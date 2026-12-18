# wurda-lexicon-data

Curated Proto-Germanic (`gem-pro`) lexicon overlays, stable ID map, builder configuration, source bibliography, and release checklists for the [Wurda](https://github.com/andskur/wurda) project. Raw upstream Wiktextract dumps are never committed to git; releases combine this repository with the pinned `2026-10-01` extract configured in [config/build.toml](config/build.toml).

## Example

Each curated override lives in its own YAML file under `curated/gem-pro/`:

```yaml
id: gem-pro/afteraz-1
changes:
  - op: overrides.set
    overrides:
      - kind: form
        slot: "Degree=Cmp"
        form: "afterōzô"
        source:
          work: enwiktionary
          locator: "Reconstruction:Proto-Germanic/afteraz"
    review:
      status: imported
```

Build a pack and validation reports with `wurda-lexicon-build` from [wurda-lexicon](https://github.com/andskur/wurda-lexicon):

```sh
wurda-lexicon-build \
  --data-repo . \
  --extract /path/to/gem-pro-2026-10-01.jsonl.zst \
  --output-dir ./out \
  --data-version 2026.10.01-1 \
  --build-date 2026-12-17 \
  --mode preview
```

## Status and Licence

Status: v0.1, pre-release (all 193 curated YAML files carry `status: imported` ahead of expert review and release signing).

All content in `wurda-lexicon-data` is licensed under the Creative Commons Attribution-ShareAlike 4.0 International Licence (`CC BY-SA 4.0`, see [LICENSE](LICENSE)). Source attribution for English Wiktionary contributors via Wiktextract (`kaikki.org`, dump `2026-10-01`) and `ProtoGermanicDictionary` (`6879580a97fd882f0593ff50e8986458472231ce`, MIT License) is in [ATTRIBUTION.md](ATTRIBUTION.md).

## Repository Layout

- [config/build.toml](config/build.toml): Pinned Wiktextract `2026-10-01` source metadata and SHA-256 checksums, pairing and suffix settings, and release gates (`min_sdk = "0.1.0"`).
- [ids/gem-pro.tsv](ids/gem-pro.tsv): Stable permanent entry ID map (`5,760` rows plus header).
- [curated/gem-pro/](curated/gem-pro/): Per-entry curated YAML files (`193` files covering `254` operations across irregular nouns, adjectives, verbs, and pronouns).
- [sources/works.yaml](sources/works.yaml): Scholarly works catalog (`enwiktionary`, `pgd`) cited by curated entries.
- [reviewers.yaml](reviewers.yaml): Authorized reviewer registry for `reviewed` and `verified` curated changes.
- [docs/](docs/): Engineering decisions ([docs/decisions.md](docs/decisions.md)), release checklist ([docs/release-checklist.md](docs/release-checklist.md)), and draft release notes ([docs/release-notes-v2026.10.01-1-draft.md](docs/release-notes-v2026.10.01-1-draft.md)).

## Verification

Pull requests run schema validation via [.github/workflows/ci.yml](.github/workflows/ci.yml) against the Draft 2020-12 JSON Schemas in `wurda-lexicon/schemas`. Built packs and offline minisign signatures are verified with `wurda verify` from [wurda](https://github.com/andskur/wurda) following [docs/release-checklist.md](docs/release-checklist.md). See [CONTRIBUTING.md](CONTRIBUTING.md) for citation and DCO rules.
