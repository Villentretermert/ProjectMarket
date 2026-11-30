"""Verify a scoped Alpine attribution review without executing downloaded code.

This supplements the historical inventories; it never marks a whole package
cleared merely because two embedded data files have an upstream notice.
"""

import argparse
import base64
import concurrent.futures
import io
import json
import re
import subprocess
import tarfile
import urllib.request
from pathlib import Path, PurePosixPath
from typing import Any

from scripts.alpine_notices import verify_file, verify_recipe
from scripts.collect_notices import ROOT, digest

EVIDENCE = ROOT / "third_party/alpine-attribution-schema-20261109"
NAMES = {"alpine-baselayout", "alpine-baselayout-data", "alpine-keys", "alpine-release"}
SOURCE_MANIFEST = "third_party/alpine-68958f1/sources.json"
INVENTORY = "third_party/schema-20261109/inventory.json"
RECIPE = "third_party/delivery-schema-20261109/recipe.json"
DEBIAN = "third_party/debian-68958f1/manifest.json"
BASE = "third_party/68958f1/inventory.json"
BINDINGS = {SOURCE_MANIFEST, INVENTORY, RECIPE, DEBIAN, BASE}
RUNTIME = {
    "lib/apk/db/installed",
    "etc/protocols",
    "etc/services",
    "etc/alpine-release",
    "usr/lib/os-release",
}
NOTICE: dict[str, Any] = {
    "path": "notices/netbase-copyright.txt",
    "terms": "notices/GPL-2.txt",
    "installed_paths": ["etc/protocols", "etc/services"],
    "scope": "Only the two exact netbase 6.4 files; no inference for other package files.",
}


def regular_archive(raw: bytes) -> dict[str, bytes]:
    """Read bounded data in memory; no links or filesystem extraction."""
    result: dict[str, bytes] = {}
    total = 0
    with tarfile.open(fileobj=io.BytesIO(raw), mode="r|*") as archive:
        for member in archive:
            name = member.name
            path = PurePosixPath(name)
            if (
                not name
                or path.is_absolute()
                or path.as_posix() != name
                or any(p in {"..", "."} for p in path.parts)
                or "\\" in name
                or ":" in name
                or "\0" in name
            ):
                raise ValueError("Unsafe archive path")
            if not member.isfile() or name in result or not 0 <= member.size <= 4_000_000:
                raise ValueError("Non-regular, duplicate or oversized member")
            total += member.size
            if total > 10_000_000 or len(result) >= 256:
                raise ValueError("Archive budget exceeded")
            stream = archive.extractfile(member)
            assert stream is not None
            value = stream.read(member.size + 1)
            if len(value) != member.size:
                raise ValueError("Truncated member")
            result[name] = value
    return result


def checked_files(review: dict[str, Any], archive: bytes) -> dict[str, bytes]:
    if digest(archive) != review["archive_sha256"]:
        raise ValueError("Evidence archive SHA-256 mismatch")
    files = regular_archive(archive)
    if set(files) != set(review["files"]):
        raise ValueError("Evidence file coverage mismatch")
    for name, raw in files.items():
        spec = review["files"][name]
        if type(spec["size"]) is not int or len(raw) != spec["size"]:
            raise ValueError("Evidence size mismatch")
        verify_file(raw, spec)
    return files


def tree_entries(raw: bytes) -> dict[str, dict[str, str]]:
    tree = json.loads(raw)
    entries = tree["tree"]
    if tree.get("truncated") is not False or not isinstance(entries, list):
        raise ValueError("Incomplete Git tree")
    result = {}
    for entry in entries:
        name = entry["path"]
        if (
            not isinstance(name, str)
            or name in {"", ".", ".."}
            or any(c in name for c in "/\\:\0")
            or name in result
            or entry["type"] not in {"blob", "tree"}
            or entry["mode"] not in {"100644", "100755", "120000", "040000"}
            or not re.fullmatch(r"[0-9a-f]{40}", entry["sha"])
        ):
            raise ValueError("Invalid Git tree entry")
        result[name] = {k: entry[k] for k in ["path", "type", "mode", "sha"]}
    return result


