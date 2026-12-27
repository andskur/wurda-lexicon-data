# Old Frisian Pack Build

This guide gives the command that builds the full Old Frisian (`ofs`) lexicon pack `ofs-2026.12.26-1`.

The release pack `ofs-2026.12.26-1` is published as a signed release (not marked as latest; `2026.10.01-3` stays latest). Raw source files are never committed to git or uploaded to a release. CI workflows use small fixture packs.

## Pinned sources

| File | Origin | SHA-256 |
| --- | --- | --- |
| `~/.wurda-sources/kaikki.org-dictionary-OldFrisian-2026-10-30.jsonl.gz` | `https://kaikki.org/dictionary/Old%20Frisian/` (dump `2026-10-01`, extracted `2026-10-30`) | `19bde04a80458382ceaeb010933e4c33c81456f3521aded353184f0db38ab872` (uncompressed: `296ff8058a71bbd10a86d84b34eed8865d72a9722b95825b6dfc6a144572ebff`) |
| `~/.wurda-sources/pgmc-2026.10.01-3/wurda-lexicon-gem-pro-2026.10.01-3.wpk` | `andskur/wurda-lexicon-data` release `2026.10.01-3` | `31629cc663c1408b14a251d6878e9f76ee0de342876592b913d2a5574c0179bd` |

The two word lists in `data/ofs/` are part of this repository. [ATTRIBUTION.md](../ATTRIBUTION.md) says how they were made.

## Build command

Build `wurda-lexicon-build` from `andskur/wurda-lexicon` `v0.8.0` (`da40ed9d252d31db21d71775e2e29198861f26b4`), then run:

```sh
cargo build --release -p wurda-lexicon-builder --bin wurda-lexicon-build

./target/release/wurda-lexicon-build \
  --data-repo /path/to/wurda-lexicon-data \
  --language ofs \
  --data-version 2026.12.26-1 \
  --build-date 2026-12-26 \
  --mode preview \
  --extract "$HOME/.wurda-sources/kaikki.org-dictionary-OldFrisian-2026-10-30.jsonl.gz" \
  --cross-pack "$HOME/.wurda-sources/pgmc-2026.10.01-3/wurda-lexicon-gem-pro-2026.10.01-3.wpk" \
  --output-dir ./out-ofs-preview
```

Running the command twice with the same inputs produces byte-identical `.wpk` output:

- Size: `919,190` bytes
- SHA-256: `aa63acb98e23f48e03b0079790e97d2e78a84a80123d6504c8b20d3757b49bb0`
- Counts: `9,033` entries, `10,536` senses, `2,981` stored forms, `202` entries with a table
- Word lists: `6,337` entries from Richthofen and `349` rows joined to a Wiktionary entry; `2,078` entries from the family trees and `1,471` rows joined to another entry
- `97` forms differ between the Wurda tables and Wiktionary, mostly past participles with `e-` and vowel length in a few words. Wiktionary's forms are the ones stored.

## Release build

With `--mode release` the same command stops on every blocking error. There are none: [ofs-review-2026-12-26.md](ofs-review-2026-12-26.md) lists what the build reports. Add these options for the manifest and the permanent IDs:

```sh
  --download-base-url https://github.com/andskur/wurda-lexicon-data/releases/download/ofs-2026.12.26-1 \
  --write-id-map ids/ofs.tsv
```

## What to keep in mind

- Most words have no inflection table, because only Wiktionary says how a word is inflected.
- For most words the only meaning is Richthofen's German one, shown as `German: …`.
- A word known only from the family trees shows the meaning of its ancestor, for example `Proto-Germanic *skeldaną “to scold”`.
- Old Frisian manuscripts are in Latin letters. Runes for these words are a convention of Wurda and are always marked so.

## Example output (`wurda` `0.12.0`)

```text
$ wurda --pack wurda-lexicon-ofs-2026.12.26-1.wpk --pack wurda-lexicon-gem-pro-2026.10.01-3.wpk --lang ofs entry kening
kening (ofs/kening-1)  noun, masculine, a-stem  attested (English Wiktionary, Richthofen (1840))
Runes: ᚳᛖᚾᛁᛝ (ceniŋ)  reconstructed
1. king
2. German: könig
Also spelled: keneg, keneng, kenig, kinig, kining, konig, koning
Etymology: From Proto-West Germanic *kuning, from Proto-Germanic *kuningaz.
Links: gmw-pro: *kuning, gem-pro: *kuningaz (gem-pro/kuningaz-1)
Descendants: frr: köning, frr: kining, frr: Köning, stq: Kening, fy: kening
Sources: Wiktionary: kening (https://en.wiktionary.org/wiki/kening, dump 2026-10-01); Richthofen (1840), p. 870; Wiktionary: Reconstruction:Proto-West Germanic/kuning (https://en.wiktionary.org/wiki/Reconstruction:Proto-West_Germanic/kuning, dump 2026-10-01) (imported)
```

```text
$ wurda --pack wurda-lexicon-ofs-2026.12.26-1.wpk --pack wurda-lexicon-gem-pro-2026.10.01-3.wpk --lang ofs search sword
swerd   ofs/swerd-1   noun, neuter   Proto-West Germanic *swerd “sword”                                                 attested
*bile   ofs/bile-1    noun           Proto-Germanic *bilją “a cutting implement; blade; axe; sword; spike; peg; nail”   reconstructed
word    ofs/word-1    noun, neuter   Proto-West Germanic *word “word”                                                   attested
swera   ofs/swera-1   verb, st       to swear                                                                           attested
swird   ofs/swird-1   noun           German: schwert (vgl. swerd)                                                       attested
```

```text
$ wurda --pack wurda-lexicon-ofs-2026.12.26-1.wpk --pack wurda-lexicon-gem-pro-2026.10.01-3.wpk --lang ofs forms ofs/hus-1
hūs, noun, neuter, a-stem (ofs/hus-1)

             Singular   Plural
Nominative   hūs        hūs
Accusative   hūs        hūs
Genitive     hūses      hūsa
Dative       hūse       hūsum, hūsem
```

```text
$ wurda --pack wurda-lexicon-ofs-2026.12.26-1.wpk --pack wurda-lexicon-gem-pro-2026.10.01-3.wpk --lang ofs write kening
ᚳᛖᚾᛁᛝ   ceniŋ   reconstructed, no inscriptions checked yet

Trace
  k e n i n g   sounds from kening
  ffu.ng        n g -> ᛝ (ng is written with one rune (ing))
  ᚳ ᛖ ᚾ ᛁ ᛝ     letters

Alternative
  ᚳᛖᚾᛁᚾᚷ   cening   with ng two (ffu.ng-two)

Basis: Old Frisian in the Anglo-Saxon futhorc: This rendering is a convention of Wurda. Pairing ofs.anglo-frisian-futhorc, profiles 1.0.0.
```

## Licences

- Wiktionary data is licensed under `CC BY-SA 4.0`, and the built pack carries that licence.
- Richthofen (1840) is credited as a public domain source.
