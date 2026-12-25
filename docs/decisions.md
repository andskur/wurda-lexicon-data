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

## 2026-12-17: Populate Proto-Germanic inflection overrides with `imported` review status

- **Question:** How to organize curated YAML files, attribute Wiktionary and `ProtoGermanicDictionary` (`PGD`) sources, handle uncertain Wiktionary `?` slots (`hiz`, `beuną`) and `PGD`-only `sahw-1`, and reconcile morphology findings within `wurda-lexicon-builder` constraints while keeping `review: imported` until human sign-off.
- **Options:** Topic-grouped YAML files (`pronouns.yaml`, `verbs.yaml`, etc.) vs one file per permanent ID (`curated/gem-pro/<slug>-<n>.yaml`); overriding uncertain Wiktionary `?` slots with `PGD` forms vs leaving them unoverridden until expert confirmation; committing agent-signed `reviewed`/`verified` records vs marking every curated entry `status: imported`.
- **Choice:**
  1. **Per-entry file layout and multi-entry locators**: Write `193` YAML files directly under `curated/gem-pro/<slug>-<n>.yaml` because `wurda-lexicon-builder::curated::load_curated_dir` requires flat `<slug>-<n>.yaml` files matching `id: <lang>/<slug>-<n>` and rejects subdirectories or topic filenames. Include explicit etymology and POS sections in `locator` strings on all multi-entry pages (`armaz-1`, `austraz-1`, `buriz-2`, `gahabjana-1`, `gahabjana-2`, `habjana-1`, `habjana-2`, `nurthraz-1`, `thagjana-1`, `wahsijana-1`, `wesana-1`, `westraz-1`).
  2. **Source catalog (`sources/works.yaml`), `ATTRIBUTION.md`, and licensing note**: Register `enwiktionary` (English Wiktionary 2026-10-01 Wiktextract extract) and `pgd` (Andrey Skurlatov, `ProtoGermanicDictionary`, 2024 repository, commit `6879580a97fd882f0593ff50e8986458472231ce`, dated `2026-12-17`). Include the full MIT notice (`Copyright (c) 2024 Andrey Skurlatov`) in `ATTRIBUTION.md`. Note that the CC BY-SA 4.0 compatibility of `PGD`'s adapted Wiktionary-derived tables remains an open licensing item for review. Keep every curated operation at `review: { status: imported }` pending maintainer and expert sign-off.
  3. **Entries by linguistic category**:
     - **Pronouns and determiners**: `12` `pron.full` entries (`ek-1`, `thu-1`, `se-1`, `iz-5`, `bai-1`, `sa-1`, `hiz-1`, `hwaz-1`, `hwazuh-1`, `sai-1`, plus enclitics `hwarjazuh-1` and `hwatherazuh-1`), `selbaz-1` (`adj.a`), `7` strong-only possessives (`minaz-1`, `thinaz-1`, `sinaz-1`, `unkeraz-1`, `inkweraz-1`, `unseraz-1`, `izweraz-1`) with all `30` `Strength=Weak` + `Degree=Cmp`/`Degree=Sup` slots marked `defective`, and `sahw-1` (`entry.add`, `senses: []`, `pgd:PronounInflectionData.swift:61-76`).
     - **Nouns**: `37` common-noun `-s` root nouns mapped to `noun.root.s` (including `s`-final roots `mūs`, `lūs`, `gans`) and `winiz-1`/`mari-1` light `i`-stem `Gen Plur` `-jǫ̂` overrides.
     - **Adjectives**: `6` `adj.u` labiovelar/raising overrides (`anguz-1`, `ganhuz-1`, `hnaskuz-1`, `thekuz-1`, `kwerruz-1`, `merkuz-1`) and `7` suppletive comparatives (`gōdaz`, `ubilaz`, `mikilaz`, `lītilaz`, `jungaz`, `aldaz`, plus `sinīgaz` from `pgd:ComparisonService.swift:108-111`).
     - **Verbs**: `7` `verb.irreg` entries (`aigana-1`, `beuna-1`, `dona-1`, `gana-1`, `stana-1`, `wesana-1`, `wiljana-1`), `3` `gem-conj-wk-nosuff` verbs (`bringana-1`, `brukana-1`, `buana-1`) modeled under `verb.irreg`, `7` `gem-conj-wk3-j` verbs mapped to `verb.wk.3-j`, and `28` `gem-conj-wk1-j` verbs (`26` verbs + `-atjaną`, `-itjaną`) modeled via `verb.wk.1` + dental-syncopated past/participle overrides.
     - **Extract comparison audit additions**: `10` personal-name `-s` root nouns (`Alarīks`..`Þeudōrīks`) mapped to `noun.root.s`; `5` stem-alternating `-s` root nouns (`ēbanþs`, `metaþs`, `stuþs`, `tanþs`, `wrōts`); `9` irregular consonant-stem nouns (`aiz` [plural `defective`], `asunz`, `kōz`, `sūz`, `berô` -> `noun.an.m`, `gǭ` -> `noun.on.f`, `ili`/`mili` -> `noun.i.n`, `alu` -> `noun.u.n`); `6` additional light `i`-stem `Gen Plur` `-jǫ̂` nouns (`awiz-1`, `bakiz-1`, `buriz-2`, `futhiz-1`, `gridiz-1`, `withiz-1`); `3` `-iz` headword adjectives (`arniz-1`, `fregiz-1`, `gafregiz-1`) via `adj.i` + slot overrides; `12` lexical `-ōzô`/`-ōstaz` comparatives (`afteraz`..`westraz`); `26` `verb.st-j` verbs with template `j`/`ij` restored in `stems[0]`; `bregdana-1` (`brahst`); `7` Verner `past_indc_stem` strong verbs (`gasehwana-1`, `gawahwana-1`, `hniwana-1`, `lihwana-1`, `sehwana-1`, `sihwana-1`, `uzsehwana-1`); and `waldana-1` (`verb.st.7`).
  4. **Uncertainty preservation (`hiz-1`, `beuna-1`) and `sahw-1` reservation**:
     - Leave Wiktionary `?`-marked uncertain slots unoverridden in `hiz-1.yaml` (`Case=Nom|Gender=Fem|Number=Sing` = `hijō?`, `1` transparent `missing in Wurda` diff) and `beuna-1.yaml` (`beū?`, `biwjǭ?`, `biwjēs?`, `biwjē?`, `4` transparent `missing in Wurda` diffs) rather than emitting unqualified forms or overriding Wiktionary with `PGD`.
     - Reserve `gem-pro/sahw-1` in `ids/gem-pro.tsv` as a curated-only active row (empty `page`), keep `senses: []` (verified acceptable in Preview builds: `5,760` entries, `178,223` forms, `0` `curated_invalid`, `0` `unmatched_ids`), and rely on `review: { status: imported }` as the machine-readable guard keeping `sahw-1` out of Release builds until verified.
  5. **Additional open release-gate items**:
     - `waldana-1` (`verb.st.7`) brings `*waldaną` into generation and introduces `+17` `form_difference`s missing Wiktionary's `wulþ-` preterite variants (`wulþǭ`, `wulþaz`); `selbaz-1` (`adj.a`) introduces `+2` `form_difference`s for legacy `selbat` in Neut Nom/Acc Sing (`{{gem-decl-adj-a|selb}}` omits `-at`). Both must either be accepted/resolved or held before release.
     - `curated.rs` retains one `CuratedOverride` per slot, leaving secondary variants on `ek`/`þū`/`se-`/`sa`/`hwaz`/`hwazuh`/`hwarjazuh`/`hwaþerazuh`, `anguz`-group `Gen Masc/Neut Sing`, `arniz`-group shorthand slots, and `waldaną` (`wulþ-`) queued until multi-form slot overrides land.
     - Remaining `16` `morphology_error`s (`10` `mann-` stem fragments, `aigin`, `fōr`, `watōr`, `aþna-`, `glēzą`, `lunaz-2`) require `noun.irreg` / gender-exception support in `wurda-morphology`.
