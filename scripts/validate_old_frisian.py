#!/usr/bin/env python3
"""Validate the Old Frisian word lists in data/ofs (Python 3 stdlib only)."""

from __future__ import annotations

import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "ofs"
FIELDS = {
    "lemma", "pos", "number", "gender", "spellings", "meanings",
    "locator", "page", "reconstructed", "ancestors", "join",
}
POS = {
    "noun", "name", "verb", "adj", "adv", "prep", "num", "det", "pron",
    "conj", "particle", "article", "intj", "x",
}
# The dictionary runs from book page 585 to page 1165 of the volume.
PAGES = range(585, 1166)
NO_MEANING = "Meaning not given by Richthofen"


def check_row(row: dict, scanned: bool) -> list[str]:
    errors = []
    unknown = set(row) - FIELDS
    if unknown:
        errors.append(f"unknown fields {sorted(unknown)}")
    if not row.get("lemma") or row["lemma"] != row["lemma"].strip():
        errors.append("lemma is empty or has outer spaces")
    if row.get("pos") not in POS:
        errors.append(f"unknown part of speech {row.get('pos')!r}")
    if row.get("gender", "m") not in {"m", "f", "n"}:
        errors.append(f"unknown gender {row['gender']!r}")
    if ("number" in row) == ("join" in row):
        errors.append("needs exactly one of number (new entry) and join (existing entry)")
    for meaning in row.get("meanings", []):
        text, lang = meaning.get("text"), meaning.get("lang")
        # Meanings of the dictionary are German; only notes about an entry are English.
        note = text == NO_MEANING or (text or "").startswith("see ")
        if not text or lang != ("de" if scanned and not note else "en"):
            errors.append(f"bad meaning {meaning!r}")
    if scanned:
        page = re.fullmatch(r"p\. (\d+)", row.get("locator", ""))
        if not page or int(page[1]) not in PAGES:
            errors.append(f"bad page {row.get('locator')!r}")
    elif not row.get("page") or not row.get("ancestors"):
        errors.append("a family-tree row needs its Wiktionary page and its ancestors")
    return errors


def main() -> int:
    errors = []
    without_meaning, joined = {}, set()
    for name, scanned in (("richthofen", True), ("family-trees", False)):
        path = DATA / f"{name}.jsonl"
        seen = set()
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            row = json.loads(line)
            errors += [f"{path.name}:{number}: {e}" for e in check_row(row, scanned)]
            if "join" in row and row.get("meanings"):
                joined.add((row["join"][0], row["join"][1]))
            if "number" in row:
                if not row.get("meanings"):
                    word = f"richthofen-1840:{row['lemma']}" if scanned else row["page"]
                    without_meaning[(word, row["pos"])] = f"{path.name}:{number}"
                key = (row["lemma"], row["pos"], row["number"])
                if key in seen:
                    errors.append(f"{path.name}:{number}: duplicate entry {key}")
                seen.add(key)
        print(f"{path.name}: {number} rows")
    for key, place in without_meaning.items():
        if key not in joined:
            errors.append(f"{place}: no meaning here or in a row that joins it")
    for error in errors[:50]:
        print(error, file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
