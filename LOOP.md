# LOOP - make, score, fix, repeat until 95 (nobody needed in the middle)
Read first: rulebooks/00 THE DESIGNER - master brain.md, the category book + study, RULES.md, CONCEPT REGISTRY.md, RUBRIC.md.
Position is kept in STATE.md (next design, round, last score). Every round is logged in SCORES.md.

## For each design (2 per batch)
0. PLAN (write it in SCORES.md before any picture): simcha code, card kind (scene / frame / poster), concept + one-line meaning
   (registry check), balance kind (symmetric / diagonal / poster side), card shape, headline slot (types.json), body face,
   the ink hue it will take from the object. Different kind / shape / slot from the last 3 designs.
1. PICTURE: ChatGPT in the built-in browser (PIPELINE.md step 4) with the plan's balance and BIG object wording:
   place the CARD off-centre first ("its left edge at about 36% of the picture width, right edge at 92%") and the object
   BESIDE it, never in front: "the [object] stands beside the card on the left part of the table, about 30% of the picture
   height, only just touching the card's lower-left edge (covering at most 6% of the card's width)" (L85); symmetric:
   "a matching pair, one on the left and one on the right"; diagonal: "one in the top-left corner and its echo in the
   bottom-right corner". Always: card blank, nothing cut by any edge, no people / hands / letters.
2a. PICTURE GATE (L90): an INDEPENDENT agent scores the bare picture (V1-V5, 40 points) against his cards AND our own

- MAIN = THE PICK (L115): before the independent check, the option that best fits his style becomes the main look (build it as P1, or `tools/promote.py ID OPT "reason"`). The front page always shows the pick.
   backgrounds of the category, and says GO / NO-GO. NO-GO -> new picture before any text is built (pictures are the
   biggest loss: B5 89, B7 88, B8 84 all lost most on V4/V5).
2. LOOK at the picture (V1-V4). Anything below full -> ONE fix prompt ("keep this exact image, only one change: ...") -> look
   again. Two failed fixes -> a FRESH prompt with the wording fixed (do not keep fixing). At most 5 pictures per design.
3. TEXT: tools/remake/build.py with the category stack (wed.py / bav.py ...): sizes in three tiers (S1), ONE text hue taken
   from the picture (C3) + at most one accent, the slot's fonts. Run until every pairing prints "clean".
4. POST locally (tools/remake/post.py) and SCORE with the INDEPENDENT CHECKER (.claude/skills/design-checker/SKILL.md) - a
   separate agent / session that did not make the design (machine 40 + eye 60). The maker may pre-check, but the checker's
   score is the one that counts. Write the round in SCORES.md: total, every point lost, the fix chosen.
5. FIX the biggest loss first:
   - picture problem (V1-V4, V5) -> back to step 1/2
   - layout / size / colour (M4-M8, V6, V7) -> change the config, back to step 3
   - lettering (V8) -> another font of the same slot
   Re-score. Stop at >= 95 with no X failure. After 4 rounds still < 95 -> status "needs Moshe", note why, go on.
6. SHIP: commit + push, check live, update CONCEPT REGISTRY / CONCEPT LOG / FIX QUEUE / STATE.md, send the 2 PNGs with the
   score of each and one line each.
7. LEARN: when Moshe changes or rejects something, add the rule to the master brain + RUBRIC the same day, re-score the
   design, and note in SCORES.md whether the scorecard had caught it (calibration, RUBRIC D).
- 2026-12-07 tip: attach a studio picture to ChatGPT: new Image() crossOrigin='anonymous' from moses699.github.io -> canvas -> File -> paste ClipboardEvent into .ProseMirror (fetch is blocked by CSP, img is not)
