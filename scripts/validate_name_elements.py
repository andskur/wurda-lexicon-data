#!/usr/bin/env python3
"""Validate data/gem-pro/name-elements.yaml against its schema and ids map."""

from __future__ import annotations

import json
from pathlib import Path
import sys
import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "schemas" / "name-elements.schema.json"
DATA_PATH = ROOT / "data" / "gem-pro" / "name-elements.yaml"
IDS_PATH = ROOT / "ids" / "gem-pro.tsv"


def load_active_ids(ids_path: Path) -> set[str]:
    active: set[str] = set()
    with ids_path.open("r", encoding="utf-8") as fh:
        fh.readline()
        for line in fh:
            parts = line.rstrip("\n").split("\t")
            if len(parts) >= 6 and parts[5] == "active":
                active.add(parts[0])
    return active


def main() -> int:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    data = yaml.safe_load(DATA_PATH.read_text(encoding="utf-8"))

    errors: list[str] = []
    for err in sorted(validator.iter_errors(data), key=lambda e: list(e.path)):
        loc = ".".join(str(p) for p in err.path) or "<root>"
        errors.append(f"schema: {loc}: {err.message}")

    if errors:
        for line in errors:
            print(f"ERROR: {line}", file=sys.stderr)
        return 1

    active_ids = load_active_ids(IDS_PATH)

    def check_id(eid: str, where: str) -> None:
        if eid not in active_ids:
            errors.append(f"missing_id: {where}: {eid} not active in {IDS_PATH.name}")

    for alias in data["lemma_aliases"]:
        check_id(alias["target_entry_id"], f"lemma_aliases[{alias['alias']}]")

    first_ids: set[str] = set()
    for fe in data["first_elements"]:
        eid = fe["entry_id"]
        check_id(eid, f"first_elements[{eid}]")
        if eid in first_ids:
            errors.append(f"duplicate: first_elements[{eid}]")
        first_ids.add(eid)
        for form in fe["forms"]:
            for ev in form["evidence"]:
                if "entry_id" in ev:
                    check_id(ev["entry_id"], f"first_elements[{eid}].forms[{form['form']}]")

    second_ids: set[str] = set()
    for se in data["second_elements"]:
        eid = se["entry_id"]
        check_id(eid, f"second_elements[{eid}]")
        if eid in second_ids:
            errors.append(f"duplicate: second_elements[{eid}]")
        second_ids.add(eid)
        for ev in se["evidence"]:
            if "entry_id" in ev:
                check_id(ev["entry_id"], f"second_elements[{eid}]")
        fe = se.get("female_ending")
        if fe is not None:
            for ev in fe["evidence"]:
                if "entry_id" in ev:
                    check_id(ev["entry_id"], f"second_elements[{eid}].female_ending")

    for att in data["attested_names"]:
        where = f"attested_names[{att['inscription_id']}:{att['token_index']}]"
        check_id(att["first_entry_id"], f"{where}.first_entry_id")
        check_id(att["second_entry_id"], f"{where}.second_entry_id")
        if att["first_entry_id"] not in first_ids:
            errors.append(f"unlisted_first: {where}: {att['first_entry_id']}")
        if att["second_entry_id"] not in second_ids:
            errors.append(f"unlisted_second: {where}: {att['second_entry_id']}")
        if att["wiktionary_entry_id"] is not None:
            check_id(att["wiktionary_entry_id"], f"{where}.wiktionary_entry_id")

    # Guard against accidentally copying Rundata readings or markup quotes.
    raw_text = DATA_PATH.read_text(encoding="utf-8")
    for forbidden in ("fornspr", "RUNTEXT", "Samnordisk", "srd2014", "agilamundon", "agilamudon"):
        if forbidden in raw_text:
            errors.append(f"licence_check: forbidden Rundata text marker '{forbidden}' found in {DATA_PATH.name}")

    if errors:
        for line in errors:
            print(f"ERROR: {line}", file=sys.stderr)
        return 1

    print(
        "OK: validated name-elements.yaml "
        f"(first={len(data['first_elements'])}, "
        f"second={len(data['second_elements'])}, "
        f"attested={len(data['attested_names'])}, "
        f"aliases={len(data['lemma_aliases'])}, "
        f"first_rules={len(data['first_part_rules'])}, "
        f"female_rules={len(data['female_rules'])})."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
