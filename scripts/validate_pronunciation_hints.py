#!/usr/bin/env python3
"""Validate every data/pronunciation-hints-<lang>.json file against schemas/pronunciation-hints.schema.json."""

from __future__ import annotations

import csv
import json
from pathlib import Path
import sys

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "schemas" / "pronunciation-hints.schema.json"
LANGUAGES = ("gem-pro", "non", "got", "ang", "ofs")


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
        errors.append(f"language field {doc['language']!r} != {lang!r}")

    valid_ids = load_active_ids(lang)
    prev_id: str | None = None
    with_split = 0
    with_dotted = 0
    undotted = 0
    with_twin = 0
    uncertain = 0

    for idx, entry in enumerate(doc["entries"]):
        eid = entry["id"]
        if eid not in valid_ids:
            errors.append(f"entries[{idx}]: unknown or inactive id {eid!r}")
        if prev_id is not None and eid <= prev_id:
            errors.append(f"entries[{idx}]: ids must be strictly sorted and unique ({prev_id!r}, {eid!r})")
        prev_id = eid
        if "split" in entry:
            with_split += 1
        if "dotted" in entry:
            with_dotted += 1
        if entry.get("undotted"):
            undotted += 1
        if "twin_macroned" in entry:
            with_twin += 1
        if entry.get("uncertain"):
            uncertain += 1

    st = doc["stats"]
    if st["total_active"] != len(doc["entries"]):
        errors.append(f"stats.total_active {st['total_active']} != {len(doc['entries'])}")
    if st["with_split"] != with_split:
        errors.append(f"stats.with_split {st['with_split']} != {with_split}")
    if st["with_dotted"] != with_dotted:
        errors.append(f"stats.with_dotted {st['with_dotted']} != {with_dotted}")
    if st["undotted_unresolved"] != undotted:
        errors.append(f"stats.undotted_unresolved {st['undotted_unresolved']} != {undotted}")
    if st["with_twin_macroned"] != with_twin:
        errors.append(f"stats.with_twin_macroned {st['with_twin_macroned']} != {with_twin}")
    if st["uncertain"] != uncertain:
        errors.append(f"stats.uncertain {st['uncertain']} != {uncertain}")

    return errors


def main() -> int:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    failed = False

    for lang in LANGUAGES:
        path = ROOT / "data" / f"pronunciation-hints-{lang}.json"
        errs = validate_file(lang, path, validator)
        if errs:
            failed = True
            print(f"FAIL {path.relative_to(ROOT)} ({len(errs)} errors):", file=sys.stderr)
            for err in errs[:20]:
                print(f"  - {err}", file=sys.stderr)
        else:
            st = json.loads(path.read_text(encoding="utf-8"))["stats"]
            print(f"OK   {path.relative_to(ROOT)} ({st})")

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
