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

CONTENT_POS = {"noun", "adj", "verb", "adv", "name"}

# Verb prefixes (longest matching prefix wins; double prefixes allowed when remainder is a real stem).
VERB_PREFIXES = {
    "ang": (
        "under", "ofer", "fore", "ymbe", "wiþ", "for", "mis", "ymb",
        "æt", "be", "ġe", "ge", "on", "tō", "oþ", "of", "un", "ā",
    ),
    "got": (
        "faura", "faur", "ufar", "ana", "and", "dis", "fra", "miþ",
        "af", "at", "bi", "du", "ga", "in", "uf", "us",
    ),
    "non": ("ú", "ó"),
    "gem-pro": (
        "furi", "umbi", "ana", "and", "fra", "af", "bi", "ga", "in", "uz",
    ),
}

# Non-verb prefixes split only when the remainder is a real stem (or nested prefix + stem).
NOMINAL_PREFIXES = {
    "ang": ("un", "fore", "for", "be", "ġe", "ge", "ā", "on", "tō"),
    "got": ("ga", "bi", "fra"),
    "non": ("ú", "ó"),
}

# Words where an apparent prefix is part of the root or otherwise must not be split.
PREFIX_EXCLUDE_WORDS = {
    "ang": {
        "under", "unnan", "unne", "unc", "uncer", "unor",
        "ġeorn", "ġeong", "ġeard", "ġeoguþ", "ġeolu", "ġēar", "ġeofon", "ġeond",
        "ġefan", "ġerela", "ġelagu", "ġemǣnelīċ", "ġemǣnsċipe",
        "georn", "geong", "geard", "geoguþ", "geolu", "gear", "geofon", "geond",
        "beorgan", "bendan", "berstan", "ġelpan", "ācsian",
        "āfor", "ānett", "formest",
        "bearm", "beall", "bearg", "bearu", "beald", "bealdor", "bealu", "bearce", "beorc",
        "ġealdor", "ġeofen",
    },
    "got": {
        "gabei", "gabigs", "gabigaba", "gaits", "gaitein", "garda",
        "gastigōdei", "gastigōþs", "gaggan", "bindan", "bidjan", "fraþjan",
        "frauja", "fram", "framis", "framwairþis", "framwigis", "abiaþar",
    },
    "non": {
        "úfr", "óflunarmaðr", "úffúinn", "tiltala", "úróast",
    },
    "gem-pro": {
        "ganganą", "bindaną", "bidjaną", "gawjaną",
    },
}

# Inflectional/derivational endings and non-compound lookalikes excluded from right-hand compound stems.
SUFFIX_EXCLUDE_RIGHT = {
    "non": {"inn", "andi", "ari", "ing", "ung", "úfr", "umb", "um", "ið", "að", "nað", "ala"},
    "ofs": {
        "en", "er", "ia", "gia", "tia", "ing", "ting", "ser", "fa", "os", "is", "as", "an", "on",
        "ere", "ria", "lia", "nia", "sia", "ila", "wel", "her", "der", "ter", "ner", "ler",
        "erlik", "serlik", "eria", "ursia", "tere", "ened", "mere",
    },
    "ang": {"en", "er", "ig", "iġ", "nes", "ness", "ing", "ung", "ed", "od", "an", "on", "um"},
    "gem-pro": {"þiz", "ingaz", "ungō", "janą", "ōną", "ēną", "aną"},
    "got": {"ins", "eis", "sa", "af", "in", "us", "du", "bi"},
}

OFS_ALLOWED_SHORT_RIGHT = {
    "hus", "hūs", "fot", "fōt", "bok", "bōk", "dag", "man", "mon", "rad", "rēd", "red",
    "lan", "land", "sē", "dōm", "dom", "hof", "hōf", "sperne",
    "lik", "līk", "las", "lās", "los", "lōs", "sum", "ben", "bēn", "raf", "rāf",
    "falle", "wedene", "meithe",
}
ANG_ALL_VOWELS = set("aeiouyæāēīōūȳǣ")
# Short-diphthong lookalikes where be-/ġe- + vowel splits a root diphthong (ea/eo).
ANG_DIPHTHONG_NEXT_VOWELS = set("ao")

