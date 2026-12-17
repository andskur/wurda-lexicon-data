# Wurda Lexicon Data Decisions

This log records curated-data and source-catalog decisions in `wurda-lexicon-data`.

## Entry format

- **Date:** YYYY-MM-DD
- **Question:** What needed deciding
- **Options:** Alternatives considered
- **Choice:** What was chosen
- **Reason:** Why this keeps curated facts verifiable, deterministic, and compatible with `wurda-lexicon-builder`
- **Spec section:** Relevant document and section
- **PR:** Pull request link or identifier

---

## 2026-12-17: Populate `SF-370`..`SF-373` and `SF-376` Proto-Germanic inflection overrides with `imported` review status

- **Question:** How to organize curated YAML files, attribute Wiktionary and `ProtoGermanicDictionary` (`PGD`) sources, handle uncertain Wiktionary `?` slots (`hiz`, `beuną`) and `PGD`-only `sahw-1`, and reconcile `SF-370`..`SF-373` + `SF-376` findings within `wurda-lexicon-builder` constraints while keeping `review: imported` until human sign-off.
- **Options:** Topic-grouped YAML files (`pronouns.yaml`, `verbs.yaml`, etc.) vs one file per permanent ID (`curated/gem-pro/<slug>-<n>.yaml`); overriding uncertain Wiktionary `?` slots with `PGD` forms vs leaving them unoverridden until expert confirmation; committing agent-signed `reviewed`/`verified` records vs marking every curated entry `status: imported`.
- **Choice:**
  1. **Per-entry file layout and multi-entry locators**: Write `193` YAML files directly under `curated/gem-pro/<slug>-<n>.yaml` because `wurda-lexicon-builder::curated::load_curated_dir` requires flat `<slug>-<n>.yaml` files matching `id: <lang>/<slug>-<n>` and rejects subdirectories or topic filenames. Include explicit etymology and POS sections in `locator` strings on all multi-entry pages (`armaz-1`, `austraz-1`, `buriz-2`, `gahabjana-1`, `gahabjana-2`, `habjana-1`, `habjana-2`, `nurthraz-1`, `thagjana-1`, `wahsijana-1`, `wesana-1`, `westraz-1`).
  2. **Source catalog (`sources/works.yaml`), `ATTRIBUTION.md`, and `SF-356` licensing note**: Register `enwiktionary` (English Wiktionary 2026-10-01 Wiktextract extract) and `pgd` (Andrey Skurlatov, `ProtoGermanicDictionary`, 2024 repository, commit `6879580a97fd882f0593ff50e8986458472231ce`, dated `2026-12-17`). Include the full MIT notice (`Copyright (c) 2024 Andrey Skurlatov`) in `ATTRIBUTION.md`. Note that the CC BY-SA 4.0 compatibility of `PGD`'s adapted Wiktionary-derived tables remains open (`SF-356`, tracked on `SF-426`). Keep every curated operation at `review: { status: imported }` pending Andrew and expert sign-off (`SF-384`).
  3. **Entries from `SF-370`..`SF-373` vs `SF-376`**:
     - **From `SF-373` (pronouns and determiners)**: `12` `pron.full` entries (`ek-1`, `thu-1`, `se-1`, `iz-5`, `bai-1`, `sa-1`, `hiz-1`, `hwaz-1`, `hwazuh-1`, `sai-1`, plus enclitics `hwarjazuh-1` and `hwatherazuh-1`), `selbaz-1` (`adj.a`), `7` strong-only possessives (`minaz-1`, `thinaz-1`, `sinaz-1`, `unkeraz-1`, `inkweraz-1`, `unseraz-1`, `izweraz-1`) with all `30` `Strength=Weak` + `Degree=Cmp`/`Degree=Sup` slots marked `defective`, and `sahw-1` (`entry.add`, `senses: []`, `pgd:PronounInflectionData.swift:61-76`).
     - **From `SF-370` (nouns)**: `37` common-noun `-s` root nouns mapped to `noun.root.s` (including `s`-final roots `mūs`, `lūs`, `gans`) and `winiz-1`/`mari-1` light `i`-stem `Gen Plur` `-jǫ̂` overrides.
     - **From `SF-371` (adjectives)**: `6` `adj.u` labiovelar/raising overrides (`anguz-1`, `ganhuz-1`, `hnaskuz-1`, `thekuz-1`, `kwerruz-1`, `merkuz-1`) and `7` suppletive comparatives (`gōdaz`, `ubilaz`, `mikilaz`, `lītilaz`, `jungaz`, `aldaz`, plus `sinīgaz` from `pgd:ComparisonService.swift:108-111`).
     - **From `SF-372` (verbs)**: `7` `verb.irreg` entries (`aigana-1`, `beuna-1`, `dona-1`, `gana-1`, `stana-1`, `wesana-1`, `wiljana-1`), `3` `gem-conj-wk-nosuff` verbs (`bringana-1`, `brukana-1`, `buana-1`) modeled under `verb.irreg`, `7` `gem-conj-wk3-j` verbs mapped to `verb.wk.3-j`, and `28` `gem-conj-wk1-j` verbs (`26` verbs + `-atjaną`, `-itjaną`) modeled via `verb.wk.1` + dental-syncopated past/participle overrides.
     - **From `SF-376` (extract comparison audit)**: `10` personal-name `-s` root nouns (`Alarīks`..`Þeudōrīks`) mapped to `noun.root.s`; `5` stem-alternating `-s` root nouns (`ēbanþs`, `metaþs`, `stuþs`, `tanþs`, `wrōts`); `9` irregular consonant-stem nouns (`aiz` [plural `defective`], `asunz`, `kōz`, `sūz`, `berô` -> `noun.an.m`, `gǭ` -> `noun.on.f`, `ili`/`mili` -> `noun.i.n`, `alu` -> `noun.u.n`); `6` additional light `i`-stem `Gen Plur` `-jǫ̂` nouns (`awiz-1`, `bakiz-1`, `buriz-2`, `futhiz-1`, `gridiz-1`, `withiz-1`); `3` `-iz` headword adjectives (`arniz-1`, `fregiz-1`, `gafregiz-1`) via `adj.i` + slot overrides; `12` lexical `-ōzô`/`-ōstaz` comparatives (`afteraz`..`westraz`); `26` `verb.st-j` verbs with template `j`/`ij` restored in `stems[0]`; `bregdana-1` (`brahst`); `7` Verner `past_indc_stem` strong verbs (`gasehwana-1`, `gawahwana-1`, `hniwana-1`, `lihwana-1`, `sehwana-1`, `sihwana-1`, `uzsehwana-1`); and `waldana-1` (`verb.st.7`).
  4. **Uncertainty preservation (`hiz-1`, `beuna-1`) and `sahw-1` reservation**:
     - Leave Wiktionary `?`-marked uncertain slots unoverridden in `hiz-1.yaml` (`Case=Nom|Gender=Fem|Number=Sing` = `hijō?`, `1` transparent `missing in Wurda` diff) and `beuna-1.yaml` (`beū?`, `biwjǭ?`, `biwjēs?`, `biwjē?`, `4` transparent `missing in Wurda` diffs) rather than emitting unqualified forms or overriding Wiktionary with `PGD`.
     - Reserve `gem-pro/sahw-1` in `ids/gem-pro.tsv` as a curated-only active row (empty `page`), keep `senses: []` (verified acceptable in Preview builds: `5,760` entries, `178,223` forms, `0` `curated_invalid`, `0` `unmatched_ids`), and rely on `review: { status: imported }` as the machine-readable guard keeping `sahw-1` out of Release builds until verified on `SF-426`.
  5. **Additional `SF-426` / `SF-384` queued items**:
     - `waldana-1` (`verb.st.7`) brings `*waldaną` into generation and introduces `+17` `form_difference`s missing Wiktionary's `wulþ-` preterite variants (`wulþǭ`, `wulþaz`); `selbaz-1` (`adj.a`) introduces `+2` `form_difference`s for legacy `selbat` in Neut Nom/Acc Sing (`{{gem-decl-adj-a|selb}}` omits `-at`). Both must either be accepted/resolved or held before `SF-384`.
     - `curated.rs` retains one `CuratedOverride` per slot, leaving secondary variants on `ek`/`þū`/`se-`/`sa`/`hwaz`/`hwazuh`/`hwarjazuh`/`hwaþerazuh`, `anguz`-group `Gen Masc/Neut Sing`, `arniz`-group shorthand slots, and `waldaną` (`wulþ-`) queued until multi-form slot overrides land.
     - Remaining `16` `morphology_error`s (`10` `mann-` stem fragments, `aigin`, `fōr`, `watōr`, `aþna-`, `glēzą`, `lunaz-2`) require `noun.irreg` / gender-exception support in `wurda-morphology`.