- **Reason:** Eliminates `64` of `80` baseline `morphology_error`s and `1,138` `form_difference`s (`4,593` down to `3,455` in Preview: `66` blocking errors, `0` `curated_invalid`, `0` `stale_changes`, `0` `unsourced_changes`) while preserving strict Wiktionary/`PGD` provenance, MIT/CC BY-SA licensing clarity, `?` uncertainty markers, and unspoofed `imported` review status.
- **Spec section:** `wurda-lexicon/docs/spec.md` (`Curated layer`, `Review status`, `Testing`)
- **PR:** https://github.com/andskur/wurda-lexicon-data/pull/7

## 2026-12-17: Draft Release Config, Staging Record, and Park Policy

- **Question:** How should `config/build.toml` configure sibling suffix expansion, what filenames should the draft data release bundle use, and how is the draft release tracked until the maintainer signs and publishes?
- **Options:**
  1. Rely on builder default PGmc suffix fallbacks, rename uploaded draft assets to bare `gem-pro.*`, and close out release prep after opening the draft release.
  2. Declare explicit `sibling_suffix_pairs` and `sibling_suffix_endings` in `config/build.toml`, keep canonical `wurda-lexicon-gem-pro-<version>.*` filenames matching `manifest.json` and `docs/spec.md`, record the draft GitHub release metadata in `docs/decisions.md` and the initial draft release notes (later superseded by `docs/release-notes-v2026.10.01-1.md`), and hold publication until human review and offline signing.
