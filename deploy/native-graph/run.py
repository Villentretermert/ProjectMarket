"""Resolve sources inside the disposable Linux container without executing build scripts."""

import hashlib
import json
import os
import shutil
import subprocess
import tarfile
from pathlib import Path

root = Path("/work")
cfg = json.loads((root / "config.json").read_text())
vendor = root / "vendor"
vendor.mkdir()
for spec in cfg["inputs"]:
    p = root / "inputs" / spec["path"]
    destination = vendor if spec["kind"] == "crate" else root / "projects"
    destination.mkdir(exist_ok=True)
    with tarfile.open(p) as t:
        t.extractall(destination, filter="data")
    if spec["kind"] == "crate":
        folder = vendor / (spec["name"] + "-" + spec["version"])
        files = {
            str(f.relative_to(folder)): hashlib.sha256(f.read_bytes()).hexdigest()
            for f in folder.rglob("*")
            if f.is_file()
        }
        (folder / ".cargo-checksum.json").write_text(
            json.dumps({"package": spec["sha256"], "files": files})
        )
with tarfile.open(root / "upstream.tar.gz") as t:
    t.extractall(root / "upstream", filter="data")
up = next((root / "upstream").iterdir())
js = root / "projects/jsonschema_rs-0.57.1"
for child in (up / "crates").iterdir():
    if child.is_dir() and (not (js / "crates" / child.name).exists()):
        shutil.copytree(child, js / "crates" / child.name, symlinks=True)
(root / ".cargo").mkdir()
(root / ".cargo/config.toml").write_text(
    '[source.crates-io]\nreplace-with="vendored"\n[source.vendored]\ndirectory="/work/vendor"\n[net]\noffline=true\n'
)
results = []
out = root / "results"
out.mkdir()
for version in ("1.98.1", "1.99.0"):
    tc = root / ("tc-" + version)
    tc.mkdir()
    for component in ("cargo", "rustc", "rust-std"):
        p = root / "toolchains" / f"{component}-{version}-x86_64-unknown-linux-gnu.tar.xz"
        tmp = root / "unpack"
        tmp.mkdir(exist_ok=True)
        with tarfile.open(p) as t:
            t.extractall(tmp, filter="data")
        dist = next(tmp.iterdir())
        folder = dist / (
            "rust-std-x86_64-unknown-linux-gnu" if component == "rust-std" else component
        )
        shutil.copytree(folder, tc, dirs_exist_ok=True, symlinks=True)
        shutil.rmtree(tmp)
    for name, folder, manifest in (
        [("jsonschema-rs", "jsonschema_rs-0.57.1", "crates/jsonschema-py/Cargo.toml")]
        if version == "1.98.1"
        else [
            ("pydantic-core", "pydantic_core-2.50.1", "Cargo.toml"),
            ("rpds-py", "rpds_py-2026.9.1", "Cargo.toml"),
        ]
    ):
        project = root / "projects" / folder
        lock = hashlib.sha256((project / "Cargo.lock").read_bytes()).hexdigest()
        env = dict(
            os.environ,
            PATH=str(tc / "bin") + ":" + os.environ["PATH"],
            CARGO_HOME="/work/cargo",
            RUSTUP_TOOLCHAIN=version,
        )
        cmd = [
            str(tc / "bin/cargo"),
            "tree",
            "--offline",
            "--locked",
            "--target",
            "x86_64-unknown-linux-gnu",
            "--edges",
            "normal,build",
            "--prefix",
            "none",
            "--format",
            "{p}|{f}",
            "--manifest-path",
            str(project / manifest),
        ]
        p = subprocess.run(cmd, cwd=root, env=env, capture_output=True, text=True, timeout=180)
        (out / (name + ".tree.txt")).write_text(p.stdout)
        (out / (name + ".stderr.txt")).write_text(p.stderr)
        results.append(
            {
                "name": name,
                "rust": version,
                "returncode": p.returncode,
                "lines": len(p.stdout.splitlines()),
                "lock_unchanged": lock
                == hashlib.sha256((project / "Cargo.lock").read_bytes()).hexdigest(),
                "stderr_tail": p.stderr[-1500:],
            }
        )
(out / "result.json").write_text(json.dumps(results, indent=2))
print(json.dumps(results), flush=True)
