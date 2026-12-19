# Review Package: Proto-Germanic Lexicon Data (`2026.10.01-1`)

- **Reviewer:** `andskur` (project maintainer, acting as v0.1 release reviewer)
- **Review date:** `2026-12-19`
- **Build mode:** `--release` (`wurda build lexicon --release --data-version 2026.10.01-1 --build-date 2026-12-19`)
- **Pinned extract:** `gem-pro-2026-10-01.jsonl.zst` (SHA-256 `d97df3704d380c47ad958ab3853f3898c7095bb2410e13587511c4d00b1afacf`)
- **Pack format:** `2.0` (`4,713,081` bytes, `286,919` bytes under the `5,000,000`-byte gate)
- **Pack SHA-256:** `e4ff0775b23ceda51c94b91dab7eab7529e8d8de1663b1b1e57e858ba71f0765`

## Release-Mode Build Summary

| Metric | Preview (`2026-12-17`) | Release (`2026-12-19`) |
| --- | ---: | ---: |
| Entries | `5,760` | `5,764` |
| Senses | `7,784` | `7,790` |
| Forms | `178,223` | `178,431` |
| Blocking errors | `66` | `0` |
| `unmatched_ids` | `4` | `0` |
| `unreviewed_changes` | `254` | `0` |
| `stale_changes` | `0` | `0` |
| `unsourced_changes` | `0` | `0` |
| `new_ids` (after ID map update) | `0` | `0` |
| `unmapped_records` | `1` | `1` |
| `form_differences` | `3,455` | `3,467` |

## Curated Operations by Status

All `303` curated operations across `224` YAML files under `curated/gem-pro/` were reviewed on `2026-12-19` by `andskur` (`reviewers.yaml`):

| Status | Operations |
| --- | ---: |
| `imported` | `0` |
| `reviewed` | `303` |
| `verified` | `0` |
| **Total** | **`303`** |

Operations by kind: `overrides.set` (`134`), `class.set` (`123`), `stems.set` (`38`), `etymology.remove` (`2`), `etymology.add` (`2`), `entry.move` (`2`), `gender.set` (`1`), `entry.add` (`1`).

## Fixed Preview Blocking Errors (`66` -> `0`)

All `66` blocking errors from the `2026-12-17` preview build were resolved with `31` new curated YAML files and targeted engine support:

1. **16 `morphology_error` entries:**
   - **15 `noun.irreg` entries** (`aigin-1`, `akramann-1`, `alamann-1`, `alamann-2`, `athna-1`, `for-1`, `harjamann-1`, `lunaz-2`, `mann-1`, `markomann-1`, `nurthramann-1`, `skipamann-1`, `wardamann-1`, `wator-1`, `wigamann-1`): assigned `class.set: noun.irreg` (`full_override = true` in `wurda-morphology`) with full Wiktionary-attested paradigm overrides.
   - **1 gender/class mismatch** (`gleza-1`): set `gender.set: Neut` and `class.set: noun.a.n`.
2. **48 `spelling_error` entries:**
   - **11 verbs with optional parentheses in Wiktionary stem notation** (`bannana-1`, `blewwana-1`, `brewwana-1`, `hawwana-1`, `hnewwana-1`, `hrewwana-1`, `kewwana-1`, `kwerrana-1`, `swerana-1` with 4th stem `swur`, `threwwana-1`, `wallana-1`): explicit `stems.set` without parenthesized markers, resolving all parenthesized generated verb forms.
   - **2 lemmas with optional parentheses** (`ginn-ij-az-1` -> `ginnaz`, `tat-t-uraz-1` -> `taturaz`): `entry.move` with `new_lemma` updating the headword and `ids/gem-pro.tsv`.
3. **2 `dangling_target` entries:**
   - `abnijana-1` -> `gem-pro/ab-2` and `dungo-1` -> `gem-pro/dungijo-1`: disambiguated etymology targets via `etymology.remove` + `etymology.add`.

## Disambiguated Duplicate Keys (`4` `unmatched_id` -> `0`)

Enabling `disambiguate_duplicate_keys = true` in `config/build.toml` deterministically resolved the two duplicate `(page, pos, "")` groups in the pinned `2026-10-01` extract, adding `4` permanent entries (`5,760` -> `5,764`):

- `gem-pro/amliz-1` and `gem-pro/amliz-2` (`Reconstruction:Proto-Germanic/amliz`, `noun`, etymology numbers `1` and `2`)
- `gem-pro/saigaz-1` and `gem-pro/saigaz-2` (`Reconstruction:Proto-Germanic/saigaz`, `adj`, etymology numbers `1` and `2`)

## Remaining Non-Blocking Record (`1` `unmapped_record`)

- `Reconstruction:Proto-Germanic/huldą` (line `2479`, `noun`): `no English glosses in senses`. Left out of the compiled pack rather than inventing a gloss; tracked for upstream Wiktionary/extract updates.

## Specific Entry Dispositions

