#!/usr/bin/env python3
"""Generate data/gem-pro/name-elements.yaml and docs/name-review-<date>.md.

Uses only the Python 3 standard library (plus the `zstd` CLI for `.jsonl.zst`).
Sources are strictly limited to the pinned English Wiktionary Wiktextract
extract and accepted runic matches from the released wurda-inscriptions corpus.
No Rundata text or readings are copied into the generated YAML file.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tomllib
import unicodedata
from typing import Any

# Explicit Wiktionary template lemma aliases where the etymology links a lemma
# that has no entry of its own in the pinned extract.
EXPLICIT_ALIASES: dict[str, tuple[str, str]] = {
    "sigiz": (
        "segaz",
        "Wiktionary name etymologies link *sigiz, which has no entry in the 2026-10-01 extract; mapped to *segaz (z-stem).",
    ),
}

PINNED_INSCRIPTIONS_COMMIT: dict[str, str] = {
    "2026.12.20-1": "e27fea79a6e8fd4e7bea59f1e61aa9958c2eb3a3",
}


def collect_gmq_pro_descendants(rec: dict[str, Any]) -> set[str]:
    """Recursively collect all Proto-Norse (gmq-pro) descendant word strings."""
    found: set[str] = set()

    def walk(nodes: list[dict[str, Any]]) -> None:
        for node in nodes:
            if node.get("lang_code") == "gmq-pro":
                word = str(node.get("word") or "").strip().lstrip("*")
                if word:
                    found.add(nfc(word))
            children = node.get("descendants")
            if isinstance(children, list):
                walk(children)

    root = rec.get("descendants")
    if isinstance(root, list):
        walk(root)
    return found


def verify_inscriptions_pin(inscriptions_dir: Path, release: str) -> None:
    """Verify the inscriptions directory matches the pinned release commit or manifest."""
    expected_commit = PINNED_INSCRIPTIONS_COMMIT.get(release)
    if not expected_commit:
        return
    repo_root = inscriptions_dir.parent if inscriptions_dir.name == "inscriptions" else inscriptions_dir
    if (repo_root / ".git").exists():
        res = subprocess.run(
            ["git", "-C", str(repo_root), "rev-parse", "HEAD"],
            check=True,
            capture_output=True,
            text=True,
        )
        actual_commit = res.stdout.strip()
        if actual_commit != expected_commit:
            raise RuntimeError(
                f"inscriptions commit mismatch for {release}: expected {expected_commit}, got {actual_commit}"
            )
    elif (repo_root / "manifest.json").is_file():
        manifest = json.loads((repo_root / "manifest.json").read_text(encoding="utf-8"))
        actual_ver = str(manifest.get("data_version") or "")
        if actual_ver != release:
            raise RuntimeError(
                f"inscriptions manifest data_version mismatch: expected {release}, got {actual_ver}"
            )


def eval_rule_note(
    sup_count: int,
    variant_count: int,
    total_count: int,
    counters: list[str],
    weak_evidence: bool,
    extra_suffix: str = "",
) -> str:
    """Build a factual rule note strictly from computed evaluation counts."""
    parts: list[str] = []
    if weak_evidence:
        parts.append("Weak evidence:")
    if variant_count > 0:
        primary_count = sup_count - variant_count
        parts.append(
            f"{sup_count} of {total_count} attested elements match "
            f"({primary_count} primary, {variant_count} via variant)."
        )
    else:
        parts.append(f"{sup_count} of {total_count} attested elements match.")
    if counters:
        parts.append(f"Counter-examples: {'; '.join(counters)}.")
    if extra_suffix:
        parts.append(extra_suffix)
    return " ".join(parts)

# Preferred entry disambiguation when multiple extract entries share a lemma.
PREFERRED_ENTRY_ID: dict[str, str] = {
    "kunja": "gem-pro/kunja-1",  # "kin, family, clan" (matches Kunimunduz t1)
}

# Second-element name-ending overrides where the compound name takes a different
# ending, class, or gender than the standalone common noun or adjective.
SECOND_ELEMENT_OVERRIDES: dict[str, dict[str, str]] = {
    "gem-pro/mundo-1": {
        "ending_form": "munduz",
        "class": "noun.u.m",
        "gender": "Masc",
    },
    "gem-pro/laibo-1": {
        "ending_form": "laibaz",
        "class": "noun.a.m",
        "gender": "Masc",
    },
    "gem-pro/walda-1": {
        "ending_form": "waldaz",
        "class": "noun.a.m",
        "gender": "Masc",
    },
    "gem-pro/riks-1": {
        "ending_form": "rīks",
        "class": "noun.root.s",
        "gender": "Masc",
    },
    "gem-pro/merijaz-1": {
        "ending_form": "mērijaz",
        "class": "noun.ja.m",
        "gender": "Masc",
    },
}

# Regular Proto-Norse to Proto-Germanic correspondence used only when verifying
# an accepted direct link to a compound Wiktionary given-name entry.
PN_TO_PGMC_FIRST: dict[str, str] = {
    "swaba": "swēba",
}

PN_TO_PGMC_SECOND: dict[str, str] = {
    "warijaz": "warjaz",
}

CLASS_MAP_NOUN: dict[tuple[str, str], str] = {
    ("a-stem", "Masc"): "noun.a.m",
    ("a-stem", "Neut"): "noun.a.n",
    ("ja-stem", "Masc"): "noun.ja.m",
    ("ja-stem", "Neut"): "noun.ja.n",
    ("ō-stem", "Fem"): "noun.o.f",
    ("jō-stem", "Fem"): "noun.jo.f",
    ("ī/jō-stem", "Fem"): "noun.i-jo.f",
    ("i-stem", "Masc"): "noun.i.m",
    ("i-stem", "Fem"): "noun.i.f",
    ("i-stem", "Neut"): "noun.i.n",
    ("u-stem", "Masc"): "noun.u.m",
    ("u-stem", "Fem"): "noun.u.f",
    ("u-stem", "Neut"): "noun.u.n",
    ("an-stem", "Masc"): "noun.an.m",
    ("an-stem", "Neut"): "noun.an.n",
    ("ōn-stem", "Fem"): "noun.on.f",
    ("īn-stem", "Fem"): "noun.in.f",
    ("z-stem", "Neut"): "noun.z.n",
}

STEM_STRIP_BY_CLASS: dict[str, str] = {
    "noun.a.m": "az",
    "noun.a.n": "ą",
    "noun.ja.m": "az",
    "noun.ja.n": "ą",
    "noun.o.f": "ō",
    "noun.jo.f": "ō",
    "noun.i-jo.f": "ī",
    "noun.i.m": "iz",
    "noun.i.f": "iz",
    "noun.i.n": "i",
    "noun.u.m": "uz",
    "noun.u.f": "uz",
    "noun.u.n": "u",
    "noun.an.m": "ô",
    "noun.an.n": "ô",
    "noun.on.f": "ǭ",
    "noun.z.n": "az",
    "adj.a": "az",
    "adj.ja": "az",
    "adj.wa": "az",
    "adj.i": "iz",
    "adj.u": "uz",
    "adj.n": "ô",
    "adj.in": "ô",
}

GENDER_MAP = {"m": "Masc", "f": "Fem", "n": "Neut"}

# Minimal YAML serializer producing clean, deterministic block YAML using stdlib only.
def _yaml_scalar(value: Any) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, str):
        # Always double-quote strings that could be ambiguous in YAML or contain non-ASCII/special chars.
        if not value or re.search(r"[:#\[\]{},&*!|>'\"%@`\n\t\\]", value) or value.strip() != value:
            return json.dumps(value, ensure_ascii=False)
        if value.lower() in ("true", "false", "null", "yes", "no", "on", "off"):
            return json.dumps(value, ensure_ascii=False)
        if re.match(r"^[0-9+-]", value):
            return json.dumps(value, ensure_ascii=False)
        return json.dumps(value, ensure_ascii=False)
    raise TypeError(f"Unsupported YAML scalar type: {type(value)}")


def dump_yaml(value: Any, indent: int = 0) -> str:
    pad = " " * indent
    if isinstance(value, dict):
        if not value:
            return "{}"
        lines: list[str] = []
        for k, v in value.items():
            if isinstance(v, (dict, list)) and v:
                lines.append(f"{pad}{k}:")
                lines.append(dump_yaml(v, indent + 2))
            else:
                lines.append(f"{pad}{k}: {dump_yaml(v, indent + 2)}")
        return "\n".join(lines)
    if isinstance(value, list):
        if not value:
            return "[]"
        lines = []
        for item in value:
            if isinstance(item, dict) and item:
                sub = dump_yaml(item, indent + 2).splitlines()
                first = sub[0].lstrip(" ")
                lines.append(f"{pad}- {first}")
                for line in sub[1:]:
                    lines.append(line)
            else:
                lines.append(f"{pad}- {_yaml_scalar(item)}")
        return "\n".join(lines)
    return _yaml_scalar(value)


def _parse_yaml_scalar(raw: str) -> Any:
    raw = raw.strip()
    if raw == "null":
        return None
    if raw == "true":
        return True
    if raw == "false":
        return False
    if raw == "[]":
        return []
    if raw == "{}":
        return {}
    if raw.startswith('"') and raw.endswith('"'):
        return json.loads(raw)
    if re.fullmatch(r"-?[0-9]+", raw):
        return int(raw)
    return raw


def _parse_yaml_block(lines: list[tuple[int, str]], idx: int, indent: int) -> tuple[Any, int]:
    """Parse block YAML produced by dump_yaml() using stdlib only."""
    if idx >= len(lines) or lines[idx][0] < indent:
        return None, idx
    if lines[idx][1].startswith("- "):
        items: list[Any] = []
        while idx < len(lines) and lines[idx][0] == indent and lines[idx][1].startswith("- "):
            rest = lines[idx][1][2:]
            idx += 1
            if ":" in rest and not rest.startswith('"'):
                key, _, val = rest.partition(":")
                obj: dict[str, Any] = {}
                val = val.strip()
                if val:
                    obj[key.strip()] = _parse_yaml_scalar(val)
                elif idx < len(lines) and lines[idx][0] > indent:
                    child, idx = _parse_yaml_block(lines, idx, lines[idx][0])
                    obj[key.strip()] = child
                else:
                    obj[key.strip()] = None
                if idx < len(lines) and lines[idx][0] == indent + 2:
                    more, idx = _parse_yaml_block(lines, idx, indent + 2)
                    if isinstance(more, dict):
                        obj.update(more)
                items.append(obj)
            else:
                items.append(_parse_yaml_scalar(rest))
        return items, idx

    obj = {}
    while idx < len(lines) and lines[idx][0] == indent and not lines[idx][1].startswith("- "):
        line = lines[idx][1]
        key, sep, val = line.partition(":")
        if not sep:
            raise ValueError(f"Expected ':' in YAML mapping line: {line!r}")
        idx += 1
        val = val.strip()
        if val:
            obj[key.strip()] = _parse_yaml_scalar(val)
        elif idx < len(lines) and lines[idx][0] > indent:
            child, idx = _parse_yaml_block(lines, idx, lines[idx][0])
            obj[key.strip()] = child
        else:
            obj[key.strip()] = None
    return obj, idx


def load_generated_yaml(path: Path) -> dict[str, Any]:
    """Load a name-elements.yaml file emitted by dump_yaml() using stdlib only."""
    lines: list[tuple[int, str]] = []
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        indent = len(raw_line) - len(raw_line.lstrip(" "))
        lines.append((indent, stripped))
    if not lines:
        return {}
    parsed, _ = _parse_yaml_block(lines, 0, lines[0][0])
    if not isinstance(parsed, dict):
        raise ValueError(f"Expected YAML mapping at root of {path}")
    return parsed


def _strip_reviews(item: dict[str, Any]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for k, v in item.items():
        if k == "review":
            continue
        if k == "female_ending" and isinstance(v, dict):
            out[k] = _strip_reviews(v)
        else:
            out[k] = v
    return out


def _copy_if_reviewed(old_item: dict[str, Any], new_item: dict[str, Any]) -> int:
    old_rev = old_item.get("review")
    if (
        isinstance(old_rev, dict)
        and old_rev.get("status") in ("reviewed", "verified")
        and _strip_reviews(old_item) == _strip_reviews(new_item)
    ):
        new_item["review"] = dict(old_rev)
        return 1
    return 0


def carry_forward_reviews(data: dict[str, Any], existing: dict[str, Any]) -> int:
    """Preserve reviewed/verified blocks from existing YAML when underlying facts are unchanged."""
    carried = 0
    sections = [
        ("lemma_aliases", lambda x: x.get("alias")),
        ("first_elements", lambda x: x.get("entry_id")),
        ("second_elements", lambda x: x.get("entry_id")),
        ("attested_names", lambda x: (x.get("inscription_id"), x.get("token_index"))),
        ("first_part_rules", lambda x: x.get("id")),
        ("female_rules", lambda x: x.get("id")),
    ]
    for section, key_fn in sections:
        old_list = existing.get(section)
        new_list = data.get(section)
        if not isinstance(old_list, list) or not isinstance(new_list, list):
            continue
        old_by_key = {key_fn(item): item for item in old_list if isinstance(item, dict)}
        for new_item in new_list:
            old_item = old_by_key.get(key_fn(new_item))
            if not old_item:
                continue
            carried += _copy_if_reviewed(old_item, new_item)
            if section == "second_elements":
                old_fe = old_item.get("female_ending")
                new_fe = new_item.get("female_ending")
                if isinstance(old_fe, dict) and isinstance(new_fe, dict):
                    carried += _copy_if_reviewed(old_fe, new_fe)
    return carried


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def iter_extract_lines(extract_path: Path):
    if extract_path.suffix == ".zst":
        proc = subprocess.Popen(
            ["zstd", "-dc", str(extract_path)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
        )
        assert proc.stdout is not None and proc.stderr is not None
        try:
            yield from proc.stdout
        finally:
            proc.stdout.close()
            err = proc.stderr.read()
            proc.stderr.close()
            rc = proc.wait()
        if rc != 0:
            raise RuntimeError(f"zstd -dc failed ({rc}): {err.strip()}")
    else:
        with extract_path.open("r", encoding="utf-8") as fh:
            yield from fh


def nfc(s: str) -> str:
    return unicodedata.normalize("NFC", s)


def strip_inline_tags(s: str) -> str:
    return re.sub(r"<[^>]+>", "", s).strip()


def load_ids(ids_path: Path) -> tuple[dict[str, dict[str, str]], dict[tuple[str, str, str], str], dict[str, list[str]]]:
    by_id: dict[str, dict[str, str]] = {}
    by_key: dict[tuple[str, str, str], str] = {}
    by_lemma_lower: dict[str, list[str]] = defaultdict(list)
    with ids_path.open("r", encoding="utf-8") as fh:
        fh.readline()
        for line in fh:
            line = line.rstrip("\n")
            if not line:
                continue
            eid, lemma, pos, page, etym_num, state, date = line.split("\t")[:7]
            if state != "active":
                continue
            row = {
                "id": eid,
                "lemma": nfc(lemma),
                "pos": pos,
                "page": nfc(page),
                "etymology_number": etym_num,
            }
            by_id[eid] = row
            by_key[(nfc(page), pos, etym_num)] = eid
            by_lemma_lower[nfc(lemma).lstrip("*").lower()].append(eid)
    return by_id, by_key, by_lemma_lower


def infer_class_from_record(rec: dict[str, Any]) -> tuple[str | None, str | None]:
    raw_class = None
    for f in rec.get("forms", []):
        if "class" in f.get("tags", []):
            raw_class = f.get("form", "")
            break
    gender = None
    for ht in rec.get("head_templates", []):
        if ht.get("name") in ("gem-noun", "gem-proper noun"):
            g = ht.get("args", {}).get("1", "")
            gender = GENDER_MAP.get(g)
            break
    pos = rec.get("pos")
    if pos == "adj":
        if raw_class == "a-stem":
            return "adj.a", gender
        if raw_class == "ja-stem":
            return "adj.ja", gender
        if raw_class == "i-stem":
            return "adj.i", gender
        if raw_class == "u-stem":
            return "adj.u", gender
        return None, gender
    if pos in ("noun", "name"):
        if raw_class and gender:
            cls = CLASS_MAP_NOUN.get((raw_class, gender))
            if cls:
                return cls, gender
        w = nfc(rec.get("word", "").lstrip("*"))
        if w.endswith("rīks") or w == "rīks":
            return "noun.root.s", gender or "Masc"
    if pos == "det" and raw_class == "a-stem":
        return "adj.a", gender
    return None, gender


def derive_stem(lemma: str, cls_id: str) -> str | None:
    strip = STEM_STRIP_BY_CLASS.get(cls_id)
    if strip and lemma.endswith(strip) and len(lemma) > len(strip):
        return lemma[: -len(strip)]
    return None


def match_first_element_id(
    raw_e1: str,
    gloss_t1: str,
    by_id: dict[str, dict[str, str]],
    by_lemma_lower: dict[str, list[str]],
) -> tuple[str | None, str | None]:
    cleaned = nfc(strip_inline_tags(raw_e1).lstrip("*"))
    lower = cleaned.lower()
    alias_used = None
    if lower in EXPLICIT_ALIASES:
        alias_used = lower
        lower = EXPLICIT_ALIASES[lower][0]
    cands = by_lemma_lower.get(lower, [])
    if not cands:
        return None, alias_used
    if len(cands) == 1:
        return cands[0], alias_used
    # Check preferred override (e.g. kunją -> gem-pro/kunja-1).
    stem_hint = re.sub(r"[^a-z]", "", lower.replace("ą", "a"))
    for eid in cands:
        if PREFERRED_ENTRY_ID.get(stem_hint) == eid:
            return eid, alias_used
    # Prefer noun/adj over others.
    na = [eid for eid in cands if by_id[eid]["pos"] in ("noun", "adj")]
    if len(na) == 1:
        return na[0], alias_used
    return sorted(cands)[0], alias_used


def match_second_element_id(
    raw_e2: str,
    gloss_t2: str,
    by_id: dict[str, dict[str, str]],
    by_lemma_lower: dict[str, list[str]],
) -> str | None:
    cleaned = nfc(strip_inline_tags(raw_e2).lstrip("*"))
    lower = cleaned.lower()
    cands = by_lemma_lower.get(lower, [])
    if not cands:
        return None
    if len(cands) == 1:
        return cands[0]
    # Disambiguate *waldaz: adj ("powerful, mighty") vs noun ("ruler, authority").
    gl = gloss_t2.lower()
    if lower == "waldaz":
        if "powerful" in gl or "mighty" in gl:
            for eid in cands:
                if by_id[eid]["pos"] == "adj":
                    return eid
        if "ruler" in gl or "wielder" in gl or "authority" in gl:
            for eid in cands:
                if by_id[eid]["pos"] == "noun":
                    return eid
    na = [eid for eid in cands if by_id[eid]["pos"] == "noun"]
    if len(na) == 1:
        return na[0]
    return sorted(cands)[0]


def generate(
    extract_path: Path,
    inscriptions_dir: Path,
    ids_path: Path,
    config: dict[str, Any],
    review_date: str,
    inscriptions_release: str,
) -> tuple[dict[str, Any], str, dict[str, Any]]:
    source_cfg = config["source"]
    dump_date = str(source_cfg["dump_date"])
    extract_name = str(source_cfg["extract"])

    by_id, by_key, by_lemma_lower = load_ids(ids_path)

    # Index extract records by entry ID where possible and by (word_lower, pos).
    recs_by_eid: dict[str, dict[str, Any]] = {}
    recs_by_lemma_pos: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    name_records: list[tuple[str, dict[str, Any]]] = []

    for raw_line in iter_extract_lines(extract_path):
        line = raw_line.strip()
        if not line:
            continue
        rec = json.loads(line)
        word = nfc(str(rec.get("word", "")).lstrip("*"))
        pos = str(rec.get("pos", ""))
        etym_num = str(rec.get("etymology_number") or "")
        page = f"Reconstruction:Proto-Germanic/{word}"
        # Map Wiktextract POS to ids.tsv POS if needed.
        eid = by_key.get((page, pos, etym_num)) or by_key.get((page, pos, ""))
        if not eid:
            # Handle disambiguated duplicate keys (e.g. kunją 1/2).
            matches = [e for e in by_lemma_lower.get(word.lower(), []) if by_id[e]["pos"] == pos and e not in recs_by_eid]
            if matches:
                eid = sorted(matches)[0]
        if eid:
            recs_by_eid[eid] = rec
        recs_by_lemma_pos[(word.lower(), pos)].append(rec)
        if pos == "name" and eid:
            name_records.append((eid, rec))

    # Extract given names with compound/com/af etymologies and two non-suffix gem-pro elements.
    given_names: list[dict[str, Any]] = []
    for eid, rec in sorted(name_records, key=lambda x: x[0]):
        senses = rec.get("senses", [])
        gloss_joined = " | ".join(g for s in senses for g in s.get("glosses", []))
        is_male = bool(re.search(r"\ba male given name\b", gloss_joined, re.I))
        is_female = bool(re.search(r"\ba female given name\b", gloss_joined, re.I))
        if not (is_male or is_female):
            continue
        etym_tmpls = [
            t for t in rec.get("etymology_templates", []) if t.get("name") in ("compound", "com", "af")
        ]
        if not etym_tmpls:
            continue
        tmpl = etym_tmpls[0]
        args = tmpl.get("args", {})
        if args.get("1") != "gem-pro":
            continue
        raw_e1 = str(args.get("2", ""))
        raw_e2 = str(args.get("3", ""))
        if not raw_e1 or not raw_e2 or raw_e2.startswith("*-") or raw_e2.startswith("-"):
            continue
        name_lemma = nfc(str(rec.get("word", "")).lstrip("*"))
        page = f"Reconstruction:Proto-Germanic/{name_lemma}"
        e1_id, alias_used = match_first_element_id(raw_e1, str(args.get("t1", "")), by_id, by_lemma_lower)
        e2_id = match_second_element_id(raw_e2, str(args.get("t2", "")), by_id, by_lemma_lower)
        cls_id, gender = infer_class_from_record(rec)
        given_names.append(
            {
                "entry_id": eid,
                "lemma": name_lemma,
                "page": page,
                "is_male": is_male,
                "is_female": is_female,
                "raw_e1": nfc(strip_inline_tags(raw_e1).lstrip("*")),
                "raw_e2": nfc(strip_inline_tags(raw_e2).lstrip("*")),
                "first_id": e1_id,
                "second_id": e2_id,
                "alias_used": alias_used,
                "class": cls_id,
                "gender": gender,
            }
        )

    # First pass: resolve second elements (ending form, class, gender, evidence).
    second_by_id: dict[str, dict[str, Any]] = {}
    for gn in given_names:
        e2_id = gn["second_id"]
        if not e2_id:
            raise RuntimeError(f"Second element missing from ids map for {gn['entry_id']}: {gn['raw_e2']}")
        e2_lemma = by_id[e2_id]["lemma"]
        e2_rec = recs_by_eid.get(e2_id, {})
        override = SECOND_ELEMENT_OVERRIDES.get(e2_id)
        if override:
            ending_form = override["ending_form"]
            cls_id = override["class"]
            gender = override["gender"]
        else:
            ending_form = e2_lemma
            cls_id = gn["class"]
            gender = gn["gender"]
            if not cls_id or not gender:
                cls_id, gender = infer_class_from_record(e2_rec)
        if not cls_id or not gender:
            raise RuntimeError(f"Could not determine class/gender for second element {e2_id} ({gn['entry_id']})")
        entry = second_by_id.setdefault(
            e2_id,
            {
                "entry_id": e2_id,
                "lemma": e2_lemma,
                "ending_form": ending_form,
                "class": cls_id,
                "gender": gender,
                "female_ending": {
                    "ending_form": ending_form,
                    "class": cls_id,
                    "gender": "Fem",
                    "evidence": [],
                    "sources": [],
                    "review": {"status": "imported"},
                }
                if gender == "Fem"
                else None,
                "evidence": [],
                "sources": [],
                "review": {"status": "imported"},
            },
        )
        entry["evidence"].append({"entry_id": gn["entry_id"]})
        src_obj = {"wiktionary": gn["page"], "dump_date": dump_date}
        if src_obj not in entry["sources"]:
            entry["sources"].append(src_obj)
        if entry["female_ending"] is not None:
            entry["female_ending"]["evidence"].append({"entry_id": gn["entry_id"]})
            if src_obj not in entry["female_ending"]["sources"]:
                entry["female_ending"]["sources"].append(src_obj)

    # Second pass: resolve first elements (attested first-part forms from each name minus its ending).
    first_by_id: dict[str, dict[str, Any]] = {}
    missing_first_in_names: list[dict[str, str]] = []
    aliases_seen: dict[str, str] = {}

    for gn in given_names:
        e2_id = gn["second_id"]
        ending_form = second_by_id[e2_id]["ending_form"]
        if not gn["lemma"].lower().endswith(ending_form.lower()):
            raise RuntimeError(
                f"Name {gn['lemma']} ({gn['entry_id']}) does not end with expected ending {ending_form}"
            )
        fp_form = gn["lemma"][: -len(ending_form)].lower()
        e1_id = gn["first_id"]
        if gn["alias_used"]:
            aliases_seen[gn["alias_used"]] = e1_id
        if not e1_id:
            # First element lacks an entry in the pinned extract (e.g. *uhtô "fear").
            missing_first_in_names.append(
                {
                    "raw_lemma": gn["raw_e1"],
                    "first_part": fp_form,
                    "name_entry_id": gn["entry_id"],
                    "name_lemma": gn["lemma"],
                }
            )
            continue
        e1_lemma = by_id[e1_id]["lemma"]
        entry = first_by_id.setdefault(
            e1_id,
            {
                "entry_id": e1_id,
                "lemma": e1_lemma,
                "forms_map": defaultdict(list),
                "sources": [],
                "review": {"status": "imported"},
            },
        )
        entry["forms_map"][fp_form].append({"entry_id": gn["entry_id"]})
        src_obj = {"wiktionary": gn["page"], "dump_date": dump_date}
        if src_obj not in entry["sources"]:
            entry["sources"].append(src_obj)

    # Compute verified first-part rule statistics from the 72 Wiktionary names.
    # Track distinct (entry_id, first_part) pairs per rule group.
    class_entries: dict[str, list[tuple[str, str, str, str, list[str]]]] = defaultdict(list)
    for e1_id, entry in sorted(first_by_id.items()):
        rec = recs_by_eid.get(e1_id, {})
        pos = by_id[e1_id]["pos"]
        cls_id, _ = infer_class_from_record(rec)
        # Also read raw Wiktionary class tag.
        raw_cls = ""
        for f in rec.get("forms", []):
            if "class" in f.get("tags", []):
                raw_cls = f.get("form", "")
                break
        names_list = [
            by_id[ev["entry_id"]]["lemma"]
            for evs in entry["forms_map"].values()
            for ev in evs
        ]
        for fp_form in sorted(entry["forms_map"]):
            class_entries[raw_cls or "none"].append((e1_id, entry["lemma"], pos, fp_form, sorted(names_list)))

    # Build first-part rules with verified exact counts from the extract.
    def eval_rule(
        rule_id: str,
        raw_classes: list[str],
        morph_classes: list[str],
        strip_stem_suffix: str | None,
        append: str,
        variant_strip: str | None,
        variant_append: str | None,
        weak_evidence: bool,
        include_det: bool = False,
        extra_suffix: str = "",
    ) -> dict[str, Any]:
        sup_names: list[str] = []
        counters: list[str] = []
        sup_count = 0
        variant_count = 0
        total_count = 0
        sources: list[dict[str, str]] = []
        seen_src: set[str] = set()
        for rc in raw_classes:
            for e1_id, lemma, pos, fp_form, names in class_entries.get(rc, []):
                if pos not in ("noun", "adj") and not (include_det and pos == "det"):
                    continue
                rec = recs_by_eid.get(e1_id, {})
                cls_id, _ = infer_class_from_record(rec)
                if not cls_id:
                    continue
                stem = derive_stem(lemma, cls_id)
                if not stem:
                    continue
                if strip_stem_suffix:
                    base = stem[: -len(strip_stem_suffix)] if stem.endswith(strip_stem_suffix) else stem
                else:
                    base = stem
                predicted = (base + append).lower()
                predicted_variant = None
                if variant_append is not None:
                    if variant_strip:
                        vbase = stem[: -len(variant_strip)] if stem.endswith(variant_strip) else stem
                    else:
                        vbase = stem
                    predicted_variant = (vbase + variant_append).lower()
                total_count += 1
                page = by_id[e1_id]["page"]
                if page not in seen_src:
                    seen_src.add(page)
                    sources.append({"wiktionary": page, "dump_date": dump_date})
                if fp_form == predicted:
                    sup_count += 1
                    sup_names.append(f"{fp_form}- (*{lemma}: {', '.join(names[:2])})")
                elif predicted_variant is not None and fp_form == predicted_variant:
                    sup_count += 1
                    variant_count += 1
                    sup_names.append(f"{fp_form}- (*{lemma}: {', '.join(names[:2])}, variant)")
                else:
                    counters.append(f"{fp_form}- (*{lemma}, predicted {predicted}-)")
        if not sources:
            sources.append({"wiktionary": "Category:Proto-Germanic_given_names", "dump_date": dump_date})
        return {
            "id": rule_id,
            "classes": morph_classes,
            "strip_stem_suffix": strip_stem_suffix,
            "append": append,
            "variant_strip_stem_suffix": variant_strip,
            "variant_append": variant_append,
            "weak_evidence": weak_evidence,
            "supporting_count": sup_count,
            "total_count": total_count,
            "supporting_names": sup_names,
            "counter_examples": counters,
            "note": eval_rule_note(
                sup_count,
                variant_count,
                total_count,
                counters,
                weak_evidence,
                extra_suffix=extra_suffix,
            ),
            "sources": sources,
            "review": {"status": "imported"},
        }

    first_part_rules = [
        eval_rule(
            "gem.name.first.a",
            ["a-stem"],
            ["noun.a.m", "noun.a.n", "adj.a"],
            None,
            "a",
            None,
            None,
            False,
            include_det=True,
            extra_suffix="Includes determiner *allaz (ala-); nouns and adjectives alone are 15 of 17.",
        ),
        eval_rule(
            "gem.name.first.i",
            ["i-stem"],
            ["noun.i.m", "noun.i.f", "noun.i.n", "adj.i"],
            None,
            "i",
            None,
            None,
            False,
        ),
        eval_rule(
            "gem.name.first.u",
            ["u-stem"],
            ["noun.u.m", "noun.u.f", "noun.u.n", "adj.u"],
            None,
            "u",
            None,
            None,
            False,
        ),
        eval_rule(
            "gem.name.first.ja",
            ["ja-stem"],
            ["noun.ja.m", "noun.ja.n", "adj.ja"],
            None,
            "a",
            "j",
            "i",
            False,
            extra_suffix="Morphology ja-stem keeps j on the stem, so primary stem + a gives harja- and variant stripping j + i gives kuni-.",
        ),
        eval_rule(
            "gem.name.first.o",
            ["ō-stem"],
            ["noun.o.f"],
            None,
            "ō",
            None,
            None,
            False,
        ),
        eval_rule(
            "gem.name.first.n",
            ["an-stem", "ōn-stem"],
            ["noun.an.m", "noun.an.n", "noun.on.f", "adj.n", "adj.in"],
            None,
            "a",
            None,
            None,
            True,
            extra_suffix="One additional cited element (*uhtô -> uhta-) has no entry in the pinned extract.",
        ),
    ]

    female_rules = [
        {
            "id": "gem.name.female.a",
            "source_ending": "az",
            "source_classes": ["noun.a.m"],
            "target_ending": "ō",
            "target_class": "noun.o.f",
            "note": "Follows strong a/o adjective gender switch (-wulfaz -> -wulfō).",
            "sources": [{"wiktionary": "Appendix:Proto-Germanic_adjectives", "dump_date": dump_date}],
            "review": {"status": "imported"},
        },
        {
            "id": "gem.name.female.ja",
            "source_ending": "jaz",
            "source_classes": ["noun.ja.m"],
            "target_ending": "jō",
            "target_class": "noun.jo.f",
            "note": "Follows strong ja/jo adjective gender switch (-harjaz -> -harjō).",
            "sources": [{"wiktionary": "Appendix:Proto-Germanic_adjectives", "dump_date": dump_date}],
            "review": {"status": "imported"},
        },
        {
            "id": "gem.name.female.an",
            "source_ending": "ô",
            "source_classes": ["noun.an.m"],
            "target_ending": "ǭ",
            "target_class": "noun.on.f",
            "note": "Follows weak an/on adjective gender switch.",
            "sources": [{"wiktionary": "Appendix:Proto-Germanic_adjectives", "dump_date": dump_date}],
            "review": {"status": "imported"},
        },
        {
            "id": "gem.name.female.i",
            "source_ending": "iz",
            "source_classes": ["noun.i.m"],
            "target_ending": "iz",
            "target_class": "noun.i.f",
            "note": "Same nominative singular; switches to feminine i-stem declension.",
            "sources": [{"wiktionary": "Appendix:Proto-Germanic_nouns", "dump_date": dump_date}],
            "review": {"status": "imported"},
        },
        {
            "id": "gem.name.female.u",
            "source_ending": "uz",
            "source_classes": ["noun.u.m"],
            "target_ending": "uz",
            "target_class": "noun.u.f",
            "note": "Same nominative singular; switches to feminine u-stem declension. Review question for -munduz: see inscription n-kj69.",
            "sources": [
                {"wiktionary": "Appendix:Proto-Germanic_nouns", "dump_date": dump_date},
                {"inscription": "n-kj69"},
            ],
            "review": {"status": "imported"},
        },
    ]

    # Build lookup maps for attested inscription matching.
    known_first_forms: dict[str, set[str]] = defaultdict(set)
    for e1_id, entry in first_by_id.items():
        for fp in entry["forms_map"]:
            known_first_forms[fp].add(e1_id)

    known_second_forms: dict[str, set[str]] = defaultdict(set)
    for e2_id, entry in second_by_id.items():
        known_second_forms[entry["ending_form"].lower()].add(e2_id)

    given_name_by_id: dict[str, dict[str, Any]] = {gn["entry_id"]: gn for gn in given_names}

    # Scan inscriptions corpus for attested compound names vs proposals.
    attested_names: list[dict[str, Any]] = []
    proposals: list[dict[str, str]] = []
    seen_attested: set[tuple[str, int]] = set()
    seen_proposal: set[tuple[str, int, str]] = set()

    for ins_path in sorted(inscriptions_dir.glob("*.json")):
        ins = json.loads(ins_path.read_text(encoding="utf-8"))
        ins_id = ins["id"]
        signum = ins["signum"]
        fornspr_texts = [r["text"] for r in ins.get("readings", []) if r.get("kind") == "fornspr"]
        marked_words: set[str] = set()
        for txt in fornspr_texts:
            for m in re.finditer(r'"([A-Za-zþðæøöåäāēīōūĀĒĪŌŪŋʀÞÐÆØÖÅÄ]+)', txt):
                mw = m.group(1).lower()
                marked_words.add(mw)

        for tok in ins.get("tokens", []):
            tok_idx = int(tok["index"])
            norm = str(tok.get("normalised") or "").lower()
            all_links = list(tok.get("links", []))
            acc_links = [l for l in all_links if l.get("status") == "accepted"]
            prop_links = [l for l in all_links if l.get("status") == "proposed"]
            if not norm:
                continue

            # Identify if token is a personal name in Rundata or has any accepted/proposed compound or name link.
            is_marked = norm in marked_words
            name_link = next((l for l in acc_links if l["entry"] in given_name_by_id), None)
            compound_links = [l for l in acc_links if l["kind"] == "compound"]
            any_compound_links = [l for l in all_links if l["kind"] == "compound"]
            any_name_links = [
                l for l in all_links if l["entry"] in by_id and by_id[l["entry"]]["pos"] == "name"
            ]

            if not (is_marked or name_link or any_compound_links or any_name_links):
                continue

            matched = False

            # Case A: accepted direct link to one of the 72 Wiktionary compound given-name entries.
            if name_link is not None:
                gn = given_name_by_id[name_link["entry"]]
                e1_id = gn["first_id"]
                e2_id = gn["second_id"]
                if e1_id and e2_id:
                    e2_form = second_by_id[e2_id]["ending_form"].lower()
                    first_forms = sorted(first_by_id[e1_id]["forms_map"])
                    # Deterministic selection: prefer exact matching form, otherwise lexicographically first.
                    e1_form = next(
                        (
                            ff
                            for ff in first_forms
                            if norm == ff + e2_form
                            or any(
                                norm == ff + pn_s
                                for pn_s, pg_s in PN_TO_PGMC_SECOND.items()
                                if pg_s == e2_form
                            )
                        ),
                        first_forms[0],
                    )
                    # Confirm runic term came from Wiktionary and matches the extract's gmq-pro descendants.
                    wik_src = next(
                        (s for s in name_link.get("sources", []) if s.get("kind") == "wiktionary"),
                        None,
                    )
                    wik_runic = wik_src.get("term", "") if wik_src else ""
                    wik_page = wik_src.get("page", gn["page"]) if wik_src else gn["page"]
                    if wik_runic:
                        extract_runic = collect_gmq_pro_descendants(recs_by_eid.get(gn["entry_id"], {}))
                        if nfc(wik_runic) not in extract_runic:
                            raise RuntimeError(
                                f"wiktionary_runic mismatch for {ins_id}:{tok_idx} ({gn['entry_id']}): "
                                f"{wik_runic!r} not in extract descendants {sorted(extract_runic)!r}"
                            )
                    # Accept automatically only when the token matches the full compound (not an oblique/shortened form
                    # unless Wiktionary directly links it as the name entry itself and the stem boundary is clean).
                    exact_pn = (
                        norm == e1_form + e2_form
                        or any(
                            norm == pn_f + e2_form
                            for pn_f, pg_f in PN_TO_PGMC_FIRST.items()
                            if pg_f == e1_form
                        )
                        or any(
                            norm == e1_form + pn_s
                            for pn_s, pg_s in PN_TO_PGMC_SECOND.items()
                            if pg_s == e2_form
                        )
                    )
                    if exact_pn and wik_runic:
                        key = (ins_id, tok_idx)
                        if key not in seen_attested:
                            seen_attested.add(key)
                            attested_names.append(
                                {
                                    "inscription_id": ins_id,
                                    "token_index": tok_idx,
                                    "agreed_form": norm,
                                    "wiktionary_runic": wik_runic,
                                    "first_entry_id": e1_id,
                                    "second_entry_id": e2_id,
                                    "wiktionary_entry_id": gn["entry_id"],
                                    "sources": [
                                        {"inscription": ins_id},
                                        {"wiktionary": wik_page, "dump_date": dump_date},
                                    ],
                                    "review": {"status": "imported"},
                                }
                            )
                            matched = True
                    elif wik_runic:
                        # Inflected or reshaped form of a known Wiktionary name (e.g. kunimudiu dative on DR IK184).
                        pkey = (ins_id, tok_idx, norm)
                        if pkey not in seen_proposal:
                            seen_proposal.add(pkey)
                            proposals.append(
                                {
                                    "inscription_id": ins_id,
                                    "signum": signum,
                                    "token_index": str(tok_idx),
                                    "form": norm,
                                    "reason": f"Inflected or reshaped form linked to {gn['entry_id']} (Wiktionary runic form {wik_runic})",
                                }
                            )
                            matched = True

            # Case B: accepted compound link under an element where the remainder equals a known element form.
            if not matched and compound_links:
                for cl in compound_links:
                    linked_id = cl["entry"]
                    wik_src = next(
                        (s for s in cl.get("sources", []) if s.get("kind") == "wiktionary"),
                        None,
                    )
                    wik_runic = wik_src.get("term", "") if wik_src else ""
                    wik_page = wik_src.get("page", "") if wik_src else ""
                    if not wik_runic:
                        continue
                    # Verify the runic descendant term actually appears in the linked element's extract record.
                    if linked_id in recs_by_eid:
                        extract_runic = collect_gmq_pro_descendants(recs_by_eid[linked_id])
                        if nfc(wik_runic) not in extract_runic:
                            raise RuntimeError(
                                f"wiktionary_runic mismatch for {ins_id}:{tok_idx} ({linked_id}): "
                                f"{wik_runic!r} not in extract descendants {sorted(extract_runic)!r}"
                            )
                    # Check if remainder matches a known second element ending.
                    if linked_id in by_id and by_id[linked_id]["pos"] in ("noun", "adj"):
                        for e2_form, e2_ids in sorted(known_second_forms.items()):
                            if norm.endswith(e2_form) and len(norm) > len(e2_form):
                                prefix = norm[: -len(e2_form)]
                                e1_lemma = by_id[linked_id]["lemma"]
                                e1_cls, _ = infer_class_from_record(recs_by_eid.get(linked_id, {}))
                                e1_stem = derive_stem(e1_lemma, e1_cls) if e1_cls else None
                                # Confirm prefix derives cleanly from linked_id.
                                # Note: noun.z.n (e.g. *hlewaz -> hlewa-) is allowed ONLY here for attested
                                # Wiktionary gmq-pro descendants and is NOT added to first_part_rules.
                                expected_prefix = None
                                if linked_id in first_by_id and prefix in first_by_id[linked_id]["forms_map"]:
                                    expected_prefix = prefix
                                elif e1_stem and e1_cls in ("noun.a.m", "noun.a.n", "adj.a") and prefix == e1_stem + "a":
                                    expected_prefix = prefix
                                elif e1_stem and e1_cls == "noun.z.n" and prefix == e1_stem + "a":
                                    expected_prefix = prefix
                                elif e1_stem and e1_cls in ("noun.i.m", "noun.i.f", "noun.i.n", "adj.i") and prefix == e1_stem + "i":
                                    expected_prefix = prefix
                                elif e1_stem and e1_cls in ("noun.u.m", "noun.u.f", "noun.u.n", "adj.u") and prefix == e1_stem + "u":
                                    expected_prefix = prefix
                                if expected_prefix and len(e2_ids) == 1:
                                    e2_id = next(iter(e2_ids))
                                    key = (ins_id, tok_idx)
                                    if key not in seen_attested:
                                        seen_attested.add(key)
                                        attested_names.append(
                                            {
                                                "inscription_id": ins_id,
                                                "token_index": tok_idx,
                                                "agreed_form": norm,
                                                "wiktionary_runic": wik_runic,
                                                "first_entry_id": linked_id,
                                                "second_entry_id": e2_id,
                                                "wiktionary_entry_id": None,
                                                "sources": [
                                                    {"inscription": ins_id},
                                                    {"wiktionary": wik_page, "dump_date": dump_date},
                                                ],
                                                "review": {"status": "imported"},
                                            }
                                        )
                                        # Record newly attested first element form (e.g. hlewa- from DR 12).
                                        fe = first_by_id.setdefault(
                                            linked_id,
                                            {
                                                "entry_id": linked_id,
                                                "lemma": e1_lemma,
                                                "forms_map": defaultdict(list),
                                                "sources": [],
                                                "review": {"status": "imported"},
                                            },
                                        )
                                        fe["forms_map"][prefix].append(
                                            {"inscription": ins_id, "token_index": tok_idx}
                                        )
                                        ins_src = {"inscription": ins_id}
                                        if ins_src not in fe["sources"]:
                                            fe["sources"].append(ins_src)
                                        wik_src_obj = {"wiktionary": wik_page, "dump_date": dump_date}
                                        if wik_src_obj not in fe["sources"]:
                                            fe["sources"].append(wik_src_obj)
                                        matched = True
                                        break
                    if matched:
                        break

            # Emit a proposal for every token marked as a personal name in Rundata, or carrying any
            # accepted or proposed compound/name link, that did not match as an accepted attested name.
            if not matched and (is_marked or any_compound_links or any_name_links):
                pkey = (ins_id, tok_idx, norm)
                if pkey not in seen_proposal:
                    seen_proposal.add(pkey)
                    if compound_links:
                        cids = ", ".join(cl["entry"] for cl in compound_links)
                        reason = f"Accepted compound link ({cids}) did not match a clean known element boundary (reshaped or unattested second/first part)"
                    elif any_name_links:
                        nids = ", ".join(f"{l['entry']} ({l.get('status', 'unknown')})" for l in any_name_links)
                        reason = f"Name link ({nids}) not auto-accepted (proposed, single-element, or reshaped)"
                    elif any_compound_links:
                        cids = ", ".join(f"{l['entry']} ({l.get('status', 'unknown')})" for l in any_compound_links)
                        reason = f"Proposed compound link ({cids}) pending review"
                    else:
                        reason = "Marked as personal name in Rundata without matching Wiktionary compound-name analysis"
                    proposals.append(
                        {
                            "inscription_id": ins_id,
                            "signum": signum,
                            "token_index": str(tok_idx),
                            "form": norm,
                            "reason": reason,
                        }
                    )

    # Sort and finalize first_elements, second_elements, attested_names, aliases.
    first_elements: list[dict[str, Any]] = []
    for e1_id in sorted(first_by_id):
        entry = first_by_id[e1_id]
        forms = []
        for form_str in sorted(entry["forms_map"]):
            evs = entry["forms_map"][form_str]
            evs_sorted = sorted(
                evs,
                key=lambda e: (0, e["entry_id"], 0) if "entry_id" in e else (1, e["inscription"], e["token_index"]),
            )
            forms.append({"form": form_str, "evidence": evs_sorted})
        first_elements.append(
            {
                "entry_id": entry["entry_id"],
                "lemma": entry["lemma"],
                "forms": forms,
                "sources": entry["sources"],
                "review": entry["review"],
            }
        )

    second_elements: list[dict[str, Any]] = []
    for e2_id in sorted(second_by_id):
        entry = second_by_id[e2_id]
        entry["evidence"].sort(key=lambda e: e["entry_id"])
        if entry["female_ending"] is not None:
            entry["female_ending"]["evidence"].sort(key=lambda e: e["entry_id"])
        second_elements.append(entry)

    attested_names.sort(key=lambda r: (r["inscription_id"], r["token_index"]))

    lemma_aliases: list[dict[str, Any]] = []
    for alias, target_id in sorted(aliases_seen.items()):
        _, note = EXPLICIT_ALIASES[alias]
        target_lemma = by_id[target_id]["lemma"]
        # Collect names that used this alias as sources.
        alias_sources = []
        for gn in given_names:
            if gn["alias_used"] == alias:
                src_obj = {"wiktionary": gn["page"], "dump_date": dump_date}
                if src_obj not in alias_sources:
                    alias_sources.append(src_obj)
        lemma_aliases.append(
            {
                "alias": alias,
                "target_entry_id": target_id,
                "target_lemma": target_lemma,
                "note": note,
                "sources": alias_sources,
                "review": {"status": "imported"},
            }
        )

    data: dict[str, Any] = {
        "format_version": 1,
        "language": "gem-pro",
        "dump_date": dump_date,
        "source": {
            "name": str(source_cfg["name"]),
            "licence": "CC BY-SA 4.0",
            "extract": extract_name,
            "inscriptions_release": inscriptions_release,
        },
        "lemma_aliases": lemma_aliases,
        "first_elements": first_elements,
        "second_elements": second_elements,
        "attested_names": attested_names,
        "first_part_rules": first_part_rules,
        "female_rules": female_rules,
    }

    # Build maintainer review markdown for proposals and missing-entry notes.
    proposals.sort(key=lambda r: (r["signum"], int(r["token_index"]), r["form"]))
    review_lines = [
        f"# Name Element Proposals for Maintainer Review ({review_date})",
        "",
        "These items are **not released** and do not enter `data/gem-pro/name-elements.yaml`.",
        "Inscription IDs reference the Scandinavian Runic-text Database, Uppsala University (ODbL),",
        f"release `{inscriptions_release}` of `wurda-inscriptions`.",
        "",
        f"## Summary",
        "",
        f"- Wiktionary given names with two-element compound etymology: **{len(given_names)}**",
        f"- First elements in released file (including inscription-attested additions): **{len(first_elements)}**",
        f"- Second elements in released file: **{len(second_elements)}**",
        f"- Auto-accepted attested names: **{len(attested_names)}**",
        f"- Proposed inscription names for review: **{len(proposals)}**",
        f"- First elements cited in Wiktionary names with no extract entry: **{len(missing_first_in_names)}**",
        "",
    ]

    if missing_first_in_names:
        review_lines.extend(
            [
                "## First elements with no extract entry",
                "",
                "| Cited lemma | First-part form | Name entry |",
                "| --- | --- | --- |",
            ]
        )
        for item in sorted(missing_first_in_names, key=lambda x: x["raw_lemma"]):
            review_lines.append(
                f"| `*{item['raw_lemma']}` | `{item['first_part']}-` | `{item['name_entry_id']}` (`*{item['name_lemma']}`) |"
            )
        review_lines.append("")

    review_lines.extend(
        [
            "## Open review questions",
            "",
            "- **Female u-stem (`-munduz`)**: Check inscription `n-kj69` (Rosseland stone) to confirm how the maintainer wants to document the `-munduz` / `-mundo-` gap for `--female` names (moved out of CC BY-SA `data/gem-pro/name-elements.yaml`).",
            "",
            "## Proposed inscription names",
            "",
            "Each row below cites an inscription ID and token index from `wurda-inscriptions`",
            "that was marked as a personal name in Rundata or linked to an element/name without",
            "matching a clean unreshaped two-element boundary in Wiktionary.",
            "",
            "| Signum | Inscription ID | Token | Normalised form | Reason |",
            "| --- | --- | --- | --- | --- |",
        ]
    )
    for row in proposals:
        review_lines.append(
            f"| {row['signum']} | `{row['inscription_id']}` | {row['token_index']} | `{row['form']}` | {row['reason']} |"
        )
    review_lines.append("")

    summary = {
        "given_names": len(given_names),
        "first_elements": len(first_elements),
        "second_elements": len(second_elements),
        "attested_names": len(attested_names),
        "proposals": len(proposals),
        "missing_first_in_names": len(missing_first_in_names),
    }
    return data, "\n".join(review_lines), summary


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extract", type=Path, required=True)
    parser.add_argument("--inscriptions", type=Path, required=True)
    parser.add_argument("--config", type=Path, default=Path("config/build.toml"))
    parser.add_argument("--ids", type=Path, default=Path("ids/gem-pro.tsv"))
    parser.add_argument("--out", type=Path, default=Path("data/gem-pro/name-elements.yaml"))
    parser.add_argument("--review-out", type=Path, default=Path("docs/name-review-2026-12-21.md"))
    parser.add_argument("--review-date", default="2026-12-21")
    parser.add_argument("--inscriptions-release", default="2026.12.20-1")
    parser.add_argument("--skip-sha-check", action="store_true")
    parser.add_argument("--check", action="store_true")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    with args.config.open("rb") as fh:
        config = tomllib.load(fh)

    if not args.skip_sha_check:
        if args.extract.suffix == ".zst":
            expected = str(config["source"]["extract_sha256"])
            actual = sha256_file(args.extract)
            if actual != expected:
                print(f"error: extract SHA-256 mismatch: expected {expected}, got {actual}", file=sys.stderr)
                return 1
        else:
            expected_content = str(config["source"]["extract_content_sha256"])
            actual_content = sha256_file(args.extract)
            if actual_content != expected_content:
                print(
                    f"error: extract content SHA-256 mismatch: expected {expected_content}, got {actual_content}",
                    file=sys.stderr,
                )
                return 1
        verify_inscriptions_pin(args.inscriptions, args.inscriptions_release)

    data, review_md, summary = generate(
        extract_path=args.extract,
        inscriptions_dir=args.inscriptions,
        ids_path=args.ids,
        config=config,
        review_date=args.review_date,
        inscriptions_release=args.inscriptions_release,
    )

    if args.out.is_file():
        existing_data = load_generated_yaml(args.out)
        summary["reviews_carried_forward"] = carry_forward_reviews(data, existing_data)

    header = (
        "# Proto-Germanic name elements derived from the pinned 2026-10-01 Wiktionary extract\n"
        "# and accepted runic matches in wurda-inscriptions 2026.12.20-1.\n"
        "# Licence: CC BY-SA 4.0. Inscriptions are referenced by ID only; no Rundata text is copied.\n"
    )
    yaml_text = header + dump_yaml(data) + "\n"

    if args.check:
        ok = True
        if not args.out.is_file() or args.out.read_text(encoding="utf-8") != yaml_text:
            print(f"error: {args.out} is out of date", file=sys.stderr)
            ok = False
        if not args.review_out.is_file() or args.review_out.read_text(encoding="utf-8") != review_md:
            print(f"error: {args.review_out} is out of date", file=sys.stderr)
            ok = False
        if not ok:
            return 1
        print(f"OK: {args.out} and {args.review_out} match generated output.")
        return 0

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(yaml_text, encoding="utf-8")
    args.review_out.parent.mkdir(parents=True, exist_ok=True)
    args.review_out.write_text(review_md, encoding="utf-8")
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
