# Old Norse Stage 2 Human Review Checklist (2026-12-24)

Items in this file were prepared during automated preview work and require human review before any Old Norse release. None of the agent-authored items below are marked as `reviewed` or `verified`.

## 1. Agent-authored OCR correction (status: `imported`)

| Headword | Original text | Corrected text | Source cited | Locator | Review status |
| --- | --- | --- | --- | --- | --- |
| `vatn` | `vatris` | `vatns` | `cleasby-vigfusson-1874` | `s.v. vatn` | `imported` (needs human review) |

Verify against a scan of Zoega (1910) before promoting from `imported` to `reviewed`.

## 2. Doubtful `ö` normalization in Zoega headwords

The digital text of Zoega writes `ǫ` as `ö`. Six headwords in the shared/imported set need human verification of whether the headword has `ǫ` or `ø`:

- `frörinn`
- `görsemi`
- `kör`
- `röri`
- `þröngð`
- `öx`

## 3. Summary of Stage 2 corrections

- Wiktionary-leading inflection tables: every entry with a Wiktionary table stores Wiktionary's exact forms in order, enforced by a build-time contradiction check in both preview and release modes (`0` contradictions across nouns, verbs, and adjectives; `unmapped_wiktionary_tags` is empty; `0` uncompared verb slots; `0` suffix-only cells).
- Zoega entry heads: `I)` / `II)` homographs are split (`731` extra records), entry heads and numbered senses are parsed, `1,275` pure cross-references become form pointers, `3,672` entries merge into Wiktionary (including `155` spelling-variant merges such as `úlfr`/`ulfr`), and `Pos::X` dropped from `3,099` to `343` (`128` affixes and `215` unparsed stubs).
- Tables for Zoega words: `3,382` entries have classes from Zoega's printed endings (`m_s_ar` restricted to `-r`, dropping `-ll`/`-nn`/`-ss` below 98% cell accuracy), and `4,444` compound entries link to a unique Wiktionary last part (`1910 (compound last part: <id>)`) and resolve forms on demand without materializing rows into the pack.
- Five plain single-class types remain disabled because each falls below the required 98% cell-level accuracy against Wiktionary: masculine `-i` (not `-ndi`, `noun.an.m`: 88.38%), feminine `-a` (not `-ja`, `noun.on.f`: 95.11%), feminine `-i` (`noun.in.f`: 93.75%), feminine `-an` (`noun.i-an.f`: 94.51%), and neuter `-i` (`noun.ja.n`: 92.57% cells, 97.10% class).

## 4. Remaining preview diagnostics (`54` blocking errors, `84` non-blocking notes)

### Blocking errors (`54`)

1. **`morphology_error` (`9` upstream Wiktionary gender conflicts)**: Wiktionary's head template gender disagrees with its declension template gender. Each entry still stores Wiktionary's table, but stays blocking until a human reviewer chooses the gender:
   - `non/arfkaup-1` (`noun.a.n` vs head `Masc`)
   - `non/ella-1` (`noun.on.f` vs head `Masc`; male given name)
   - `non/fe-1` (`noun.u.m` vs head `Neut`)
   - `non/fylkir-1` (`noun.ja.m` vs head `Neut`)
   - `non/gratr-1` (`noun.a.m` vs head `Neut`)
   - `non/hringing-1` (`noun.o-ing.f` vs head `Masc`)
   - `non/logdir-1` (`noun.ja.m` vs head `Neut`)
   - `non/slagr-1` (`noun.a.n` vs head `Masc`)
   - `non/thenasta-1` (`noun.on.f` vs head `Masc`)
2. **`spelling_error` (`11` non-standard Wiktionary headwords)**: vowel macrons (`ā`, `ē`, `ī`, `ō`, `ū`, `ȳ`, `ǣ`) and `ę` are normalized for Younger Futhark spelling in builder code, reducing `spelling_error` from `155` to `11`. Remaining headwords: `non/ec-1` (`ec`), `non/entry-31` (`ꝥ`), `non/entry-32` (`ꝧ`), `non/oos-1` (`òos`), `non/s-1` (`-'s`), `non/wi-1` (`wīʀ`), `non/goer-v-a-1` (`gør(v)a`), `non/klifra-st-1` (`klifra(st)`), `non/snoeri-s-spjot-1` (`snœri(s)spjót`), `non/vix-l-tr-1` (`víx(l)tr`), and `non/thrywja-1` (`þrywja`).
3. **`dangling_target` (`34` ambiguous intra-pack homograph links)**: etymology and descendant links matching multiple homographs with no unique POS disambiguation.

### Non-blocking diagnostics (`84`)

- `morphology_error_wiktionary_table` (`84`): entries where Wiktionary already supplies the complete table, but Morphology cannot generate (`68` irregular/r-less/pluralia-tantum `lemma_class_mismatch` and `16` strong verbs lacking 4 principal-part stems). All `84` remain recorded in `report.json` under `diagnostics`.

## 5. Release blockers and follow-ups before `--mode release`

1. Confirm the upstream provenance of the digital text in `old-icelandic-zoega` 1.2.5 and confirm no restrictions apply beyond the public domain 1910 book. The builder gates `--mode release` with `--zoega` until this is resolved.
2. Review and resolve or record accepted Wiktionary table differences so `fail_on_unexplained_form_differences` in `config/non.toml` can be enabled before release.
3. Resolve or accept the `54` blocking preview diagnostics above and review the `84` non-blocking `morphology_error_wiktionary_table` notes and `81` skipped Wiktionary cells in `report.json`.
4. Reserve Zoega form-pointer redirect IDs (`non/<form>-1`) in `ids/non.tsv` or move form pointers out of `redirects` before any Old Norse release.
5. Consider moving Old Norse scholarly macron and `ę` input normalization from builder code into `wurda-alphabet` Younger Futhark rules so live `wurda write` and pack rune keys share one path.
6. Note for downstream apps: inferred compound forms are computed on demand from the last part's stored table (`FormOrigin::Generated`) and are not indexed in `FST_FORM`. Searching or analysing an inflected compound form will not match the compound entry.
