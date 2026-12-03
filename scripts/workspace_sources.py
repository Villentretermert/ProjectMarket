"""Check the jsonschema release supplement without executing source/build scripts."""

import argparse
import hashlib
import io
import json
import tarfile
import tomllib
from pathlib import Path, PurePosixPath
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT / "third_party/workspace-schema-20261109"
COMMIT = "5f2f3f341f20a9460caef88f017d10ce2dc91227"
UPSTREAM_SHA = "2550e14050d0331e2ccad408305a50582175514b2c8c6b5fe7ff8d6c1dc83e1c"
SDIST_SHA = "08ed69730c526544aff246d802373a2abf76082eb1aa7759528d104cad9a883b"
MANIFEST = "third_party/embedded-68958f1/sources.json"


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def archive_files(raw: bytes, prefix: str) -> dict[str, bytes]:
    """Bounded in-memory reads; symlinks are not dereferenced or created."""
    result = {}
    seen: set[str] = set()
    total = 0
    with tarfile.open(fileobj=io.BytesIO(raw), mode="r|*") as archive:
        for member in archive:
            path = PurePosixPath(member.name)
            if (
                not member.name
                or path.is_absolute()
                or ".." in path.parts
                or "\\" in member.name
                or ":" in member.name
                or path.parts[0] != prefix
                or member.name in seen
                or len(seen) >= 10000
            ):
                raise ValueError("Unsafe, duplicate or excessive archive member")
            seen.add(member.name)
            if member.isdir() or member.issym():
                continue
            if not member.isfile() or not 0 <= member.size <= 8_000_000:
                raise ValueError("Unsupported or oversized archive member")
            total += member.size
            if total > 64_000_000 or len(path.parts) < 2:
                raise ValueError("Archive byte budget or root file")
            stream = archive.extractfile(member)
            assert stream is not None
            value = stream.read(member.size + 1)
            if len(value) != member.size:
                raise ValueError("Truncated archive member")
            result[PurePosixPath(*path.parts[1:]).as_posix()] = value
    return result


def compare(upstream: dict[str, bytes], sdist: dict[str, bytes]) -> dict[str, Any]:
    matched, changed, absent = [], [], []
    for path, raw in sorted(sdist.items()):
        if path not in upstream:
            absent.append(path)
        elif upstream[path] != raw:
            changed.append(path)
        else:
            matched.append(path)
    return {"matching": matched, "changed": changed, "absent": absent}


def inspect(upstream_raw: bytes, sdist_raw: bytes, parent: dict[str, Any]) -> dict[str, Any]:
    if sha(upstream_raw) != UPSTREAM_SHA or sha(sdist_raw) != SDIST_SHA:
        raise ValueError("Pinned source archive differs")
    upstream = archive_files(upstream_raw, "jsonschema-" + COMMIT)
    sdist = archive_files(sdist_raw, "jsonschema_rs-0.57.1")
    lock = sdist["Cargo.lock"]
    if sha(lock) != parent["cargo_lock"]["sha256"]:
        raise ValueError("Historical Cargo.lock differs")
    wanted = {p["name"]: p["version"] for p in parent["workspace_entries"] if not p["member"]}
    recovered = []
    for path, raw in sorted(upstream.items()):
        if not path.endswith("/Cargo.toml"):
            continue
        package = tomllib.loads(raw.decode()).get("package", {})
        if package.get("name") not in wanted:
            continue
        if wanted[package["name"]] != package["version"]:
            raise ValueError("Recovered workspace version differs")
        recovered.append(
            {
                "path": path,
                "name": package["name"],
                "version": package["version"],
                "sha256": sha(raw),
            }
        )
    if {p["name"] for p in recovered} != set(wanted) or len(recovered) != len(wanted):
        raise ValueError("Recovered workspace coverage differs")
    # Maturin relocates README/license/Python files in the sdist. Dependency
    # declarations in the two changed manifests must remain semantically equal.
    differences = compare(upstream, sdist)
    for path in differences["changed"]:
        if path.endswith("Cargo.toml"):
            a, b = (tomllib.loads(raw.decode()) for raw in (upstream[path], sdist[path]))
            a["package"].pop("readme", None)
            b["package"].pop("readme", None)
            if a != b:
                raise ValueError("Packaging changed dependency declarations")
    if upstream["crates/jsonschema-py/Cargo.toml"] != sdist["crates/jsonschema-py/Cargo.toml"]:
        raise ValueError("Python binding manifest differs")
    return {
        "upstream_commit": COMMIT,
        "upstream_archive_sha256": UPSTREAM_SHA,
        "sdist_sha256": SDIST_SHA,
        "cargo_lock_sha256": sha(lock),
        "recovered": recovered,
        "comparison": differences,
        "producer_binary_reproduced": False,
        "producer_linux_link_map_established": False,
    }


def verify(directory: Path = DEFAULT) -> dict[str, Any]:
    manifest_raw = (ROOT / MANIFEST).read_bytes()
    manifest = json.loads(manifest_raw)
    parent = next(p for p in manifest["parents"] if p["name"] == "jsonschema-rs")
    recorded = json.loads((directory / "review.json").read_text(encoding="utf-8"))
    if recorded["historical_manifest_sha256"] != sha(manifest_raw):
        raise ValueError("Historical manifest binding changed")
    actual = inspect(
        (directory / "upstream.tar.gz").read_bytes(),
        (directory / "sdist.tar.gz").read_bytes(),
        parent,
    )
    if recorded["review"] != actual:
        raise ValueError("Recorded source comparison or scope differs")
    return {
        "result": "PASS",
        "recovered_manifests": len(actual["recovered"]),
        "matching_files": len(actual["comparison"]["matching"]),
        "producer_binary_reproduced": False,
        "producer_linux_link_map_established": False,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path, default=DEFAULT)
    print(json.dumps(verify(parser.parse_args().directory), indent=2))


if __name__ == "__main__":
    main()
