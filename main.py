#!/usr/bin/env python3
"""Kitchen Perfumery: inspired-by Black Opium recipe (<=1000 chars).

Draft candidates considered:
 A) 20% concentrate (6g oils + 24g alcohol, 30g total): strong, but
    patchouli/pink pepper final percentages get harsh for a beginner.
 B) 15% concentrate (4.5g aromatics + 25.5g alcohol, 30g total):
    EDP strength, gentler, still coffee/vanilla-forward.
 C) Vanilla absolute + orange-blossom absolute: authentic but thick,
    costly, hard to weigh/pour in sub-gram amounts at home.
 D) Vanillin crystals + neroli oil: real perfumery materials for the
    vanilla and orange-blossom notes, weighable and beginner-friendly.
 E) Pear: fresh pear/juice (spoils, mostly water - rejected) vs
    fructalate, a real fruity-pear perfumery ester (chosen).

v1: candidate B+D+E, grams listed, basic mix/macerate/patch-test.
Ran v1: 932 chars, grams sum to exactly 30.00g, concentrate 4.50g
= 15%. Gaps found on re-read: (1) no tare instruction, so sub-gram
additions into one bottle are easy to overshoot; (2) coffee CO2 and
jasmine absolute are thick and slow to pour/dissolve with no tip;
(3) no rest after filtering, so alcohol harshness may be judged too
early; (4) patch-test said stop but not wash off; (5) no finished
volume, so bottle size was guesswork.
v2 revision: added tare-between-additions, warm (not hot) water bath
for thick materials, 48h rest after filtering, wash-off instruction,
and ~30-35ml yield. First v2 draft ran 1117 chars (over the 1000
limit), so wording was trimmed (shorter oil names, tighter mix/
macerate/safety sentences) while keeping every gram, the 15%
dilution, and all eight notes; final length verified by running it.
"""

import os
from pathlib import Path

ENTRY = """Black Opium-Inspired Perfume (30g/30-35ml, 15% EDP)
Weigh on a 0.01g scale into clean glass, taring between additions:
25.50g perfumer's alcohol (96% ethanol)
1.05g vanillin crystals (vanilla)
0.75g coffee CO2 extract (black coffee)
0.75g cedarwood oil (cedar)
0.60g jasmine absolute
0.45g patchouli oil
0.45g fructalate (pear)
0.30g neroli oil (orange blossom)
0.15g pink pepper oil
Total 30.00g.
Mix: stir vanillin into alcohol until clear. Add cedar, patchouli, coffee, then jasmine, neroli, then fructalate and pink pepper last. Warm thick extracts 5 minutes in warm, not hot, water to pour. Cap, shake 1 minute.
Macerate 2-4 weeks cool/dark, shaking daily week 1. If cloudy, rest 2 days, coffee-filter into a spray bottle, rest 48 hours. Label with date.
Safety: patch-test a dab inside the elbow; wait 24 hours. If itching/redness, wash off with soap/water and do not use. Flammable; keep from flames, eyes, broken skin, children. Do not ingest."""


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
