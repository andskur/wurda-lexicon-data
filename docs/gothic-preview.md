# Gothic Pack Build

This guide documents the deterministic command to build the Gothic (`got`) pack: a preview pack with Bible verses, and the release pack without them. The review of the release build is in [got-review-2026-12-26.md](got-review-2026-12-26.md).

The release pack `got-2026.12.26-1` (without Bible verses) is published as a signed release. The preview pack with Bible verses is **not committed to git**, **not signed with the release key**, and **not published**. CI workflows use a small fixture pack.

## Pinned external sources

Keep the exact pinned copies outside git in `~/.wurda-sources/`:

| File under `~/.wurda-sources/` | Origin | SHA-256 |
| --- | --- | --- |
| `kaikki.org-dictionary-Gothic-2026-10-30.jsonl.gz` | `https://kaikki.org/dictionary/Gothic/kaikki.org-dictionary-Gothic.jsonl.gz` (dump `2026-10-01`, extracted `2026-10-30`) | `0119b06123b0f663a7d7910e392fa18b2ce723b01113acbd23bd1088ca45d477` (uncompressed: `93a9f8b158da97f0e248d9252adb83a9a860755eee1af81997c52ba13e01bcb4`) |
| `wulfila-edition-2026-12-25.xml` | Project Wulfila, TEI edition of the Gothic Bible (`https://www.wulfila.be/gothic/`), fetched 2026-12-25 | `ef5da62f5327d7acc88ccb78f3e8cca25fa242f18c9b5b9aa18791d032e68d86` |
| `pgmc-2026.10.01-3/wurda-lexicon-gem-pro-2026.10.01-3.wpk` | `andskur/wurda-lexicon-data` release `2026.10.01-3` | `31629cc663c1408b14a251d6878e9f76ee0de342876592b913d2a5574c0179bd` |

Do not upload these raw source files to a release.

## Build command

Build `wurda-lexicon-build` from `andskur/wurda-lexicon` `v0.5.0`, then run:

```sh
cargo build --release -p wurda-lexicon-builder --bin wurda-lexicon-build

./target/release/wurda-lexicon-build \
  --data-repo /path/to/wurda-lexicon-data \
  --language got \
  --data-version 2026.12.26-1 \
  --build-date 2026-12-26 \
  --mode preview \
  --extract "$HOME/.wurda-sources/kaikki.org-dictionary-Gothic-2026-10-30.jsonl.gz" \
  --text "$HOME/.wurda-sources/wulfila-edition-2026-12-25.xml" \
  --cross-pack "$HOME/.wurda-sources/pgmc-2026.10.01-3/wurda-lexicon-gem-pro-2026.10.01-3.wpk" \
  --output-dir ./out-got-preview
```

Running the command twice with the same inputs produces byte-identical `.wpk` output:

- Size: `1,928,738` bytes
- SHA-256: `9aefccb653cfda3f7719ebdd79d87252d35083e5ee9caef8c3999ae8da2664b2`
- Counts: `3,675` entries, `4,240` senses, `97,675` form rows

### Release pack

Leave out `--text`, and use `--mode release` and `--download-base-url https://github.com/andskur/wurda-lexicon-data/releases/download/got-2026.12.26-1`. This builds a pack in which no table form is attested and all words stay attested:

- Size: `1,875,885` bytes
- SHA-256: `06d4dcd86b44a581174fe0bc7e97f6a374a1e647609b771298f9ec6d7e0b413b`
- `0` blocking errors

## Forms and the Gothic Bible

A table form is attested when its spelling occurs in the text, and the pack stores the first verse and the number of places. When the spelling fits several cells of one word, the form is attested and the answer says that the text does not tell the cells apart. When several words share the spelling, the form stays reconstructed.

- The text has `65,139` words with `8,845` spellings. `8,404` spellings match a form of an entry.
- `441` spellings match nothing. Most are names that Wiktionary does not list in that spelling, words with an attached `-uh` (`qaþuh`, `wasuh`) and participle forms (`habandans`).

## What is open

- `text_not_cleared` stops a release build with `--text`: the header of the TEI file allows use for non-commercial purposes only. Project Wulfila has to agree first. Then set `cleared_for_release = true` in `config/got.toml`.
- `101` source records are not mapped, all listed in the review: `37` contractions (such as words with an attached `-uh`), `35` phrases, `27` letters of the alphabet and `2` pages without a headword. They need a word class in the pack format or stay out.
- `142` table cells differ between Wiktionary and the Morphology engine. The Wiktionary form is the one that is shown.

## Licences and restrictions

- Wiktionary data is licensed under `CC BY-SA 4.0`, and the built pack carries that licence.
- The pack holds verse numbers and counts, never the running text.
- The word analysis of Project Wulfila and of the PROIEL treebank is for non-commercial use. It is not read and not included.
