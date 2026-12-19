# Proto-Germanic Lexicon Data `2026.10.01-1`

Signed v0.1 Proto-Germanic (`gem-pro`) lexicon data release built from the pinned `2026-10-01` English Wiktionary / Kaikki Wiktextract extract and the reviewed curated layer in `wurda-lexicon-data`.

- **Release tag:** `2026.10.01-1`
- **Build date:** `2026-12-19`
- **Minimum SDK:** `0.1.0`
- **Pack format:** `2.0` (block-compressed sections, hash-consed descendant trees, deduplicated string/source/review tables, varint records, delta-encoded postings)
- **Signing key:** Ed25519 minisign key ID `92C302CDDA0F3753` (embedded in `wurda` `v0.1.0`; verifies with no `--pubkey` flag)
- **Review package:** [docs/review-2026.10.01-1.md](review-2026.10.01-1.md) (reviewed by `andskur` on `2026-12-19`; `0` blocking errors, `0` `imported` curated entries)

## Upstream Source

- **Source:** English Wiktionary via Kaikki (`kaikki-gem-pro`)
- **Dump date:** `2026-10-01`
- **Extracted date:** `2026-10-30`
- **Wiktextract commit:** `19f9a30`
- **Extract filename:** `gem-pro-2026-10-01.jsonl.zst` (`3,925,789` bytes, attached to this release)
- **Extract SHA-256 (compressed):** `d97df3704d380c47ad958ab3853f3898c7095bb2410e13587511c4d00b1afacf`
- **Extract content SHA-256 (uncompressed JSONL):** `6c077b266f5f9525e77803862c851be1493984c8f1e4d662a0ad767f9a42e236`

## Release Build Summary

Built with `wurda build lexicon --release --data-version 2026.10.01-1 --build-date 2026-12-19`:

- **Entries:** `5,764`
- **Senses:** `7,790`
- **Forms:** `178,431`
- **Curated layer:** `224` YAML files (`303` operations, all `review.status: reviewed`, `by: andskur`, `date: 2026-12-19`)
- **Blocking errors:** `0` (`unmatched_ids`: `0`, `unreviewed_changes`: `0`, `stale_changes`: `0`, `unsourced_changes`: `0`, `new_ids`: `0`)
- **Non-blocking diagnostics:** `3,467` `form_difference` (100% grouped and explained in [docs/review-2026.10.01-1.md](review-2026.10.01-1.md)), `1` `unmapped_record` (`huldą`, no English glosses in senses)
- **Pack size:** `4,713,081` bytes (`4.71 MB` decimal / `4.49 MiB`, under the `5,000,000`-byte limit; `24.61x` smaller than format `1.0`'s `115,986,808` bytes)
- **Determinism:** Two independent `--release` builds produced byte-identical `.wpk` output and identical `ids/gem-pro.tsv`.

## Release Assets & SHA-256 Checksums

| File | Size (bytes) | SHA-256 |
| --- | ---: | --- |
| `wurda-lexicon-gem-pro-2026.10.01-1.wpk` | `4,713,081` | `e4ff0775b23ceda51c94b91dab7eab7529e8d8de1663b1b1e57e858ba71f0765` |
| `wurda-lexicon-gem-pro-2026.10.01-1.wpk.minisig` | detached signature | signed offline with key ID `92C302CDDA0F3753` |
| `manifest.json` | `550` | `8d452485a305bffb61c3b67234621e2a8064b424e5d2b61c4bc7a9d401f36ecd` |
| `manifest.json.minisig` | detached signature | signed offline with key ID `92C302CDDA0F3753` |
| `wurda-lexicon-gem-pro-2026.10.01-1.sqlite.zst` | `19,656,269` | `6948017150d4cb6d1c33ee740d633be9dd9d7f14c260a47456755a8d8302ced6` |
| `wurda-lexicon-gem-pro-2026.10.01-1.jsonl.zst` | `5,101,846` | `b6e61d7e99af1340c67a7278d388549296691a34f1de5996082d075237a3a97a` |
| `report.json` | `1,580,944` | `3f4c8529621962a3ff4c8fa3b9a991edd80326478ba7f7eb28f135160daafa8c` |
| `report.md` | `465,536` | `7ed00ad85eb878d70a990f368db821842a2325f5ee9ad95e12e38fcbe4cfed20` |
| `SHA256SUMS` | `408` | `30c105131cb0aa0c3c39e6e58e1f5797449cf464ec438b855a3dc13da0eb6d93` |
| `gem-pro-2026-10-01.jsonl.zst` | `3,925,789` | `d97df3704d380c47ad958ab3853f3898c7095bb2410e13587511c4d00b1afacf` |

## Attribution and Licensing

- **English Wiktionary / Kaikki:** CC BY-SA 4.0 (see [ATTRIBUTION.md](../ATTRIBUTION.md)).
- **ProtoGermanicDictionary (`6879580a97fd882f0593ff50e8986458472231ce`):** MIT License (`Copyright (c) 2024 Andrey Skurlatov`), with Wiktionary-derived tables attributed under CC BY-SA 4.0.
- **wurda-lexicon-data:** CC BY-SA 4.0 (see [LICENSE](../LICENSE)).
