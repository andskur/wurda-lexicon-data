# Old Norse Preview Pack Build

This guide documents the deterministic command to build the full Old Norse (`non`) preview pack for development and testing across Wurda repositories.

The preview pack is **not committed to git**, **not signed with the release key**, and **not published**. CI workflows use a small fixture pack signed with a test key where a signature is needed.

## Pinned external sources

Upstream files on `kaikki.org` are replaced over time, so keep the exact pinned copies outside git in `~/.wurda-sources/`:

| File under `~/.wurda-sources/` | Origin | SHA-256 |
| --- | --- | --- |
| `kaikki.org-dictionary-OldNorse-2026-10-30.jsonl.gz` | `https://kaikki.org/dictionary/Old%20Norse/kaikki.org-dictionary-OldNorse.jsonl.gz` (dump `2026-10-01`, extracted `2026-10-30`) | `ac9074feab199424c751c42ad6fa7725fff513d1e6deafa67fb8f91fd0b959ea` (uncompressed: `3d661ea0667ef3954a2df3d0726196f41b9f9d1458b9d3fe4dbaafb29bb3246b`) |
| `zoega-1.2.5/zoega-no-markup.json` | `https://github.com/stscoundrel/old-icelandic-zoega` v1.2.5 | `c5ebeb8d628c439d5cc7155a30d3a1732ef6f0d981b5ba454d29432b6ed685b3` |
| `pgmc-2026.10.01-3/wurda-lexicon-gem-pro-2026.10.01-3.wpk` | `andskur/wurda-lexicon-data` release `2026.10.01-3` | `31629cc663c1408b14a251d6878e9f76ee0de342876592b913d2a5574c0179bd` |

Do not upload these raw source files to a release.

## Build command

Build `wurda-lexicon-build` from the `old-norse` branch of `andskur/wurda-lexicon` (commit `98f488cc0eb0cd309966fc48371f04b3a38cc810` or later on `old-norse`), then run:

```sh
cargo build --release -p wurda-lexicon-builder --bin wurda-lexicon-build

./target/release/wurda-lexicon-build \
  --data-repo /path/to/wurda-lexicon-data \
  --language non \
  --data-version 2026.12.24-1 \
  --build-date 2026-12-24 \
  --mode preview \
  --extract "$HOME/.wurda-sources/kaikki.org-dictionary-OldNorse-2026-10-30.jsonl.gz" \
  --zoega "$HOME/.wurda-sources/zoega-1.2.5/zoega-no-markup.json" \
  --cross-pack "$HOME/.wurda-sources/pgmc-2026.10.01-3/wurda-lexicon-gem-pro-2026.10.01-3.wpk" \
  --output-dir ./out-non-preview
```

Running the command twice with the same inputs produces byte-identical `.wpk` output.

## Licences and restrictions

- Wiktionary data is licensed under `CC BY-SA 4.0`, and the built pack carries that licence.
- Zoega (1910) text is credited as a public domain source. Release mode (`--mode release`) with `--zoega` stays blocked until the digital-text provenance of `old-icelandic-zoega` 1.2.5 is confirmed (see [docs/non-review-2026-12-24.md](non-review-2026-12-24.md)).
- No Rundata content is included in this pack.
- Without `--zoega`, the same command builds a Wiktionary-only Old Norse preview pack.
