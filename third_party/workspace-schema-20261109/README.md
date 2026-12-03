# jsonschema workspace source supplement

3 December 2026. This supplement recovers five manifests absent from the
jsonschema-rs 0.57.1 sdist, from the official `python-v0.57.1` release tag.
The annotated tag points to commit `5f2f3f341f20a9460caef88f017d10ce2dc91227`.

`upstream.tar.gz` contains the complete archive from
[that immutable revision](https://github.com/Stranger6667/jsonschema/tree/5f2f3f341f20a9460caef88f017d10ce2dc91227).
`sdist.tar.gz` contains the already locked PyPI source distribution.
`review.json` binds both hashes and the historical embedded manifest.

Recovered: benchmark-suite, jsonschema-cli, jsonschema-macros-standalone,
jsonschema-rb and jsonschema-wasm. Names and versions agree with the sdist's
unchanged Cargo.lock. 859 regular source files match byte for byte. Two Cargo
manifest differences only relocate/add a README reference; dependency
declarations remain equal. The root README is different. Fourteen regular
sdist paths are absent at the same path in the upstream archive, including
generated metadata, Cargo.lock, relocated Python files and copied license files.
The complete lists are retained; no whole-archive equality is claimed.

```text
python -m scripts.workspace_sources
```

This command reads bounded archives in memory, without extraction or source
execution. Symlinks in the upstream archive are never followed or recreated.
The source recovery does not establish the producer's exact Linux link map,
build options, PGO profile, signed attestation or reproducibility of a wheel.
The historical source kits remain unchanged. Preserve the upstream MIT license
and per-directory notices inside the archive when distributing these sources.