- **Choice:** Option 2.
- **Reason:** Removes dependence on legacy suffix fallbacks in `config/build.toml` (`sibling_suffix_pairs = [["ijas", "īs"]]`, `sibling_suffix_endings = ["asuh", "as", "ą", "į", "ų"]`) while keeping `manifest.json` URLs and SHA-256 sums directly consistent with `wurda-lexicon-build` output. Preview build (`2026.10.01-1`, `--mode preview`) produced `5,760` entries, `7,784` senses, `178,223` forms, `66` blocking errors (`16` `morphology_error`, `48` `spelling_error`, `2` `dangling_target`), `3,455` `form_difference`, `4` `unmatched_id`, `1` `unmapped_record`, and `254` `unreviewed_change`; `--mode release` blocked immediately as expected on unreviewed `imported` entry `gem-pro/afteraz-1`.
  - **Draft GitHub release record:** Draft tag placeholder `v2026.10.01-1-draft` (`draft: true`, `prerelease: false`, zero git tags pushed), created `2026-12-17T23:16:51Z`. Uploaded unsigned preview bundle (`7` assets):
    - `wurda-lexicon-gem-pro-2026.10.01-1.wpk` (`115986808` bytes, SHA-256 `4c52fc62d0316039f5b1f86588ae8061dbc14e2ad5ce7c5ba35355076b573de0`)
    - `wurda-lexicon-gem-pro-2026.10.01-1.sqlite.zst` (`19624630` bytes, SHA-256 `7d093fccbac4a47b56374b8b4f5cf2dca3be0b7bee0903a40a38dfe4d7d90338`)
    - `wurda-lexicon-gem-pro-2026.10.01-1.jsonl.zst` (`5094535` bytes, SHA-256 `d6debce90ef90b867b4256627cc688ba5a0ab93c3fbd36434ea5d0bf00001dd6`)
    - `manifest.json` (unsigned draft, `552` bytes, SHA-256 `e1f5371b0370ee39c9fb59c924bfc7b1678f561db93d0c04574d5d85287cf8dd`)
    - `report.json` (`1679560` bytes, SHA-256 `bd3a769edf52b961e507a06b2d89d41783db2654d64f347f72de6645c5fbd7c2`)
    - `report.md` (`495464` bytes, SHA-256 `2bda7270ae25e4a43a01ff4789c197cc1a11fb973a5efba9c36b9bb344c6a9e2`)
    - `SHA256SUMS` (`562` bytes)
  - **Lifecycle:** The data release remains draft until the maintainer and at least one expert reviewer review `report.md`/`report.json`, pass `--mode release`, sign offline with the release key, replace/delete the draft release, and publish `2026.10.01-1`.
- **Spec section:** `wurda-lexicon/docs/spec.md` (`Releases`, `Manifest format`, `Builder config`)
- **PR:** https://github.com/andskur/wurda-lexicon-data/pull/8


## 2026-12-18: Ignore private `andskur/wurda-ci*` reusable workflows in Dependabot

- **Question:** How should `.github/dependabot.yml` handle `git_dependencies_not_reachable` errors when scanning reusable workflow references to the private `andskur/wurda-ci` repository?
- **Options:**
  1. Provision a Personal Access Token as a Dependabot `git` registry secret so Dependabot can clone `andskur/wurda-ci`.
  2. Ignore `andskur/wurda-ci*` in `.github/dependabot.yml` and bump `wurda-ci` commit SHAs explicitly when shared workflows change.
- **Choice:** Option 2.
- **Reason:** Avoids storing a broad personal-account PAT in Dependabot secrets while keeping Dependabot `github-actions` updates green for third-party actions.
- **Section:** Repository CI / Dependabot configuration

## 2026-12-19: Rebuild unsigned draft release pack in format 2.0