SHORT_STEMS = {
    "ang": {"sǣ", "ēa", "īe", "ā", "fē", "gē", "sē", "dō", "gā", "ōs", "īs", "ūr"},
    "non": {"fé", "sæ", "bý", "tré", "ár", "ór", "ís", "ós", "úr", "ær", "æ"},
    "got": {"sa", "af", "in", "us", "du", "bi"},
    "gem-pro": {"sī", "fō", "hō"},
    "ofs": {"fē", "ā", "ē", "ī", "ō", "ū", "os", "sē"},
}

ANG_NON_PREFIX_GE_ROOTS = {
    "ġeorn", "ġeong", "ġeard", "ġeoguþ", "ġeolu", "ġēar", "ġeofon", "ġeond",
    "ġefan", "ġerela", "ġelagu",
    "georn", "geong", "geard", "geoguþ", "geolu", "gear", "geofon", "geond",
    "gefan", "gerela", "gelagu",
}

# Verified non-affricate Old English /gg/ stems (Campbell 1959, sec. 439; Hogg 1992, sec. 7.17-7.18).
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

ANG_NO_DOT_WORDS = {"beġānnes"}

# Verified Old English undotted compound words with c+g or nc+g boundaries.
# Keep split strictly to the lemma's own letters (no added dots inside split).
ANG_EXPLICIT_SPLITS = {
    "beġānnes": ("be+ġān+nes", None),
    "beġinnan": ("be+ġinnan", None),
    "beġangol": ("be+ġangol", None),
    "beġbēam": ("beġ+bēam", None),
    "geonlīcung": ("ge+on+līcung", "ġe+on+līcung"),
    "sceadwiġ": ("sceadw+iġ", None),
    "blæcgymm": ("blæc+gymm", "blæc+ġymm"),
    "folcgetrum": ("folc+getrum", "folc+ġetrum"),
    "hrǣcgebræc": ("hrǣc+gebræc", "hrǣc+ġebræc"),
    "lācgeofa": ("lāc+geofa", "lāc+ġeofa"),
    "mearcgemot": ("mearc+gemot", "mearc+ġemōt"),
    "munucgegyrela": ("munuc+gegyrela", "munuc+ġegyrela"),
    "oferbæcgetēung": ("ofer+bæc+getēung", "ofer+bæc+ġetēung"),
    "relicgang": ("relic+gang", "relic+gang"),
    "scancgebeorg": ("scanc+gebeorg", "scanc+ġebeorg"),
    "scancgegirela": ("scanc+gegirela", "scanc+ġegirela"),
    "scuccgyld": ("scucc+gyld", "scucc+gyld"),
    "sincgewæge": ("sinc+gewæge", "sinc+ġewæge"),
    "sincgim": ("sinc+gim", "sinc+ġim"),
    "badimyncgtun": ("badimyncg+tun", "badimyncg+tūn"),
}

# Verified Old English palatal ċġ stems/elements (Campbell 1959, sec. 427; Hogg 1992, sec. 7.16).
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
    return raw_pos.strip().lower()


def strip_dots(s: str) -> str:
    return nfc_lower(s).translate(ANG_DOT_TRANS)


def load_active_rows(lang: str) -> list[dict[str, str]]:
    with (IDS_DIR / f"{lang}.tsv").open(encoding="utf-8") as f:
        return [r for r in csv.DictReader(f, delimiter="\t") if r["state"] == "active"]


def load_wikt_ids(lang: str) -> set[str]:
    doc = json.loads((DATA_DIR / f"pronunciation-{lang}.json").read_text(encoding="utf-8"))
    return {e["id"] for e in doc["entries"]}


def is_usable_stem(lang: str, lemma: str, pos: str, *, for_right: bool = False) -> bool:
    p = norm_pos(pos)
    if p not in CONTENT_POS:
        # Allow OFS 'x' (Richthofen unspecified POS) only for length >= 4 stems.
        if not (lang == "ofs" and p == "x" and len(nfc_lower(lemma.lstrip("*"))) >= 4):
            return False
    clean = nfc_lower(lemma.lstrip("*"))
    if not clean or " " in clean or "-" in clean or "+" in clean:
        return False
    if for_right and clean in SUFFIX_EXCLUDE_RIGHT.get(lang, set()):
        return False
    if for_right and lang == "ofs":
        if norm_pos(pos) == "x":
            return clean in OFS_ALLOWED_SHORT_RIGHT
        if len(clean) == 3 and clean not in OFS_ALLOWED_SHORT_RIGHT:
            return False
    if len(clean) >= 3:
        return True
    return (not for_right) and clean in SHORT_STEMS.get(lang, set())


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


