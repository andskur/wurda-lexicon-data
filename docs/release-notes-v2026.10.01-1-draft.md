# Proto-Germanic Lexicon Data `2026.10.01-1` (Draft)

> **Draft Status Warning:** This is an unsigned preview bundle awaiting maintainer and expert sign-off.
> - **Draft GitHub release:** Draft tag placeholder `v2026.10.01-1-draft` (`draft: true`, `prerelease: false`, no git tag created), created `2026-12-17T23:16:51Z`, updated `2026-12-19` with the pack format 2.0 `.wpk`, `manifest.json`, and `SHA256SUMS`.
> - The `.wpk` pack was rebuilt in format `2.0` (`4,703,602` bytes, down from `115,986,808` bytes in format `1.0`) losslessly from the draft release's unchanged `wurda-lexicon-gem-pro-2026.10.01-1.jsonl.zst` export using `wurda-lexicon` `518d7b8a7b71d2400a3bc8f22574472910cd23bf`. The SQLite export, JSONL export, and preview reports are unchanged.
> - `manifest.json` is unsigned (`"format": "2.0"`; `signature` references `wurda-lexicon-gem-pro-2026.10.01-1.wpk.minisig`, which will only be generated after the maintainer and at least one expert reviewer sign off the release).
> - All `254` curated operations across `193` YAML files currently carry `review.status: imported` and must be reviewed before a `--mode release` build can pass.
> - Open review items remain on `gem-pro/sahw-1` (`senses: []`, unverified against Wiktionary), uncertain `?` slots on `gem-pro/hiz-1` and `gem-pro/beuna-1`, `gem-pro/waldana-1` (`+17` `wulþ-` missing variants), and `gem-pro/selbaz-1` (`+2` legacy `selbat` `-at` forms).

## Upstream Source

- **Source:** English Wiktionary via Kaikki (`kaikki-gem-pro`)
- **Dump date:** `2026-10-01`
- **Extracted date:** `2026-10-30`
- **Wiktextract commit:** `19f9a30`
- **Extract filename:** `gem-pro-2026-10-01.jsonl.zst`
- **Extract SHA-256 (compressed):** `d97df3704d380c47ad958ab3853f3898c7095bb2410e13587511c4d00b1afacf`
- **Extract content SHA-256 (uncompressed JSONL):** `6c077b266f5f9525e77803862c851be1493984c8f1e4d662a0ad767f9a42e236`

## Preview Build Summary

Built with `wurda-lexicon-build --mode preview --data-version 2026.10.01-1 --build-date 2026-12-17`:

- **Entries:** `5,760`
- **Senses:** `7,784`
- **Forms:** `178,223`
- **Curated layer:** `193` entry YAML files (`254` `status: imported` operations)
- **Preview blocking errors:** `66` (`16` `morphology_error`, `48` `spelling_error`, `2` `dangling_target`)
- **Other diagnostics:** `3,455` `form_difference`, `4` `unmatched_id` (`amliz` x2, `saigaz` x2), `1` `unmapped_record`, `254` `unreviewed_change`

## Draft Bundle Assets & SHA-256 Checksums

| File | Size (bytes) | SHA-256 |
| --- | ---: | --- |
| `wurda-lexicon-gem-pro-2026.10.01-1.wpk` | `4,703,602` | `e5a3fc9f734be248b177b7a16eac0412b40ca7a58d141dd7068713b906ca99d4` |
| `wurda-lexicon-gem-pro-2026.10.01-1.sqlite.zst` | `19,624,630` | `7d093fccbac4a47b56374b8b4f5cf2dca3be0b7bee0903a40a38dfe4d7d90338` |
| `wurda-lexicon-gem-pro-2026.10.01-1.jsonl.zst` | `5,094,535` | `d6debce90ef90b867b4256627cc688ba5a0ab93c3fbd36434ea5d0bf00001dd6` |
| `manifest.json` | `550` | `a56c87ed9a9dcf20a89c6a70268e5cea4371763bc34753fcd9e8b598db9eab33` |
| `report.json` | `1,679,560` | `bd3a769edf52b961e507a06b2d89d41783db2654d64f347f72de6645c5fbd7c2` |
| `report.md` | `495,464` | `2bda7270ae25e4a43a01ff4789c197cc1a11fb973a5efba9c36b9bb344c6a9e2` |

`SHA256SUMS` (`562` bytes, SHA-256 `9913aa2e445d713b24f51db00870d1a3288dbf7b3880c183b3de6f78a5cbf868`) records the checksums for all six files above.

## Pack Format 2.0 Rebuild Details

Rebuilt `2026-12-19` from the unchanged `wurda-lexicon-gem-pro-2026.10.01-1.jsonl.zst` export with `wurda-lexicon` `518d7b8a7b71d2400a3bc8f22574472910cd23bf`:

- **Format:** `2.0` (block-compressed sections with hash-consed descendant trees, deduplicated string/source/review tables, varint records, and delta-encoded postings)
- **Size:** `4,703,602` bytes (`24.66x` smaller than format `1.0`'s `115,986,808` bytes; under the `5,000,000`-byte limit)
- **Lossless check:** `verify_pack_matches_jsonl` passed for all `5,760` entries (`0` differences)
- **Determinism:** Two independent builds produced byte-identical `.wpk` output
- **Dedup counts:** `349,706` strings, `5,783` sources, `1` review, `133,654` unique `ETYM_NODES` (`480,269` expanded descendants)

## Attribution and Licensing

- **English Wiktionary / Kaikki:** CC BY-SA 4.0 (see [ATTRIBUTION.md](../ATTRIBUTION.md)).
- **ProtoGermanicDictionary (`6879580a97fd882f0593ff50e8986458472231ce`):** MIT License (`Copyright (c) 2024 Andrey Skurlatov`), with open CC BY-SA 4.0 licensing review tracked for Wiktionary-derived tables.
