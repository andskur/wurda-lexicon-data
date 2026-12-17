# Curated Layer

Per-entry YAML override and curation files live under `curated/<lang>/<slug>-<n>.yaml`
matching each permanent ID `<lang>/<slug>-<n>` in `ids/<lang>.tsv`.

- Each file holds `id` plus a `changes` list, one file per entry; a new entry starts
  with `entry.add`.
- Every fact-adding or fact-replacing change must cite a `source` referencing a key in
  `../sources/works.yaml` with a required `locator`, or an attested corpus inscription key
  (`{ inscription: <id> }`), never free text.
- A non-empty `reason` is required for `gloss.remove`, `etymology.remove`, `entry.move`,
  and `entry.retire`.
- Curated text must be written in Wurda's own words citing handbooks as sources, never
  copied from handbooks.
- Preview builds apply changes marked `imported` and report them as unreviewed; release
  builds require `reviewed` or `verified` with a reviewer key in `../reviewers.yaml` and
  a valid `YYYY-MM-DD` date.
- Stale changes whose upstream target no longer matches are not applied and are recorded
  in the build report.
- Pull requests are the review mechanism. In `SF-436`, initial Proto-Germanic inflection overrides queued from `SF-370`..`SF-373` (`193` per-entry YAML files in `curated/gem-pro/<slug>-<n>.yaml`) were populated with `review: { status: imported }` pending human/expert verification before `SF-384`.
