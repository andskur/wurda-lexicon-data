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

Build `wurda-lexicon-build` from the `old-norse` branch of `andskur/wurda-lexicon` (commit `d33d2333ac6672163f4f96301960f096d6e7414d` or later on `old-norse`), then run:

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

Running the command twice with the same inputs produces byte-identical `.wpk` output:

- Size: `4,958,010` bytes (`41,990` bytes free under the `5,000,000` byte limit)
- SHA-256: `8eb1a60b51e461d437e3bfbc9c5c45de7fbd3cdcf675579402cdb776c18fbedb`
- Counts: `30,761` entries, `41,819` senses, `90,305` stored form rows, `0` skipped secondary Wiktionary tables, `0` Wiktionary contradictions, `4,357` `compound_last_part` + `10` `compound_stigr_source` (43 compounds blocked from false shorter splits)

Note: inferred compound forms are computed on demand from the last part's stored table (`FormOrigin::Generated`) and are not indexed in `FST_FORM`. Searching or analysing an inflected compound form resolves through `Pack::by_compound_form`.

## Example output (release `wurda` on `old-norse`)

```text
$ wurda --pack wurda-lexicon-non-2026.12.24-1.wpk --pack wurda-lexicon-gem-pro-2026.10.01-3.wpk --lang non entry úlfr
ulfr (non/ulfr-1)  noun, masculine, a-stem  attested (English Wiktionary, Zoega (1910))
Runes: ᚢᛚᚠᛦ (ulfR)  reconstructed
1. wolf
2. wolf; ala e-m úlfa, to breed wolves for one, plan mischief (spyr ek þat frá, at Danir muni enn ala oss úlfa); fig. enemy.
Links: gmq-pro: *ᚹᚢᛚᚠᚨᛉ, gem-pro: *wulfaz (gem-pro/wulfaz-1), ine-pro: *wĺ̥kʷos, osx: wulf, ofs: wolf, ang: ƿulf, goh: wolf, got: 𐍅𐌿𐌻𐍆𐍃
```

```text
$ wurda --pack wurda-lexicon-non-2026.12.24-1.wpk --pack wurda-lexicon-gem-pro-2026.10.01-3.wpk forms non/dagr-1
dagr, noun, masculine, a-stem (non/dagr-1)

            Sg ind.  Sg def.  Pl ind.  Pl def.
Nominative  dagr     dagrinn  dagar    dagarnir
Accusative  dag      daginn   daga     dagana
Genitive    dags     dagsins  daga     daganna
Dative      degi     deginum  dǫgum    dǫgunum
```

```text
$ wurda --pack wurda-lexicon-non-2026.12.24-1.wpk --pack wurda-lexicon-gem-pro-2026.10.01-3.wpk forms non/hornkona-1
hornkona, noun, feminine, on-stem (non/hornkona-1)

            Sg ind.   Sg def.       Pl ind.     Pl def.
Nominative  hornkona  hornkonan     hornkonur   hornkonurnar
Accusative  hornkonu  hornkonuna    hornkonur   hornkonurnar
Genitive    hornkonu  hornkonunnar  hornkvenna  hornkvennanna
Dative      hornkonu  hornkonunni   hornkonum   hornkonunum
```

```text
$ wurda --pack wurda-lexicon-non-2026.12.24-1.wpk --pack wurda-lexicon-gem-pro-2026.10.01-3.wpk write non/konungr-1
ᚴᚢᚾᚢᚴᛦ (non/konungr-1)   kunukR   reconstructed, no inscriptions checked yet
Variants
  Younger Futhark, long-branch                  ᚴᚢᚾᚢᚴᛦ   kunukR
  Younger Futhark, short-twig                   ᚴᚢᚿᚢᚴᛧ   kunukR
  Younger Futhark, staveless (Hälsinge runes)   ᚴᚢᚿᚢᚴᛦ   kunukR
```

## Licences and restrictions

- Wiktionary data is licensed under `CC BY-SA 4.0`, and the built pack carries that licence.
- Zoega (1910) text is credited as a public domain source. Release mode (`--mode release`) with `--zoega` stays blocked until the digital-text provenance of `old-icelandic-zoega` 1.2.5 is confirmed (see [docs/non-review-2026-12-24.md](non-review-2026-12-24.md)).
- No Rundata content is included in this pack.
- Without `--zoega`, the same command builds a Wiktionary-only Old Norse preview pack.
