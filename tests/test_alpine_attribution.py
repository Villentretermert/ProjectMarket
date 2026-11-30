"""Attribution decisions must preserve their file-level scope and evidence."""

import copy
import io
import json
import tarfile
from typing import Any

import pytest

from scripts.alpine_attribution import EVIDENCE, check, checked_files, regular_archive, tree_entries
from scripts.collect_notices import digest


def bundle() -> tuple[dict[str, Any], dict[str, bytes]]:
    review = json.loads((EVIDENCE / "review.json").read_text(encoding="utf-8"))
    return review, checked_files(review, (EVIDENCE / "evidence.tar.gz").read_bytes())


def test_published_review_has_four_honest_decisions() -> None:
    review, files = bundle()
    check(review, files)
    assert sum(bool(p["notices"]) for p in review["packages"]) == 1
    assert all(not p["package_attribution_complete"] for p in review["packages"])


@pytest.mark.parametrize(
    "field,value",
    [
        ("version", "999-r0"),
        ("source_package", "other"),
        ("source_commit", "0" * 40),
        ("declared_license", "MIT"),
    ],
)
def test_review_rejects_different_installed_identity(field: str, value: str) -> None:
    review, files = bundle()
    review["packages"][0][field] = value
    with pytest.raises(ValueError, match="identity"):
        check(review, files)


def test_review_rejects_different_proxy() -> None:
    review, files = bundle()
    review["proxy_image_id"] = "sha256:" + "0" * 64
    with pytest.raises(ValueError, match="Proxy identity"):
        check(review, files)


@pytest.mark.parametrize("mutation", ["global", "package", "gap", "scope", "wrong-package"])
def test_two_file_notice_cannot_clear_whole_package(mutation: str) -> None:
    review, files = bundle()
    target = next(p for p in review["packages"] if p["name"] == "alpine-baselayout-data")
    if mutation == "global":
        review["full_package_attribution_complete"] = True
    elif mutation == "package":
        target["package_attribution_complete"] = True
    elif mutation == "gap":
        target["open_items"] = []
    elif mutation == "scope":
        target["notices"][0]["installed_paths"] = ["*"]
    else:
        next(p for p in review["packages"] if p["name"] == "alpine-baselayout")["notices"] = (
            copy.deepcopy(target["notices"])
        )
    with pytest.raises(ValueError, match="scope|gap"):
        check(review, files)


@pytest.mark.parametrize("mutation", ["missing", "duplicate"])
def test_all_four_packages_must_be_present_once(mutation: str) -> None:
    review, files = bundle()
    if mutation == "missing":
        review["packages"].pop()
    else:
        review["packages"].append(copy.deepcopy(review["packages"][0]))
    with pytest.raises(ValueError, match="coverage"):
        check(review, files)


@pytest.mark.parametrize(
    "name",
    [
        "runtime/etc/protocols",
        "runtime/etc/services",
        "notices/netbase-copyright.txt",
        "notices/GPL-2.txt",
    ],
)
def test_embedded_notice_requires_exact_source_and_runtime_bytes(name: str) -> None:
    review, files = bundle()
    files[name] += b"tampered"
    with pytest.raises(ValueError, match="bytes differ|notice differs|terms differ"):
        check(review, files)


def test_review_rejects_changed_historical_bindings() -> None:
    review, files = bundle()
    review["bindings"][next(iter(review["bindings"]))] = "0" * 64
    with pytest.raises(ValueError, match="Historical binding"):
        check(review, files)


def test_review_rejects_changed_origin_tree() -> None:
    review, files = bundle()
    name = "trees/alpine-keys/root.json"
    tree = json.loads(files[name])
    tree["truncated"] = True
    files[name] = json.dumps(tree).encode()
    with pytest.raises(ValueError, match="Incomplete Git tree"):
        check(review, files)


def test_review_rejects_omitted_package_source() -> None:
    review, files = bundle()
    name = "trees/alpine-keys/package.json"
    tree = json.loads(files[name])
    tree["tree"].pop()
    files[name] = json.dumps(tree).encode()
    with pytest.raises(ValueError, match="directory coverage"):
        check(review, files)


def test_tree_rejects_duplicate_names() -> None:
    _, files = bundle()
    tree = json.loads(files["trees/alpine-keys/package.json"])
    tree["tree"].append(copy.deepcopy(tree["tree"][0]))
    with pytest.raises(ValueError, match="Invalid Git tree entry"):
        tree_entries(json.dumps(tree).encode())


def test_package_git_symlink_is_preserved_as_data() -> None:
    _, files = bundle()
    entries = tree_entries(files["trees/alpine-baselayout/package.json"])
    assert entries["alpine-baselayout.post-upgrade"]["mode"] == "120000"
    assert (
        files["aports/alpine-baselayout/alpine-baselayout.post-upgrade"]
        == b"alpine-baselayout.post-install"
    )


@pytest.mark.parametrize(
    "name", ["../secret", "/etc/secret", "C:/private", "a\\b", "a/./b", "a//b"]
)
def test_archive_cannot_escape_or_alias_paths(name: str) -> None:
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w") as archive:
        member = tarfile.TarInfo(name)
        member.size = 1
        archive.addfile(member, io.BytesIO(b"x"))
    with pytest.raises(ValueError, match="Unsafe archive"):
        regular_archive(buffer.getvalue())


@pytest.mark.parametrize("kind", ["symlink", "hardlink", "duplicate", "oversized"])
def test_archive_rejects_links_and_ambiguous_members(kind: str) -> None:
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w") as archive:
        member = tarfile.TarInfo("notice")
        if kind == "oversized":
            member.size = 4_000_001
            archive.addfile(member, io.BytesIO(b"x" * member.size))
        elif kind == "duplicate":
            archive.addfile(member)
            archive.addfile(member)
        else:
            member.type = tarfile.SYMTYPE if kind == "symlink" else tarfile.LNKTYPE
            member.linkname = "../../secret"
            archive.addfile(member)
    with pytest.raises(ValueError, match="Non-regular, duplicate or oversized"):
        regular_archive(buffer.getvalue())


def test_tampered_archive_fails_before_reading_members() -> None:
    review, _ = bundle()
    with pytest.raises(ValueError, match="archive SHA-256"):
        checked_files(review, b"not a tar")


def test_manifest_cannot_skip_or_relabel_archived_files() -> None:
    review, _ = bundle()
    review["files"].pop(next(iter(review["files"])))
    with pytest.raises(ValueError, match="file coverage"):
        checked_files(review, (EVIDENCE / "evidence.tar.gz").read_bytes())


def test_recomputed_archive_hash_does_not_hide_changed_file() -> None:
    review, files = bundle()
    name = next(iter(files))
    files[name] += b"changed"
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w") as archive:
        for key, raw in files.items():
            member = tarfile.TarInfo(key)
            member.size = len(raw)
            archive.addfile(member, io.BytesIO(raw))
    review["archive_sha256"] = digest(buffer.getvalue())
    with pytest.raises(ValueError, match="size mismatch"):
        checked_files(review, buffer.getvalue())
