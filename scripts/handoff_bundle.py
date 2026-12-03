"""Build/verify an aggregate handoff without executing or extracting its contents.

The published manifest hash is the trust anchor. PASS establishes file integrity,
not release acceptance, legal clearance, or the correctness of source build claims.
This file can also run standalone outside the repository.
"""

import argparse
import hashlib
import json
import shutil
from pathlib import Path, PurePosixPath
from typing import Any

SCHEMA = "marketob-handoff/v1"
OPEN_ITEMS = [
    "alpine-package-attribution",
    "producer-native-binary-provenance",
    "nested-vendor-attribution",
    "remaining-build-source-inputs",
    "remaining-library-replacements-and-full-rebuild",
    "full-offline-toolchain-bootstrap",
    "android-and-widget-device-acceptance",
    "full-L2-on-idle-host",
    "owner-acceptance-and-external-deployment",
]


def file_hash(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def child(root: Path, name: str) -> Path:
    path = PurePosixPath(name)
    if (
        not name
        or path.is_absolute()
        or path.as_posix() != name
        or any(p in {".", ".."} for p in path.parts)
        or "\\" in name
        or ":" in name
    ):
        raise ValueError("Unsafe handoff path")
    target = root / name
    if not target.resolve().is_relative_to(root.resolve()) or target.resolve() == root.resolve():
        raise ValueError("Handoff path escapes root")
    if any(p.is_symlink() for p in (target, *target.parents) if p != root.parent):
        raise ValueError("Symlinks are not handoff files")
    return target


def verify(root: Path, expected_sha256: str) -> dict[str, Any]:
    manifest_path = child(root, "manifest.json")
    if file_hash(manifest_path) != expected_sha256:
        raise ValueError("Manifest hash differs from trusted receipt")
    if manifest_path.stat().st_size > 2_000_000:
        raise ValueError("Manifest too large")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if (
        manifest["schema"] != SCHEMA
        or manifest["coverage_state"] != "partial"
        or manifest["open_items"] != OPEN_ITEMS
        or not manifest["files"]
    ):
        raise ValueError("Handoff scope changed")
    actual = set()
    for path in root.rglob("*"):
        if path.is_symlink():
            raise ValueError("Symlink in handoff")
        if path.is_file():
            actual.add(path.relative_to(root).as_posix())
    expected = set(manifest["files"]) | {"manifest.json", "SHA256SUMS"}
    if actual != expected:
        raise ValueError("Missing or unexpected handoff files")
    for name, spec in manifest["files"].items():
        path = child(root, name)
        if (
            type(spec["bytes"]) is not int
            or path.stat().st_size != spec["bytes"]
            or file_hash(path) != spec["sha256"]
        ):
            raise ValueError("Handoff file differs: " + name)
    if (root / "SHA256SUMS").read_text().strip() != expected_sha256 + "  manifest.json":
        raise ValueError("Checksum label differs")
    return {
        "result": "PASS",
        "files": len(manifest["files"]),
        "bytes": sum(f["bytes"] for f in manifest["files"].values()),
        "coverage_state": "partial",
        "open_items": OPEN_ITEMS,
        "manifest_sha256": expected_sha256,
    }


def build(sources: dict[str, Path], output: Path, readme: str) -> dict[str, Any]:
    if output.exists():
        raise ValueError("Output must be new")
    if any(output.resolve().is_relative_to(p.resolve()) for p in sources.values()):
        raise ValueError("Output must be outside source directories")
    output.mkdir(parents=True)
    marker = output / "INCOMPLETE.txt"
    marker.write_text("Do not deliver until verified.\n")
    for role, source in sources.items():
        destination = child(output, role)
        if not source.is_dir() or source.is_symlink():
            raise ValueError("Source must be a regular directory")
        for path in sorted(source.rglob("*")):
            if path.is_symlink() or path.name == "INCOMPLETE.txt" or path.name.endswith(".env"):
                raise ValueError("Incomplete, private or linked source")
            if path.is_file():
                relative = path.relative_to(source).as_posix()
                target = child(destination, relative)
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(path, target)
    (output / "README.md").write_text(readme, encoding="utf-8")
    shutil.copyfile(Path(__file__), output / "verify.py")
    files = {}
    for path in sorted(output.rglob("*")):
        if path.is_file() and path != marker:
            files[path.relative_to(output).as_posix()] = {
                "bytes": path.stat().st_size,
                "sha256": file_hash(path),
            }
    manifest = {
        "schema": SCHEMA,
        "coverage_state": "partial",
        "open_items": OPEN_ITEMS,
        "files": files,
    }
    (output / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    receipt_hash = file_hash(output / "manifest.json")
    (output / "SHA256SUMS").write_text(receipt_hash + "  manifest.json\n", encoding="ascii")
    marker.unlink()
    try:
        return verify(output, receipt_hash)
    except Exception:
        marker.write_text("Verification failed; do not deliver.\n")
        raise


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", type=Path, required=True)
    parser.add_argument("--sha256", required=True)
    args = parser.parse_args()
    print(json.dumps(verify(args.verify, args.sha256), indent=2))


if __name__ == "__main__":
    main()
