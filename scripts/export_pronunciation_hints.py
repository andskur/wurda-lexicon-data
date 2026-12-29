#!/usr/bin/env python3
"""Export deterministic word hints (POS, splits, OE dots, OFS macron twins) per headword."""

from __future__ import annotations

import csv
import json
from pathlib import Path
import re
import unicodedata

ROOT = Path(__file__).resolve().parent.parent
IDS_DIR = ROOT / "ids"
DATA_DIR = ROOT / "data"

LANGUAGES = ("gem-pro", "non", "got", "ang", "ofs")

VERB_PREFIXES = {
    "ang": (
        "under", "ofer", "ymbe", "wiþ", "for", "mis", "ymb",
        "æt", "be", "ġe", "ge", "on", "tō", "oþ", "of", "un", "ā",
    ),
    "got": (
        "faura", "faur", "ufar", "ana", "and", "dis", "fra", "miþ",
        "af", "at", "bi", "du", "ga", "in", "uf", "us",
    ),
    "gem-pro": (
        "furi", "umbi", "ana", "and", "fra", "af", "bi", "ga", "in", "uz",
    ),
}

VERB_ENDINGS = {
    "ang": ("ian", "an", "on"),
    "got": ("jan", "nan", "ōn", "an"),
    "gem-pro": ("janą", "ōną", "ēną", "aną"),
}

SHORT_STEMS = {
    "ang": {"sǣ", "ēa", "īe", "ā", "fē", "gē", "sē", "dō", "gā", "ōs", "īs", "ūr"},
    "non": {"fé", "sæ", "bý", "tré", "ár", "ór", "ís", "ós", "úr", "ær", "æ"},
    "got": {"sa", "af", "in", "us", "du", "bi"},
    "gem-pro": {"sī", "fō", "hō"},
    "ofs": {"fē", "ā", "ē", "ī", "ō", "ū", "fa", "en", "os", "sē"},
}

# Verified non-affricate Old English /gg/ stems (Campbell 1959; Hogg 1992).
# Never given palatal dots.
ANG_VELAR_GG_WORDS = {
    "docga",
    "ēarwicga",
    "earwicga",
    "feaxsċeacga",
    "feaxsceacgede",
    "sceacgede",
    "sċeacga",
    "flocgian",
    "micga",
    "picga",
    "clucge",
    "stagga",
    "sugga",
    "tæcga",
    "frogga",
    "frocga",
    "wæterfrocga",
}

# Verified Old English undotted compound words with c+g or nc+g boundaries.
ANG_EXPLICIT_SPLITS = {
    "blæcgymm": "blæc+ġymm",
    "folcgetrum": "folc+ġetrum",
    "hrǣcgebræc": "hrǣc+ġebræc",
    "lācgeofa": "lāc+ġeofa",
    "mearcgemot": "mearc+ġemōt",
    "munucgegyrela": "munuc+ġegyrela",
    "oferbæcgetēung": "ofer+bæc+ġetēung",
    "relicgang": "relic+gang",
    "scancgebeorg": "scanc+ġebeorg",
    "scancgegirela": "scanc+ġegirela",
    "scuccgyld": "scucc+gyld",
    "sincgewæge": "sinc+ġewæge",
    "sincgim": "sinc+ġim",
    "badimyncgtun": "badimyncg+tūn",
}

# Verified Old English palatal ċġ stems/elements used only when Wiktionary does not list the compound.
ANG_CG_PALATAL_REPLACEMENTS = (
    ("hycgende", "hyċġende"),
    ("hicgende", "hiċġende"),
    ("hycgean", "hyċġean"),
    ("licgende", "liċġende"),
    ("licgend", "liċġend"),
    ("licgan", "liċġan"),
    ("secgendlīċe", "seċġendlīċe"),
    ("secgendlīċ", "seċġendlīċ"),
    ("secgende", "seċġende"),
    ("secgend", "seċġend"),
    ("secgscara", "seċġ+scara"),
    ("secggescere", "seċġ+ġescere"),
    ("secgihtiġ", "seċġihtiġ"),
    ("secga", "seċġa"),
    ("secge", "seċġe"),
    ("secg", "seċġ"),
    ("mecg", "meċġ"),
    ("mæcga", "mæċġa"),
    ("ecged", "eċġed"),
    ("ecgede", "eċġede"),
    ("ecge", "eċġe"),
    ("ecg", "eċġ"),
    ("brycgung", "bryċġung"),
    ("brycgwyrcende", "bryċġ+wyrcende"),
    ("brycg", "bryċġ"),
    ("hrycgmergliþ", "hryċġ+mergliþ"),
    ("hrycgrible", "hryċġ+rible"),
    ("hrycgrib", "hryċġ+rib"),
    ("hrycg", "hryċġ"),
    ("hricg", "hriċġ"),
    ("bycgung", "byċġung"),
    ("lecgende", "leċġende"),
    ("þecgan", "þeċġan"),
    ("fricgende", "friċġende"),
    ("flycge", "flyċġe"),
    ("hicga", "hiċġa"),
    ("hicge", "hiċġe"),
    ("hicgend", "hiċġend"),
    ("scecgan", "sċeċġan"),
    ("scernicge", "sċerniċġe"),
    ("sealticge", "sealtiċġe"),
    ("drȳicge", "drȳiċġe"),
    ("acennicge", "ācenniċġe"),
)

