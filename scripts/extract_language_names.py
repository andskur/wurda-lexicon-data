#!/usr/bin/env python3
"""Generate data/language-names.tsv from a pinned Wiktextract JSONL extract.

Uses only the Python 3 standard library (plus the `zstd` CLI for `.jsonl.zst`).
Every language name comes directly from the pinned extract: descendant items,
root entries, and etymology template expansions. Sentinel codes (`unknown`,
`und`) are excluded so unknown codes fall back to the code alone.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tomllib
from typing import Iterable

SENTINEL_CODES = frozenset({"unknown", "und"})
FORBIDDEN_NAME_CHARS = frozenset(":;→?*\t\n,[]")
SOURCE_TEMPLATES_ARG2 = frozenset({"inh", "der", "bor", "lbor", "slbor", "ubor"})
SOURCE_TEMPLATES_ARG1 = frozenset({"cog", "ncog", "noncog"})


def is_clean_name(name: str) -> bool:
    """Return True if `name` looks like a clean English language name."""
    if not name or name.lower() == "unknown":
        return False
    if not name[0].isalpha():
        return False
    return not any(ch in FORBIDDEN_NAME_CHARS for ch in name)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def iter_extract_lines(extract_path: Path) -> Iterable[str]:
    if extract_path.suffix == ".zst":
        proc = subprocess.Popen(
            ["zstd", "-dc", str(extract_path)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
        )
        assert proc.stdout is not None
        assert proc.stderr is not None
        try:
            yield from proc.stdout
        finally:
            proc.stdout.close()
            stderr_text = proc.stderr.read()
            proc.stderr.close()
            rc = proc.wait()
        if rc != 0:
            raise RuntimeError(
                f"zstd -dc failed with exit {rc} for {extract_path}: {stderr_text.strip()}"
            )
    else:
        with extract_path.open("r", encoding="utf-8") as fh:
            yield from fh


def walk_descendants(
    items: list[dict],
    target_codes: set[str],
    name_counts: dict[str, Counter[str]],
) -> None:
    for item in items:
        code = item.get("lang_code")
        name = item.get("lang")
        if isinstance(code, str) and code and code not in SENTINEL_CODES:
            target_codes.add(code)
            if isinstance(name, str):
                cleaned = name.strip()
                if is_clean_name(cleaned):
                    name_counts[code][cleaned] += 1
        children = item.get("descendants")
        if isinstance(children, list):
            walk_descendants(children, target_codes, name_counts)


def record_template_names(
    templates: list[dict],
    name_counts: dict[str, Counter[str]],
) -> None:
    for tmpl in templates:
        tname = tmpl.get("name")
        args = tmpl.get("args")
        expansion = tmpl.get("expansion")
        if not isinstance(tname, str) or not isinstance(args, dict):
            continue
        if not isinstance(expansion, str) or not expansion:
            continue
        if tname in SOURCE_TEMPLATES_ARG2:
            code = args.get("2")
            term = args.get("3", "")
        elif tname in SOURCE_TEMPLATES_ARG1:
            code = args.get("1")
            term = args.get("2", "")
        else:
            continue
        if not isinstance(code, str) or not code or code in SENTINEL_CODES:
            continue
        if not isinstance(term, str):
            continue
        if term and f" {term}" in expansion:
            lang = expansion.split(f" {term}", 1)[0].strip()
        elif not term:
            lang = expansion.strip()
        else:
            continue
        if is_clean_name(lang):
            name_counts[code][lang] += 1


def extract_language_names(
    lines: Iterable[str],
    source_name: str,
    dump_date: str,
) -> str:
    target_codes: set[str] = set()
    name_counts: dict[str, Counter[str]] = defaultdict(Counter)

    for raw_line in lines:
        line = raw_line.strip()
        if not line:
            continue
        rec = json.loads(line)
        root_code = rec.get("lang_code")
        root_name = rec.get("lang")
        if isinstance(root_code, str) and root_code and root_code not in SENTINEL_CODES:
            target_codes.add(root_code)
            if isinstance(root_name, str):
                cleaned = root_name.strip()
                if is_clean_name(cleaned):
                    name_counts[root_code][cleaned] += 1
        descendants = rec.get("descendants")
        if isinstance(descendants, list):
            walk_descendants(descendants, target_codes, name_counts)
        templates = rec.get("etymology_templates")
        if isinstance(templates, list):
            record_template_names(templates, name_counts)

    missing = sorted(c for c in target_codes if not name_counts.get(c))
    if missing:
        raise RuntimeError(
            f"missing clean language name(s) in extract for code(s): {', '.join(missing)}"
        )

    out_lines = [
        f"# Source: {source_name}, dump {dump_date}, CC BY-SA 4.0",
        "code\tname",
    ]
    for code in sorted(target_codes):
        best_name = sorted(
            name_counts[code].items(),
            key=lambda kv: (-kv[1], kv[0]),
        )[0][0]
        out_lines.append(f"{code}\t{best_name}")
    return "\n".join(out_lines) + "\n"


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Extract code-to-English-name TSV from a pinned Wiktextract extract."
    )
    parser.add_argument(
        "--extract",
        type=Path,
        required=True,
        help="Path to the pinned .jsonl or .jsonl.zst extract file.",
    )
    parser.add_argument(
        "--config",
        type=Path,
        default=Path("config/build.toml"),
        help="Path to build.toml with [source] metadata and extract_sha256.",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=Path("data/language-names.tsv"),
        help="Output TSV path.",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Fail with non-zero exit status if --out differs from generated bytes.",
    )
    parser.add_argument(
        "--skip-sha-check",
        action="store_true",
        help="Skip verifying extract_sha256 from config/build.toml.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if not args.extract.is_file():
        print(f"error: extract file not found: {args.extract}", file=sys.stderr)
        return 1
    if not args.config.is_file():
        print(f"error: config file not found: {args.config}", file=sys.stderr)
        return 1

    with args.config.open("rb") as fh:
        config = tomllib.load(fh)
    source = config["source"]
    source_name = str(source["name"])
    dump_date = str(source["dump_date"])
    expected_sha = str(source["extract_sha256"])

    if args.extract.suffix == ".zst" and not args.skip_sha_check:
        actual_sha = sha256_file(args.extract)
        if actual_sha != expected_sha:
            print(
                f"error: extract SHA-256 mismatch: expected {expected_sha}, got {actual_sha}",
                file=sys.stderr,
            )
            return 1

    rendered = extract_language_names(
        iter_extract_lines(args.extract),
        source_name=source_name,
        dump_date=dump_date,
    )
    rendered_bytes = rendered.encode("utf-8")

    if args.check:
        if not args.out.is_file():
            print(f"error: output file missing: {args.out}", file=sys.stderr)
            return 1
        existing_bytes = args.out.read_bytes()
        if existing_bytes != rendered_bytes:
            print(
                f"error: {args.out} is out of date; regenerate with scripts/extract_language_names.py",
                file=sys.stderr,
            )
            return 1
        print(f"OK: {args.out} matches generated output ({rendered.count(chr(10)) - 2} codes).")
        return 0

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_bytes(rendered_bytes)
    print(f"Wrote {args.out} ({rendered.count(chr(10)) - 2} codes).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
