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

## 2026-12-17: Populate `SF-370`..`SF-373` Proto-Germanic inflection overrides with `imported` review status

- **Question:** How to organize curated YAML files, cite verified sources in `sources/works.yaml`, and represent `SF-370`..`SF-373` overrides within `wurda-lexicon-builder` constraints while keeping `review: imported` until human sign-off.
- **Options:** Topic-grouped YAML files (`pronouns.yaml`, `verbs.yaml`, etc.) vs one file per permanent ID (`curated/gem-pro/<slug>-<n>.yaml`); committing agent-signed `reviewed`/`verified` records vs marking all generated curated entries `status: imported`.
- **Choice:**
  1. **Per-entry file layout**: Write `193` YAML files directly under `curated/gem-pro/<slug>-<n>.yaml` because `wurda-lexicon-builder::curated::load_curated_dir` requires flat `<slug>-<n>.yaml` files matching `id: <lang>/<slug>-<n>` and rejects subdirectories or topic filenames.
  2. **Source catalog (`sources/works.yaml`) and strict provenance**: Register `enwiktionary` (English Wiktionary 2026-10-01 Wiktextract extract) and `pgd` (`ProtoGermanicDictionary@6879580`), cite exact page/line locators on every curated operation, and keep every curated operation at `review: { status: imported }` pending Andrew and expert sign-off (`SF-384`).
  3. **Populated override groups (`193` entries)**:
     - **Pronouns and determiners (`SF-373`)**: `12` `pron.full` entries (`ek`, `þū`, `se-`, `iz`, `bai`, `sa`, `hiz`, `hwaz`, `hwazuh`, `saī`, plus enclitic determiners `hwarjazuh` and `hwaþerazuh`), `selbaz` mapped to `adj.a`, `7` strong-only possessives (`mīnaz`, `þīnaz`, `sīnaz`, `unkeraz`, `inkweraz`, `unseraz`, `izweraz`) with all `30` weak + `Degree=Cmp`/`Degree=Sup` slots marked `defective`, and `sahw-1` added via `entry.add` (`senses: []`, `pgd:PronounInflectionData.swift:61-76`, flagged unverified on Wiktionary).
     - **Nouns (`SF-370`, `SF-376`)**: `47` `-s` root nouns and personal names mapped to `noun.root.s` (including `s`-final roots `mūs`, `lūs`, `gans` and stem-alternating `ēbanþs`, `metaþs`, `stuþs`, `tanþs`, `wrōts`), `9` irregular root/consonant-stem nouns (`aiz` [plural `defective`], `asunz`, `kōz`, `sūz`, `berô` -> `noun.an.m`, `gǭ` -> `noun.on.f`, `ili`/`mili` -> `noun.i.n`, `alu` -> `noun.u.n`), and `8` light `i`-stem `Gen Plur` `-jǫ̂` overrides (`awiz`, `bakiz`, `buriz-2`, `fuþiz`, `gridiz`, `mari`, `winiz`, `wiþiz`).
     - **Adjectives (`SF-371`)**: `6` `adj.u` labiovelar/raising overrides (`anguz`, `ganhuz`, `hnaskuz`, `þekuz`, `kwerruz`, `merkuz`), `12` lexical `-ōzô`/`-ōstaz` comparatives, `7` suppletive comparatives (`gōdaz`, `ubilaz`, `mikilaz`, `lītilaz`, `jungaz`, `aldaz`, plus `sinīgaz` from `pgd:ComparisonService.swift:108-111`), and `3` `-iz` headwords (`arniz`, `frēgiz`, `gafrēgiz`) mapped via `adj.i` with Wiktionary slot overrides.
     - **Verbs (`SF-372`, `SF-376`)**: `7` `verb.irreg` entries (`aiganą`, `beuną` [with `?` uncertainty markers stripped matching `IrregularVerb.swift:200-236`], `dōną`, `gāną`, `stāną`, `wesaną-1`, `wiljaną`), `3` `gem-conj-wk-nosuff` verbs (`bringaną`, `brūkaną`, `būaną`) modeled under `verb.irreg`, `7` `gem-conj-wk3-j` verbs mapped to `verb.wk.3-j`, `28` `gem-conj-wk1-j` verbs (`26` verbs + `2` prefix/bound verbs `-atjaną`, `-itjaną`) modeled via `verb.wk.1` + past/past-participle overrides, `26` `verb.st-j` verbs with template `j`/`ij` restored in `stems[0]`, `1` `bregdaną` `brahst` override, `7` Verner `past_indc_stem` strong verbs (`gasehwaną`, `gawahwaną`, `hnīwaną`, `līhwaną`, `sehwaną`, `sīhwaną`, `uzsehwaną`), and dual-template `waldaną` mapped to `verb.st.7`.
  4. **Parked for `SF-426` / `SF-384`**:
     - `curated.rs` retains only one `CuratedOverride` per `slot`, leaving secondary variants on `ek`/`þū`/`se-`/`sa`/`hwaz`/`hwazuh`/`hwarjazuh`/`hwaþerazuh`, `anguz`-group `Gen Masc/Neut Sing`, `arniz`-group shorthand slots, and `waldaną` (`wulþ-`) queued until multi-form slot overrides land.
     - `sahw-1` (PGD-only, absent from Wiktionary), `hiz` (`hijō?`), and `beuną` (`beū?`, `biwj*`) require expert verification before release.
     - Remaining `16` `morphology_error`s (`10` `mann-` stem fragments, `aigin`, `fōr`, `watōr`, `aþna-`, `glēzą`, `lunaz-2`) require `noun.irreg` / gender-exception support in `wurda-morphology`.
- **Reason:** Eliminates `64` of `80` baseline `morphology_error`s and `1,138` `form_difference`s (`4,593` down to `3,455`) with zero stale, unsourced, or invalid curated entries while preserving strict Wiktionary/`PGD` provenance and leaving human sign-off unspoofed.
- **Spec section:** `wurda-lexicon/docs/spec.md` (Curated layer, Review status, Testing), `SF-370`..`SF-373`, `SF-426`, `SF-436`
- **PR:** `andskur/wurda-lexicon-data` (`SF-436`)