OFS_MACRON_TRANS = str.maketrans("āēīōūǣâêîôû", "aeiouæaeiou")
OFS_MACRONS = set("āēīōūǣâêîôû")
ANG_FRONT_VOWELS = set("eēiīæǣyȳœ")
ANG_DOT_TRANS = str.maketrans({"ċ": "c", "ġ": "g"})


def nfc_lower(s: str) -> str:
    return unicodedata.normalize("NFC", s).lower()


def norm_pos(raw_pos: str) -> str:
    p = raw_pos.strip().lower()
    if p in ("verb", "v"):
        return "verb"
    if p in ("noun", "name", "propn"):
        return "noun"
    if p in ("adj", "adjective"):
        return "adj"
    if p in ("adv", "adverb"):
        return "adv"
    return "other"


def load_active_rows(lang: str) -> list[dict[str, str]]:
    with (IDS_DIR / f"{lang}.tsv").open(encoding="utf-8") as f:
        return [r for r in csv.DictReader(f, delimiter="\t") if r["state"] == "active"]


def load_wikt_ids(lang: str) -> set[str]:
    doc = json.loads((DATA_DIR / f"pronunciation-{lang}.json").read_text(encoding="utf-8"))
    return {e["id"] for e in doc["entries"]}


def is_usable_stem(lang: str, lemma: str, pos: str) -> bool:
    if pos in ("prefix", "suffix", "infix", "circumfix", "interfix", "phrase", "proverb"):
        return False
    clean = nfc_lower(lemma.lstrip("*"))
    if not clean or " " in clean or "-" in clean or "+" in clean:
        return False
    if len(clean) >= 3:
        return True
    return clean in SHORT_STEMS.get(lang, set())


def build_undotted_to_dotted(ang_rows: list[dict[str, str]]) -> dict[str, str]:
    buckets: dict[str, set[str]] = {}
    for r in ang_rows:
        if r["page"].startswith("clark-hall:"):
            continue
        lem = nfc_lower(r["lemma"])
        if " " in lem or "-" in lem or lem.startswith("-") or lem.endswith("-"):
            continue
        if "ċ" in lem or "ġ" in lem:
            plain = lem.translate(ANG_DOT_TRANS)
            buckets.setdefault(plain, set()).add(lem)
    return {plain: next(iter(vals)) for plain, vals in buckets.items() if len(vals) == 1}


def strip_dots(s: str) -> str:
    return nfc_lower(s).translate(ANG_DOT_TRANS)


def find_verb_prefix_split(lang: str, clean: str, stems: set[str]) -> tuple[str | None, bool]:
    prefixes = VERB_PREFIXES.get(lang, ())
    endings = VERB_ENDINGS.get(lang, ())
    if not prefixes:
        return None, False
    matches: list[str] = []
    for pref in prefixes:
        if not clean.startswith(pref):
            continue
        rest = clean[len(pref):]
        if len(rest) < 4:
            continue
        if rest in stems:
            matches.append(f"{pref}+{rest}")
        elif any(rest.endswith(end) for end in endings) and len(rest) >= (5 if lang == "gem-pro" else 4):
            # Only accept ending-only fallback when prefix is unambiguously verbal (not overlapping root)
            if pref in ("ā", "be", "for", "ġe", "on", "tō", "ofer", "under", "wiþ", "ga", "us", "af", "fra", "bi", "dis", "faur", "faura", "miþ", "ufar", "uz", "furi", "umbi"):
                matches.append(f"{pref}+{rest}")
    if not matches:
        return None, False
    # Prefer longest prefix match if one prefix is a strict extension of another (e.g. faura+ vs faur+, ymbe+ vs ymb+, ofer+ vs of+)
    best_pref_len = max(len(m.split("+", 1)[0]) for m in matches)
    longest = sorted({m for m in matches if len(m.split("+", 1)[0]) == best_pref_len})
    if len(longest) == 1:
        return longest[0], False
    return None, True


