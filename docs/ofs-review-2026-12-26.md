# Old Frisian Lexicon Release Review (`2026.12.26-1`)

This file records the release-mode build of the Old Frisian (`ofs`) lexicon pack and what the build reports. No item is marked as `reviewed` or `verified` by a person. Every fact stays `imported` and names its source.

## Release-mode build

- **Command:** the command in [old-frisian-preview.md](old-frisian-preview.md) with `--mode release`
- **Minimum SDK:** `0.12.0`, the version of `wurda` that is planned to add Old Frisian. Check it against the real version before signing.
- **Pack size:** `919,190` bytes, limit `5,000,000`
- **Pack SHA-256 (two builds, identical):** `aa63acb98e23f48e03b0079790e97d2e78a84a80123d6504c8b20d3757b49bb0`
- **Counts:** `9,033` entries, `10,536` senses, `2,981` form rows, `0` blocking errors
- **Stable IDs:** `ids/ofs.tsv` holds `9,034` IDs: one for every entry, and `ofs/entry-1`, which leads to `ofs/kombu-1`.

`config/ofs.toml` has `fail_on_unexplained_form_differences = false`, so the 97 differences below are reported and do not stop the build. They are all listed or counted here.

## Where the words come from

- Richthofen (1840): `6,337` entries of their own, and `349` articles that join a Wiktionary entry.
- The family trees of Wiktionary's Proto-Germanic and Proto-West Germanic pages: `2,078` entries of their own, and `1,471` words that join another entry.
- The other entries come from Wiktionary's Old Frisian pages.
- The page `ᚳᚩᛒᚢ` is a word in runes. It is a rune spelling of `kombu` "comb" and not an entry of its own.

## Look-alike ancestors

Some ancestor pages hold two words of the same spelling. The word list is checked against the page for each of them, so that an Old Frisian word has the meaning of the word that lists it. This changed `heva` "to lift", `wicht` "weight", `siā` "retainer, warrior" and the ancestor of `fāch` "hostile", split `barm` "lap; bosom" from `barm`, `berm` "border, edge; bank", and added `brōk` "brook, stream; marsh" and `ēwe`, `ē`, `ā` "law".

With `link_homographs = true`, `52` links go to the Proto-Germanic homograph that lists the Old Frisian word or has the meaning of the link. All of them were read one by one against the meanings of both words.

## Table cells where Wiktionary and the Morphology engine differ (`97` in `54` entries)

The pack stores the form of Wiktionary in all of them.

### Past participle with `e-` (`50`)

Wiktionary gives the participle with and without the prefix `e-`. The engine makes only the form without it.

