"""Resolve Linux Rust source graphs offline with pinned inputs; no binary/linkage claim.

The source caches described in docs/licensing/NATIVE_WORKSPACE.md must exist.
Only missing official Cargo archives are fetched; hashes are verified before use.
"""

import argparse
import hashlib
import io
import json
import subprocess
import tarfile
import tomllib
import urllib.request
import uuid
from pathlib import Path
from typing import Any


def validate_report(rows: list[dict[str, Any]]) -> None:
    expected = {"jsonschema-rs", "pydantic-core", "rpds-py"}
    if len(rows) != 3 or {r["name"] for r in rows} != expected:
        raise ValueError("Incomplete native graph results")
    if any(
        r["returncode"] != 0 or r["lock_unchanged"] is not True or r["lines"] <= 0 for r in rows
    ):
        raise ValueError("Graph resolution failed or changed its lock")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    output = args.output.resolve()
    if output.exists() or not output.is_relative_to(root / ".local"):
        raise ValueError("Choose a new output directory below .local")
    output.mkdir(parents=True)
    cache = root / ".local/pm023/embedded-notices/sources"
    tool = root / ".local/pm023/native-provenance/sources"
    from scripts.workspace_sources import verify

    verify()
    manifest = json.loads((root / "third_party/embedded-68958f1/sources.json").read_text())
    extras = []
    for version in ("1.98.1", "1.99.0"):
        channel_raw = (root / f".local/pm023/native-provenance/rust-{version}.toml").read_bytes()
        channel_spec = next(
            e
            for e in json.loads((root / "third_party/native-68958f1/sources.json").read_text())[
                "evidence"
            ]
            if e["path"] == f"channels/rust-{version}.toml"
        )
        assert hashlib.sha256(channel_raw).hexdigest() == channel_spec["sha256"]
        channel = tomllib.loads(channel_raw.decode())
        for component in ("cargo", "rustc", "rust-std"):
            spec = channel["pkg"][component]["target"]["x86_64-unknown-linux-gnu"]
            p = tool / spec["xz_url"].split("/")[-1]
            if not p.exists():
                with urllib.request.urlopen(spec["xz_url"], timeout=90) as response:
                    p.write_bytes(response.read(200000001))
            assert hashlib.sha256(p.read_bytes()).hexdigest() == spec["xz_hash"]
            extras.append((p, version, component))
    inputs = []
    for spec in manifest["inputs"]:
        if spec["kind"] == "crate" or (
            spec["kind"] == "sdist"
            and spec["name"] in ("jsonschema-rs", "pydantic-core", "rpds-py")
        ):
            p = cache / spec["path"]
            assert hashlib.sha256(p.read_bytes()).hexdigest() == spec["sha256"]
            inputs.append(spec)
    runner = (root / "deploy/native-graph/run.py").read_text(encoding="utf-8")
    input_tar = output / "linux-inputs.tar"
    with tarfile.open(input_tar, "w") as t:
        for spec in inputs:
            t.add(cache / spec["path"], arcname="inputs/" + spec["path"])
        for p, _version, _component in extras:
            t.add(p, arcname="toolchains/" + p.name)
        t.add(
            root / "third_party/workspace-schema-20261109/upstream.tar.gz",
            arcname="upstream.tar.gz",
        )
        for name, raw in [
            ("run.py", runner.encode()),
            ("config.json", json.dumps({"inputs": inputs}).encode()),
        ]:
            info = tarfile.TarInfo(name)
            info.size = len(raw)
            t.addfile(info, io.BytesIO(raw))
    print("Prepared pinned sources/toolchains", input_tar.stat().st_size, flush=True)
    image = "sha256:97570a3fc6ce9a11509b589c33c55ab8e01e75045c582046d1b616d4adbd53b8"
    volume = "marketob-graph-" + uuid.uuid4().hex[:10]
    name = volume + "-job"

    def docker(*args: str, **kwargs: Any) -> subprocess.CompletedProcess[Any]:
        return subprocess.run(
            ["wsl", "-d", "Ubuntu", "--exec", "docker", *args], check=True, **kwargs
        )

    docker("volume", "create", volume, stdout=subprocess.DEVNULL)
    base = [
        "--pull=never",
        "--network=none",
        "--read-only",
        "--user=0",
        "--cap-drop=ALL",
        "--security-opt=no-new-privileges",
        "--cpus=2",
        "--memory=3g",
        "--pids-limit=256",
        "--mount",
        f"type=volume,src={volume},dst=/work",
        "--workdir=/work",
        "--entrypoint=python",
    ]
    try:
        with input_tar.open("rb") as f:
            docker(
                "run",
                "--rm",
                "-i",
                *base,
                image,
                "-c",
                "import tarfile,sys; "
                "tarfile.open(fileobj=sys.stdin.buffer,mode='r|')"
                ".extractall('/work',filter='data')",
                stdin=f,
            )
        docker("run", "--name", name, *base, image, "/work/run.py")
        dest = output / "linux-graphs"
        dest.mkdir(exist_ok=True)
        docker(
            "cp", name + ":/work/results/.", str(dest).replace("C:", "/mnt/c").replace("\\", "/")
        )
        validate_report(json.loads((dest / "result.json").read_text(encoding="utf-8")))
    finally:
        subprocess.run(
            ["wsl", "-d", "Ubuntu", "--exec", "docker", "rm", "-f", name],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        docker("volume", "rm", volume, stdout=subprocess.DEVNULL)


if __name__ == "__main__":
    main()
