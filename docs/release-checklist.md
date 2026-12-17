# Release Checklist: Proto-Germanic Lexicon Data (`2026.10.01-1`)

This checklist covers the manual review, sign-off, signing, and publishing steps required before promoting the `SF-384` draft release to a signed public release.

## 1. Host the Pinned Source Extract Asset

1. Verify `config/build.toml` `[source]` checksums match the pinned extract (`gem-pro-2026-10-01.jsonl.zst`):
   - `extract_sha256`: `d97df3704d380c47ad958ab3853f3898c7095bb2410e13587511c4d00b1afacf`
   - `extract_content_sha256`: `6c077b266f5f9525e77803862c851be1493984c8f1e4d662a0ad767f9a42e236`
2. Upload `gem-pro-2026-10-01.jsonl.zst` as a GitHub release asset on `andskur/wurda-lexicon-data` so CI and maintainers can fetch the exact pinned extract without storing it in git.

## 2. Review `report.md` / `report.json` with Andrew and Expert Reviewers (`SF-348` / `SF-426`)

Both Andrew and at least one expert linguistic reviewer (from the `SF-348` reviewer group) must review the draft `report.md` and `report.json` attached to draft release `487160464` before promotion:

- **Where sign-offs are recorded:**
  - Reviewer identity, public profile/consent metadata, and key IDs in `reviewers.yaml` (never using agent-authored sign-offs).
  - Per-entry `review.status` (`reviewed` or `verified`), `review.reviewer`, and `review.reviewed_on` (`YYYY-MM-DD`) fields inside each modified `curated/gem-pro/*.yaml` file.
  - Explicit sign-off notes from Andrew and the expert reviewer(s) on the release review PR / checklist before running `--mode release`.

Items to resolve in `report.md` / `report.json` (`SF-426` open items):

- **Curated operations (`254` `status: imported` entries across `193` files):**
  - Confirm `gem-pro/sahw-1` (currently `senses: []`, attested in `ProtoGermanicDictionary` but absent from Wiktionary) or remove/defer it before release.
  - Decide how to handle uncertain `?` slots left unoverridden on `gem-pro/hiz-1` (`hijō?`) and `gem-pro/beuna-1` (`beū?`, `biwjǭ?`, `biwjēs?`, `biwjē?`).
  - Review `gem-pro/waldana-1` (`+17` `wulþ-` missing-variant diffs) and `gem-pro/selbaz-1` (`+2` legacy `selbat` `-at` diffs).
- **Preview blocking errors (`66`) and diagnostics:**
  - `16` `morphology_error` entries: inspect whether remaining defects need morphology rules (`SF-376`), `class.set`, or `stems.set` curated overrides.
  - `48` `spelling_error` entries: mostly optional-parenthesis notation in headwords/forms; resolve via curated overrides or accepted spelling policy.
  - `4` `unmatched_id` records: `amliz` (x2) and `saigaz` (x2) ambiguous duplicate keys in `ids/gem-pro.tsv`.
  - `2` `dangling_target` records: `ab` and `dungijǭ` ambiguous etymology targets.
  - `3,455` `form_difference` diagnostics: review and resolve or document accepted differences (`[release].fail_on_unexplained_form_differences = true`).
- **Licensing (`SF-356` / `SF-426`):** Confirm CC BY-SA 4.0 status for any Wiktionary-derived tables adapted via `ProtoGermanicDictionary`.

## 3. Sign Off Curated Reviews and Run `--mode release`

1. Register consented Andrew and expert (`SF-348`) reviewer keys in `reviewers.yaml`.
2. Update reviewed curated YAML entries from `status: imported` to `status: reviewed` or `status: verified` with valid `review.reviewer` ID, `review.reviewed_on` date, and `expect` pins, and record the release review PR / checklist sign-off.
3. Run the builder in release mode and confirm zero blocking errors:
   - `wurda-lexicon-build --data-repo <wurda-lexicon-data> --extract <gem-pro-2026-10-01.jsonl.zst> --output-dir <out> --data-version 2026.10.01-1 --build-date <YYYY-MM-DD> --mode release`

## 4. Sign and Publish the Release

1. Using Andrew's offline Ed25519 minisign release key (`SF-353`), sign both:
   - `wurda-lexicon-gem-pro-2026.10.01-1.wpk` -> `wurda-lexicon-gem-pro-2026.10.01-1.wpk.minisig`
   - `manifest.json` -> `manifest.json.minisig`
2. Verify signatures and pack integrity offline (`wurda verify` / `VerifiedManifest::verify_and_parse` + `verify_pack`).
3. **Important:** Delete the unsigned `v2026.10.01-1-draft` draft release (`487160464`) first (or explicitly retag it to `2026.10.01-1`, rename the release title to drop `(Draft - Needs Andrew Review & Signing)`, and delete/replace every unsigned asset with the signed release set) so publishing never creates a `v2026.10.01-1-draft` git tag or ships unsigned draft assets.
4. Create/publish the non-draft GitHub release tagged `2026.10.01-1` (matching `manifest.json` download URLs) with the signed pack, exports, `.minisig` signatures, `manifest.json`, `SHA256SUMS`, and reports, then link the release from Wurda HQ and close `SF-384`.
