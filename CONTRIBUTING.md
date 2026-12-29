# Contributing to wurda-lexicon-data

Issues are open now for bug reports, linguistic corrections with sources, and design feedback.

Outside pull requests will open after the v1 release. Once pull requests are open, all commits must include a Developer Certificate of Origin (DCO) sign-off (`git commit -s`).

## Ground rules

- Every linguistic form, ending, rule, and gloss must cite its source. Nothing unsourced is released.
- Contributions to `wurda-lexicon-data` are licensed under CC BY-SA 4.0.
- Documentation and code comments are written in plain English without em dashes.

## Pronunciation hints

After changing `ids/*.tsv`, `data/pronunciation-*.json`, or the hint exporter, regenerate and verify the hint files:

```sh
python3 scripts/export_pronunciation_hints.py
python3 scripts/validate_pronunciation_hints.py --check-fresh
python3 scripts/test_pronunciation_hints.py
```
