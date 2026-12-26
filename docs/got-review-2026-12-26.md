# Gothic Lexicon Release Review (`2026.12.26-1`)

This file records the release-mode build of the Gothic (`got`) lexicon pack and every item that the build reports. No item is marked as `reviewed` or `verified` by a person.

## Release-mode build

- **Command:** the command in [gothic-preview.md](gothic-preview.md) with `--mode release`, `--data-version 2026.12.26-1`, `--build-date 2026-12-26` and without `--text`
- **Minimum SDK:** `0.9.0`
- **Pack size:** `1,875,885` bytes, limit `5,000,000`
- **Pack SHA-256 (two builds, identical):** `06d4dcd86b44a581174fe0bc7e97f6a374a1e647609b771298f9ec6d7e0b413b`
- **Counts:** `3,675` entries, `4,240` senses, `97,675` form rows, `0` blocking errors
- **Stable IDs:** `ids/got.tsv` holds all `3,675` IDs. A second build adds none.

The pack with Bible verses (`--text`) is `1,928,738` bytes, SHA-256 `9aefccb653cfda3f7719ebdd79d87252d35083e5ee9caef8c3999ae8da2664b2`. It has the same words, forms and links, and only the verses in addition. Its release build stops with `text_not_cleared` until Project Wulfila has agreed.

## Table cells where Wiktionary and the Morphology engine differ (`142`)

The pack stores the form of Wiktionary in all of them.

### 2nd singular past indicative (`87`)

