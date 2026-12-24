# Proto-Germanic Lexicon Data `2026.10.01-3`

Release `2026.10.01-3` uses the same pinned Wiktionary extract (`gem-pro-2026-10-01.jsonl.zst`) and curated layer as `2026.10.01-2`. It adds the optional pack format `2.2` `DESCENDANT_ROMANS` section (`18`), preserving Wiktionary's verbatim `roman` Latin-script spelling for descendant terms when present.

## Summary

- Pack format: `2.2` (`WURDAPK\0` `.wpk`), built with `wurda-lexicon-builder` `0.3.0`.
- Pack size: `4,766,611` bytes (`+33,133` bytes over `2026.10.01-2`'s `4,733,478` bytes, `233,389` bytes under the `5,000,000` byte cap).
- Pack SHA-256: `31629cc663c1408b14a251d6878e9f76ee0de342876592b913d2a5574c0179bd`.
- Counts: `5,764` entries, `7,790` senses, `178,431` forms, `60` names, `0` blocking errors.
- Reproducibility: two independent clean builds produced byte-identical `.wpk` and `manifest.json` files.

## Diff against `2026.10.01-2`

- New IDs: `0`
- Removed, retired, or redirected IDs: `0`
- Spelling changes: `0`
- Form differences: `0`
- Blocking errors: `0`
- Changed entries: `2,428` (every changed field is `etymology.descendants` for added `roman` spellings; no other entry field changed).

## Backwards compatibility

Section `18` (`DESCENDANT_ROMANS`) is additive and leaves `ETYM_NODES` unchanged. Released `wurda` `0.4.1` and `0.5.0` both open this format `2.2` pack without error and report `5,764` entries, `7,790` senses, and `178,431` forms.

## Descendant Latin spelling examples

Wiktionary's `roman` values are stored verbatim without runtime transliteration. When Wiktionary omits `roman`, no spelling is invented and only the original script is shown. Note that Wiktionary writes Proto-Norse `ᛉ` as `ʀ` (so `*ᚺᛚᛖᚹᚨᛉ` is `*hlewaʀ`), whereas Wurda's own transliteration uses `z`.

For `hurną` (`gem-pro/hurna-1`, `37` distinct descendant languages):

- Proto-Norse (`gmq-pro`): `ᚺᛟᚱᚾᚨ` with `horna`
- Gothic (`got`): `𐌷𐌰𐌿𐍂𐌽` with `haurn`
- Yiddish (`yi`): `האָרן` with `horn`

## Verification

- Built from the pinned `gem-pro-2026-10-01.jsonl.zst` extract and the `wurda-lexicon` `v0.3.0` commit (`b3efa97a273d2f616b4a1569cab766b260cd6dfb`).
- Signed offline with Ed25519 minisign key `92C302CDDA0F3753`.
- Verified offline with `wurda verify` against the built-in release key.

## Attribution

English Wiktionary contributors via kaikki.org (wiktextract; Tatu Ylonen, LREC 2022) and Wurda contributors, CC BY-SA 4.0.
