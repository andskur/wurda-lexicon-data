#!/usr/bin/env python3
"""Regression tests for pronunciation hint splits and dot attribution."""

from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"


def load_by_lemma(lang: str) -> dict[str, list[dict]]:
    doc = json.loads((DATA_DIR / f"pronunciation-hints-{lang}.json").read_text(encoding="utf-8"))
    by_lemma: dict[str, list[dict]] = {}
    for e in doc["entries"]:
        by_lemma.setdefault(e["lemma"], []).append(e)
    return by_lemma


def assert_no_split(by_lemma: dict[str, list[dict]], lang: str, lemma: str, errors: list[str]) -> None:
    entries = by_lemma.get(lemma, [])
    if not entries:
        errors.append(f"{lang} {lemma}: missing from hints")
        return
    for e in entries:
        if "split" in e:
            errors.append(f"{lang} {lemma}: unexpected split {e['split']!r}")


def assert_split(by_lemma: dict[str, list[dict]], lang: str, lemma: str, expected: str, errors: list[str]) -> None:
    entries = by_lemma.get(lemma, [])
    if not entries:
        errors.append(f"{lang} {lemma}: missing from hints")
        return
    if not any(e.get("split") == expected for e in entries):
        got = [e.get("split") for e in entries]
        errors.append(f"{lang} {lemma}: expected split {expected!r}, got {got!r}")


def assert_uncertain(by_lemma: dict[str, list[dict]], lang: str, lemma: str, errors: list[str]) -> None:
    entries = by_lemma.get(lemma, [])
    if not entries:
        errors.append(f"{lang} {lemma}: missing from hints")
        return
    if not any(e.get("uncertain") is True for e in entries):
        errors.append(f"{lang} {lemma}: expected uncertain=True, got {entries!r}")