| Entry | Class | Wiktionary | Engine |
| --- | --- | --- | --- |
| `got/afargaggan-1` | `verb.st.7` | afariddjēs | afariddjat |
| `got/afgaggan-1` | `verb.st.7` | afiddjēs | afiddjat |
| `got/afsteigan-1` | `verb.st.1` | afstaigt | afstaiht |
| `got/anadrigkan-1` | `verb.st.3` | anadrāht | anadraght |
| `got/anagaggan-1` | `verb.st.7` | anaiddjēs | anaiddjat |
| `got/anapraggan-1` | `verb.st.7` | anapaipranht | anapaipraght |
| `got/anatrimpan-1` | `verb.st.3` | anatranft | anatramft |
| `got/andsakan-1` | `verb.st.6` | andsōkt | andsōht |
| `got/atgaggan-1` | `verb.st.7` | atiddjēs | atiddjat |
| `got/atligan-1` | `verb.st.5` | atlagt | atlaht |
| `got/atsteigan-1` | `verb.st.1` | atstaigt | atstaiht |
| `got/bairgan-1` | `verb.st.3` | bargt | barht |
| `got/bistigqan-1` | `verb.st.3` | bistānht | bistagqt |
| `got/biswairban-1` | `verb.st.3` | biswaurft | biswarft |
| `got/brikan-1` | `verb.st.4` | brakt | braht |
| `got/brinnan-1` | `verb.st.3` | brant | brannt |
| `got/dishniupan-1` | `verb.st.2` | dishnaupt | dishnauft |
| `got/disskreitan-1` | `verb.st.1` | disskraitt | disskraist |
| `got/driggkan-1` | `verb.st.3` | drāht | dragght |
| `got/drigkan-1` | `verb.st.3` | drāht | draght |
| `got/duatgaggan-1` | `verb.st.7` | duatiddjēs | duatiddjat |
| `got/duwakan-1` | `verb.st.6` | duwōkt | duwōht |
| `got/faian-1` | `verb.st.7` | faifast | faifat |
| `got/fairgreipan-1` | `verb.st.1` | fairgraipt | fairgraift |
| `got/fairligan-1` | `verb.st.5` | fairlagt | fairlaht |
| `got/fauragaggan-1` | `verb.st.7` | fauraiddjēs | fauraiddjat |
| `got/fauraqithan-1` | `verb.st.5` | fauraqaþt | fauraqast |
| `got/faurasiggwan-1` | `verb.st.3` | faurasanht | faurasaggwt |
| `got/faurbigaggan-1` | `verb.st.7` | faurbiïddjēs | faurbiïddjat |
| `got/faurgaggan-1` | `verb.st.7` | fauriddjēs | fauriddjat |
| `got/fitan-1` | `verb.st.5` | fatt | fast |
| `got/fragildan-1` | `verb.st.3` | fragaldt | fragalst |
| `got/frahinthan-1` | `verb.st.3` | frahanþt | frahanst |
| `got/fraslindan-1` | `verb.st.3` | fraslandt | fraslanst |
| `got/fraweitan-1` | `verb.st.1` | frawaitt | frawaist |
| `got/frawrikan-1` | `verb.st.5` | frawrakt | frawraht |
| `got/gabairgan-1` | `verb.st.3` | gabargt | gabarht |
| `got/gabrikan-1` | `verb.st.4` | gabrakt | gabraht |
| `got/gadrigkan-1` | `verb.st.3` | gadrāht | gadraght |
| `got/gagaggan-1` | `verb.st.7` | gaiddjēs | gaiddjat |
| `got/gaggan-1` | `verb.st.7` | iddjēs | iddjat |
| `got/ganiutan-1` | `verb.st.2` | ganautt | ganaust |
| `got/gasteigan-1` | `verb.st.1` | gastaigt | gastaiht |
| `got/gastigqan-1` | `verb.st.3` | gastānht | gastagqt |
| `got/gawigan-1` | `verb.st.5` | gawagt | gawaht |
| `got/gildan-1` | `verb.st.3` | galdt | galst |
| `got/giutan-1` | `verb.st.2` | gautt | gaust |
| `got/greipan-1` | `verb.st.1` | graipt | graift |
| `got/innatgaggan-1` | `verb.st.7` | innatiddjēs | innatiddjat |
| `got/inngaggan-1` | `verb.st.7` | inniddjēs | inniddjat |
| `got/insaian-1` | `verb.st.7` | insaisōst | insaisōt |
| `got/inweitan-1` | `verb.st.1` | inwaitt | inwaist |
| `got/kriustan-1` | `verb.st.2` | kraustt | kraust |
| `got/ligan-1` | `verb.st.5` | lagt | laht |
| `got/liugan-1` | `verb.st.2` | laugt | lauht |
| `got/mithfrahinthan-1` | `verb.st.3` | miþfrahanþt | miþfrahanst |
| `got/mithgaggan-1` | `verb.st.7` | miþiddjēs | miþiddjat |
| `got/niutan-1` | `verb.st.2` | nautt | naust |
| `got/saian-1` | `verb.st.7` | saisōst | saisōt |
| `got/siggwan-1` | `verb.st.3` | sāht | saggwt |
| `got/sigqan-1` | `verb.st.3` | sāht | sagqt |
| `got/steigan-1` | `verb.st.1` | staigt | staiht |
| `got/stigqan-1` | `verb.st.3` | stānht | stagqt |
| `got/thairhgaggan-1` | `verb.st.7` | þairhiddjēs | þairhiddjat |
| `got/thairhwakan-1` | `verb.st.6` | þairhwōkt | þairhwōht |
| `got/thriskan-1` | `verb.st.3` | þraskt | þrasht |
| `got/ufargaggan-1` | `verb.st.7` | ufariddjēs | ufariddjat |
| `got/ufargiutan-1` | `verb.st.2` | ufargautt | ufargaust |
| `got/ufarsteigan-1` | `verb.st.1` | ufarstaigt | ufarstaiht |
| `got/ufbrikan-1` | `verb.st.4` | ufbrakt | ufbraht |
| `got/ufbrinnan-1` | `verb.st.3` | ufbrant | ufbrannt |
| `got/ufligan-1` | `verb.st.5` | uflagt | uflaht |
| `got/undgreipan-1` | `verb.st.1` | undgraipt | undgraift |
| `got/urrinnan-1` | `verb.st.3` | urrant | urrannt |
| `got/usgaggan-1` | `verb.st.7` | usiddjēs | usiddjat |
| `got/usgildan-1` | `verb.st.3` | usgaldt | usgalst |
| `got/ushinthan-1` | `verb.st.3` | ushanþt | ushanst |
| `got/ussiggwan-1` | `verb.st.3` | ussanht | ussaggwt |
| `got/ussteigan-1` | `verb.st.1` | usstaigt | usstaiht |
| `got/usthriutan-1` | `verb.st.2` | usþrautt | usþraust |
| `got/utgaggan-1` | `verb.st.7` | ūtiddjēs | ūtiddjat |
| `got/wakan-1` | `verb.st.6` | wōkt | wōht |
| `got/weipan-1` | `verb.st.1` | waipt | waift |
| `got/weitan-1` | `verb.st.1` | waitt | waist |
| `got/withragaggan-1` | `verb.st.7` | wiþraiddjēs | wiþraiddjat |
| `got/wrikan-1` | `verb.st.5` | wrakt | wraht |

