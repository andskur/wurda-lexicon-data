# Old English Preview Pack Build

This guide gives the command that builds the full Old English (`ang`) preview pack for development and testing across Wurda repositories.

The preview pack is **not committed to git**, **not signed with the release key**, and **not published**. CI workflows use small fixture packs.

## Pinned external sources

Keep the exact copies outside git in `~/.wurda-sources/`:

| File under `~/.wurda-sources/` | Origin | SHA-256 |
| --- | --- | --- |
| `kaikki.org-dictionary-OldEnglish-2026-10-30.jsonl.gz` | `https://kaikki.org/dictionary/Old%20English/kaikki.org-dictionary-OldEnglish.jsonl.gz` (dump `2026-10-01`, extracted `2026-10-30`) | `11657ca6c6b78fc31d2cf329f0214449448310f546a0163e35386383a69576e9` (uncompressed: `0a2204a8246f4f8adf44ae11ba06a760aa45b62f8f67df4b2747bf4e8dc0802f`) |
| `gutenberg-31543/31543-0.txt` | Project Gutenberg eBook 31543, J. R. Clark Hall, *A Concise Anglo-Saxon Dictionary* (2nd ed., 1916) | `9c0b638760c4b8068e0b64d21992c2c467a8c742d6ea8f0bfc25bffa7c0dabaf` |
| `pgmc-2026.10.01-3/wurda-lexicon-gem-pro-2026.10.01-3.wpk` | `andskur/wurda-lexicon-data` release `2026.10.01-3` | `31629cc663c1408b14a251d6878e9f76ee0de342876592b913d2a5574c0179bd` |

Do not upload these raw source files to a release.

## Build command

Build `wurda-lexicon-build` from the `old-english` branch of `andskur/wurda-lexicon` (commit `d8cdc748db0b52b626d07f98ccc99832b23b8603` or later), then run:

```sh
cargo build --release -p wurda-lexicon-builder --bin wurda-lexicon-build

./target/release/wurda-lexicon-build \
  --data-repo /path/to/wurda-lexicon-data \
  --language ang \
  --data-version 2026.12.25-1 \
  --build-date 2026-12-25 \
  --mode preview \
  --extract "$HOME/.wurda-sources/kaikki.org-dictionary-OldEnglish-2026-10-30.jsonl.gz" \
  --clark-hall "$HOME/.wurda-sources/gutenberg-31543/31543-0.txt" \
  --cross-pack "$HOME/.wurda-sources/pgmc-2026.10.01-3/wurda-lexicon-gem-pro-2026.10.01-3.wpk" \
  --output-dir ./out-ang-preview
```

Two runs with the same inputs give the same `.wpk` file, byte for byte:

- Size: `6,930,725` bytes, under the limit of `7,000,000` bytes for Old English
- SHA-256: `ce775019b0dfbf1bd6df8101b175872117a73b663939382d2f30f7728ab885be`
- Counts: `34,511` entries, `52,240` senses, `314,969` stored forms

## Where the words come from

- Clark Hall has `36,720` articles. `10,934` of them only point to another word, so they become other spellings of that word. `954` of these could not be tied to a word.
- `26,823` articles are words. `10,582` join an entry that Wiktionary has, and `16,241` are only in Clark Hall. `408` articles could not be read. `clark-hall-report.json` in the output folder lists them.
- About 7,000 Wiktionary pages are only another spelling of a word. They lead to the word and are not entries.

## Where the tables come from

- A table that Wiktionary shows is stored as it stands.
- A compound that only Clark Hall has takes the class of its last part (`4,972` words). The rule was checked on `4,229` compounds that Wiktionary has with a table: `4,056` have the same class as their last part, and `74,271` of `75,256` cells (98.7%) agree.
- About `4,240` more words get a class from their ending. `4,361` words have no safe class, so they have no table, and `entry` says why.
- These forms are made on demand and are not stored in the pack.

## Before a release

Preview mode reports `73` findings that stop a release build: `56` links to a word with several entries and `17` headwords with a letter or mark that has no rune, such as the abbreviation `aƀƀ`. Each needs a curated change or a reviewed exception.

## Example output

```text
$ wurda --pack wurda-lexicon-ang-2026.12.25-1.wpk --lang ang entry burhwita
burhwita (ang/burhwita-1)  noun, masculine, n-stem  attested (Clark Hall (1916))
Runes: ᛒᚢᚱᚻᚹᛁᛏᚪ (burhwita)  reconstructed
1. town councillor
Sources: clark-hall-1916, 1916 (imported)
```

```text
$ wurda --pack wurda-lexicon-ang-2026.12.25-1.wpk --lang ang analyse hūshlāfordes
hūshlāford   ang/hushlaford-1   genitive singular (Case=Gen|Number=Sing)   from analyser
```

## Licences and restrictions

- Wiktionary data is licensed under `CC BY-SA 4.0`, and the built pack carries that licence.
- Clark Hall (1916) is in the public domain. The builder removes the Project Gutenberg header, footer, and licence text. The pack does not use the Project Gutenberg name.
- No Bosworth-Toller text and no inscription data is in this pack.
- Without `--clark-hall`, the same command builds a pack from Wiktionary alone.
