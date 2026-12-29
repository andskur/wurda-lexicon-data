#!/usr/bin/env python3
"""Validate every data/pronunciation-<lang>.json file against schemas/pronunciation.schema.json."""

from __future__ import annotations

import csv
import json
from pathlib import Path
import sys
import tomllib

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "schemas" / "pronunciation.schema.json"
CONFIG_MAP = {
    "gem-pro": "config/build.toml",
    "non": "config/non.toml",
    "got": "config/got.toml",
    "ang": "config/ang.toml",
    "ofs": "config/ofs.toml",
}


def load_active_ids(lang: str) -> set[str]:
    out: set[str] = set()
    with (ROOT / "ids" / f"{lang}.tsv").open(encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            if row["state"] == "active":
                out.add(row["id"])
    return out


def validate_file(lang: str, path: Path, validator: Draft202012Validator) -> list[str]:
    errors: list[str] = []
    if not path.is_file():
        return [f"missing {path.relative_to(ROOT)}"]

    doc = json.loads(path.read_text(encoding="utf-8"))
    for err in validator.iter_errors(doc):
        errors.append(f"schema: {err.json_path}: {err.message}")
    if errors:
        return errors

    if doc["language"] != lang:
        errors.append(f"language field {doc['language']!r} does not match filename ({lang!r})")

    cfg = tomllib.loads((ROOT / CONFIG_MAP[lang]).read_text(encoding="utf-8"))
    expected_sha = cfg["source"]["extract_sha256"]
    if doc["source"]["extract_sha256"] != expected_sha:
        errors.append(
            f"source.extract_sha256 {doc['source']['extract_sha256']} != pinned {expected_sha}"
        )

    valid_ids = load_active_ids(lang)
    prev_id: str | None = None
    for idx, entry in enumerate(doc["entries"]):
        eid = entry["id"]
        if eid not in valid_ids:
            errors.append(f"entries[{idx}]: unknown or inactive id {eid!r}")
        if prev_id is not None and eid <= prev_id:
            errors.append(f"entries[{idx}]: ids must be strictly sorted and unique ({prev_id!r}, {eid!r})")
        prev_id = eid
        if not any(v["ipa"] == entry["ipa"] for v in entry["variants"]):
            errors.append(f"entries[{idx}]: primary ipa {entry['ipa']!r} missing from variants")

    return errors


def main() -> int:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    failed = False

    for lang in CONFIG_MAP:
        path = ROOT / "data" / f"pronunciation-{lang}.json"
        errs = validate_file(lang, path, validator)
        if errs:
            failed = True
            print(f"FAIL {path.relative_to(ROOT)} ({len(errs)} errors):", file=sys.stderr)
            for err in errs[:20]:
                print(f"  - {err}", file=sys.stderr)
        else:
            count = len(json.loads(path.read_text(encoding="utf-8"))["entries"])
            print(f"OK   {path.relative_to(ROOT)} ({count} entries)")

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