def find_compound_split(lang: str, clean: str, stems: set[str]) -> tuple[str | None, bool]:
    if len(clean) < 5:
        return None, False
    candidates: set[str] = set()

    # Two-part split A + B
    for i in range(2, len(clean) - 1):
        a = clean[:i]
        b = clean[i:]
        if a in stems and b in stems:
            candidates.add(f"{a}+{b}")
            continue
        # Old Norse genitive -s- link (e.g. A + s + B)
        if lang == "non" and b.startswith("s") and len(b) >= 4 and a in stems and b[1:] in stems:
            candidates.add(f"{a}s+{b[1:]}")

    # Old English three-part A + ge + B (fixes wætergelād -> wæter+ġe+lād)
    if lang == "ang" and not candidates:
        for i in range(3, len(clean) - 4):
            a = clean[:i]
            if a not in stems:
                continue
            for mid in ("ġe", "ge"):
                if clean.startswith(mid, i):
                    b = clean[i + len(mid):]
                    if len(b) >= 3 and b in stems:
                        candidates.add(f"{a}+ġe+{b}")

    if len(candidates) == 1:
        return next(iter(candidates)), False
    if len(candidates) > 1:
        return None, True
    return None, False


def transfer_ang_dots_to_part(part: str, dotted_map: dict[str, str]) -> str:
    low = nfc_lower(part)
    if "ċ" in low or "ġ" in low:
        return low
    if low in ANG_VELAR_GG_WORDS:
        return low
    if low in dotted_map:
        return dotted_map[low]
    if low == "ge":
        return "ġe"
    # Apply verified ċġ palatal stems
    for plain, dotted in ANG_CG_PALATAL_REPLACEMENTS:
        if low == plain:
            return dotted
        if low.endswith(plain) and len(low) > len(plain):
            return low[:-len(plain)] + dotted
    # Apply unambiguous Wiktionary dotted suffix/stem transfers for known patterns
    if low.startswith("scr") and len(low) >= 5 and any(ch in ANG_FRONT_VOWELS for ch in low[3:4]):
        low = "sċr" + low[3:]
    elif low.startswith("sc") and len(low) >= 4 and low[2:3] in ("i", "ī", "e", "ē", "æ", "ǣ", "y", "ȳ"):
        low = "sċ" + low[2:]
    return low


def has_unresolved_ang_dots(text: str) -> bool:
    plain = nfc_lower(text).replace("+", "")
    if plain in ANG_VELAR_GG_WORDS:
        return False
    # Check undotted cg (excluding ncg which is velar ŋɡ)
    for m in re.finditer(r"cg", plain):
        start = m.start()
        if start > 0 and plain[start - 1] == "n":
            continue
        return True
    # Check undotted c or g adjacent to a front vowel (skipping sċ/sc which is ʃ)
    for idx, ch in enumerate(plain):
        if ch not in ("c", "g"):
            continue
        if ch == "c" and idx > 0 and plain[idx - 1] == "s":
            continue
        prev_ch = plain[idx - 1] if idx > 0 else ""
        next_ch = plain[idx + 1] if idx + 1 < len(plain) else ""
        if prev_ch in ANG_FRONT_VOWELS or next_ch in ANG_FRONT_VOWELS:
            return True
    return False


