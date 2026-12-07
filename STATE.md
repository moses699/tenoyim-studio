# STATE - where the loop is (updated every round)
- done Dec 7: B3 (96 pass), B2 (93, needs Moshe)
- Dec 7 checker: W7 87 FAIL, B4 80 FAIL (maker had 96/95 - only the checker counts now, L87); B2 + B3 to be re-checked by the checker
- B2 remake Dec 7: shtreimel picture failed the gate twice (25 hard fail: hat ON seforim -> L113; 27: hat reads as spodik/papakha, card 60x69%, no ORIGINAL). L109: shtreimel picture DROPPED for B2. Then YAAMOD HECHASSAN / BIMAH STEPS: gates 29.5, 32, 35 (concept V5 10/10, but the image model will not draw a bimah PLATFORM - shulchan on the top step, twice) -> DROPPED by L109 (pictures kept in /home/claude/rb2d, not posted). B2 parked; streak work moves to tenoyim (most of HIS cards, 2 of our 3 passes).
- next: B5, B7 (FIX QUEUE order); B8 whisky barrel needs a new concept; older designs fail M7 (3 text colours) - recolour them when their turn comes
- scorecard: RUBRIC.md v1 (Dec 6) - machine half = tools/score.py
- calibration: 0 of 10 designs approved by Moshe without change since the loop started

- FONTS (Dec 7 11:30): 146 of CLAUDE-2's 155 MZ fonts added (fonts/mz/, names in fonts/catalog.json; 9 held back - fonts/mz/HELD_BACK.md). preflight classes: MZ Heavy/heavy-modern = heavy-sans, Display = mz-display, Sefer = mz-sefer, Light = light-sans, Tall = condensed, Ktav/Brush = pen. Use fonts/mz/USE_GUIDE.md. English lines stay David (C07).
- FOCUS (Moshe Dec 7 07:22): only the simcha categories - bavarfen/aufruf, tenoyim, sheva brachos, wedding etc. NO holidays (Chanukah ...).

## PROOF GOAL (Moshe, Dec 7 00:52: "It shouldn't stop until u have a proven system of 3 posters with a 95 percent score without redoing it")
- proof = 3 designs IN A ROW that pass the INDEPENDENT checker at >= 95 on their FIRST check (no redo after the checker saw it)
- streak: 0 (T18 89 FAIL Dec 7 10:55 - concept half (hourglass = 'time', cousin of C2-BM2 watch), AI texture on the console, Ellinia names again + name wider than 'שמחת'; preflight gaps noted in score_check.json rubric_gaps. Before: B12 85 FAIL Dec 7 08:45 after CH1 92). Earlier: (T3 95 PASS, T7 95 PASS, then CH1 92 FAIL Dec 7 - set-up = our T3, heavy-sans headline after T7's Aharoni). First-check passes on record: E1 96, T3 95, T7 95. Before: Earlier: streak 1 (T3 95 PASS first check Dec 7 - planner + picture gate 40/40 (picture 4) + preflight; after the pass the checker's option/name fixes were applied, which does not reset it). Before: 0 again (E1 96 PASS Dec 7 08:05, then T17 94.5 FAIL 10:35 - the 3 must be IN A ROW; E1 still counts as 1 pass on record - made with planner + picture gate 40/40 + preflight; before it: W7 + B4 first checks failed; their redos are re-checked but do not count for the streak; B5 89 + B7 88 first checks failed Dec 7 01:07; B8 84 Dec 7 01:35)
- lessons from the failures go in RULES.md L89 and are built in BEFORE the first check (B8 is the first design made that way)