- **Reason:** Eliminates `64` of `80` baseline `morphology_error`s and `1,138` `form_difference`s (`4,593` down to `3,455` in Preview: `66` blocking errors, `0` `curated_invalid`, `0` `stale_changes`, `0` `unsourced_changes`) while preserving strict Wiktionary/`PGD` provenance, MIT/`SF-356` licensing clarity, `?` uncertainty markers, and unspoofed `imported` review status.
- **Spec section:** `wurda-lexicon/docs/spec.md` (`Curated layer`, `Review status`, `Testing`), `SF-356`, `SF-370`..`SF-373`, `SF-376`, `SF-426`, `SF-436`
- **PR:** https://github.com/andskur/wurda-lexicon-data/pull/7

## 2026-12-17: SF-384 Draft Release Config, Staging Record, and Park Policy

- **Question:** How should `config/build.toml` configure sibling suffix expansion, what filenames should the `SF-384` draft release bundle use, and how is the out-of-band draft release tracked until Andrew signs and publishes?
- **Options:**
  1. Rely on builder default PGmc suffix fallbacks, rename uploaded draft assets to bare `gem-pro.*`, and close `SF-384` after opening the draft release.
  2. Declare explicit `sibling_suffix_pairs` and `sibling_suffix_endings` in `config/build.toml`, keep canonical `wurda-lexicon-gem-pro-<version>.*` filenames matching `manifest.json` and `docs/spec.md`, record the out-of-band draft GitHub release metadata in `docs/decisions.md` and `docs/release-notes-v2026.10.01-1-draft.md`, and keep `SF-384` open/parked (`Blocked` / `Needs Andrew`) alongside an `SF-384` item on Linear `SF-426` (`https://linear.app/felag/issue/SF-426`).
