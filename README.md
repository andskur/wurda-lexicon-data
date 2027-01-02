# wurda-lexicon-data

Curated Proto-Germanic (`gem-pro`) lexicon overlays, stable ID map, builder configuration, source bibliography, and release checklists for the [Wurda](https://github.com/wurdanet/wurda) project. Raw upstream Wiktextract dumps are never committed to git; releases combine this repository with the pinned `2026-10-01` extract configured in [config/build.toml](config/build.toml).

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
      status: reviewed
      by: andskur
      date: "2026-12-19"
```

Build a pack and validation reports with `wurda build lexicon` from [wurda](https://github.com/wurdanet/wurda) (with `--features authoring`):

```sh
wurda build lexicon \
  --config config/build.toml \
  --extract /path/to/gem-pro-2026-10-01.jsonl.zst \
  --release \
  --data-version 2026.10.01-1 \
  --build-date 2026-12-19 \
  --out ./out
```

## Status and Licence

Status: Proto-Germanic `2026.10.01-3` (`Latest`), Old Norse `non-2026.12.25-4` (`30,737` entries, `41,796` senses, `90,309` forms, release mode with `0` blocking errors), Old Gutnish `gmq-ogt-2026.12.25-4` (`1,512` words, `4,880` form lines), Gothic `got-2026.12.26-1` (`3,675` entries, `97,675` forms, release mode with `0` blocking errors, without Bible verses), Old English `ang-2026.12.26-1` (`34,523` entries, `52,244` senses, `314,987` forms, release mode with `0` blocking errors, combining Wiktionary and Clark Hall 1916), and Old Frisian `ofs-2026.12.26-1` (`9,033` entries, `10,536` senses, `2,981` forms, release mode with `0` blocking errors, combining Wiktionary, Richthofen 1840, and Wiktionary family trees) are published as signed releases.

All content in `wurda-lexicon-data` is licensed under the Creative Commons Attribution-ShareAlike 4.0 International Licence (`CC BY-SA 4.0`, see [LICENSE](LICENSE)), except inscription-derived review listings (`docs/name-review-2026-12-21.md`) and normalised `agreed_form` tokens citing `wurda-inscriptions` (`2026.12.20-1`, ODbL 1.0). Source attribution for English Wiktionary contributors via Wiktextract (`kaikki.org`, dump `2026-10-01`), `ProtoGermanicDictionary` (`6879580a97fd882f0593ff50e8986458472231ce`, MIT License), and Rundata / `wurda-inscriptions` (`ODbL 1.0`) is in [ATTRIBUTION.md](ATTRIBUTION.md).

## Repository Layout

- [config/build.toml](config/build.toml): Pinned Wiktextract `2026-10-01` source metadata and SHA-256 checksums, pairing and suffix settings, and release gates (`min_sdk = "0.1.0"`).
- [ids/gem-pro.tsv](ids/gem-pro.tsv): Stable permanent entry ID map (`5,764` rows plus header).
- [data/language-names.tsv](data/language-names.tsv): Language-code to English-name lookup table (`405` codes plus header and attribution comment) derived from the pinned `2026-10-01` Wiktextract extract.
- [data/gem-pro/name-elements.yaml](data/gem-pro/name-elements.yaml): Curated Proto-Germanic name elements (`42` first elements, `25` second elements, `3` attested two-element names, `1` lemma alias, and both rule tables) derived from the pinned `2026-10-01` extract and accepted matches in `wurda-inscriptions` `2026.12.20-1`, validated against [schemas/name-elements.schema.json](schemas/name-elements.schema.json).
- [data/gmq-ogt/](data/gmq-ogt/): Old Gutnish word list (`1,512` words) read from Pipping's edition of *Guta lag* and *Guta saga*, with its settings; described in [docs/old-gutnish.md](docs/old-gutnish.md) and checked in CI by [scripts/validate_word_lists.py](scripts/validate_word_lists.py).
- [scripts/extract_language_names.py](scripts/extract_language_names.py): Deterministic Python 3 stdlib script that regenerates and `--check`s [data/language-names.tsv](data/language-names.tsv) from the pinned extract.
- [scripts/generate_name_elements.py](scripts/generate_name_elements.py): Deterministic Python 3 stdlib script (plus the `zstd` CLI for `.jsonl.zst` inputs) that regenerates [data/gem-pro/name-elements.yaml](data/gem-pro/name-elements.yaml) and [docs/name-review-2026-12-21.md](docs/name-review-2026-12-21.md).
- [scripts/validate_name_elements.py](scripts/validate_name_elements.py): Schema, ID-map, and licence-separation validator run in CI.
- [scripts/export_pronunciation_hints.py](scripts/export_pronunciation_hints.py): Deterministic Python 3 stdlib exporter that regenerates `data/pronunciation-hints-{gem-pro,non,got,ang,ofs}.json` from `ids/*.tsv` and `data/pronunciation-*.json`.
- [scripts/validate_pronunciation_hints.py](scripts/validate_pronunciation_hints.py): Schema, ID-map, spelling-preservation, and freshness validator for `data/pronunciation-hints-*.json`, run in CI.
- [curated/gem-pro/](curated/gem-pro/): Per-entry curated YAML files (`224` files covering `303` reviewed operations across irregular nouns, adjectives, verbs, and pronouns).
- [sources/works.yaml](sources/works.yaml): Scholarly works catalog cited by curated entries and pronunciation hints (including `enwiktionary`, `pgd`, `campbell-1959`, and `hogg-1992`).
- [config/ofs.toml](config/ofs.toml): Pinned Old Frisian extract and the two Old Frisian word lists.
- [data/ofs/richthofen.jsonl](data/ofs/richthofen.jsonl): Headwords, spellings, genders, German meanings and page numbers (`6,686` rows) transcribed from the scan of Richthofen's *Altfriesisches Wörterbuch* (1840).
- [data/ofs/family-trees.jsonl](data/ofs/family-trees.jsonl): Old Frisian words (`3,549` rows) listed under Proto-Germanic and Proto-West Germanic words in English Wiktionary.
- [scripts/validate_old_frisian.py](scripts/validate_old_frisian.py): Check of both Old Frisian lists, run in CI.
- [reviewers.yaml](reviewers.yaml): Authorized reviewer registry for `reviewed` and `verified` curated changes.
- [docs/](docs/): Engineering decisions ([docs/decisions.md](docs/decisions.md)), release checklist ([docs/release-checklist.md](docs/release-checklist.md)), review package ([docs/review-2026.10.01-1.md](docs/review-2026.10.01-1.md)), Old Norse build instructions ([docs/old-norse-preview.md](docs/old-norse-preview.md)), Gothic build instructions and release review ([docs/gothic-preview.md](docs/gothic-preview.md), [docs/got-review-2026-12-26.md](docs/got-review-2026-12-26.md)), Old English build instructions and release review ([docs/old-english-preview.md](docs/old-english-preview.md), [docs/ang-review-2026-12-26.md](docs/ang-review-2026-12-26.md)), Old Frisian build instructions and release review ([docs/old-frisian-preview.md](docs/old-frisian-preview.md), [docs/ofs-review-2026-12-26.md](docs/ofs-review-2026-12-26.md)), Zoëga provenance record ([docs/zoega-provenance.md](docs/zoega-provenance.md)), Old Norse review checklist ([docs/non-review-2026-12-24.md](docs/non-review-2026-12-24.md)), and release notes ([docs/release-notes-v2026.10.01-1.md](docs/release-notes-v2026.10.01-1.md)).

## Verification

Pull requests run schema validation via [.github/workflows/ci.yml](.github/workflows/ci.yml) against the Draft 2020-12 JSON Schemas in `wurda-lexicon/schemas`, plus `scripts/validate_name_elements.py`. CI does not download the pinned Wiktextract extract or the `wurda-inscriptions` corpus, so run regeneration locally to verify byte-identical output:

```sh
python3 scripts/generate_name_elements.py \
  --extract /path/to/gem-pro-2026-10-01.jsonl.zst \
  --inscriptions /path/to/wurda-inscriptions/inscriptions \
  --check
```

Built packs and offline minisign signatures are verified with `wurda verify` from [wurda](https://github.com/wurdanet/wurda) following [docs/release-checklist.md](docs/release-checklist.md). See [CONTRIBUTING.md](CONTRIBUTING.md) for citation and DCO rules.
