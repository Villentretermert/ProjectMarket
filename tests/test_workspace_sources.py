"""Source recovery must not erase differences or claim binary reproduction."""

import io
import json
import shutil
import tarfile
from pathlib import Path

import pytest

from scripts.workspace_sources import DEFAULT, archive_files, compare, verify


def test_saved_sources_verify() -> None:
    result = verify()
    assert result["recovered_manifests"] == 5
    assert result["matching_files"] == 859
    assert result["producer_binary_reproduced"] is False


@pytest.mark.parametrize(
    "mutation", ["archive", "binding", "coverage", "comparison", "binary", "linkage"]
)
def test_rejects_corruption_and_expanded_claims(tmp_path: Path, mutation: str) -> None:
    shutil.copytree(DEFAULT, tmp_path / "kit")
    kit = tmp_path / "kit"
    review = json.loads((kit / "review.json").read_text())
    if mutation == "archive":
        (kit / "upstream.tar.gz").write_bytes(b"changed")
    elif mutation == "binding":
        review["historical_manifest_sha256"] = "0" * 64
    elif mutation == "coverage":
        review["review"]["recovered"].pop()
    elif mutation == "comparison":
        review["review"]["comparison"]["changed"] = []
    elif mutation == "binary":
        review["review"]["producer_binary_reproduced"] = True
    else:
        review["review"]["producer_linux_link_map_established"] = True
    (kit / "review.json").write_text(json.dumps(review))
    with pytest.raises(ValueError):
        verify(kit)


@pytest.mark.parametrize(
    "name", ["/absolute", "root/../escape", "root/a\\b", "other/file", "root/C:drive"]
)
def test_unsafe_member_names(name: str) -> None:
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w") as archive:
        member = tarfile.TarInfo(name)
        member.size = 1
        archive.addfile(member, io.BytesIO(b"x"))
    with pytest.raises(ValueError, match="Unsafe"):
        archive_files(buf.getvalue(), "root")


def test_symlink_is_not_read_or_followed() -> None:
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w") as archive:
        member = tarfile.TarInfo("root/link")
        member.type = tarfile.SYMTYPE
        member.linkname = "../../outside"
        archive.addfile(member)
    assert archive_files(buf.getvalue(), "root") == {}


def test_comparison_preserves_absence_and_difference() -> None:
    assert compare(
        {"same": b"1", "changed": b"2"}, {"same": b"1", "changed": b"3", "absent": b"4"}
    ) == {"matching": ["same"], "changed": ["changed"], "absent": ["absent"]}
