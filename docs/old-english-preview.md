# Old English Pack Build

This guide gives the command that builds the full Old English (`ang`) lexicon pack `ang-2026.12.26-1`.

The release pack `ang-2026.12.26-1` is published as a signed release (not marked as latest; `2026.10.01-3` stays latest). Raw source files are never committed to git or uploaded to a release. CI workflows use small fixture packs.

## Pinned external sources

Keep the exact copies outside git in `~/.wurda-sources/`:

| File under `~/.wurda-sources/` | Origin | SHA-256 |
| --- | --- | --- |
| `kaikki.org-dictionary-OldEnglish-2026-10-30.jsonl.gz` | `https://kaikki.org/dictionary/Old%20English/kaikki.org-dictionary-OldEnglish.jsonl.gz` (dump `2026-10-01`, extracted `2026-10-30`) | `11657ca6c6b78fc31d2cf329f0214449448310f546a0163e35386383a69576e9` (uncompressed: `0a2204a8246f4f8adf44ae11ba06a760aa45b62f8f67df4b2747bf4e8dc0802f`) |
| `gutenberg-31543/31543-0.txt` | Project Gutenberg eBook 31543, J. R. Clark Hall, *A Concise Anglo-Saxon Dictionary* (2nd ed., 1916) | `9c0b638760c4b8068e0b64d21992c2c467a8c742d6ea8f0bfc25bffa7c0dabaf` |
| `pgmc-2026.10.01-3/wurda-lexicon-gem-pro-2026.10.01-3.wpk` | `andskur/wurda-lexicon-data` release `2026.10.01-3` | `31629cc663c1408b14a251d6878e9f76ee0de342876592b913d2a5574c0179bd` |

Do not upload these raw source files to a release.

## Build command

Build `wurda-lexicon-build` from `andskur/wurda-lexicon` `v0.7.0` (`d90f7ef46a7c9c047ffb3755eaa48a6e6f26ba3c`), then run:

```sh
cargo build --release -p wurda-lexicon-builder --bin wurda-lexicon-build

./target/release/wurda-lexicon-build \
  --data-repo /path/to/wurda-lexicon-data \
  --language ang \
  --data-version 2026.12.26-1 \
  --build-date 2026-12-26 \
  --mode release \
  --download-base-url https://github.com/andskur/wurda-lexicon-data/releases/download/ang-2026.12.26-1 \
  --extract "$HOME/.wurda-sources/kaikki.org-dictionary-OldEnglish-2026-10-30.jsonl.gz" \
  --clark-hall "$HOME/.wurda-sources/gutenberg-31543/31543-0.txt" \
  --cross-pack "$HOME/.wurda-sources/pgmc-2026.10.01-3/wurda-lexicon-gem-pro-2026.10.01-3.wpk" \
  --output-dir ./out-ang
```

Two runs with the same inputs give the same `.wpk` file, byte for byte:

- Size: `6,926,116` bytes, under the limit of `7,000,000` bytes for Old English
- SHA-256: `e98392c497e488ca8d27b9da23a3214b66a0af3e851d194973a80c105f1273f6`
- Counts: `34,523` entries, `52,244` senses, `314,987` stored forms

## Where the words come from

- Clark Hall has `36,720` articles. `10,934` of them only point to another word, so they become other spellings of that word. `954` of these could not be tied to a word.
- `26,823` articles are words. `10,572` join an entry that Wiktionary has, and `16,251` are only in Clark Hall. `408` articles could not be read. `clark-hall-report.json` in the output folder lists them.
- About 7,000 Wiktionary pages are only another spelling of a word. They lead to the word and are not entries.

## Where the tables come from

- A table that Wiktionary shows is stored as it stands.
- A compound that only Clark Hall has takes the class of its last part (`4,972` words). The rule was checked on `4,229` compounds that Wiktionary has with a table: `4,056` have the same class as their last part, and `74,271` of `75,256` cells (98.7%) agree.
- About `4,240` more words get a class from their ending. `4,359` words have no safe class, so they have no table, and `entry` says why.
- These forms are made on demand and are not stored in the pack.

## Release build

With `--mode release` the same command stops on every open finding. There are none: [ang-review-2026-12-26.md](ang-review-2026-12-26.md) lists how each one was settled.

## Example output

```text
$ wurda --pack wurda-lexicon-ang-2026.12.26-1.wpk --lang ang entry burhwita
burhwita (ang/burhwita-1)  noun, masculine, n-stem  attested (Clark Hall (1916))
Runes: ᛒᚢᚱᚻᚹᛁᛏᚪ (burhwita)  reconstructed
1. town councillor
Sources: clark-hall-1916, 1916 (imported)
```

```text
$ wurda --pack wurda-lexicon-ang-2026.12.26-1.wpk --lang ang analyse hūshlāfordes
hūshlāford   ang/hushlaford-1   genitive singular (Case=Gen|Number=Sing)   from analyser
```

## Licences and restrictions

- Wiktionary data is licensed under `CC BY-SA 4.0`, and the built pack carries that licence.
- Clark Hall (1916) is in the public domain. The builder removes the Project Gutenberg header, footer, and licence text.
- No Bosworth-Toller text and no inscription data is in this pack.
- Without `--clark-hall`, the same command builds a pack from Wiktionary alone.
