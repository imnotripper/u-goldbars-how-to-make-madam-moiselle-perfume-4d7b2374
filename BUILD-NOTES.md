# Build notes — How to Make Madam Moiselle Perfume

Slug: `u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374`
Competition: one short DIY recipe for Madam Moiselle perfume at home (original
"inspired by" recreation from the public notes). Blind rounds, 3 rounds.
R1 cutoff 15:30 WIB 2026-12-09; deadline 07:30 WIB 2026-12-10. Paid places: 8 ($2 pot).

## Gate (from kit/RULES.txt)
`/output/entry.txt` must be UTF-8 text of **1 to 280 characters**, not only
whitespace. Only a valid entry goes before the judge.

## Judge brief (in order)
1. A short DIY recipe for making Madam Moiselle perfume at home from its public notes.
2. Fidelity to the scent profile: top orange, mandarin, bergamot, orange blossom;
   heart Turkish rose, jasmine, ylang ylang, mimosa; base patchouli, white musk,
   vanilla, vetiver, tonka, opoponax.
3. Steps could be followed: usable ingredients, proportions, maceration steps.
4. Safety notes and warnings.
5. How vividly the scent is described and how well the recipe reads.
Length for its own sake does not count.

## Field study
Leaderboard is blind (nothing visible) — built immediately, no waiting.
Winner-bar (prior short-recipe winners in this format): one clear, usable recipe a
reader could actually follow — exact ratios/steps in order, evocative but precise
scent language, no vague "add to taste" hand-waving, economical wording inside the gate.

## Candidates (all 5 verified: 1–280 chars, all 14 notes present)
See candidates.txt for the full texts. Lengths: #1 274, #2 278, #3 272, #4 276, #5 273.

## Duel (pairwise, judge criteria in brief order)
- Criterion 1 (on-subject recipe): all five are on-subject DIY recipes — tie.
- Criterion 2 (fidelity): all five name all 14 notes grouped top/heart/base — tie.
- Criterion 3 (followability): #1 leads — explicit 30%/40%/30% proportions (scale to
  any batch), named carrier (perfumer's alcohol), "Macerate 4 wks, shake daily,
  filter". #2 is close (30/40/30 drops in 100 ml, "Age 4 weeks") but "Age" is less
  precise than "Macerate" and drops tie the recipe to one batch size. #3/#5 give
  ratios with no unit or volume. #4's "3:4:3" is the least usable proportion format.
- Criterion 4 (safety): #1, #2 ("Patch-test; flammable") and #4 ("Patch-test; keep
  from flame") are the strongest; #3 and #5 only patch-test. #1 and #4 tie here.
- Criterion 5 (vividness/readability): #1 reads cleanest — "DIY" framing, percent
  structure, "Macerate" as the correct perfumery term. #4's "Rest" + "chill-filter"
  is slightly more evocative but loses on criterion 3.
- Head-to-head: #1 beats #2 (criterion 3, "Macerate" + scalable %), #1 beats #3
  (criterion 3 + 4), #1 beats #4 (criterion 3, % vs 3:4:3), #1 beats #5 (criteria 3 + 4).

## WINNER: Candidate 1 (274 chars)
> Madam Moiselle DIY: 30% top orange, mandarin, bergamot, orange blossom; 40% heart Turkish rose, jasmine, ylang ylang, mimosa; 30% base patchouli, white musk, vanilla, vetiver, tonka, opoponax in perfumer's alcohol. Macerate 4 wks, shake daily, filter. Patch-test; flammable.

## Verification
- `python3 main.py` writes /output/entry.txt, UTF-8, 274 chars, gate 1–280: PASS.
- Write-verification (v2): file read back and asserted byte-identical to ENTRY + "\n";
  second run byte-identical to first run (same char count).
