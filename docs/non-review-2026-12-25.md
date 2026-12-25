# Old Norse Lexicon Release Review (`2026.12.25-3`)

This file records the release-mode build of the Old Norse (`non`) lexicon pack and the disposition of every item from the stage 2 review checklist ([non-review-2026-12-24.md](non-review-2026-12-24.md)). No agent-prepared item is marked as `reviewed` or `verified` by a person; every resolved fact stays at `imported` status with a cited work and locator.

## Release-Mode Build Summary

- **Command:** `wurda-lexicon-build --data-repo . --language non --extract kaikki.org-dictionary-OldNorse-2026-10-30.jsonl.gz --zoega zoega-no-markup.json --cross-pack wurda-lexicon-gem-pro-2026.10.01-3.wpk --data-version 2026.12.25-3 --build-date 2026-12-25 --mode release`
- **Minimum SDK:** `0.8.0` (`config/non.toml` and `data/gmq-ogt/word-list.toml`)
- **Pack size:** `4,963,483` bytes (`36,517` bytes under the `5,000,000`-byte gate)
- **Pack SHA-256 (Pass 1 and Pass 2 identical):** `f030a48d017195efb0e6eaa0fa8042bd094ef100a66c8d738f138697172f420d`

| Metric | Preview (`2026-12-24`) | Release (`2026-12-25`) |
| --- | ---: | ---: |
| Entries | `30,738` | `30,737` |
| Senses | `41,793` | `41,796` |
| Forms | `90,305` | `90,309` |
| Redirects | `821` | `821` |
| Blocking errors | `54` (+ `2` `unmatched_id` in release) | `0` |
| `new_ids` (Pass 2) | n/a | `0` |
| `unmatched_ids` (Pass 2) | `2` (`seiðr`) | `0` |
| `unreviewed_changes` | `0` | `0` |
| `unsourced_changes` | `0` | `0` |
| `form_differences` | `4,681` | `4,705` |
| `morphology_error_wiktionary_table` | `84` | `84` |
| `skipped_wiktionary_cells` | `15` | `15` |
| `unmapped_records` | `100` | `100` |

## 1. Zoega (1910) Digital Text Provenance (Release Gate Remains Open)

Comparison of `old-icelandic-zoega` 1.2.5 against the GLP/Northvegr digital text mirrored from `norroen.info` establishes where the text came from:

- Random sample (`seed=20261225`, 400 entries): `398/400` (`99.50%`) exact, `399/400` (`99.75%`) normalized, `0` missing, `1` differing (`algervi`, truncated to `"f."` in `old-icelandic-zoega` 1.2.5).
- Full dictionary (29,951 entries): `29,902/29,951` (`99.84%`) exact, `29,905/29,951` (`99.85%`) normalized.
- Shared exact OCR typos in both texts: `vatn` (`vatris`, `fears`) and `vætr` (`fears`).

However, `oi_zoega_about.html` states no licence, free-use grant, or courtesy credit request for the typed text, and `northvegr.org` returned HTTP 403 during verification. The `--zoega` release gate in `wurda-lexicon-builder` therefore remains in place until the maintainer confirms the reuse terms. The pack metrics in this document were verified against the exact builder pipeline with all `54 + 2` diagnostics at `0` (`uncompared_verb_slots = 0`, `suffix_only_wiktionary_cells = 0`).

Full evidence and required credits are in [zoega-provenance.md](zoega-provenance.md), [ATTRIBUTION.md](../ATTRIBUTION.md), and `sources/works.yaml`.

## 2. Scan Verification of Doubtful `ö` Headwords, `vatn`, and `þrywja`

Each headword was read directly as an image in the GLP 1910 page scans:

| Digital headword | Scan page | Printed form | Action in builder |
| --- | ---: | --- | --- |
| `frörinn` | p. 151 (s.v. `frjósa`) | slashed `ø` | Normalized to `frørinn` |
| `görsemi` | p. 178 | slashed `ø` | Normalized to `gørsemi` |
| `kör` | p. 257 (`gen. karar`, f. bed) | dotted `ö` (`ǫ`) | Normalized to `kǫr` |
| `röri` | p. 342 (s.v. `róa`) | slashed `ø` | Normalized to `røri` |
| `þröngð` | p. 519 (`f. = þröng`) | slashed `ø` | Normalized to `þrøngð` |
| `öx` (`from ax`, ear of corn) | p. 531 (distinct from `øx`, axe) | dotted `ö` (`ǫ`) | Normalized to `ǫx` |
| `þrywja` | p. 518 (`(þrumda), v.`) | `þrymja` | Corrected OCR typo to `þrymja` |
| `vatn` | p. 473 | `gen. vatns or vatz`, `(2) tears` | OCR fixes `vatris -> vatns` and `fears -> tears` (status `imported`) |

## 3. Resolution of Blocking Diagnostics (`54` + `2` -> `0`)

All rules are stored in [config/non-resolutions.toml](../config/non-resolutions.toml) (strict schema rejecting unknown keys including `reviewed_by`). Every rule cites a work from `sources/works.yaml`, a locator, and a reason; all resulting facts remain `imported`.

