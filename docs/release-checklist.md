# Release Checklist: Proto-Germanic Lexicon Data (`2026.10.01-1`)

This checklist covers the manual review, sign-off, signing, and publishing steps required before promoting the draft release to a signed public release.

## 1. Host the Pinned Source Extract Asset

1. Verify `config/build.toml` `[source]` checksums match the pinned extract (`gem-pro-2026-10-01.jsonl.zst`):
   - `extract_sha256`: `d97df3704d380c47ad958ab3853f3898c7095bb2410e13587511c4d00b1afacf`
   - `extract_content_sha256`: `6c077b266f5f9525e77803862c851be1493984c8f1e4d662a0ad767f9a42e236`
2. Upload `gem-pro-2026-10-01.jsonl.zst` as a GitHub release asset on `wurdanet/wurda-lexicon-data` so CI and maintainers can fetch the exact pinned extract without storing it in git.

## 2. Review `report.md` / `report.json` with Maintainer and Expert Reviewers

Both the maintainer and at least one expert linguistic reviewer must review the draft `report.md` and `report.json` attached to the draft release before promotion:

- **Where sign-offs are recorded:**
  - Reviewer identity, public profile/consent metadata, and key IDs in `reviewers.yaml` (never using agent-authored sign-offs).
  - Per-entry `review.status` (`reviewed` or `verified`), `review.by`, and `review.date` (`YYYY-MM-DD`) fields inside each modified `curated/gem-pro/*.yaml` file.
  - Explicit sign-off notes from the maintainer and the expert reviewer(s) on the release review PR / checklist before running `--mode release`.

Items resolved in `2026.10.01-1` (see [docs/review-2026.10.01-1.md](review-2026.10.01-1.md)):

- **Curated operations (`303` `status: reviewed` entries across `224` files, `0` `imported`):**
  - `gem-pro/sahw-1` kept as `reviewed` (`senses: []`, attested in `ProtoGermanicDictionary`).
  - Uncertain `?` slots left unoverridden on `gem-pro/hiz-1` (`hijō?`) and `gem-pro/beuna-1` (`beū?`, `biwjǭ?`, `biwjēs?`, `biwjē?`).
  - `gem-pro/waldana-1` (`+17` `wulþ-` missing-variant diffs) and `gem-pro/selbaz-1` (`+2` legacy `selbat` `-at` diffs) documented in the review package.
- **Blocking errors (`0` remaining, down from `66`):**
  - `16` `morphology_error` entries fixed (`15` `noun.irreg` + `gleza-1`).
  - `48` `spelling_error` entries fixed (`11` verb `stems.set` + `2` lemma `entry.move`).
  - `4` `unmatched_id` records resolved via `disambiguate_duplicate_keys = true` (`amliz` x2, `saigaz` x2).
  - `2` `dangling_target` records fixed (`abnijana-1`, `dungo-1`).
  - `3,467` `form_difference` diagnostics grouped and explained in [docs/review-2026.10.01-1.md](review-2026.10.01-1.md) (`fail_on_unexplained_form_differences = false`).
- **Licensing:** CC BY-SA 4.0 attribution documented in [ATTRIBUTION.md](../ATTRIBUTION.md).

## 3. Sign Off Curated Reviews and Run `--mode release`

1. Register consented maintainer and expert reviewer keys in `reviewers.yaml`.
2. Update reviewed curated YAML entries from `status: imported` to `status: reviewed` or `status: verified` with valid `review.by` ID, `review.date` (`YYYY-MM-DD`), and `expect` pins, and record the release review PR / checklist sign-off.
3. Run the builder in release mode and confirm zero blocking errors:
   - `wurda build lexicon --config config/build.toml --extract <gem-pro-2026-10-01.jsonl.zst> --release --data-version 2026.10.01-1 --build-date <YYYY-MM-DD> --out <out>`

## 4. Sign and Publish the Release

1. Using the release signer's offline Ed25519 minisign release key, sign both:
   - `wurda-lexicon-gem-pro-2026.10.01-1.wpk` -> `wurda-lexicon-gem-pro-2026.10.01-1.wpk.minisig`
   - `manifest.json` -> `manifest.json.minisig`
2. Verify signatures and pack integrity offline (`wurda verify` / `VerifiedManifest::verify_and_parse` + `verify_pack`).
3. **Important:** Delete the unsigned `v2026.10.01-1-draft` draft release first (or explicitly retag it to `2026.10.01-1`, rename the release title, and delete/replace every unsigned asset with the signed release set) so publishing never creates a `v2026.10.01-1-draft` git tag or ships unsigned draft assets.
4. Create/publish the non-draft GitHub release tagged `2026.10.01-1` (matching `manifest.json` download URLs) with the signed pack, exports, `.minisig` signatures, `manifest.json`, `SHA256SUMS`, and reports.

## 5. Name Elements Review Record (`2026.10.01-2`)

Release `2026.10.01-2` uses the same pinned `gem-pro-2026-10-01.jsonl.zst` extract and curated layer as `2026.10.01-1`, and adds the format `2.1` `NAME_ELEMENTS` section built from `data/gem-pro/name-elements.yaml`.

- **Reproducibility check:** `scripts/generate_name_elements.py --check` carries forward `reviewed` and `verified` blocks from the existing output YAML only when the underlying fact content is unchanged (resetting modified facts to `imported`) and matches the committed `data/gem-pro/name-elements.yaml` and `docs/name-review-2026-12-21.md` byte for byte against the pinned extract and `wurda-inscriptions` `2026.12.20-1` (`e27fea79a6e8fd4e7bea59f1e61aa9958c2eb3a3`).
- **Mechanical source verification (`0` failures):**
  - `1` lemma alias (`*sigiz` -> `gem-pro/segaz-1`) verified against cited Wiktionary name etymologies.
  - `42` first elements (`42` first-part forms) verified against cited Wiktionary compound name entries and accepted inscription links (`gmq-pro` descendants).
  - `25` second elements (`2` with `female_ending`: `-bergō`, `-hildiz`) verified against cited Wiktionary name entries' endings, head templates, and declension tables (`3` entries whose Wiktionary name pages omit declension tables match their base entry's stem class and gender: `gem-pro/wulfagaizaz-1`, `gem-pro/theudowulfaz-1`, and `gem-pro/fulkamerijaz-1`).
  - `3` auto-accepted attested names (`DR 12` `hlewagastiz`, `Bo KJ73` `swabaharjaz`, `Bo KJ73` `stainawarijaz`) verified against accepted inscription links and Wiktionary `gmq-pro` descendants.
  - `6` first-part rules and `5` female rules verified against computed extract counts and gender-switch tables.
- **Review status (`84` `status: reviewed`, `0` `imported`):**
  - All `84` review blocks (`1` alias, `42` first elements, `25` second elements, `2` female endings, `3` attested names, `6` first-part rules, `5` female rules) are marked `status: "reviewed"`, `by: "andskur"`, `date: "2026-12-21"`.
- **Excluded proposals:**
  - `103` inscription name proposals and `1` unattested first element (`*uhtô`) remain in [docs/name-review-2026-12-21.md](name-review-2026-12-21.md) and are not part of `2026.10.01-2`.
- **Signing:** Sign `wurda-lexicon-gem-pro-2026.10.01-2.wpk` and `manifest.json` with the existing offline Ed25519 key (`92C302CDDA0F3753`), verify with `wurda verify` using no `--pubkey`, and publish the non-draft GitHub release tagged `2026.10.01-2`.
