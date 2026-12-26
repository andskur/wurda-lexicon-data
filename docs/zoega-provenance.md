# Provenance of the Digital Zoega (1910) Text

Date checked: 2026-12-25.

## Question

Geir T. Zoëga's *A Concise Dictionary of Old Icelandic* (Oxford: Clarendon Press, 1910) is in the public domain. The npm package `old-icelandic-zoega` 1.2.5 (wrapper code MIT-licensed, https://github.com/stscoundrel/old-icelandic-zoega) ships `zoega-no-markup.json` (SHA-256 `c5ebeb8d628c439d5cc7155a30d3a1732ef6f0d981b5ba454d29432b6ed685b3`) without stating where its digital text came from.

The Germanic Lexicon Project page for Zoega (https://germanic-lexicon-project.org/texts/oi_zoega_about.html) states:

- "Credit: Sean Crist scanned the text and did postprocessing on the images files."
- External link: "Online text version, produced by Northvegr (northvegr.org)."

That page does not state a licence, a free-use grant, or a courtesy credit request for the typed text. The site-wide About page (https://germanic-lexicon-project.org/about/aa_about.html, July 2020) describes GLP's own crowdsourced OCR corrections as "free data" and "free materials", without stating a licence or Northvegr's own terms. Because `northvegr.org` returned HTTP 403 during verification, Northvegr's own terms could not be read.

## Comparison Source

`northvegr.org` returned HTTP 403 and `web.archive.org` was unreachable during verification, so the comparison used the public ABBYY Lingvo DSL edition distributed via `https://github.com/cykusgdiv/lesser-dannatt` (`dict/*.dsl`), sourced from Tim Stridmann (`https://norroen.info/dct/zoega/`). The source page on `norroen.info` explicitly attributes the digital text in `<div class="source">` to:

- Sean Crist (Indo-European Language Resources / Germanic Lexicon Project)
- Northvegr: The Northern Way (`http://www.northvegr.org/zoega`)

## Quantitative Comparison

Both files were parsed into normalized `(headword, definitions)` records. The DSL file groups consecutive headword lines sharing a single definition block; once shared-body headwords are expanded, it contains 29,957 headwords compared to 29,951 entries in `zoega-no-markup.json`.

| Scope | Entries compared | Exact match | Normalized match | Missing | Differing |
| --- | ---: | ---: | ---: | ---: | ---: |
| Random sample (`seed=20261225`) | 400 | 398 (99.50%) | 399 (99.75%) | 0 | 1 (`algervi`) |
| Full dictionary | 29,951 | 29,902 (99.84%) | 29,905 (99.85%) | 0 (in matched set) | 46 |

The single difference in the 400-entry random sample is `algervi`, whose definition is truncated to `"f."` in `old-icelandic-zoega` 1.2.5.

## Shared OCR Errors

Identical non-accidental OCR errors appear verbatim in both `zoega-no-markup.json` and the GLP/Northvegr DSL edition:

- `vatn`: `vatris` (printed `vatns`, confirmed on GLP 1910 scan p. 473)
- `vatn`: `fears` (printed `tears`, confirmed on GLP 1910 scan p. 473)
- `vætr`: `fears` (shared verbatim in both editions)

## Conclusion and Credit

`old-icelandic-zoega` 1.2.5 agrees closely with the typed text of Northvegr and the Germanic Lexicon Project (`29,902/29,951` = `99.84%` exact match, sharing identical OCR typos). Geir T. Zoëga's 1910 book is in the public domain. No licence is stated for that digital text on `oi_zoega_about.html`, and `northvegr.org` returned HTTP 403 during verification, so its own terms could not be read.

**Maintainer's decision (2026-12-25):** publish the Old Norse dictionary with the Zoëga text and credit everyone listed below. The `--zoega` release gate in `wurda-lexicon-builder` is removed accordingly.

Credit is included in `ATTRIBUTION.md`, `sources/works.yaml`, the built `non` pack metadata, and the web app Licences page for:

1. Geir T. Zoëga, *A Concise Dictionary of Old Icelandic* (Oxford: Clarendon Press, 1910, public domain)
2. Sean Crist and the Germanic Lexicon Project (`https://germanic-lexicon-project.org/texts/oi_zoega_about.html`)
3. Northvegr (`northvegr.org`)
4. Tim Stridmann (`https://norroen.info/dct/zoega/`)
5. The npm package `old-icelandic-zoega` 1.2.5 (`https://github.com/stscoundrel/old-icelandic-zoega`)

## Visual Verification of Doubtful `ö` Headwords and `þrywja`

The digital text writes `ǫ` as `ö`. Each headword below was inspected directly as an image in the GLP 1910 page scans (which distinguish slashed `ø` from dotted `ö` = `ǫ`):

| Digital headword | 1910 scan page | Printed glyph | Resolved headword |
| --- | ---: | --- | --- |
| `frörinn` | p. 151 (s.v. `frjósa`) | slashed `ø` | `frørinn` |
| `görsemi` | p. 178 | slashed `ø` | `gørsemi` |
| `kör` | p. 257 (`gen. karar`, f. bed) | dotted `ö` (`ǫ`) | `kǫr` |
| `röri` | p. 342 (s.v. `róa`) | slashed `ø` | `røri` |
| `þröngð` | p. 519 (`f. = þröng`) | slashed `ø` | `þrøngð` |
| `öx` (`from ax`, ear of corn) | p. 531 (distinct from `øx`, axe) | dotted `ö` (`ǫ`) | `ǫx` |
| `þrywja` | p. 518 (`(þrumda), v.`) | `þrymja` (OCR typo `w` for `m`) | `þrymja` |
