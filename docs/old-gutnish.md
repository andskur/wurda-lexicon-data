# Old Gutnish word list and pack

Old Gutnish is the medieval language of Gotland. This repository holds a list of its words, read from one edition, and the settings to build a small pack from it. The pack (`gmq-ogt`) is used together with the Old Norse pack (`non`).

The pack is **not committed to git**, **not signed with the release key**, and **not published**.

## Source

Hugo Pipping, *Guta lag och Guta saga jämte ordbok* (Copenhagen, 1905-1907), scan at <https://archive.org/details/gutalagochgutas00pippgoog>. The author died in 1944 and the book is in the public domain. Its glossary lists the words of the law of Gotland (*Guta lag*) and the saga of the Gotlanders (*Guta saga*) with every place they stand in.

Texts and their letters in the list: `A` is the main text of the law, `S` the saga, both in manuscript Holm. B 64 in Stockholm; `B` is the copy of the law made by David Bilefeld in 1587 (AM 54 4to), `Bx` are readings written beside the text of that copy. Places are page and line of the edition, such as `26:9`.

## Files

- [data/gmq-ogt/words.jsonl](../data/gmq-ogt/words.jsonl): 1,512 words with 4,880 form lines, one word per line.
- [data/gmq-ogt/word-list.toml](../data/gmq-ogt/word-list.toml): texts, sources, checksum and rune spelling rules, checked by `scripts/validate_word_lists.py`.
- [data/gmq-ogt/doubtful-links.tsv](../data/gmq-ogt/doubtful-links.tsv): 76 pairs that look alike but were not linked, each with the reason.

## How the list was made

- The scan's own text is too poor to use, so the glossary was read from the page images. Every place was then looked up in the text of the edition by a program: 12,035 references agreed. 200 words picked at random were compared with the page images again: 200 were right.
- The spelling is the edition's. Cross references and four words that the edition calls scribal errors are left out as words.
- `headword_attested` is `false` for the 605 words whose dictionary form does not stand in a text itself (Pipping prints an asterisk); their forms do.
- 131 words, mostly compounds, have no places of their own. For all but two of them the edition gives the places under another word, named in `places_under`.
- Some words were first misread by the program that split the glossary into fields (49 form lines and 12 headwords of two words). They were found by checking the finished list, and corrected.
- The English meanings are translations of Pipping's Swedish ones, which stand beside them. They are not taken from the Old Norse word, because the two can differ: Old Gutnish *lamb* means a sheep.
- The meanings were compared with C. J. Schlyter's glossary to the same law (1852). For 1,218 words a comparison was possible. In seven the two scholars disagree, and Pipping's meaning is kept: *hel* 51:9, *gyrþla* 30:8, *tassal* 61:5, *harund* 28:3, *inna* 3:23, *caup manna schepr* 65:17, *schiauþa* 29:12.

## Links to Old Norse

900 words are linked to an Old Norse word. A link needs either a pair given by Wiktionary (102 links) or a match of both sound and meaning, with the sound rule named after Adolf Noreen, *Altschwedische Grammatik* (Halle, 1904). The reason is stored with each link. One link has irregular vowels and rests on what Noreen says about the word itself (*sial*, Old Norse *sál*). Three of the Old Norse words (*áðan*, *drukkinn*, *staðinn*) have no entry of their own in the Old Norse pack, so those links are text only.

## Runes

The runes of a headword are written with the Old Norse rules. They are marked as attested when an inscription from Gotland carries the word in the same spelling, and as reconstructed otherwise. The list only respells letters of the manuscripts, each by a rule from Noreen's grammar (see `[runes]` in the settings). Words with *oy*, *ie* or *z* get no runes, because no source gives a rule for them. Words that end in *r* without a linked Old Norse word get none either, since the r could be either of two runes. 1,203 words can be written.

## Build command

Build the Old Norse pack first ([old-norse-preview.md](old-norse-preview.md)). Then, with `wurda-lexicon-build` from `andskur/wurda-lexicon` (branch `old-gutnish`, commit `7f678b20377cf322feb25f56f9cb44225d142dce` or later):

```sh
./target/release/wurda-lexicon-build \
  --data-repo /path/to/wurda-lexicon-data \
  --word-list /path/to/wurda-lexicon-data/data/gmq-ogt/word-list.toml \
  --cross-pack ./out-non-preview/wurda-lexicon-non-2026.12.25-2.wpk \
  --data-version 2026.12.25-3 \
  --output-dir ./out-ogt-preview
```

Running the command twice produces the same bytes:

- Size: `256,298` bytes
- SHA-256: `0dbb268b3e36a13fbc6673bcdee424ff7db4406024bf48ed69bd99c1a1656a67`
- Counts: `1,512` words, `4,880` form lines, `4,208` different forms, `897` words linked to `898` Old Norse entries
