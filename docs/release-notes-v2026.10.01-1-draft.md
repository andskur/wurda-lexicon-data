# Proto-Germanic Lexicon Data `2026.10.01-1` (Draft)

> **Draft Status Warning:** This is an unsigned preview bundle prepared for review under `SF-384` (tracked for Andrew and expert sign-off on Linear `SF-426`).
> - **Out-of-band GitHub draft release:** Release ID `487160464`, draft tag placeholder `v2026.10.01-1-draft` (`draft: true`, `prerelease: false`, no git tag created), created `2026-12-17T23:16:51Z`, URL `https://github.com/andskur/wurda-lexicon-data/releases/tag/untagged-e78ddddbbcf1c83ef4d6`.
> - `manifest.json` is unsigned (`signature` references `wurda-lexicon-gem-pro-2026.10.01-1.wpk.minisig`, which will only be generated after Andrew and at least one expert reviewer (`SF-348`) review and sign off the release).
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
| `wurda-lexicon-gem-pro-2026.10.01-1.wpk` | `115,986,808` | `4c52fc62d0316039f5b1f86588ae8061dbc14e2ad5ce7c5ba35355076b573de0` |
| `wurda-lexicon-gem-pro-2026.10.01-1.sqlite.zst` | `19,624,630` | `7d093fccbac4a47b56374b8b4f5cf2dca3be0b7bee0903a40a38dfe4d7d90338` |
| `wurda-lexicon-gem-pro-2026.10.01-1.jsonl.zst` | `5,094,535` | `d6debce90ef90b867b4256627cc688ba5a0ab93c3fbd36434ea5d0bf00001dd6` |
| `manifest.json` | `552` | `e1f5371b0370ee39c9fb59c924bfc7b1678f561db93d0c04574d5d85287cf8dd` |
| `report.json` | `1,679,560` | `bd3a769edf52b961e507a06b2d89d41783db2654d64f347f72de6645c5fbd7c2` |
| `report.md` | `495,464` | `2bda7270ae25e4a43a01ff4789c197cc1a11fb973a5efba9c36b9bb344c6a9e2` |

`SHA256SUMS` (`562` bytes) records the checksums for all six files above.

## Attribution and Licensing

- **English Wiktionary / Kaikki:** CC BY-SA 4.0 (see [ATTRIBUTION.md](../ATTRIBUTION.md)).
- **ProtoGermanicDictionary (`6879580a97fd882f0593ff50e8986458472231ce`):** MIT License (`Copyright (c) 2024 Andrey Skurlatov`), with open CC BY-SA 4.0 licensing item tracked under `SF-356` / `SF-426` for Wiktionary-derived tables.
