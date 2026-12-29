#!/usr/bin/env python3
"""Export Wiktionary IPA pronunciations to data/pronunciation-<lang>.json.

Reads each language's pinned extract config from config/*.toml, verifies the
extract SHA-256 checksum, joins records against ids/<lang>.tsv, and writes a
deterministic JSON file sorted by entry id.
"""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tomllib

ROOT = Path(__file__).resolve().parent.parent
CONFIG_MAP = {
    "gem-pro": "config/build.toml",
    "non": "config/non.toml",
    "got": "config/got.toml",
    "ang": "config/ang.toml",
    "ofs": "config/ofs.toml",
}
NON_WIKTIONARY_PREFIXES = (
    "zoega:",
    "clark-hall:",
    "richthofen-1840:",
    "ofs:",
    "family-trees:",
)
POS_ALIASES = {
    "prop": "name",
    "proper noun": "name",
    "proper_noun": "name",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while True:
            chunk = f.read(1024 * 1024)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def iter_jsonl(path: Path):
    if path.suffix == ".zst":
        proc = subprocess.Popen(
            ["zstd", "-dc", str(path)],
            stdout=subprocess.PIPE,
            text=True,
            encoding="utf-8",
        )
        assert proc.stdout is not None
        try:
            for line in proc.stdout:
                line = line.strip()
                if line:
                    yield json.loads(line)
        finally:
            rc = proc.wait()
            if rc != 0:
                raise RuntimeError(f"zstd failed on {path} with exit code {rc}")
    elif path.suffix == ".gz":
        with gzip.open(path, "rt", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    yield json.loads(line)
    else:
        with path.open("r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    yield json.loads(line)


def normalise_pos(raw: str) -> str:
    return POS_ALIASES.get(raw, raw)


def clean_sounds(raw_sounds: list[dict] | None) -> list[dict]:
    out: list[dict] = []
    seen: set[tuple[str, tuple[str, ...], str]] = set()
    for s in raw_sounds or []:
        if not isinstance(s, dict):
            continue
        ipa = (s.get("ipa") or "").strip()
        if not ipa:
            continue
        tags = [t.strip() for t in (s.get("tags") or []) if isinstance(t, str) and t.strip()]
        note = (s.get("note") or "").strip()
        key = (ipa, tuple(tags), note)
        if key in seen:
            continue
        seen.add(key)
        item: dict = {"ipa": ipa}
        if tags:
            item["tags"] = tags
        if note:
            item["note"] = note
        out.append(item)
    return out


def variant_rank(lang: str, idx: int, item: dict) -> tuple[int, int, int]:
    ipa = item["ipa"]
    tags_lower = " ".join(item.get("tags") or []).lower()
    note_lower = (item.get("note") or "").lower()

    # Prefer phonemic /.../ over phonetic [...].
    phonemic_pen = 0 if (ipa.startswith("/") and ipa.endswith("/")) else 1

    # Prefer target-period standard entries over late/dialectal tags.
    period_pen = 0
    if lang == "non":
        if "12th century" in note_lower:
            period_pen = 0
        elif not tags_lower and not note_lower:
            period_pen = 1
        elif "13th" in note_lower or "14th" in note_lower or "later" in note_lower:
            period_pen = 3
        else:
            period_pen = 2
    elif lang == "ofs":
        if "late-old-frisian" in tags_lower:
            period_pen = 2
        else:
            period_pen = 0
    elif lang == "ang":
        if any(d in tags_lower or d in note_lower for d in ("anglian", "kentish", "mercian", "northumbrian", "late")):
            period_pen = 2
        else:
            period_pen = 0
    else:
        if tags_lower:
            period_pen = 1

    return (phonemic_pen, period_pen, idx)


def select_primary(lang: str, variants: list[dict]) -> str:
    best_idx = min(range(len(variants)), key=lambda i: variant_rank(lang, i, variants[i]))
    return variants[best_idx]["ipa"]


def export_language(lang: str, extract_path: Path, out_path: Path) -> tuple[int, int, int]:
    cfg = tomllib.loads((ROOT / CONFIG_MAP[lang]).read_text(encoding="utf-8"))
    src_cfg = cfg["source"]
    expected_sha = src_cfg["extract_sha256"]
    actual_sha = sha256_file(extract_path)
    if actual_sha != expected_sha:
        raise ValueError(
            f"{lang}: SHA-256 mismatch for {extract_path}: "
            f"expected {expected_sha}, got {actual_sha}"
        )

    # Index Wiktionary pronunciations by (word, pos, etym), (word, pos), and (word).
    by_exact: dict[tuple[str, str, str], list[dict]] = {}
    by_word_pos: dict[tuple[str, str], list[dict]] = {}
    by_word: dict[str, list[dict]] = {}

    for rec in iter_jsonl(extract_path):
        word = (rec.get("word") or "").strip()
        if not word:
            continue
        pos = normalise_pos((rec.get("pos") or "").strip())
        etym = str(rec.get("etymology_number") or "").strip()
        sounds = clean_sounds(rec.get("sounds"))
        if not sounds:
            continue
        by_exact.setdefault((word, pos, etym), []).extend(sounds)
        if not etym:
            by_word_pos.setdefault((word, pos), []).extend(sounds)
        by_word.setdefault(word, []).extend(sounds)

    def dedup(items: list[dict]) -> list[dict]:
        out: list[dict] = []
        seen: set[tuple[str, tuple[str, ...], str]] = set()
        for it in items:
            key = (it["ipa"], tuple(it.get("tags") or []), it.get("note") or "")
            if key not in seen:
                seen.add(key)
                out.append(it)
        return out

    dump_date = src_cfg["dump_date"]
    total_active = 0
    total_wikt = 0
    entries: list[dict] = []

    with (ROOT / "ids" / f"{lang}.tsv").open(encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            if row["state"] != "active":
                continue
            total_active += 1
            page = row["page"].strip()
            if page.startswith(NON_WIKTIONARY_PREFIXES):
                continue
            total_wikt += 1
            lookup_word = page.removeprefix("Reconstruction:Proto-Germanic/")
            pos = normalise_pos(row["pos"].strip())
            etym = row["etymology_number"].strip()

            variants = by_exact.get((lookup_word, pos, etym))
            if not variants and etym:
                # Only fall back to an untagged page-level entry when exact etymology has no IPA.
                variants = by_word_pos.get((lookup_word, pos))
            if not variants:
                variants = by_exact.get((lookup_word, pos, ""))
            if not variants:
                continue

            variants = dedup(variants)
            entry = {
                "id": row["id"],
                "lemma": row["lemma"],
                "ipa": select_primary(lang, variants),
                "variants": variants,
                "source": f"enwiktionary:{dump_date}:{page}",
            }
            entries.append(entry)

    entries.sort(key=lambda e: e["id"])
    doc = {
        "format_version": 1,
        "language": lang,
        "licence": "CC BY-SA 4.0",
        "source": {
            "name": src_cfg["name"],
            "dump_date": dump_date,
            "extracted": src_cfg["extracted"],
            "extract": src_cfg["extract"],
            "extract_sha256": expected_sha,
        },
        "entries": entries,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return total_active, total_wikt, len(entries)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gem-pro", type=Path, required=True)
    parser.add_argument("--non", type=Path, required=True)
    parser.add_argument("--got", type=Path, required=True)
    parser.add_argument("--ang", type=Path, required=True)
    parser.add_argument("--ofs", type=Path, required=True)
    parser.add_argument("--out-dir", type=Path, default=ROOT / "data")
    args = parser.parse_args()

    paths = {
        "gem-pro": args.gem_pro,
        "non": args.non,
        "got": args.got,
        "ang": args.ang,
        "ofs": args.ofs,
    }
    for lang, extract in paths.items():
        out_path = args.out_dir / f"pronunciation-{lang}.json"
        total_active, total_wikt, exported = export_language(lang, extract, out_path)
        pct = (100.0 * exported / total_wikt) if total_wikt else 0.0
        size_kb = out_path.stat().st_size / 1024.0
        print(
            f"{lang}: {exported}/{total_wikt} Wiktionary entries ({pct:.1f}%) "
            f"[active ids: {total_active}] -> {out_path.name} ({size_kb:.1f} KiB)"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
