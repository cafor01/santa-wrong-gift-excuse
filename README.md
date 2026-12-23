# Santa's Funniest Excuse for the Wrong Gift

[![make.fun · u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec](https://make.fun/badge/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec.svg)](https://make.fun/bounty/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec)
[![make.fun rank](https://make.fun/badge/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec/cafor01/santa-wrong-gift-excuse/rank.svg)](https://make.fun/bounty/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec)
[![make.fun reward](https://make.fun/badge/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec/cafor01/santa-wrong-gift-excuse/reward.svg)](https://make.fun/bounty/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec)

One line, in English: Santa's excuse for delivering the wrong gift.

## Entry text

> I ate your cookies at the first stop and spent three counties in a sugar haze, grabbing boxes by feel. You wanted a telescope. You got a fondue set.

148 characters, one line, no surrounding quotes.

## How to run

```sh
python3 main.py
```

The program writes the text to `/output/entry.txt` as UTF-8, with no trailing
newline, creating `/output` if it does not exist. It uses only the Python
standard library and is deterministic. An optional first argument sends the
same text somewhere else, which is how the local checks below avoid touching
`/output`:

```sh
python3 main.py work/run2/entry.txt
```

## Design

1. 31 candidate lines were drafted first, each built on a different comedic
   mechanism rather than a variation of one idea: uniform-box weight sorting,
   narrow chimneys with a new elf, alphabetical first names and a second
   Kevin, colour-blind wrapping and bow codes, a reindeer satnav and
   indistinguishable pines, a dry label printer and last year's stickers, a
   naughty-list flip at 11:58, cookie bingeing and a sugar haze, duplicate
   street addresses, bow dye running in sleigh humidity, a sneeze on the
   manifest, quality holds on rattling gifts, a backorder kit, a holding
   pattern, right paper around the wrong thing, a candlelit list and Greg, a
   blocked flue and a raccoon, a repeat-delivery button, mandated elf breaks,
   phone dictation (pony/phony), shared postcodes, lost reading glasses and
   silhouettes, a cat and the coal pile, an imaginary second sleigh, barcode
   "miscellaneous", unionised reindeer, nameless labels ("the guy with the
   red door"), Mrs. Claus and a nephew, an over-broad "electronics" label, a
   towed trailer that came unhitched, and back-to-front loading with a candy
   cane from a pocket.
2. Each was scored 1-10 against the judge brief, weighing subject fit first,
   then the size and speed of the laugh, Santa's voice, and clean wording.
   The best four were shortlisted: the cookie sugar haze, the naughty-list
   flip and folding chair, the second Kevin and his guitar lessons, and Greg's
   scarf.
3. The cookie line won: it uses Santa's own best-known habit, twists it into
   a route-scale mechanism (loading the sleigh by touch), names a gift the
   recipient wanted, and lands the mismatch in the final two words. Three
   phrasings were compared; the chosen one keeps the last sentence as two
   short beats so the punch lands without a wind-up. Every word that did not
   earn its place was cut.

## Validation

Run twice into separate directories under `work/`; both runs produce
byte-identical files (sha256
`a2cd63be764fe56b921e2878054063de7a346a076000029547a469171e8ba5a0`), and the
file decodes as strict UTF-8:

- bytes: 148
- characters: 148 (gate: 1 to 200)
- words: 29
- lines: 1
- trailing newline: none
- non-blank: yes

## No score claimed

This README states the entry and how it was built and checked. It claims no
score, rank, or judge result.