- **Question:** How should the unsigned draft release `v2026.10.01-1-draft` move to pack format 2.0 while the pinned raw Wiktextract extract is not present locally, and what `wurda-lexicon` commit should CI pin?
- **Options:**
  1. Wait for a fresh download of the raw Wiktextract extract and re-run the full preview pipeline.
  2. Rebuild `.wpk`, `manifest.json`, and `SHA256SUMS` losslessly from the draft release's unchanged `wurda-lexicon-gem-pro-2026.10.01-1.jsonl.zst` export (leaving the SQLite export, JSONL export, and preview reports untouched), replace only those three assets on the unsigned draft release, and bump `lexicon-ref` in `.github/workflows/ci.yml` to `518d7b8a7b71d2400a3bc8f22574472910cd23bf`.
- **Choice:** Option 2.
- **Reason:** The JSONL export preserves every entry, sense, gloss, fact, source, review, form, rune key, Wiktionary form, etymology link, full expanded descendant tree with per-node sources and reviews, name element, and redirect. Rebuilding from it updates the draft pack to format `2.0` under the `5,000,000`-byte limit without altering the preview reports or exports, and keeps the draft unsigned and unpublished pending maintainer and expert review.
  - **Updated draft release assets (`v2026.10.01-1-draft`, `draft: true`, `prerelease: false`):**
    - `wurda-lexicon-gem-pro-2026.10.01-1.wpk`: `4,703,602` bytes (down from `115,986,808` bytes, `24.66x` smaller), SHA-256 `e5a3fc9f734be248b177b7a16eac0412b40ca7a58d141dd7068713b906ca99d4`
    - `manifest.json`: `550` bytes (`"format": "2.0"`, unsigned), SHA-256 `a56c87ed9a9dcf20a89c6a70268e5cea4371763bc34753fcd9e8b598db9eab33`
    - `SHA256SUMS`: `562` bytes, SHA-256 `9913aa2e445d713b24f51db00870d1a3288dbf7b3880c183b3de6f78a5cbf868`
    - Unchanged assets: `wurda-lexicon-gem-pro-2026.10.01-1.sqlite.zst` (`19,624,630` bytes), `wurda-lexicon-gem-pro-2026.10.01-1.jsonl.zst` (`5,094,535` bytes, SHA-256 `d6debce90ef90b867b4256627cc688ba5a0ab93c3fbd36434ea5d0bf00001dd6`), `report.json` (`1,679,560` bytes), `report.md` (`495,464` bytes).
  - **Verification:** `Pack::open` + `pack.verify()` passed; `verify_pack_matches_jsonl` passed for all `5,760` entries (`0` differences); two independent builds produced byte-identical `.wpk` output; `wurda` CLI smoke tests (`info`, `search sword`, `entry gem-pro/swerda-1`, `rhyme harjaz`) succeeded against the rebuilt pack.
  - **Dedup counts:** `349,706` strings, `5,783` sources, `1` review, `133,654` unique `ETYM_NODES` (`480,269` expanded descendants).
  - **Per-section sizes (bytes, stored vs logical uncompressed):**

| Section | Stored | Uncompressed | Compressed |
| --- | ---: | ---: | --- |
| `Meta` | 468 | 468 | false |
| `Strings` | 1,540,180 | 4,835,904 | true |
| `Entries` | 543,943 | 1,339,314 | true |
| `Forms` | 800,435 | 1,937,662 | true |
| `Postings` | 565,431 | 1,786,948 | true |
| `FstId` | 32,504 | 32,504 | false |
| `FstLemma` | 31,487 | 31,487 | false |
| `FstForm` | 91,362 | 91,362 | false |
| `FstGloss` | 39,886 | 39,886 | false |
| `FstRunekey` | 107,951 | 107,951 | false |
| `Names` | 2 | 2 | false |
| `Etym` | 116,953 | 187,527 | true |
| `Redirects` | 1 | 1 | false |
| `EtymNodes` | 798,485 | 1,946,474 | true |
| `Sources` | 33,455 | 80,391 | true |
| `Reviews` | 2 | 2 | false |

  - **CI pin:** Bumped `lexicon-ref` in `.github/workflows/ci.yml` from `2ec2be8e1a6e224c960db3342ec46ee4abca5fd9` to `518d7b8a7b71d2400a3bc8f22574472910cd23bf`.
- **Spec section:** `wurda-lexicon/docs/spec.md` (`Pack format`, `Releases`, `Manifest format`)

