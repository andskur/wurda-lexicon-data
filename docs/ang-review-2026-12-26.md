# Old English Lexicon Release Review (`2026.12.26-1`)

This file records the release-mode build of the Old English (`ang`) lexicon pack and what the build reports. No item is marked as `reviewed` or `verified` by a person. Every resolved fact stays `imported` and names its source.

## Release-mode build

- **Command:** the command in [old-english-preview.md](old-english-preview.md) with `--mode release`
- **Minimum SDK:** `0.11.0`
- **Pack size:** `6,926,116` bytes, limit `7,000,000` for this language
- **Pack SHA-256 (two builds, identical):** `e98392c497e488ca8d27b9da23a3214b66a0af3e851d194973a80c105f1273f6`
- **Counts:** `34,523` entries, `52,244` senses, `314,987` form rows, `0` blocking errors
- **Stable IDs:** `ids/ang.tsv` holds all `34,523` IDs. A second build adds none.

## The 73 findings of the preview build

All rules are in [config/ang-resolutions.toml](../config/ang-resolutions.toml), each with a source, a place in it and a reason.

- **17 headwords without a rune spelling.** Fifteen are abbreviations of manuscripts such as `aƀƀ` and `⁊`, which stand for a word and do not spell its sounds. Two are Latin words with `q`, for which the futhorc has no sign (`reliquias`, `reliquiasōcn`). The words stay in the dictionary.
- **56 links that fit more than one entry.** `51` go to the entry that the etymology means, by its gloss, its part of speech, or because Wiktionary has only one entry of that spelling. `5` are left out, because the etymology does not settle them.
- **Two nouns `stēor`.** They share a page, a part of speech and an etymology number. Both are entries now, `ang/steor-2` "rudder" and `ang/steor-3` "steering". The preview build held them back and showed only the word of Clark Hall.

| Entry | Word in its etymology | Link |
| --- | --- | --- |
| `ang/ablysian-1` | blysċan | `ang/blyscan-1` |
| `ang/aer-5` | ǣr | left out |
| `ang/agen-2` | onġēan | `ang/ongean-1` |
| `ang/agen-4` | onġēan | `ang/ongean-1` |
| `ang/agen-5` | onġēan | `ang/ongean-2` |
| `ang/aglac-1` | ācol | `ang/acol-1` |
| `ang/ang-1` | ange | `ang/ange-1` |
| `ang/cippian-1` | ċipp | `ang/cipp-1` |
| `ang/costian-1` | cost | `ang/cost-2` |
| `ang/cuppe-1` | copp | `ang/copp-1` |
| `ang/dwaes-1` | dysiġ | `ang/dysig-1` |
| `ang/dwaes-2` | dysiġ | `ang/dysig-1` |
| `ang/fleard-1` | flāh | `ang/flah-1` |
| `ang/forcippian-1` | ċipp | `ang/cipp-1` |
| `ang/fruma-1` | for | `ang/for-3` |
| `ang/full-4` | full | `ang/full-2` |
| `ang/fysan-1` | fūs | left out |
| `ang/gaelan-1` | *gāl | `ang/gal-2` |
| `ang/geaflas-1` | ġeagl | `ang/geagl-2` |
| `ang/gelome-1` | lama | `ang/lama-1` |
| `ang/genge-2` | genġe | left out |
| `ang/gydda-2` | gydda | left out |
| `ang/haeftan-1` | hæft | left out |
| `ang/heald-1` | heald | `ang/heald-2` |
| `ang/hold-1` | heald | `ang/heald-2` |
| `ang/hund-4` | hund | `ang/hund-2` |
| `ang/ieg-1` | ēa | `ang/ea-2` |
| `ang/lareow-1` | þēow | `ang/theow-2` |
| `ang/liefan-1` | lēaf | `ang/leaf-2` |
| `ang/liefan-2` | lēof | `ang/leof-1` |
| `ang/lysu-1` | lyswen | `ang/lyswen-1` |
| `ang/lysu-1` | lēas | `ang/leas-2` |
| `ang/lysu-2` | lyswen | `ang/lyswen-1` |
| `ang/lysu-2` | lēas | `ang/leas-2` |
| `ang/ne-5` | ne | `ang/ne-3` |
| `ang/notu-1` | nytt | `ang/nytt-2` |
| `ang/regn-2` | reġnian | `ang/regnian-1` |
| `ang/sam-3` | same | `ang/same-1` |
| `ang/stefna-1` | stemn | `ang/stemn-1` |
| `ang/sum-1` | same | `ang/same-1` |
| `ang/teag-1` | tēon | `ang/teon-2` |
| `ang/thurh-2` | þurh | `ang/thurh-1` |
| `ang/umbor-1` | byre | `ang/byre-1` |
| `ang/under-2` | under | `ang/under-1` |
| `ang/under-3` | under | `ang/under-1` |
| `ang/utlaga-1` | lagu | `ang/lagu-2` |
| `ang/waefer-1` | wafian | `ang/wafian-2` |
| `ang/wis-1` | wīse | `ang/wise-2` |
| `ang/wist-1` | wist | `ang/wist-2` |
| `ang/wist-1` | wesan | `ang/wesan-1` |
| `ang/with-1` | wiþer | `ang/wither-1` |
| `ang/with-2` | wiþer | `ang/wither-1` |
| `ang/with-3` | wiþ | `ang/with-2` |
| `ang/wither-2` | wiþer | `ang/wither-1` |
| `ang/wregan-1` | wrōht | `ang/wroht-1` |
| `ang/wyrgan-1` | wearg | `ang/wearg-1` |

## Table cells where Wiktionary and the Morphology engine differ (`33,967` in `5,223` entries)

The pack stores the form of Wiktionary in all of them.

| Cells | Entries | Kind |
| ---: | ---: | --- |
| `15,152` | `3,193` | **Wiktionary has more forms.** The engine's form is one of them. |
| `14,153` | `2,428` | **Another form.** Shortened endings of the present tense (`oferbȳġþ` for `oferbūgeþ`), a dropped middle vowel (`māmres` for `māmores`), `h` before a vowel (`ġenōgum` for `ġenōhum`), a doubled consonant (`nēodfullan`). |
| `2,749` | `657` | **The same letters, other marks.** A dot or a length mark differs (`oferfylge` for `oferfylġe`). |
| `492` | `167` | **Some forms agree, some do not.** |
| `1,421` | `1,254` | **The engine gives no form,** because the class needs principal parts that the page does not list. |

## Records that are not in the pack

- `132` pages have no part of speech that the dictionary carries (`86` letters and signs, `27` phrases, `4` prepositional phrases, `3` articles, `2` proverbs) or no English meaning (`10`).
- `157` table cells were skipped: a table of another part of speech on the page, or a broken cell.
- `777` entries have a Wiktionary table that the engine cannot make itself. The stored table is used.
- `408` articles of Clark Hall could not be read, and `954` of his cross references could not be tied to a word. `clark-hall-report.json` lists them.

## Links to Proto-Germanic words with homographs

`33` more links, in `32` words, are decided by the build (`link_homographs` in `config/ang.toml`): the homograph that lists the Old English word among its descendants, or else the one with the meaning that the link gives. All were read one by one against the meanings of the homographs. Examples: `ang/hebban-1` ("to lift, raise") leads to `gem-pro/habjana-2` ("to lift, heave"), `ang/loga-1` ("liar") to `gem-pro/lugo-1` ("liar") and `ang/wesan-2` ("to consume or feast") to `gem-pro/wesana-2` ("to consume, feast").