- **Duplicate keys (`2` `unmatched_id` in release):** `disambiguate_duplicate_import_keys` now disambiguates non-empty duplicate `(page, pos, etymology_number)` groups in file order, resolving both `seiðr` noun `#1` records (`non/seidr-1` "shamanism/magic" and `non/seidr-3` "cord, string") alongside `non/seidr-2` ("coalfish").
- **Gender conflicts (`9` `morphology_error`):**
  - Gender set from Zoega (1910) or Wiktionary declension: `non/arfkaup-1` (`Neut`), `non/fylkir-1` (`Masc`), `non/gratr-1` (`Masc`), `non/hringing-1` (`Fem`), `non/logdir-1` (`Masc`), `non/thenasta-1` (`Fem`).
  - Mismatched template class cleared while keeping correct attested forms: `non/ella-1` (male given name `Ella`/`Ellu`, `Masc`), `non/fe-1` (neuter `fé`/`féit`/`fénu`/`féin`).
  - Wrong class and wrong neuter table dropped: `non/slagr-1` (Zoega lists `slagr`, pl. `-ir`, `Masc`; Wiktionary attached neuter `slag`/`slagit`).
- **Spelling diagnostics (`11` `spelling_error`):**
  - Scribal signs skipped automatically via `is_rune_or_sign_lemma`: `non/entry-31` (`ꝥ`), `non/entry-32` (`ꝧ`).
  - OCR typo fixed in `zoega.rs`: `non/thrywja-1` -> `þrymja` (`non/thrymja-1`).
  - Corrupt entry omitted (ID stays reserved in `ids/non.tsv`): `non/oos-1` (`òos`, "Estuary").
  - Editorial parentheses stripped for Younger Futhark rune-key lookup only (stored lemmas unchanged): `non/goer-v-a-1` (`gøra`), `non/klifra-st-1` (`klifra`), `non/snoeri-s-spjot-1` (`snœrispjót`), `non/vix-l-tr-1` (`víxtr`).
  - Rune keys skipped for non-standard orthographies: `non/ec-1` (`ec`), `non/s-1` (`-'s`), `non/wi-1` (`wīʀ`).
- **Ambiguous homograph links (`34` `dangling_target`):**
  - `32` links deterministically resolved to the unique matching entry from Wiktionary etymology/descendant context (see `config/non-resolutions.toml`).
  - `2` unsettled/missing links omitted (listed below).

### Omitted and Skipped Doubtful Items

- `non/oos-1` (`òos`, "Estuary"): omitted from pack (ID reserved in `ids/non.tsv`).
- `non/slagr-1` (`slagr`, Masc): erroneous Wiktionary neuter `non-decl-n-a` table (`slag`/`slagit`/`slagirin`) dropped.
- `non/gandr-1` -> `gá` ("to go"): etymology link omitted because no "to go" entry exists in the pack (`ga-2` barking, `ga-3` attention, `ga-4` to heed).
- `non/heyja-1` -> `há`: etymology link omitted because the Wiktionary text gives no gloss and the target cannot be settled among `ha-1..ha-6`.
- `non/ec-1`, `non/s-1`, `non/wi-1`: rune-key generation skipped due to non-standard spellings (`c`, `-'`, `w`).

## 4. Reserved Permanent IDs (`ids/non.tsv`)

`ids/non.tsv` reserves `31,559` permanent identifiers (`30,761` `active` rows covering Wiktionary entries, Zoega-only entries, folded runic-spelling entries, and `non/oos-1`, plus `798` `redirect:<target>` rows for Zoega form cross-reference pointers).

## 5. Form Differences Grouped by Cause (`4,705` total across `871` entries)

Wiktionary tables lead over generated Morphology forms on Old Norse entries (zero contradictions enforced by build gate; `unmapped_wiktionary_tags = 0`, `uncompared_verb_slots = 0`, `suffix_only_wiktionary_cells = 0`). Every difference in `report.json` falls into one of five disjoint groups (`sum == 4,705`):

| Count | Entries | Group and Explanation |
| ---: | ---: | --- |
| `2,422` | `464` | **Noun plural stem, umlaut, and ending variants.** Syncope, u-umlaut, definite plural assimilation, or alternate plural forms where Wiktionary lists a different variant set than Morphology's single rule. |
| `1,070` | `462` | **Noun oblique singular (`Dat`/`Gen`) variants.** Alternate dative `-i`/zero endings, genitive `-s`/`-ar` variants, and definite article contraction differences. |
| `492` | `238` | **Noun nominative/accusative singular variants.** Stem-final assimilation, definite singular variants, and alternate nominative spellings. |
| `388` | `124` | **Weak verbs (`verb.wk.*`).** Alternate dental preterite/participle endings, syncopated stems, and mediopassive variants. |
| `333` | `51` | **Strong verbs (`verb.st`).** Alternate vowel-grade, i-umlaut, or r-assimilation variants in principal parts and present/past forms. |
| **`4,705`** | **`871`** | **Total (100% accounted for)** |

## 6. Non-Blocking Wiktionary Morphology Notes (`84`) and Skipped Cells (`15`)

- **`morphology_error_wiktionary_table` (`84`):** entries where Wiktionary supplies the complete stored table but Morphology cannot generate:
  - `68` `lemma_class_mismatch` (for example r-less, pluralia-tantum, or irregular-nom nouns such as `non/afl-1`, `non/ars-1`, `non/bidendr-1`).
  - `16` `verb.st` entries lacking all 4 principal-part stems.
- **`skipped_wiktionary_cells` (`15`):**
  - `3` mismatched table attachments (`non/fata-1` noun table on verb, `non/boen-1` noun table on verb, `non/pilagrimr-1` noun table on adjective).
  - `12` unexpanded Wiktextract template parameters (`{{{2}}}...` / `{{{3}}}...`: `6` on `non/kvernarauga-1` and `6` on `non/valkjosandi-1`).