- **Choice:** Option 2.
- **Reason:** Removes dependence on the `SF-381` legacy suffix fallback in `config/build.toml` (`sibling_suffix_pairs = [["ijas", "īs"]]`, `sibling_suffix_endings = ["asuh", "as", "ą", "į", "ų"]`) while keeping `manifest.json` URLs and SHA-256 sums directly consistent with `wurda-lexicon-build` output. Preview build (`2026.10.01-1`, `--mode preview`) produced `5,760` entries, `7,784` senses, `178,223` forms, `66` blocking errors (`16` `morphology_error`, `48` `spelling_error`, `2` `dangling_target`), `3,455` `form_difference`, `4` `unmatched_id`, `1` `unmapped_record`, and `254` `unreviewed_change`; `--mode release` blocked immediately as expected on unreviewed `imported` entry `gem-pro/afteraz-1`.
  - **Out-of-band draft GitHub release record:** Release ID `487160464`, draft tag placeholder `v2026.10.01-1-draft` (`draft: true`, `prerelease: false`, zero git tags pushed), created `2026-12-17T23:16:51Z`, URL `https://github.com/andskur/wurda-lexicon-data/releases/tag/untagged-e78ddddbbcf1c83ef4d6`. Uploaded unsigned preview bundle (`7` assets):
    - `wurda-lexicon-gem-pro-2026.10.01-1.wpk` (`115986808` bytes, SHA-256 `4c52fc62d0316039f5b1f86588ae8061dbc14e2ad5ce7c5ba35355076b573de0`)
    - `wurda-lexicon-gem-pro-2026.10.01-1.sqlite.zst` (`19624630` bytes, SHA-256 `7d093fccbac4a47b56374b8b4f5cf2dca3be0b7bee0903a40a38dfe4d7d90338`)
    - `wurda-lexicon-gem-pro-2026.10.01-1.jsonl.zst` (`5094535` bytes, SHA-256 `d6debce90ef90b867b4256627cc688ba5a0ab93c3fbd36434ea5d0bf00001dd6`)
    - `manifest.json` (unsigned draft, `552` bytes, SHA-256 `e1f5371b0370ee39c9fb59c924bfc7b1678f561db93d0c04574d5d85287cf8dd`)
    - `report.json` (`1679560` bytes, SHA-256 `bd3a769edf52b961e507a06b2d89d41783db2654d64f347f72de6645c5fbd7c2`)
    - `report.md` (`495464` bytes, SHA-256 `2bda7270ae25e4a43a01ff4789c197cc1a11fb973a5efba9c36b9bb344c6a9e2`)
    - `SHA256SUMS` (`562` bytes)
  - **Lifecycle:** `SF-384` stays open/parked (`Blocked` / `Needs Andrew`) until Andrew and at least one expert reviewer (`SF-348`) review `report.md`/`report.json`, pass `--mode release`, sign with the `SF-353` key, replace/delete the draft release, and publish `2026.10.01-1` (tracked in Linear `SF-426`).
- **Spec section:** `wurda-lexicon/docs/spec.md` (`Releases`, `Manifest format`, `Builder config`), `SF-348`, `SF-353`, `SF-381`, `SF-384`, `SF-426`
- **PR:** https://github.com/andskur/wurda-lexicon-data/pull/8

