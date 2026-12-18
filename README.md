# wurda-lexicon-data

Curated Proto-Germanic (`gem-pro`) lexicon overlays, stable ID map, builder configuration, source bibliography, and release checklists for the [Wurda](https://github.com/andskur/wurda) project.

Raw upstream Wiktextract dumps are never committed to git; releases combine this repository with the pinned `2026-10-01` extract (`gem-pro-2026-10-01.jsonl.zst`) configured in [config/build.toml](config/build.toml).

## Repository layout

- [config/build.toml](config/build.toml): Pinned Wiktextract `2026-10-01` source metadata and SHA-256 checksums (`extract_sha256` and `extract_content_sha256`), `gem-pro` pairing/suffix settings, and release gates (`min_sdk = "0.1.0"`, `fail_on_unexplained_form_differences = true`).
- [ids/gem-pro.tsv](ids/gem-pro.tsv): Stable permanent entry ID map (`5,760` `gem-pro/<slug>-<n>` rows plus TSV header).
- [curated/gem-pro/](curated/gem-pro/): Per-entry curated YAML files (`193` files covering `254` curated operations, all `status: imported` pending review, across irregular nouns, adjectives, verbs, and pronouns).
- [sources/works.yaml](sources/works.yaml): Scholarly works catalog (`enwiktionary`, `pgd`) referenced by curated entry citations.
- [reviewers.yaml](reviewers.yaml): Authorized reviewer registry for `reviewed` and `verified` curated changes.
- [docs/](docs/): Engineering decisions ([docs/decisions.md](docs/decisions.md)), release checklist ([docs/release-checklist.md](docs/release-checklist.md)), and draft release notes ([docs/release-notes-v2026.10.01-1-draft.md](docs/release-notes-v2026.10.01-1-draft.md)).
- [notes/](notes/) and [.github/workflows/ci.yml](.github/workflows/ci.yml): Release notes directory and CI validation workflow (`andskur/wurda-ci/.github/workflows/data-ci.yml@main`).

## Inspecting, validating, and building packs

Lexicon packs (`.wpk`), SQLite/JSONL exports, `manifest.json`, and validation reports (`report.md`, `report.json`) are built with `wurda-lexicon-build` from [wurda-lexicon](https://github.com/andskur/wurda-lexicon) against the pinned `2026-10-01` extract:

```sh
# Preview build (allows status: imported entries and emits diagnostics/reports)
wurda-lexicon-build \
  --data-repo . \
  --extract /path/to/gem-pro-2026-10-01.jsonl.zst \
  --output-dir ./out \
  --data-version 2026.10.01-1 \
  --build-date 2026-12-17 \
  --mode preview

# Release build (enforces reviewed/verified entries and fail_on_unexplained_form_differences)
wurda-lexicon-build \
  --data-repo . \
  --extract /path/to/gem-pro-2026-10-01.jsonl.zst \
  --output-dir ./out \
  --data-version 2026.10.01-1 \
  --build-date <YYYY-MM-DD> \
  --mode release
```

Built packs and offline minisign signatures are verified with the `wurda` CLI from [wurda](https://github.com/andskur/wurda) (`wurda verify`), following [docs/release-checklist.md](docs/release-checklist.md).

## Licensing and attribution

- All content in `wurda-lexicon-data` is licensed under the Creative Commons Attribution-ShareAlike 4.0 International Licence (`CC BY-SA 4.0`). See [LICENSE](LICENSE).
- Source attribution for English Wiktionary contributors via Wiktextract (`kaikki.org`, dump `2026-10-01`) and `ProtoGermanicDictionary` (`6879580a97fd882f0593ff50e8986458472231ce`, MIT License) is documented in [ATTRIBUTION.md](ATTRIBUTION.md).
- See [CONTRIBUTING.md](CONTRIBUTING.md) for citation and DCO rules.