def main() -> int:
    errors: list[str] = []
    ang = load_by_lemma("ang")
    got = load_by_lemma("got")
    non = load_by_lemma("non")
    ofs = load_by_lemma("ofs")
    pgm = load_by_lemma("gem-pro")

    # No ending-only verb false splits
    for lem in ("beorgan", "bendan", "berstan", "ġelpan", "ācsian"):
        assert_no_split(ang, "ang", lem, errors)
    assert_split(ang, "ang", "beġānnes", "be+ġān+nes", errors)
    for e in ang.get("beġānnes", []):
        if "dotted" in e:
            errors.append(f"ang beġānnes: unexpected dotted {e['dotted']!r}")
    for lem in ("gaggan", "bindan", "bidjan", "fraþjan"):
        assert_no_split(got, "got", lem, errors)
    for lem in ("ganganą", "bindaną", "bidjaną", "gawjaną", "waiþiz"):
        assert_no_split(pgm, "gem-pro", lem, errors)

    # No OE nominal be-/ġe-/ā-/for- vowel/diphthong false splits
    for lem in (
        "bearm", "beall", "bearg", "bearu", "beald", "bealdor", "bealu", "bearce", "beorc",
        "ġealdor", "ġeofen", "āfor", "ānett", "formest",
    ):
        assert_no_split(ang, "ang", lem, errors)

    # No suffix-as-compound false splits
    for lem in ("fallinn", "enginn", "dróttinn", "umbreyta", "úfr", "óflunarmaðr", "úffúinn", "tiltala", "úróast"):
        assert_no_split(non, "non", lem, errors)
    assert_no_split(got, "got", "abiaþar", errors)
    assert_split(got, "got", "þiudareiks", "þiuda+reiks", errors)
    assert_split(ang, "ang", "beġinnan", "be+ġinnan", errors)
    assert_split(ang, "ang", "beġangol", "be+ġangol", errors)
    assert_split(ang, "ang", "beġbēam", "beġ+bēam", errors)
    assert_split(ang, "ang", "geonlīcung", "ge+on+līcung", errors)
    assert_split(ang, "ang", "sceadwiġ", "sceadw+iġ", errors)
    assert_split(ang, "ang", "ġeendung", "ġe+endung", errors)
    assert_split(ang, "ang", "ġeearnung", "ġe+earnung", errors)
    assert_split(ang, "ang", "ġeandweard", "ġe+andweard", errors)
    assert_split(ang, "ang", "ġeāgen", "ġe+āgen", errors)
    assert_split(ang, "ang", "beæftan", "be+æftan", errors)
    for lem in (
        "kostia", "fergia", "gaten", "keiser", "schatting",
        "fadere", "festere", "haldere", "lageria", "bedelia", "wernia", "wissia",
        "krawel", "wigila", "wether", "mother",
        "beteria", "gadursia", "slatere", "herened", "palmere",
    ):
        assert_no_split(ofs, "ofs", lem, errors)
    assert_split(ofs, "ofs", "faderlik", "fader+lik", errors)
    assert_split(ofs, "ofs", "hinderlik", "hinder+lik", errors)
    assert_split(ofs, "ofs", "keiserlik", "keiser+lik", errors)
    assert_split(ofs, "ofs", "kranklik", "krank+lik", errors)
    assert_split(ofs, "ofs", "frowlik", "frow+lik", errors)
    assert_split(ofs, "ofs", "langsum", "lang+sum", errors)
    assert_split(ofs, "ofs", "husraf", "hus+raf", errors)
    assert_split(ofs, "ofs", "noseben", "nose+ben", errors)
    assert_split(ofs, "ofs", "skulderben", "skulder+ben", errors)
    assert_split(ofs, "ofs", "wisdom", "wis+dom", errors)
    assert_split(ofs, "ofs", "aindom", "ain+dom", errors)
    assert_split(ofs, "ofs", "mūsfalle", "mūs+falle", errors)
    assert_split(ofs, "ofs", "bernwedene", "bern+wedene", errors)
    assert_split(ofs, "ofs", "ervemeithe", "erve+meithe", errors)
    assert_uncertain(non, "non", "fornyrðislag", errors)

    # Required clean splits
    assert_split(ang, "ang", "forecuman", "fore+cuman", errors)
    assert_split(ang, "ang", "forelǣdan", "fore+lǣdan", errors)
    assert_split(ang, "ang", "tōdōn", "tō+dōn", errors)
    assert_split(ang, "ang", "ongān", "on+gān", errors)
    assert_split(ang, "ang", "onhōn", "on+hōn", errors)
    assert_split(ang, "ang", "tōfōn", "tō+fōn", errors)
    assert_split(ang, "ang", "unfæst", "un+fæst", errors)
    assert_split(ang, "ang", "norþġemǣre", "norþ+ġe+mǣre", errors)
    assert_split(ang, "ang", "brēostgebeorh", "brēost+ge+beorh", errors)
    assert_split(got, "got", "miþgaswiltan", "miþ+ga+swiltan", errors)
    assert_split(non, "non", "úfenginn", "ú+fenginn", errors)
    assert_split(non, "non", "úfallinn", "ú+fallinn", errors)
    assert_split(non, "non", "úfróðr", "ú+fróðr", errors)
    assert_split(non, "non", "úfrœði", "ú+frœði", errors)
    assert_split(ofs, "ofs", "fotsperne", "fot+sperne", errors)
    assert_split(ofs, "ofs", "stenhus", "sten+hus", errors)
    assert_split(ofs, "ofs", "breidhus", "breid+hus", errors)

    # Dotted entry keeps split free of added dots and carries accurate dot_source
    for e in ang.get("brēostgebeorh", []):
        if e.get("dotted") != "brēost+ġe+beorh":
            errors.append(f"ang brēostgebeorh: expected dotted 'brēost+ġe+beorh', got {e.get('dotted')!r}")
        if e.get("dot_source") != "rule":
            errors.append(f"ang brēostgebeorh: expected dot_source 'rule', got {e.get('dot_source')!r}")

    # Verify all dot_source labels are populated accurately
    ang_doc = json.loads((DATA_DIR / "pronunciation-hints-ang.json").read_text(encoding="utf-8"))
    dot_sources = {e.get("dot_source") for e in ang_doc["entries"] if "dotted" in e}
    for required in ("lemma", "wiktionary", "rule", "hand-list"):
        if required not in dot_sources:
            errors.append(f"ang dot_source missing expected value {required!r} (got {dot_sources!r})")

    if errors:
        print(f"FAIL ({len(errors)}):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print("OK all pronunciation hint regression tests passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
