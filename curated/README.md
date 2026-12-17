# Curated Layer

Per-entry YAML override and curation files live under `curated/<lang>/<slug>-<n>.yaml`
matching each permanent ID `<lang>/<slug>-<n>` in `ids/<lang>.tsv`.

- Every fact-adding or fact-replacing change must cite a `source` (referencing a key in
  `../sources/works.yaml`, a corpus inscription, or a Wiktionary page).
- Release builds require `review.status` to be `reviewed` or `verified` with a reviewer
  key registered in `../reviewers.yaml` and a valid `YYYY-MM-DD` date.
- Per-lemma inflection overrides queued from morphology testing (`SF-370`/`SF-371`)
  will be added once `SF-381` integrates morphology verification and Andrew signs off.