def check(review: dict[str, Any], files: dict[str, bytes], root: Path = ROOT) -> None:
    if (
        review["schema_version"] != 1
        or review["full_package_attribution_complete"] is not False
        or set(review["bindings"]) != BINDINGS
    ):
        raise ValueError("Review scope or bindings changed")
    bound = {}
    for path, expected in review["bindings"].items():
        raw = (root / path).read_bytes()
        if digest(raw) != expected:
            raise ValueError("Historical binding changed: " + path)
        bound[path] = json.loads(raw)
    proxy = next(i for i in bound[INVENTORY]["images"] if i["role"] == "proxy")
    if review["proxy_image_id"] != proxy["id"] or proxy["id"] != bound[RECIPE]["images"]["proxy"]:
        raise ValueError("Proxy identity mismatch")
    packages = {p["name"]: p for p in review["packages"]}
    if set(packages) != NAMES or len(review["packages"]) != len(NAMES):
        raise ValueError("Package coverage mismatch")
    components = {p["name"]: p for p in proxy["components"] if p["name"] in NAMES}
    records = {}
    for block in files["runtime/lib/apk/db/installed"].decode().split("\n\n"):
        row = dict(line.split(":", 1) for line in block.splitlines() if ":" in line)
        if row.get("P") in NAMES:
            if row["P"] in records:
                raise ValueError("Duplicate installed package")
            records[row["P"]] = row
    if set(records) != NAMES:
        raise ValueError("Installed package coverage mismatch")
    for name, package in packages.items():
        for field, apk_field in [
            ("version", "V"),
            ("source_package", "o"),
            ("source_commit", "c"),
            ("declared_license", "L"),
        ]:
            if (
                package[field] != components[name][field]
                or package[field] != records[name][apk_field]
            ):
                raise ValueError("Installed package identity mismatch")
        expected = (
            "partial-subcomponent-notice" if name == "alpine-baselayout-data" else "unresolved"
        )
        if (
            package["decision"] != expected
            or package["package_attribution_complete"] is not False
            or package["open_items"] != ["package-attribution"]
            or package["notices"] != ([NOTICE] if name == "alpine-baselayout-data" else [])
        ):
            raise ValueError("Attribution scope or unresolved gap changed")

    origins = {
        o["name"]: o
        for o in bound[SOURCE_MANIFEST]["origins"]
        if o["name"] in {p["source_package"] for p in packages.values()}
    }
    if set(review["trees"]) != set(origins):
        raise ValueError("Origin coverage mismatch")
    expected_files = {"runtime/" + name for name in RUNTIME}
    expected_files.update(["netbase/netbase_6.4.tar.xz", NOTICE["path"], NOTICE["terms"]])
    for name, origin in origins.items():
        for spec in origin["files"]:
            verify_file(files[spec["path"]], spec)
            if review["files"][spec["path"]].get("url") != spec["url"]:
                raise ValueError("Source URL changed")
            expected_files.add(spec["path"])
        verify_recipe(origin, files)
        recipe = files[origin["recipe_path"]].decode()
        declared = re.search(r'^license="([^"]+)"$', recipe, re.M)
        if not declared or any(
            p["declared_license"] != declared[1]
            for p in packages.values()
            if p["source_package"] == name
        ):
            raise ValueError("Declared recipe license differs")
        lookup = origin["commit"]
        for level, child in [("root", "main"), ("main", name), ("package", None)]:
            path = f"trees/{name}/{level}.json"
            if review["trees"][name].get(level) != path:
                raise ValueError("Tree scope changed")
            expected_files.add(path)
            tree = json.loads(files[path])
            url = "https://api.github.com/repos/alpinelinux/aports/git/trees/" + lookup
            if tree["sha"] != lookup or review["files"][path].get("url") != url:
                raise ValueError("Tree revision linkage changed")
            entries = tree_entries(files[path])
            if level == "package":
                expected_blobs = {
                    Path(f["path"]).name: f["git_blob"]
                    for f in origin["files"]
                    if f["path"].startswith("aports/")
                }
                if {
                    n: e["sha"] for n, e in entries.items() if e["type"] == "blob"
                } != expected_blobs or len(entries) != len(expected_blobs):
                    raise ValueError("Package directory coverage changed")
            else:
                for entry in entries.values():
                    if entry["type"] != "blob":
                        continue
                    path = f"ancestors/{name}/{level}/{entry['path']}"
                    expected_files.add(path)
                    spec = review["files"][path]
                    relative = ("main/" if level == "main" else "") + entry["path"]
                    url = f"https://raw.githubusercontent.com/alpinelinux/aports/{origin['commit']}/{relative}"
                    if spec.get("git_blob") != entry["sha"] or spec.get("url") != url:
                        raise ValueError("Ancestor blob linkage changed")
                    verify_file(files[path], spec)
            if child:
                if entries[child]["type"] != "tree":
                    raise ValueError("Expected child tree")
                lookup = entries[child]["sha"]
    if set(files) != expected_files:
        raise ValueError("Review input coverage changed")

    package = next(p for p in bound[DEBIAN]["packages"] if p["package"] == "netbase")
    source = next(f for f in package["files"] if f["name"] == "netbase_6.4.tar.xz")
    raw = files["netbase/" + source["name"]]
    url = "https://deb.debian.org/debian/" + package["directory"] + "/" + source["name"]
    if (
        package["version"] != "6.4"
        or len(raw) != source["size"]
        or digest(raw) != source["sha256"]
        or review["files"]["netbase/" + source["name"]].get("url") != url
    ):
        raise ValueError("Netbase source identity differs")
    with tarfile.open(fileobj=io.BytesIO(raw)) as archive:
        for relative in ["etc/protocols", "etc/services", "debian/copyright"]:
            members = [m for m in archive.getmembers() if m.name == "netbase/" + relative]
            if len(members) != 1 or not members[0].isfile() or members[0].size > 100_000:
                raise ValueError("Ambiguous netbase member")
            stream = archive.extractfile(members[0])
            assert stream is not None
            value = stream.read()
            if relative.startswith("etc/"):
                source_path = "sources/alpine-baselayout/" + Path(relative).name + "-6.4"
                if value != files[source_path] or value != files["runtime/" + relative]:
                    raise ValueError("Netbase installed/source bytes differ")
            elif value != files[NOTICE["path"]]:
                raise ValueError("Netbase notice differs")
    shared = next(
        n
        for im in bound[BASE]["images"]
        for n in im["shared_notices"]
        if n["source_path"] == "usr/share/common-licenses/GPL-2"
    )
    if digest(files[NOTICE["terms"]]) != shared["sha256"]:
        raise ValueError("Standard GPL terms differ")
    if files["runtime/etc/alpine-release"] != b"3.23.7\n":
        raise ValueError("Installed release differs")


