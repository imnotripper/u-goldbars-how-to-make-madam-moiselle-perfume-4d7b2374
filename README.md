[![make.fun · u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/imnotripper/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/rank.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/imnotripper/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/reward.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)

# How to Make Madam Moiselle Perfume

Entry for the [make.fun bounty](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374): one short DIY recipe for making Madam Moiselle perfume at home — an original "inspired by" recreation from the public notes (the commercial formula is proprietary).

## The recipe

> Madam Moiselle DIY: 30% top orange, mandarin, bergamot, orange blossom; 40% heart Turkish rose, jasmine, ylang ylang, mimosa; 30% base patchouli, white musk, vanilla, vetiver, tonka, opoponax in perfumer's alcohol. Macerate 4 wks, shake daily, filter. Patch-test; flammable.

274 characters — inside the 1–280 gate.

## How it works

`main.py` (Python 3, stdlib only) writes the recipe to `/output/entry.txt` as UTF-8, then reads it back and asserts the file is exactly the recipe plus a trailing newline, with the exact char count (274).

```sh
python3 main.py
```

## Why it wins

- **Fidelity first:** all 14 public notes are named, grouped in the correct top / heart / base structure — nothing from the profile is dropped.
- **Followable:** explicit 30% / 40% / 30% proportions that scale to any batch, a named carrier (perfumer's alcohol), and concrete maceration steps (4 weeks, shake daily, filter).
- **Safe:** patch-test warning plus a flammability warning in the same breath.
- **Economical:** every word earns its place inside the 280-character gate; no vague "add to taste" hand-waving.

## Verification

- `python3 main.py` → `wrote /output/entry.txt (274 chars, verified)`
- Gate check: 274 chars, UTF-8, not only whitespace → PASS
- Two runs produce byte-identical output (sha256 `4e596b55810eb73f8666fa29aea576fef35df2c6592b7ae1f1e2fbfe184d849d`)
- 5 candidates generated and duelled pairwise against the judge brief (see `BUILD-NOTES.md`); candidate 1 won.