def _match_prefix_chain(
    clean: str,
    prefixes: tuple[str, ...],
    stems: set[str],
    lang: str,
    allow_double: bool = True,
    is_verb_mode: bool = True,
) -> list[str]:
    matches: list[str] = []
    for pref in prefixes:
        if not clean.startswith(pref):
            continue
        rest = clean[len(pref):]
        if len(rest) < 3:
            continue
        # Refuse OE nominal be-/ġe-/ge- before short a/o in short words (splits ea/eo root diphthongs).
        if (
            lang == "ang"
            and not is_verb_mode
            and pref in ("be", "ġe", "ge")
            and rest[0] in ANG_DIPHTHONG_NEXT_VOWELS
            and len(clean) <= 7
        ):
            continue
        if (
            lang == "ang"
            and not is_verb_mode
            and pref in ("be", "ġe", "ge")
            and rest[0] in ANG_ALL_VOWELS
            and len(rest) < 4
        ):
            continue
        nested_matches: list[str] = []
        if allow_double:
            for pref2 in prefixes:
                if not rest.startswith(pref2):
                    continue
                rest2 = rest[len(pref2):]
                if len(rest2) >= 3 and rest2 in stems:
                    nested_matches.append(f"{pref}+{pref2}+{rest2}")
        if nested_matches:
            matches.extend(nested_matches)
        elif rest in stems:
            matches.append(f"{pref}+{rest}")
    return matches


def find_prefix_split(
    lang: str,
    clean: str,
    pos: str,
    stems: set[str],
    *,
    is_verb_mode: bool,
) -> tuple[str | None, bool]:
    if clean in PREFIX_EXCLUDE_WORDS.get(lang, set()):
        return None, False
    prefixes = VERB_PREFIXES.get(lang, ()) if is_verb_mode else NOMINAL_PREFIXES.get(lang, ())
    if not prefixes:
        return None, False
    matches = _match_prefix_chain(clean, prefixes, stems, lang, allow_double=True, is_verb_mode=is_verb_mode)
    if not matches:
        return None, False
    best_pref_len = max(len(m.split("+", 1)[0]) for m in matches)
    longest = sorted({m for m in matches if len(m.split("+", 1)[0]) == best_pref_len})
    if len(longest) == 1:
        return longest[0], False
    return None, True


def find_compound_split(
    lang: str,
    clean: str,
    left_stems: set[str],
    right_stems: set[str],
) -> tuple[str | None, bool]:
    if len(clean) < 5:
        return None, False

    # Old English three-part A + ge + B (prefer over A + geB unless geB is a non-prefixed root).
    if lang == "ang":
        ge_cands: set[str] = set()
        for i in range(3, len(clean) - 4):
            a = clean[:i]
            if a not in left_stems:
                continue
            for mid in ("ġe", "ge"):
                if clean.startswith(mid, i):
                    tail = clean[i:]
                    if tail in ANG_NON_PREFIX_GE_ROOTS:
                        continue
                    b = clean[i + len(mid):]
                    if len(b) >= 3 and b in right_stems:
                        ge_cands.add(f"{a}+{mid}+{b}")
        if len(ge_cands) == 1:
            return next(iter(ge_cands)), False
        if len(ge_cands) > 1:
            return None, True

    candidates: set[str] = set()

    # Two-part split A + B and Old Norse linking -s- (As + B).
    for i in range(2, len(clean) - 1):
        a = clean[:i]
        b = clean[i:]
        if a in left_stems and b in right_stems:
            candidates.add(f"{a}+{b}")
        if lang == "non" and b.startswith("s") and len(b) >= 4 and a in left_stems and b[1:] in right_stems:
            candidates.add(f"{a}s+{b[1:]}")

    if len(candidates) == 1:
        return next(iter(candidates)), False
    if len(candidates) > 1:
        return None, True
    return None, False


def _combine_sources(sources: set[str]) -> str | None:
    if not sources:
        return None
    if len(sources) == 1:
        return next(iter(sources))
    return "mixed"