def replay(review: dict[str, Any], files: dict[str, bytes]) -> int:
    """Refetch public inputs. JSON formatting is not part of a Git-tree identity."""

    def fetch(name: str) -> None:
        spec = review["files"][name]
        url = spec["url"]
        if not url.startswith(
            (
                "https://api.github.com/repos/alpinelinux/aports/",
                "https://raw.githubusercontent.com/alpinelinux/aports/",
                "https://distfiles.alpinelinux.org/",
                "https://deb.debian.org/debian/",
            )
        ):
            raise ValueError("Unexpected source URL")
        request = urllib.request.Request(url, headers={"User-Agent": "MarkeTOB-attribution/1"})
        with urllib.request.urlopen(request, timeout=45) as response:
            raw = response.read(4_000_001)
        if len(raw) > 4_000_000:
            raise ValueError("Oversized download")
        if name.startswith("trees/"):
            if json.loads(raw)["sha"] != json.loads(files[name])["sha"] or tree_entries(
                raw
            ) != tree_entries(files[name]):
                raise ValueError("Replayed tree differs")
        else:
            if "/git/blobs/" in url:
                value = json.loads(raw)
                if value["encoding"] != "base64":
                    raise ValueError("Unexpected blob encoding")
                raw = base64.b64decode(value["content"], validate=False)
            if raw != files[name]:
                raise ValueError("Replayed source differs: " + name)

    names = [name for name, spec in review["files"].items() if "url" in spec]
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        list(pool.map(fetch, names))
    return len(names)


def probe(image: str, files: dict[str, bytes], wsl: str | None) -> None:
    prefix = ["wsl", "-d", wsl, "--exec"] if wsl else []
    command = prefix + [
        "docker",
        "run",
        "--rm",
        "--pull=never",
        "--network=none",
        "--read-only",
        "--cap-drop=ALL",
        "--security-opt=no-new-privileges",
        "--memory=128m",
        "--pids-limit=32",
        "--workdir=/",
        "--entrypoint=/bin/tar",
        image,
        "-c",
        *sorted(RUNTIME),
    ]
    observed = regular_archive(subprocess.check_output(command, stderr=subprocess.PIPE))
    if observed != {name: files["runtime/" + name] for name in RUNTIME}:
        raise ValueError("Immutable-image evidence differs")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evidence", type=Path, default=EVIDENCE)
    parser.add_argument("--fetch-check", action="store_true")
    parser.add_argument("--probe", action="store_true")
    parser.add_argument("--wsl")
    args = parser.parse_args()
    review = json.loads((args.evidence / "review.json").read_text(encoding="utf-8"))
    files = checked_files(review, (args.evidence / "evidence.tar.gz").read_bytes())
    check(review, files)
    result: dict[str, Any] = {
        "result": "PASS",
        "packages_reviewed": 4,
        "package_attribution_gaps_remaining": 4,
        "scoped_notice_files": 2,
        "evidence_files": len(files),
        "archive_sha256": review["archive_sha256"],
    }
    if args.fetch_check:
        result["public_inputs_replayed"] = replay(review, files)
    if args.probe:
        probe(review["proxy_image_id"], files, args.wsl)
        result["immutable_image_probe"] = "PASS"
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
