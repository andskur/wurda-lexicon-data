#!/usr/bin/env python3
"""Validate every data/*/word-list.toml and the word list it names."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import sys
import tomllib

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "schemas" / "word-list.schema.json"
# Grammar labels and remarks of the edition belong in "slot" and "note", never in "form".
EDITOR_TEXT = re.compile(
    r"[0-9:;,=?]|\b(refl|imper(at)?|pass|sup|ptc|felskr|läs|utgår|jfr|se not|från|[ABS] har|Säve)\b"
)


def check(config_path: Path, validator: Draft202012Validator) -> list[str]:
    config = tomllib.loads(config_path.read_text(encoding="utf-8"))
    errors = [f"schema: {err.message}" for err in validator.iter_errors(config)]
    if errors:
        return errors
    raw = (config_path.parent / config["words"]).read_bytes()
    if hashlib.sha256(raw).hexdigest() != config["words_sha256"]:
        errors.append("checksum of the word list differs from words_sha256")
    texts = {text["code"] for text in config["texts"]}
    seen: set[str] = set()
    for number, line in enumerate(raw.decode("utf-8").splitlines(), start=1):
        word = json.loads(line)
        if word["id"] in seen:
            errors.append(f"line {number}: {word['id']} occurs twice")
        seen.add(word["id"])
        if not all(sense["en"].strip() for sense in word["senses"]) or not word["senses"]:
            errors.append(f"line {number}: {word['id']} has no English meaning")
        for form in word.get("forms", []):
            if form["text"] not in texts:
                errors.append(f"line {number}: unknown text {form['text']}")
            if EDITOR_TEXT.search(form["form"]):
                errors.append(f"line {number}: {form['form']!r} has a remark of the edition in it")
            if not form.get("at") and not form.get("count"):
                errors.append(f"line {number}: {form['form']} has no place")
        related = word.get("related")
        if related and not related["why"].strip():
            errors.append(f"line {number}: the related word has no reason")
    if not errors:
        print(f"OK: {config_path.relative_to(ROOT)}: {len(seen)} words")
    return errors


def main() -> int:
    validator = Draft202012Validator(json.loads(SCHEMA_PATH.read_text(encoding="utf-8")))
    failed = False
    for config_path in sorted((ROOT / "data").glob("*/word-list.toml")):
        for error in check(config_path, validator):
            failed = True
            print(f"ERROR: {config_path.relative_to(ROOT)}: {error}", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