def transfer_ang_dots_to_part(part: str, dotted_map: dict[str, str]) -> tuple[str, set[str]]:
    low = nfc_lower(part)
    sources: set[str] = set()
    if "ċ" in low or "ġ" in low:
        return low, {"lemma"}
    if low in ANG_VELAR_GG_WORDS:
        return low, sources
    if low == "ge":
        return "ġe", {"rule"}
    if low in dotted_map:
        return dotted_map[low], {"wiktionary"}
    # Apply verified ċġ palatal stems (Campbell 1959, sec. 427; Hogg 1992, sec. 7.16).
    for plain, dotted in ANG_CG_PALATAL_REPLACEMENTS:
        if low == plain:
            return dotted, {"hand-list"}
        if low.endswith(plain) and len(low) > len(plain):
            return low[:-len(plain)] + dotted, {"hand-list"}
    # Apply unambiguous sc/scr + front vowel rule (Campbell 1959, sec. 440; Hogg 1992, sec. 7.37).
    if low.startswith("scr") and len(low) >= 5 and any(ch in ANG_FRONT_VOWELS for ch in low[3:4]):
        return "sċr" + low[3:], {"rule"}
    if low.startswith("sc") and len(low) >= 4 and low[2:3] in ("i", "ī", "e", "ē", "æ", "ǣ", "y", "ȳ"):
        return "sċ" + low[2:], {"rule"}
    return low, sources


def has_unresolved_ang_dots(text: str) -> bool:
    plain = nfc_lower(text).replace("+", "")
    if plain in ANG_VELAR_GG_WORDS:
        return False
    for m in re.finditer(r"cg", plain):
        start = m.start()
        if start > 0 and plain[start - 1] == "n":
            continue
        return True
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


def preserve_clean_boundaries(clean: str, raw_split: str) -> str:
    """Apply `+` positions from raw_split back onto `clean`, keeping `clean`'s exact letters."""
    parts = raw_split.split("+")
    out_parts: list[str] = []
    cursor = 0
    for part in parts:
        plen = len(part)
        out_parts.append(clean[cursor:cursor + plen])
        cursor += plen
    return "+".join(out_parts)


