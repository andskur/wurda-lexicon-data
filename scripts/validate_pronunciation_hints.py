#!/usr/bin/env python3
"""Validate every data/pronunciation-hints-<lang>.json file against schemas and ids/*.tsv."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
import sys
import unicodedata

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "schemas" / "pronunciation-hints.schema.json"
LANGUAGES = ("gem-pro", "non", "got", "ang", "ofs")
ANG_DOT_TRANS = str.maketrans({"ċ": "c", "ġ": "g"})


def nfc_lower(s: str) -> str:
    return unicodedata.normalize("NFC", s).lower()


def load_active_map(lang: str) -> dict[str, dict[str, str]]:
    out: dict[str, dict[str, str]] = {}
    with (ROOT / "ids" / f"{lang}.tsv").open(encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            if row["state"] == "active":
                out[row["id"]] = row
    return out


def validate_file(lang: str, path: Path, validator: Draft202012Validator, check_fresh: bool) -> list[str]:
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

    active = load_active_map(lang)
    seen_ids: set[str] = set()
    prev_id: str | None = None
    with_split = 0
    with_dotted = 0
    undotted = 0
    with_twin = 0
    uncertain = 0

    for idx, entry in enumerate(doc["entries"]):
        eid = entry["id"]
        if eid not in active:
            errors.append(f"entries[{idx}]: unknown or inactive id {eid!r}")
            continue
        if prev_id is not None and eid <= prev_id:
            errors.append(f"entries[{idx}]: ids must be strictly sorted and unique ({prev_id!r}, {eid!r})")
        prev_id = eid
        seen_ids.add(eid)

        row = active[eid]
        if entry["lemma"] != row["lemma"]:
            errors.append(f"entries[{idx}]: lemma {entry['lemma']!r} != TSV {row['lemma']!r}")
        if entry["pos"] != row["pos"].strip().lower():
            errors.append(f"entries[{idx}]: pos {entry['pos']!r} != TSV {row['pos']!r}")

        clean = nfc_lower(entry["lemma"].lstrip("*"))
        if "split" in entry:
            with_split += 1
            rejoined = entry["split"].replace("+", "")
            if rejoined != clean:
                errors.append(f"entries[{idx}]: split {entry['split']!r} does not spell {clean!r}")

        if "dotted" in entry:
            with_dotted += 1
            if "dot_source" not in entry:
                errors.append(f"entries[{idx}]: missing dot_source alongside dotted")
            stripped_dotted = nfc_lower(entry["dotted"]).replace("+", "").translate(ANG_DOT_TRANS)
            stripped_clean = clean.translate(ANG_DOT_TRANS)
            if stripped_dotted != stripped_clean:
                # Allow documented explicit macron corrections in ANG_EXPLICIT_SPLITS
                plain_d = stripped_dotted.translate(str.maketrans("āēīōūǣ", "aeiouæ"))
                plain_c = stripped_clean.translate(str.maketrans("āēīōūǣ", "aeiouæ"))
                if plain_d != plain_c:
                    errors.append(f"entries[{idx}]: dotted {entry['dotted']!r} does not match {clean!r}")

        if entry.get("undotted"):
            undotted += 1
        if "twin_macroned" in entry:
            with_twin += 1
        if entry.get("uncertain"):
            uncertain += 1
        elif "uncertain_reason" in entry:
            errors.append(f"entries[{idx}]: uncertain_reason present without uncertain: true")

    missing = sorted(set(active.keys()) - seen_ids)
    if missing:
        errors.append(f"missing {len(missing)} active ids from file (first: {missing[:5]})")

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

    if check_fresh and not errors:
        sys.path.insert(0, str(ROOT / "scripts"))
        from export_pronunciation_hints import export_language  # noqa: E402

        fresh = export_language(lang)
        expected_bytes = (json.dumps(fresh, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
        actual_bytes = path.read_bytes()
        if actual_bytes != expected_bytes:
            errors.append(
                f"{path.relative_to(ROOT)} differs byte-for-byte from a fresh run of export_pronunciation_hints.py"
            )

    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check-fresh", action="store_true", help="Assert committed files equal fresh exporter output.")
    args = parser.parse_args()

    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    failed = False

    for lang in LANGUAGES:
        path = ROOT / "data" / f"pronunciation-hints-{lang}.json"
        errs = validate_file(lang, path, validator, args.check_fresh)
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
