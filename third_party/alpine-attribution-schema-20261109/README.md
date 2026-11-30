# Scoped Alpine attribution review · 30 November 2026

This sidecar supplements the historical notice/source kits without changing them.
It binds four package decisions to the current proxy image
`sha256:031c3f1f15156d1a0054dbe3328220c81ca0090b9dab5384fd0210d88672164b`.

| Package | Decision | Remaining scope |
|---|---|---|
| alpine-baselayout 3.7.2-r0 | No additional package notice found in the reviewed inputs | Package attribution remains unresolved |
| alpine-baselayout-data 3.7.2-r0 | netbase 6.4 copyright applies to the two exact files `etc/protocols` and `etc/services` | Other package files remain unresolved |
| alpine-keys 2.6-r0 | MIT declaration and public signing-key data retained | No package-specific copyright/permission notice established |
| alpine-release 3.23.7-r0 | MIT declaration and generated release-data recipe retained | No package-specific copyright/permission notice established |

All four package-level gaps remain open. There is no new blanket MIT notice,
inferred copyright holder, legal conclusion, or authorization to distribute.
Maintainer and commit-author identities are not used as copyright evidence.

## Evidence

`review.json` indexes 83 files inside `evidence.tar.gz` (299,717 bytes).
Archive SHA-256:
`2a9f69da4288825129ec3b7d20866ee806bc9a6af500c6932c4513bcb9e3019c`.

- All 39 pinned inputs of the three aports origins, including APKBUILD,
  package scripts, public keys, and the two netbase files.
- Nine non-recursive GitHub API tree listings: root, main, package at each
  recorded aports revision. Twenty-seven root/main blob files are retained.
  None of those directory listings names a repository-wide LICENSE/COPYING;
  the checked README/CODINGSTYLE texts provide no blanket license notice.
  This bounded observation is not a claim about every file, historical revision,
  Alpine repository, or unpublished upstream statement.
- The exact Debian netbase 6.4 source archive, already referenced in the
  historical Debian manifest. Its `netbase/etc/protocols` and `netbase/etc/services`
  match both Alpine recipe inputs and files from the immutable proxy image.
- `notices/netbase-copyright.txt` is the unchanged `netbase/debian/copyright`.
  `notices/GPL-2.txt` is the unchanged standard GPL-2 text from the existing
  notice collection. The latter is license terms, not component authorship.
- Five allowlisted public files read from a fresh isolated proxy container:
  APK installed metadata, protocols, services, alpine-release and os-release.
  No application volume, environment secret, or running service was inspected.

Git symlink `alpine-baselayout.post-upgrade` is preserved as its link-target
bytes, not followed or recreated. All archive members are regular data files.
APKBUILD and downloaded scripts are never executed.

## Verify

Run from the ProjectMarket repository root with Python 3.14; the verifier uses
only the standard library and existing repository helpers. Git, Docker and
network access are not needed for the first command.

```text
python -m scripts.alpine_attribution
python -m scripts.alpine_attribution --fetch-check
python -m scripts.alpine_attribution --probe --wsl Ubuntu
```

The optional fetch check independently rereads 76 public source inputs and
compares bytes/Git-tree entries. JSON whitespace from GitHub is not an identity.
The optional probe needs the pinned image already present; it runs with no
network, no host volumes, a read-only filesystem and dropped capabilities.
On native Linux omit `--wsl Ubuntu`.

The verifier rejects changed historical bindings, versions, origin commits,
missing/duplicate files, archive links, altered source/runtime bytes, widened
notice scope, and removal of unresolved package gaps. PASS means the scoped
evidence agrees; it does not mean that full package attribution is complete.

For reading, open the archive in an archive viewer and use the paths in
`review.json`. This is an additional artifact; older Docker/source kits do not
automatically contain it. [Review and source links](../../docs/licensing/ALPINE_ATTRIBUTION.md).