def export_language(lang: str) -> dict:
    rows = load_active_rows(lang)
    wikt_ids = load_wikt_ids(lang)

    all_stems: set[str] = set()
    left_stems: set[str] = set()
    right_stems: set[str] = set()

    got_name_left: set[str] = set()
    got_name_right: set[str] = set()
    for r in rows:
        lem = nfc_lower(r["lemma"].lstrip("*"))
        p = norm_pos(r["pos"])
        if p not in ("prefix", "suffix", "infix", "circumfix", "interfix", "phrase", "proverb"):
            if " " not in lem and "-" not in lem and "+" not in lem and len(lem) >= 3:
                all_stems.add(lem)
        if is_usable_stem(lang, r["lemma"], r["pos"], for_right=False):
            if not (lang == "ang" and lem == "beġ"):
                left_stems.add(lem)
        if is_usable_stem(lang, r["lemma"], r["pos"], for_right=True):
            right_stems.add(lem)
        if lang == "got" and p in ("noun", "adj", "verb") and len(lem) >= 4 and " " not in lem and "-" not in lem:
            got_name_left.add(lem)
            got_name_right.add(lem)

    # For Old Frisian compounds, also index macron-stripped stems so unmacroned compounds
    # like stenhus / breidhus split cleanly and refuse instead of guessing short vowels.
    if lang == "ofs":
        for s in list(left_stems):
            plain = s.translate(OFS_MACRON_TRANS)
            if len(plain) >= 3:
                left_stems.add(plain)
        for s in list(right_stems):
            plain = s.translate(OFS_MACRON_TRANS)
            if len(plain) >= 3 and plain not in SUFFIX_EXCLUDE_RIGHT["ofs"]:
                right_stems.add(plain)

    # For Old English, also index undotted stems so Clark Hall compounds split cleanly.
    ang_undotted_all: set[str] = set()
    ang_undotted_left: set[str] = set()
    ang_undotted_right: set[str] = set()
    ang_dotted_map: dict[str, str] = {}
    if lang == "ang":
        ang_dotted_map = build_undotted_to_dotted(rows)
        ang_undotted_all = {strip_dots(s) for s in all_stems}
        ang_undotted_left = {strip_dots(s) for s in left_stems if s != "beġ"}
        ang_undotted_right = {strip_dots(s) for s in right_stems}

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
        explicit_dotted: str | None = None
        uncertain = False
        uncertain_reason: str | None = None

        if lang == "ang" and clean in ANG_EXPLICIT_SPLITS:
            split, explicit_dotted = ANG_EXPLICIT_SPLITS[clean]
        elif pos == "verb" and lang in VERB_PREFIXES:
            split, uncertain = find_prefix_split(lang, clean, pos, all_stems, is_verb_mode=True)
            if uncertain:
                uncertain_reason = "ambiguous verb prefix split"
            elif split is None and lang == "ang":
                raw_split, uncertain = find_prefix_split(
                    lang, strip_dots(clean), pos, ang_undotted_all, is_verb_mode=True
                )
                if raw_split is not None:
                    split = preserve_clean_boundaries(clean, raw_split)
                elif uncertain:
                    uncertain_reason = "ambiguous verb prefix split"
        elif pos in ("noun", "adj", "adv") and lang in NOMINAL_PREFIXES:
            split, uncertain = find_prefix_split(lang, clean, pos, all_stems, is_verb_mode=False)
            if uncertain:
                uncertain_reason = "ambiguous nominal prefix split"
            elif split is None and lang == "ang":
                raw_split, uncertain = find_prefix_split(
                    lang, strip_dots(clean), pos, ang_undotted_all, is_verb_mode=False
                )
                if raw_split is not None:
                    split = preserve_clean_boundaries(clean, raw_split)
                elif uncertain:
                    uncertain_reason = "ambiguous nominal prefix split"

        if split is None and not uncertain and clean not in PREFIX_EXCLUDE_WORDS.get(lang, set()):
            if lang == "got" and pos == "name":
                split, uncertain = find_compound_split(lang, clean, got_name_left, got_name_right)
            elif lang == "ang" and is_clark_hall:
                raw_split, uncertain = find_compound_split(
                    lang, strip_dots(clean), ang_undotted_left, ang_undotted_right
                )
                if raw_split is not None:
                    split = preserve_clean_boundaries(clean, raw_split)
            elif not is_wikt or (lang in ("non", "ang") and len(clean) >= 7):
                split, uncertain = find_compound_split(lang, clean, left_stems, right_stems)
            if uncertain:
                uncertain_reason = "ambiguous compound split"

        # Old English nominal prefix/element fallback for attested bound forms.
        if lang == "ang" and split is None and not uncertain:
            if clean.startswith("twi") and len(clean) >= 7 and (
                clean[3:] in all_stems or strip_dots(clean[3:]) in ang_undotted_all
            ):
                split = f"twi+{clean[3:]}"
            elif clean.endswith("hām") and len(clean) >= 7 and clean != "hām" and not clean.endswith("ġehām"):
                split = f"{clean[:-3]}+hām"
            elif clean.startswith("riht") and clean[4:].startswith(("sċrīf", "scrīf")):
                split = f"riht+{clean[4:]}"

        if split is not None:
            entry["split"] = split
            with_split += 1

        # Old English Clark Hall dot transfer and unresolved check.
        if (
            lang == "ang"
            and clean not in ANG_NO_DOT_WORDS
            and (is_clark_hall or (not is_wikt and "ċ" not in clean and "ġ" not in clean))
        ):
            if explicit_dotted is not None:
                dotted = explicit_dotted
                dot_sources: set[str] = {"hand-list"} if ("ċ" in dotted or "ġ" in dotted) else set()
            else:
                parts = (split or clean).split("+")
                dotted_parts: list[str] = []
                dot_sources = set()
                for p in parts:
                    dp, ds = transfer_ang_dots_to_part(p, ang_dotted_map)
                    dotted_parts.append(dp)
                    dot_sources.update(ds)
                dotted = "+".join(dotted_parts)
            if "ċ" in dotted or "ġ" in dotted:
                entry["dotted"] = dotted
                combined = _combine_sources(dot_sources)
                if combined is None:
                    raise RuntimeError(f"missing dot_source for dotted entry {eid}")
                entry["dot_source"] = combined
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