### 2nd singular present imperative (`20`)

| Entry | Class | Wiktionary | Engine |
| --- | --- | --- | --- |
| `got/afgiban-1` | `verb.st.5` | afgib | afgif |
| `got/anabiudan-1` | `verb.st.2` | anabiud | anabiuþ |
| `got/beidan-1` | `verb.st.1` | beid | beiþ |
| `got/fauragaredan-1` | `verb.st.7` | fauragarēd | fauragarēþ |
| `got/faurbiudan-1` | `verb.st.2` | faurbiud | faurbiuþ |
| `got/fratrudan-1` | `verb.st.4` | fratrud | fratruþ |
| `got/gabeidan-1` | `verb.st.1` | gabeid | gabeiþ |
| `got/garedan-1` | `verb.st.7` | garēd | garēþ |
| `got/gatrudan-1` | `verb.st.4` | gatrud | gatruþ |
| `got/gawidan-1` | `verb.st.5` | gawid | gawiþ |
| `got/inwidan-1` | `verb.st.5` | inwid | inwiþ |
| `got/ogan-1` | `verb.pp` | ōgs | none |
| `got/redan-1` | `verb.st.7` | rēd | rēþ |
| `got/sweiban-1` | `verb.st.1` | sweib | sweif |
| `got/trudan-1` | `verb.st.4` | trud | truþ |
| `got/undredan-1` | `verb.st.7` | undrēd | undrēþ |
| `got/unsweiban-1` | `verb.st.1` | unsweib | unsweif |
| `got/urredan-1` | `verb.st.7` | urrēd | urrēþ |
| `got/usbeidan-1` | `verb.st.1` | usbeid | usbeiþ |
| `got/waian-1` | `verb.st.7` | wē | wai |

### Comparative (`19`)

| Entry | Class | Wiktionary | Engine |
| --- | --- | --- | --- |
| `got/altheis-1` | `adj.ja-ei` | alþiza | none |
| `got/azets-1` | `adj.a` | azētiza | none |
| `got/faus-1` | `adj.wa` | fawiza | none |
| `got/froths-1` | `adj.a-d` | frōdōza | none |
| `got/garaihts-1` | `adj.a` | garaihtōza | none |
| `got/goths-1` | `adj.a-d` | batiza, iusiza | none |
| `got/handugs-1` | `adj.a` | handugōza | none |
| `got/hardus-1` | `adj.u` | hardiza | none |
| `got/hauhs-1` | `adj.a` | hauhiza | none |
| `got/hlas-1` | `adj.a-0` | hlasōza | none |
| `got/juggs-1` | `adj.a` | juhiza | none |
| `got/leitils-1` | `adj.a` | minniza | none |
| `got/manags-1` | `adj.a` | managiza | none |
| `got/mikils-1` | `adj.a` | maiza | none |
| `got/speths-1` | `adj.a-d` | spēdiza | none |
| `got/swinths-1` | `adj.a` | swinþōza | none |
| `got/ubils-1` | `adj.a` | wairsiza | none |
| `got/unswikunths-1` | `adj.a` | unswikunþōza | none |
| `got/usdauths-1` | `adj.a-d` | usdaudōza | none |