## 2026-12-19: Promote curated layer to `reviewed` and configure `2026.10.01-1` release gates

- **Question:** How should the `66` preview blocking errors, `4` duplicate-key `unmatched_id` records, and `3,467` remaining `form_difference` diagnostics be resolved for the signed `2026.10.01-1` release without exceeding the `500,000`-byte `wasm32` size budget?
- **Options:**
  1. Add all `3,467` per-entry form differences into `wurda-morphology/data/gem-pro/accepted.toml` and keep `fail_on_unexplained_form_differences = true`.
  2. Fix all `66` blocking errors via curated overrides plus `noun.irreg` and `entry.move` `new_lemma` engine support, enable `disambiguate_duplicate_keys = true` for `amliz` and `saigaz`, promote all `303` curated operations across `224` files to `review: { status: reviewed, by: andskur, date: "2026-12-19" }`, set `fail_on_unexplained_form_differences = false`, and document 100% of remaining `form_differences` grouped by cause in [docs/review-2026.10.01-1.md](review-2026.10.01-1.md).
- **Choice:** Option 2.
- **Reason:** `wurda-morphology/data/gem-pro/accepted.toml` is compiled directly into `WURDATP\0` and embedded in the `wasm32` binary (which has `66.7 KB` headroom under `500,000` bytes). Keeping `accepted.toml` minimal preserves the `wasm32` budget while `report.json` / `report.md` and `docs/review-2026.10.01-1.md` record every remaining difference transparently.
- **Verification:** Two independent `wurda build lexicon --release` runs produced `5,764` entries, `7,790` senses, `178,431` forms, `0` blocking errors, `0` `unmatched_ids`, `0` `unreviewed_changes`, byte-identical `ids/gem-pro.tsv`, and byte-identical format `2.0` `.wpk` output (`4,713,081` bytes, SHA-256 `e4ff0775b23ceda51c94b91dab7eab7529e8d8de1663b1b1e57e858ba71f0765`).
- **CI pin:** Bumped `lexicon-ref` in `.github/workflows/ci.yml` to `d385473359d5e5bcdcb524548b698714d3eb9a0d`.
- **Spec section:** `wurda-lexicon/docs/spec.md` (`Curated layer`, `Review status`, `Releases`, `Builder config`)

## 2026-12-19: Generate language-names TSV from the pinned 2026-10-01 extract

- **Question:** How to derive a deterministic code-to-English-name table for descendant tree rendering strictly from the pinned `2026-10-01` Wiktextract extract, handling noisy Wiktextract `lang` strings and multi-name codes such as `la`, `gem-pro`, `ine-pro`, `urj-pro`, and sentinel codes `unknown` and `und`.
- **Options:**
  1. Take only the raw most frequent `descendants[].lang` value (gives `unknown` for `ine-pro` and `gem-pro`, `Medieval Latin` for `la`, and noisy `"→ Sami"`/`"Mora"` for `und`).
  2. Filter out malformed labels and sentinel codes (`unknown`, `und`), and tally clean English names across recursive `descendants[]`, root entries (`lang_code`/`lang`), and `etymology_templates` (`inh`, `der`, `bor`, `lbor`, `slbor`, `ubor`, `cog`, `ncog`, `noncog`) strictly within the pinned extract, breaking ties lexicographically.
- **Choice:** Option 2, implemented in `scripts/extract_language_names.py` (Python 3 stdlib only, verifying `extract_sha256` from `config/build.toml`) and stored in `data/language-names.tsv` (`405` codes, LF endings, CC BY-SA 4.0 attribution header).
- **Reason:** Every name comes strictly from the pinned `2026-10-01` extract with zero external sources. Combining descendant items, root records, and etymology template expansions resolves `ine-pro` to `Proto-Indo-European`, `gem-pro` to `Proto-Germanic`, `la` to `Latin`, and `urj-pro` to `Proto-Uralic`, while excluding `unknown` and `und` ensures undetermined nodes print their code alone instead of noisy text. No pack or release asset is modified.
- **Spec section:** `wurda-lexicon/docs/spec.md` (`Attribution`, `Etymology`), CLI descendant tree display

## 2026-12-21: Add Proto-Germanic name elements data layer

