# Old Norse Stage 2 Human Review Checklist (2026-12-24)

Items in this file were prepared during automated preview work and require human review before any Old Norse release. None of the agent-authored items below are marked as `reviewed` or `verified`.

## 1. Agent-authored OCR correction (status: `imported`)

| Headword | Original text | Corrected text | Source cited | Locator | Review status |
| --- | --- | --- | --- | --- | --- |
| `vatn` | `vatris` | `vatns` | `cleasby-vigfusson-1874` | `s.v. vatn` | `imported` (needs human review) |

Verify against a scan of Zoega (1910) before promoting from `imported` to `reviewed`.

## 2. Doubtful `ö` normalization in Zoega headwords

The digital text of Zoega writes `ǫ` as `ö`. Six headwords in the shared/imported set need human verification of whether the headword has `ǫ` or `ø`:

- `frörinn`
- `görsemi`
- `kör`
- `röri`
- `þröngð`
- `öx`

## 3. Release blockers before `--mode release`

1. Confirm the upstream provenance of the digital text in `old-icelandic-zoega` 1.2.5 and confirm no restrictions apply beyond the public domain 1910 book. The builder gates `--mode release` with `--zoega` until this is resolved.
2. Review and resolve or record accepted Wiktionary table differences so `fail_on_unexplained_form_differences` in `config/non.toml` can be enabled before release.
3. Review the `166` preview diagnostics reported by `wurda-lexicon-build` (dangling targets, morphology errors, spelling errors, unmapped records, unmatched IDs).