### Superlative (`12`)

| Entry | Class | Wiktionary | Engine |
| --- | --- | --- | --- |
| `got/aftuma-1` | `adj.in` | aftumists | none |
| `got/arms-1` | `adj.a` | armōsts | none |
| `got/fruma-1` | `adj.in` | frumists | none |
| `got/goths-1` | `adj.a-d` | batists | none |
| `got/hauhs-1` | `adj.a` | hauhists | none |
| `got/lasiws-1` | `adj.a` | lasiwōsts | none |
| `got/leitils-1` | `adj.a` | minnists | none |
| `got/manags-1` | `adj.a` | managists | none |
| `got/mikils-1` | `adj.a` | maists | none |
| `got/reikeis-1` | `adj.ja-ei` | reikists | none |
| `got/sineigs-1` | `adj.a` | sinists | none |
| `got/ubils-1` | `adj.a` | wairsists | none |

### 1st singular past indicative (`2`)

| Entry | Class | Wiktionary | Engine |
| --- | --- | --- | --- |
| `got/gabidjan-1` | `verb.st.j-short` | gabad | gabaþ |
| `got/usbidjan-1` | `verb.st.j-short` | usbad | usbaþ |

### 3rd singular past indicative (`2`)

| Entry | Class | Wiktionary | Engine |
| --- | --- | --- | --- |
| `got/gabidjan-1` | `verb.st.j-short` | gabad | gabaþ |
| `got/usbidjan-1` | `verb.st.j-short` | usbad | usbaþ |

### 2nd singular present indicative (`1`)

| Entry | Class | Wiktionary | Engine |
| --- | --- | --- | --- |
| `got/dugan-1` | `verb.pp` | dauht | daugt |

## Tables that no class of the engine fits (`70`)

These entries have the table of Wiktionary without a class name.

`got/afskaidan-1`, `got/ahaks-1`, `got/aiwaggeli-1`, `got/aket-1`, `got/alewabagms-1`, `got/ands-1`, `got/ans-1`, `got/aqizi-1`, `got/auhjodus-1`, `got/badus-1`, `got/berusjos-1`, `got/bigraban-1`, `got/brothrahans-1`, `got/daddjan-1`, `got/dal-1`, `got/daurons-1`, `got/disskaidan-1`, `got/drobjan-1`, `got/eis-1`, `got/faurawenjan-1`, `got/fidurraginja-1`, `got/framaldroza-1`, `got/freis-1`, `got/gadaukans-1`, `got/gais-1`, `got/galiugaguth-1`, `got/garehsns-1`, `got/gariudi-1`, `got/gaskaidan-1`, `got/gasuljan-1`, `got/gawiss-1`, `got/graban-1`, `got/guth-1`, `got/hairthra-1`, `got/iakobus-1`, `got/jan-1`, `got/jiuht-1`, `got/lausawaurdi-1`, `got/laushandja-1`, `got/liudan-1`, `got/luftus-1`, `got/lustusama-1`, `got/mekeis-1`, `got/nahts-1`, `got/nds-1`, `got/niujis-1`, `got/onds-1`, `got/plat-1`, `got/salithwos-1`, `got/sarwa-1`, `got/siponeis-1`, `got/skaidan-1`, `got/spedists-1`, `got/spedumists-1`, `got/stiur-1`, `got/sutis-1`, `got/swes-1`, `got/taui-1`, `got/toja-1`, `got/tweifl-1`, `got/ubni-1`, `got/ufgraban-1`, `got/ungahobains-1`, `got/unsaltans-1`, `got/usgraban-1`, `got/usstass-1`, `got/wadjabokos-1`, `got/weitwoths-1`, `got/wigadeinom-1`, `got/wopjan-1`.