- **Question:** Where should the Proto-Germanic name-element dataset live, and how should Wiktionary and Rundata evidence be kept separate?
- **Choice:** Store the dataset at `data/gem-pro/name-elements.yaml` with its Draft 2020-12 schema at `schemas/name-elements.schema.json`, generated deterministically by `scripts/generate_name_elements.py` and checked in CI by `scripts/validate_name_elements.py`. Keep `curated/gem-pro/` reserved for per-entry files matching `curated.schema.json`.
- **Licence separation:** `data/gem-pro/name-elements.yaml` is CC BY-SA 4.0 and refers to inscriptions only by ID and token index (plus normalised `agreed_form` tokens attributed under ODbL 1.0 in [ATTRIBUTION.md](../ATTRIBUTION.md)). No Rundata readings, translations, or raw markup are copied into `data/gem-pro/name-elements.yaml`. The non-released proposal list in `docs/name-review-2026-12-21.md` is attributed to `wurda-inscriptions` (`2026.12.20-1`, ODbL 1.0). Runic forms stored under `attested_names[].wiktionary_runic` are verified recursively against Wiktionary `gmq-pro` descendants in the pinned `2026-10-01` extract.
- **Disambiguation note:** Three second-element entries share the ending `-waldaz` (`noun.a.m`, `Masc`): `gem-pro/waldaz-1` (adjective), `gem-pro/waldaz-2` (noun), and `gem-pro/walda-1` (from `*waldą`). In the SDK/CLI, passing bare `waldaz` is ambiguous between `gem-pro/waldaz-1` and `gem-pro/waldaz-2` and returns both candidate IDs to choose from, while `waldą` resolves uniquely to `gem-pro/walda-1`.
- **Z-stem note:** `*hlewaz` (`noun.z.n`) is accepted as an attested first element strictly from the Wiktionary-listed `gmq-pro` descendant on `dr-12`. The `z`-stem class is not added to `first_part_rules`, so unattested `z`-stem nouns remain refused when guessing.
- **Counts verified against the 2026-10-01 extract and `wurda-inscriptions` 2026.12.20-1 (commit `e27fea79a6e8fd4e7bea59f1e61aa9958c2eb3a3`):**
  - `72` Wiktionary given-name entries with `compound`, `com`, or `af` two-element etymologies.
  - `42` first elements (`41` from Wiktionary names after mapping `*sigiz` to `*segaz` and setting aside `*uhtô` with no extract entry, plus `gem-pro/hlewaz-1` from `dr-12`).
  - `25` second elements (`24` distinct lemmas; `*waldaz` keeps both adjective `gem-pro/waldaz-1` and noun `gem-pro/waldaz-2`).
  - `3` auto-accepted attested names (`bo-kj73` `swabaharjaz`, `bo-kj73` `stainawarijaz`, `dr-12` `hlewagastiz`).
  - `103` proposed inscription names written to `docs/name-review-2026-12-21.md` (not released; covers Rundata-marked tokens plus accepted and proposed compound/name links not auto-accepted).
  - First-part rule counts: a-stem `16/18` (`15/17` nouns and adjectives plus determiner `*allaz`; counter-examples `ala-`, `þursa-`), i-stem `5/5`, u-stem `5/5`, ja-stem `2/2` (`harja-` primary, `kuni-` via variant stripping `j` + `i`), o-stem `2/3` (`badwō-`, `þeudō-` vs `agi-`), n-stems `1/4` (`wilja-` vs `anu-`, `ingwô-`, `brunjō-`, marked weak evidence).
  - All new facts start as `review: { status: imported }`.
- **Spec section:** `wurda-lexicon/docs/spec.md` (`Name elements`, `Attribution`)

## 2026-12-25: Old Frisian from two word lists beside the Wiktionary extract

- **Question:** English Wiktionary has only `542` Old Frisian entries of its own. How does the pack become a useful dictionary without copying a modern one?
- **Choice:** Add two word lists under `data/ofs/`. `richthofen.jsonl` is transcribed from the scan of Richthofen's dictionary of 1840 (public domain), with German meanings and page numbers. `family-trees.jsonl` holds the Old Frisian words that English Wiktionary lists under Proto-Germanic and Proto-West Germanic words. `config/ofs.toml` names both files, so the builder needs no code for this language's sources.
- **Joining:** A row with `join` adds to an existing entry. The joins were decided word by word; a row that may be a different word stays an entry of its own (for example `swird`, which Richthofen lists with a reference to `swerd`).
- **Not used:** Corpus Oudfries and the word list of Hofmann and Popkema (2008), because no open licence is stated for them.
- **Reason:** Every word keeps a source that can be checked, and nothing is translated or guessed: German meanings stay German, and a meaning taken from an ancestor says so.