def export_language(lang: str) -> dict:
    rows = load_active_rows(lang)
    wikt_ids = load_wikt_ids(lang)

    stems: set[str] = set()
    for r in rows:
        if is_usable_stem(lang, r["lemma"], r["pos"]):
            stems.add(nfc_lower(r["lemma"].lstrip("*")))

    # For Old English, also index undotted stems so Clark Hall compounds split cleanly.
    ang_undotted_stems: set[str] = set()
    ang_dotted_map: dict[str, str] = {}
    if lang == "ang":
        ang_dotted_map = build_undotted_to_dotted(rows)
        for s in stems:
            ang_undotted_stems.add(strip_dots(s))

    # Build POS-aware plain -> macroned twin index for Old Frisian.
    ofs_macron_twins: dict[tuple[str, str], set[str]] = {}
    ofs_wikt_plain: set[str] = set()
    if lang == "ofs":
        for r in rows:
            low = nfc_lower(r["lemma"])
            if " " in low or "-" in low:
                continue
            plain = low.translate(OFS_MACRON_TRANS)
            rpos = norm_pos(r["pos"])
            if any(c in OFS_MACRONS for c in low):
                ofs_macron_twins.setdefault((plain, rpos), set()).add(low)
            elif r["id"] in wikt_ids:
                ofs_wikt_plain.add(plain)

    entries: list[dict] = []
    with_split = 0
    with_dotted = 0
    undotted_unresolved = 0
    with_twin = 0
    uncertain_count = 0

    for r in sorted(rows, key=lambda x: x["id"]):
        eid = r["id"]
        lemma = r["lemma"]
        pos = norm_pos(r["pos"])
        clean = nfc_lower(lemma.lstrip("*"))
        is_wikt = eid in wikt_ids
        is_clark_hall = lang == "ang" and r["page"].startswith("clark-hall:")

        entry: dict = {
            "id": eid,
            "lemma": lemma,
            "pos": pos,
        }

        if " " in clean or clean.startswith("-") or clean.endswith("-"):
            entries.append(entry)
            continue

        split: str | None = None
        uncertain = False
        uncertain_reason: str | None = None

        if lang == "ang" and clean in ANG_EXPLICIT_SPLITS:
            split = ANG_EXPLICIT_SPLITS[clean]
        elif pos == "verb" and lang in VERB_PREFIXES:
            split, uncertain = find_verb_prefix_split(lang, clean, stems)
            if uncertain:
                uncertain_reason = "ambiguous verb prefix split"
            elif split is None and lang == "ang":
                split, uncertain = find_verb_prefix_split(lang, strip_dots(clean), ang_undotted_stems)
                if split is not None and "ċ" not in clean and "ġ" not in clean:
                    pass
                elif split is not None:
                    # Preserve original dots when present
                    pref_len = len(split.split("+", 1)[0])
                    split = f"{clean[:pref_len]}+{clean[pref_len:]}"
                if uncertain:
                    uncertain_reason = "ambiguous verb prefix split"

        if split is None and not uncertain:
            if lang == "ang" and is_clark_hall:
                raw_split, uncertain = find_compound_split(lang, strip_dots(clean), ang_undotted_stems)
                if raw_split is not None:
                    # Preserve original dot positions from `clean` while inserting `+` boundaries
                    out_parts = []
                    cursor = 0
                    for part in raw_split.split("+"):
                        plen = len(part)
                        if part == "ġe" and clean[cursor:cursor + plen] == "ge":
                            out_parts.append("ġe")
                        else:
                            out_parts.append(clean[cursor:cursor + plen])
                        cursor += plen
                    split = "+".join(out_parts)
            elif not is_wikt or (lang in ("non", "ang") and len(clean) >= 7):
                split, uncertain = find_compound_split(lang, clean, stems)
            if uncertain:
                uncertain_reason = "ambiguous compound split"

        # Old English nominal prefix/element fallback for attested bound forms (e.g. twi-, riht+sċrīfend, -hām)
        if lang == "ang" and split is None and not uncertain:
            if clean.startswith("twi") and len(clean) >= 7 and (clean[3:] in stems or strip_dots(clean[3:]) in ang_undotted_stems):
                split = f"twi+{clean[3:]}"
            elif clean.endswith("hām") and len(clean) >= 7 and clean != "hām" and not clean.endswith("ġehām"):
                split = f"{clean[:-3]}+hām"
            elif clean.startswith("riht") and clean[4:].startswith(("sċrīf", "scrīf")):
                split = f"riht+{clean[4:]}"

        if split is not None:
            entry["split"] = split
            with_split += 1

        # Old English Clark Hall dot transfer and unresolved check
        if lang == "ang" and (is_clark_hall or (not is_wikt and "ċ" not in clean and "ġ" not in clean)):
            if clean in ANG_EXPLICIT_SPLITS:
                dotted = ANG_EXPLICIT_SPLITS[clean]
            else:
                parts = (split or clean).split("+")
                dotted_parts = [transfer_ang_dots_to_part(p, ang_dotted_map) for p in parts]
                dotted = "+".join(dotted_parts)
            if "ċ" in dotted or "ġ" in dotted:
                entry["dotted"] = dotted
                with_dotted += 1
            if has_unresolved_ang_dots(dotted):
                entry["undotted"] = True
                undotted_unresolved += 1

        # Old Frisian unique macron twin: require same POS, length >= 3, and no Wiktionary plain short-vowel entry.
        if (
            lang == "ofs"
            and len(clean) >= 3
            and not any(c in OFS_MACRONS for c in clean)
            and clean not in ofs_wikt_plain
        ):
            twins = ofs_macron_twins.get((clean, pos), set())
            if len(twins) == 1:
                entry["twin_macroned"] = next(iter(twins))
                with_twin += 1

        if uncertain:
            entry["uncertain"] = True
            entry["uncertain_reason"] = uncertain_reason or "ambiguous split"
            uncertain_count += 1

        entries.append(entry)

    return {
        "format_version": 1,
        "language": lang,
        "stats": {
            "total_active": len(entries),
            "with_split": with_split,
            "with_dotted": with_dotted,
            "undotted_unresolved": undotted_unresolved,
            "with_twin_macroned": with_twin,
            "uncertain": uncertain_count,
        },
        "entries": entries,
    }


def main() -> None:
    for lang in LANGUAGES:
        doc = export_language(lang)
        out_path = DATA_DIR / f"pronunciation-hints-{lang}.json"
        out_path.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"Wrote {out_path.relative_to(ROOT)}: {doc['stats']}")


if __name__ == "__main__":
    main()