| Entry | Class | Wiktionary | Engine |
| --- | --- | --- | --- |
| `ofs/andbinda-1` | `verb.st` | andbunden, eandbunden | andbunden |
| `ofs/askia-1` | `verb.wk.2` | eāskad, āskad | āskad |
| `ofs/besluta-1` | `verb.st` | besleten, ebesleten | besleten |
| `ofs/bida-1` | `verb.st` | biden, ebiden | biden |
| `ofs/bidda-1` | `verb.st` | beden, ebeden | beden |
| `ofs/bifiuchta-1` | `verb.st` | bifuchten, ebifuchten | bifuchten |
| `ofs/biliaga-1` | `verb.st` | bilegen, ebilegen | bilegen |
| `ofs/biliva-1` | `verb.st` | biliven, ebiliven | biliven |
| `ofs/biswera-1` | `verb.st` | bisweren, ebisweren | bisweren |
| `ofs/bita-1` | `verb.st` | biten, ebiten | biten |
| `ofs/blika-1` | `verb.st` | bliken, ebliken | bliken |
| `ofs/blixenia-1` | `verb.wk.1` | blixenied, eblixenied | blixenied |
| `ofs/breda-1` | `verb.st` | brēden, ebrēden | brēden |
| `ofs/bruka-1` | `verb.st` | breken, ebreken | breken |
| `ofs/davia-1` | `verb.wk.2` | dāvad, edāvad | dāvad |
| `ofs/dela-1` | `verb.wk.1` | dēled, edēled | dēled |
| `ofs/drinka-1` | `verb.st` | drunken, edrunken | drunken |
| `ofs/driva-1` | `verb.st` | driven, edriven | driven |
| `ofs/geia-1` | `verb.wk.1` | egēied, gēied | gēied |
| `ofs/heligia-1` | `verb.wk.2` | ehēligad, hēligad | hēligad |
| `ofs/hera-2` | `verb.wk.1` | ehēred, hēred | hēred |
| `ofs/ielda-1` | `verb.st` | egulden, gulden | gulden |
| `ofs/ivenia-1` | `verb.wk.2` | eivenad, ivenad | ivenad |
| `ofs/jeta-1` | `verb.st` | ejeten, jeten | jeten |
| `ofs/jeva-1` | `verb.st` | ejeven, jeven | jeven |
| `ofs/kapia-1` | `verb.wk.2` | ekāpad, kāpad | kāpad |
| `ofs/lagia-1` | `verb.wk.2` | elagad, lagad | lagad |
| `ofs/litha-1` | `verb.st` | elithen, lithen | lithen |
| `ofs/lovia-1` | `verb.wk.2` | elovad, lovad | lovad |
| `ofs/luka-1` | `verb.st` | eleken, leken | leken |
| `ofs/luvia-1` | `verb.wk.2` | eluvad, luvad | luvad |
| `ofs/makia-1` | `verb.wk.2` | emakad, makad | makad |
| `ofs/mitha-1` | `verb.st` | emithen, mithen | mithen |
| `ofs/nima-1` | `verb.st` | enimen, nimen | nimen |
| `ofs/nithawerpa-1` | `verb.st` | enithawurpen, nithawurpen | nithawurpen |
| `ofs/sia-1` | `verb.st` | esien, sien | sien |
| `ofs/skera-1` | `verb.st` | eskeren, skeren | skeren |
| `ofs/skriva-1` | `verb.st` | eskriven, skriven | skriven |
| `ofs/slepa-1` | `verb.st` | eslēpen, slēpen | slēpen |
| `ofs/sluta-1` | `verb.st` | esleten, sleten | sleten |
| `ofs/snitha-1` | `verb.st` | esnithen, snithen | snithen |
| `ofs/spreka-1` | `verb.st` | espreken, spreken | spreken |
| `ofs/swella-1` | `verb.st` | eswullen, swullen | swullen |
| `ofs/swera-1` | `verb.st` | esweren, sweren | sweren |
| `ofs/swigia-1` | `verb.wk.2` | eswigad, swigad | swigad |
| `ofs/thiania-1` | `verb.wk.2` | ethiānad, thiānad | thiānad |
| `ofs/tiuna-1` | `verb.wk.1` | etiūned, tiūned | tiūned |
| `ofs/wakia-1` | `verb.wk.2` | ewakad, wakad | wakad |
| `ofs/werpa-1` | `verb.st` | ewurpen, wurpen | wurpen |
| `ofs/wunia-1` | `verb.wk.2` | ewunad, wunad | wunad |

### Vowel length (`47` cells in `4` entries)

The headword line and the table of these pages do not mark the same vowels as long.

| Entry | Class | Cells | Example in Wiktionary's table | Engine |
| --- | --- | ---: | --- | --- |
| `ofs/kriusgia-1` | `verb.wk.2` | 16 | kriusga | kriūsga |
| `ofs/seka-1` | `verb.wk.1` | 15 | sēkden | sekden |
| `ofs/alond-1` | `noun.a.n` | 8 | alond | ālond |
| `ofs/knif-1` | `noun.a.m` | 8 | knifa, knifar | knīfa, knīfar |

## Not in the pack

- `353` table cells of `24` entries were skipped. In `352` the tags do not say clearly which cell it is, mostly in tables of pronouns and determiners. The last one is the table of `ofs/abba-1`, whose stem in `-a` does not fit its endings.
- `470` Wiktionary words have no inflection class, so they have no table.
- Words that only Richthofen or a family tree has get no table, because neither says how the word is inflected.