- **`gem-pro/sahw-1`:** Kept as a curated `entry.add` (`pron.full`, `senses: []`, sourced from `ProtoGermanicDictionary` `PronounInflectionData.swift:61-76`) with `review: { status: reviewed, by: andskur, date: "2026-12-19" }`. Produces `0` form differences.
- **`gem-pro/hiz-1`:** Uncertain Wiktionary slot `Case=Nom|Gender=Fem|Number=Sing` (`hijō?`) remains unoverridden (`1` transparent form difference below) to avoid publishing an unqualified form.
- **`gem-pro/beuna-1`:** Four uncertain Wiktionary slots (`beū?`, `biwjǭ?`, `biwjēs?`, `biwjē?`) remain unoverridden (`4` transparent form differences below).
- **`gem-pro/waldana-1`:** Kept as `verb.st.7`; the `17` alternate `wulþ-` preterite variants remain documented as a grouped difference below until multi-form curated slot overrides are supported.
- **`gem-pro/selbaz-1`:** Kept as `adj.a`; the `2` legacy neuter `-at` variants (`selbat`) belong to the `adj.a` strong neuter nom/acc sg group below.

## Form Differences Grouped by Cause (`3,467` total, `100%` accounted for)

Remaining `form_differences` are reported in full in `report.json` / `report.md` and intentionally not duplicated into `wurda-morphology/data/gem-pro/accepted.toml` so the compiled `WURDATP\0` table stays within the `500,000`-byte `wasm32` budget. Every entry in the `2026.10.01-1` release report falls into one of the disjoint groups below (`sum == 3,467` across `648` entries):

| Count | Entries | Group & Explanation |
| ---: | ---: | --- |
| `903` | `30` | **Weak-only adjective slot schema mismatch (`adj.in` / `adj.n`).** Wiktionary omits `Strength=Weak` on weak-only adjectives; `wurda` emits the canonical `Strength=Weak` slot keys, so comparison sees unaligned keys (e.g. `gem-pro/aftumo-1`). |
| `886` | `443` | **Strong neuter nom/acc sg legacy `-at` variant.** `wurda`'s adjective generator emits the alternate `-at` form alongside `-atō` and `-ą` while Wiktionary's template emits `-atō`/`-ą` only (includes `gem-pro/selbaz-1`, `2` diffs; e.g. `gem-pro/abagebanaz-1`). |
| `486` | `25` | **Adjective weak declension stem/ending variants.** Syncope, ablaut, or alternate stem shapes in weak adjective cells (e.g. `gem-pro/blotharaudaz-1`: `blōþaraudōnunz` vs `blōþraudōnunz`). |
| `393` | `98` | **Noun declension stem/ending or missing alternate variants.** Irregular oblique syncope and alternate Wiktionary variants not yet representable with single-form overrides (e.g. `gem-pro/abo-1`: `abanunz` vs `abnuz`). |
| `283` | `21` | **Verb conjugation stem/ablaut/umlaut or optional variants.** Secondary stem or single-vs-double consonant variants in verb paradigms (e.g. `gem-pro/bannana-1`: `bebann` vs `beban`, `bebann`). |
| `224` | `12` | **Adjective `i`-stem strong declension variants.** Alternate `-atō`/`-ą` or stem-extension variants on `adj.i` lemmas (e.g. `gem-pro/arniz-1`). |
| `98` | `10` | **Other adjective declension variants.** Strong non-genitive stem/ending or syncope differences on `adj.a` / `adj.n` (e.g. `gem-pro/blotharaudaz-1`). |
| `92` | `9` | **Adjective `u`-stem strong declension variants.** Alternate `-wī-`/`-wij-` forms on `adj.u` lemmas (e.g. `gem-pro/anguz-1`). |
| `42` | `21` | **Adjective `a`-stem gen sg `-is`/`-es`/`-as` raising/ablaut variants.** Vowel-height variants in `Gen Masc/Neut Sing Strength=Strong` (e.g. `gem-pro/antheraz-1`). |
| `17` | `1` | **Weak preterite alternate stem `wulþ-` on `gem-pro/waldana-1`.** `wurda` generates the regular `wewald-` reduplicated preterite; Wiktionary also lists secondary weak `wulþē-` forms. |
| `16` | `8` | **Adjective `ja`-stem strong declension variants.** Contraction/umlaut variants such as `aris` vs `arjis` on `adj.ja` lemmas (e.g. `gem-pro/arjaz-1`). |
| `12` | `1` | **Missing `Strength` tag on noun-like adjective declension (`gem-pro/brantaz-1`).** Wiktionary tags `12` cells without `Strength=Strong/Weak`. |
| `10` | `5` | **Pronoun alternate variant forms (`pron.full`).** Secondary variants on full pronouns pending multi-form override support (e.g. `gem-pro/hwarjazuh-1`). |
| `5` | `2` | **Uncertain Wiktionary forms marked with `?` (`gem-pro/hiz-1`, `gem-pro/beuna-1`).** Intentionally left unoverridden (`hijō?`, `beū?`, `biwjǭ?`, `biwjēs?`, `biwjē?`). |
| **`3,467`** | **`648`** | **Total (100% explained)** |