## Records that are not in the pack (`101`)

Contractions, phrases and single letters have no word class in the pack format.

| Reason | Count | Pages |
| --- | ---: | --- |
| unmapped pos: contraction | `37` | 𐌹𐌽𐌿𐌷, 𐌵𐌴𐌸𐌿𐌽𐌿𐌷, 𐌵𐌰𐌸𐌿𐌷, 𐌵𐌹𐌸𐌿𐌷, 𐌵𐌹𐌸𐌹𐌳𐌿𐌷, 𐌵𐌹𐌸𐌰𐌽𐌿𐌷, 𐌹𐌳𐌳𐌾𐌴𐌳𐌿𐌽𐌿𐌷, 𐌹𐌳𐌳𐌾𐌿𐌷, 𐌹𐌼𐌼𐌿𐌷, 𐌰𐌽𐌳𐌿𐌷, 𐌰𐌽𐌿𐌷𐌺𐌿𐌼𐌱𐌴𐌹, 𐌰𐌽𐌸𐌰𐍂𐌹𐌶𐌿𐌷, 𐌰𐌽𐌸𐌰𐍂𐌰𐌽𐌿𐌷, 𐌼𐌰𐌹𐌶𐌿𐌷, 𐍆𐍂𐌹𐌾𐍉𐌳𐌿𐌷, 𐌷𐌰𐌱𐌰𐌹𐌳𐌴𐌳𐌿𐌽𐌿𐌷, 𐍃𐌽𐌰𐌿𐌷, 𐍅𐌴𐍃𐌿𐌽𐌿𐌷, 𐍅𐌰𐍃𐌿𐌷, 𐌽𐌰𐌼𐌿𐌷, 𐌽𐌹𐌼𐌿𐌷, 𐍃𐍄𐌰𐌽𐌳𐌰𐌹𐌳𐌿𐌷, 𐍃𐍄𐍉𐌸𐌿𐌷, 𐍃𐌿𐌼𐌰𐌹𐌷, 𐍃𐌿𐌼𐌰𐌹𐌶𐌴𐌷, 𐍃𐌿𐌼𐌰𐌼𐌼𐌿𐌷, 𐍃𐌿𐌼𐌰𐌽𐌶𐌿𐌷, 𐍃𐌿𐌼𐍃𐌿𐌷, 𐍅𐌰𐌹𐍄𐌿𐌷, 𐍅𐌹𐍃𐍃𐌿𐌷, 𐍅𐌹𐍄𐌰𐌹𐌳𐌴𐌳𐌿𐌽𐌿𐌷, 𐍅𐌹𐍄𐌰𐌹𐌳𐌿𐌷, 𐍅𐌹𐍄𐌿𐌼𐌿𐌷, 𐌿𐌶𐌿𐌷, 𐍈𐌹𐌻𐌴𐌹𐌺𐌿𐌷, 𐍃𐌰𐌼𐌰𐌻𐌴𐌹𐌺𐍉𐌷, 𐍃𐌿𐌼𐌰𐌹𐌸𐌸𐌰𐌽 |
| unmapped pos: phrase | `35` | 𐌰𐌱𐌿, 𐌰𐍆𐌰𐍂𐌿𐌷, 𐌰𐌻𐌻𐌿𐌷, 𐌸𐌰𐌽𐌴𐌹, 𐍈𐌰𐌽𐌿𐌷, 𐌰𐌹𐌽𐌶𐌿, 𐌹𐌽𐌿𐌷𐍃𐌰𐌽𐌳𐌹𐌳𐌴𐌳𐌿𐌽, 𐌰𐌽𐌸𐌰𐍂𐌰𐌽𐌿, 𐌰𐌽𐌸𐌰𐍂𐌿𐌷, 𐌵𐌹𐌼𐌰𐌹𐌿, 𐍆𐍂𐌰𐌷𐌿𐌷, 𐍆𐍂𐌰𐌼𐌿𐌷, 𐌷𐌰𐌹𐌻𐌹𐌳𐌴𐌳𐌹𐌿, 𐌷𐌰𐌱𐌰𐌹𐌿, 𐌼𐌰𐌲𐌿𐍄𐍃𐌿, 𐍃𐌹𐌾𐌰𐌹𐌳𐌿, 𐍃𐌺𐌿𐌻𐌳𐌿, 𐍅𐌹𐌻𐌴𐌹𐌳𐌿, 𐍅𐌹𐌻𐌴𐌹𐌶𐌿, 𐍅𐌹𐍄𐌿𐌳𐌿, 𐌿𐌱𐌿𐌷𐍅𐍉𐍀𐌹𐌳𐌰, 𐍃𐌰𐌿, 𐌿𐌶𐌿, 𐍃𐌹𐌰𐌹𐌿, 𐍃𐍅𐌰𐌿, 𐌲𐌰𐌿𐌻𐌰𐌿𐌱𐌾𐌰𐍄𐍃, 𐌲𐌰𐌿𐌻𐌰𐌿𐌱𐌴𐌹𐍃, 𐌱𐌹𐌿𐌲𐌹𐍄𐌰𐌹, 𐌲𐌰𐌿𐍈𐌰𐍃𐌴𐍈𐌹, 𐌲𐌰𐌸𐌰𐌿𐌻𐌰𐌿𐌱𐌹𐌳𐌴𐌳𐌴𐌹𐌸, 𐌲𐌰𐌱𐌰𐌳𐌰𐌿𐌸𐌽𐌹𐌸, 𐌱𐌹𐌾𐌰𐌽𐌳𐌶𐌿𐌸𐌸𐌰𐌽, 𐌰𐌽𐌿𐌸𐌸𐌰𐌽𐌽𐌹𐌿𐌾𐌰𐌹𐌸, 𐌼𐌹𐌸𐌽𐌹𐌵𐌰𐌼, 𐌳𐌹𐌶𐌿𐌷𐌸𐌰𐌽𐍃𐌰𐍄 |
| unmapped pos: character | `27` | 𐍈, 𐌰, 𐌱, 𐌲, 𐌳, 𐌴, 𐌵, 𐌶, 𐌷, 𐌸, 𐌹, 𐌺, 𐌻, 𐌾, 𐌽, 𐌼, 𐌿, 𐍀, 𐍁, 𐍂, 𐍃, 𐍄, 𐍅, 𐍆, 𐍇, 𐍉, 𐍊 |
| empty lemma | `2` | ƕ, Ƕ |

## Corrections with a source

The rules are in [config/got-resolutions.toml](../config/got-resolutions.toml).

- `got/swairban-1`: the Wiktionary table has `biswaurft` for the second person singular past, a form of `biswairban`. It is left out, and the Morphology engine gives `swarft`. The table of `biswairban` has the same form, and there it stays as Wiktionary has it.
- `got/hafjan-1` and `got/laiwa-1` lead to `gem-pro/habjana-2` ("to lift, heave") and `gem-pro/lewo-2` ("lion").

## Links to words with homographs

`37` more links to a Proto-Germanic word with homographs are decided by the build (`link_homographs` in `config/got.toml`): the homograph that lists the Gothic word among its descendants, or else the one with the meaning that the link gives. Ten words keep an open link, because the pack and the link do not decide: `a-2`, `an-1`, `bibaurgeins-1`, `eis-1`, `hriggs-1`, `hwelauths-1`, `jan-1`, `lukan-1`, `o-1` and `samalauths-1`.
