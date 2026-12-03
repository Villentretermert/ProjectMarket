"""Aggregate delivery rejects changed bytes, hidden extras and unsafe locations."""

import json
from pathlib import Path
from typing import Any

import pytest

from scripts.handoff_bundle import build, child, file_hash, verify
from scripts.native_graph import validate_report


def kit(tmp_path: Path) -> tuple[Path, dict[str, Any]]:
    source = tmp_path / "source"
    source.mkdir()
    (source / "public.txt").write_text("Public source evidence")
    output = tmp_path / "kit"
    receipt = build({"component": source}, output, "Local pilot, partial coverage")
    return output, receipt


def test_roundtrip_and_trust_anchor(tmp_path: Path) -> None:
    output, receipt = kit(tmp_path)
    assert verify(output, receipt["manifest_sha256"]) == receipt
    with pytest.raises(ValueError, match="trusted receipt"):
        verify(output, "0" * 64)


@pytest.mark.parametrize("mutation", ["missing", "extra", "bytes", "scope", "path", "label"])
def test_tampering(tmp_path: Path, mutation: str) -> None:
    output, receipt = kit(tmp_path)
    manifest = json.loads((output / "manifest.json").read_text())
    if mutation == "missing":
        (output / "component/public.txt").unlink()
    elif mutation == "extra":
        (output / "unexpected.txt").write_text("extra")
    elif mutation == "bytes":
        (output / "component/public.txt").write_text("changed")
    elif mutation == "label":
        (output / "SHA256SUMS").write_text("wrong")
    else:
        if mutation == "scope":
            manifest["coverage_state"] = "complete"
        else:
            manifest["files"]["../escape"] = {"bytes": 0, "sha256": "0" * 64}
        (output / "manifest.json").write_text(json.dumps(manifest))
        receipt["manifest_sha256"] = file_hash(output / "manifest.json")
    with pytest.raises(ValueError):
        verify(output, receipt["manifest_sha256"])


@pytest.mark.parametrize(
    "name", ["../escape", "/absolute", "a/../escape", "a\\b", "C:drive", ".", "a//b"]
)
def test_reject_unsafe_relative_paths(tmp_path: Path, name: str) -> None:
    with pytest.raises(ValueError):
        child(tmp_path, name)


@pytest.mark.parametrize("name", ["secret.env", "INCOMPLETE.txt"])
def test_incomplete_or_private_input(tmp_path: Path, name: str) -> None:
    source = tmp_path / "source"
    source.mkdir()
    (source / name).write_text("not for delivery")
    with pytest.raises(ValueError, match="Incomplete"):
        build({"component": source}, tmp_path / "kit", "readme")


def test_cannot_build_inside_input(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="outside"):
        build({"component": tmp_path}, tmp_path / "nested", "readme")


@pytest.mark.parametrize("mutation", ["missing", "failed", "lock", "empty"])
def test_failed_linux_graph_cannot_pass(mutation: str) -> None:
    rows = [
        {"name": name, "returncode": 0, "lock_unchanged": True, "lines": 1}
        for name in ["jsonschema-rs", "pydantic-core", "rpds-py"]
    ]
    validate_report(rows)
    if mutation == "missing":
        rows.pop()
    elif mutation == "failed":
        rows[0]["returncode"] = 101
    elif mutation == "lock":
        rows[0]["lock_unchanged"] = False
    else:
        rows[0]["lines"] = 0
    with pytest.raises(ValueError):
        validate_report(rows)
