# RUBRIC - the scorecard every design must pass (95 of 100, no X failure)
Built on rulebooks/00 THE DESIGNER - master brain.md (rule IDs in brackets). Used by LOOP.md.

## A. Machine half - 40 points - `python3 tools/score.py <ID>` (writes designs/<ID>/score_machine.json)
| # | What | Points | Rule |
|---|---|---|---|
| M1 | quality gate passes on the design AND every option (sizes, contrast, fonts, families, dates) | 8 | X7 X8 X9 X11 |
| M2 | 6-7 options (4-5 fonts + 2 colours) | 3 | L81 |
| M3 | every line on one centre line | 3 | S6 L43 |
| M4 | every line inside the card, none under the object | 8 | X2 |
| M5 | no line touches another (6px air) in any option | 6 | X3 |
| M6 | text fills the card (>= 78% of its height, no gap > 13%) | 4 | S4 S5 |
| M7 | one text hue + at most one accent, accent on <= 4 lines | 4 | C1 C2 |
| M8 | mid lines 0.26-0.40 of the headline | 4 | S1 |

## B. Eye half - 60 points - Claude LOOKS at the full picture and the phone-size picture
Score each: full / half / zero. Write the reason in one line.
| # | What | Points | Rule |
|---|---|---|---|
| V1 | nothing that matters is cut by the picture edge (card, object top, text) | 8 | P9 X1 |
| V2 | balance: symmetric pair, diagonal pair, or poster object on one side; the object is big (30-60% of the height) and real | 10 | P2 P3 P10 |
| V3 | the card is big (60-80% width) and has a real shape (not a plain small rectangle) | 6 | P1 P6 |
| V4 | the back is calm, muted, same colour family; light unless it is a poster | 6 | P4 P5 |
| V5 | concept (5): belongs to THIS simcha, one-line meaning, new in the registry (words AND picture), dignified. ORIGINALITY (5): his set-ups may be mixed, but there is at least one clearly original visual idea none of his cards has (named in the idea as ORIGINAL:). LAYOUT repeats are allowed (L111: he reuses his own layouts and even whole backgrounds); only a picture that looks the SAME as one of ours side by side at phone size (same object kind + same layout + same palette) loses points here | 10 | O1 O2 X4 X5 L88 |
| V6 | at phone size (390px): headline reads at a glance, then names, then day/place; groups are clear blocks | 8 | S1 S5 S9 |
| V7 | the text colour comes from the picture and agrees with its warmth; nothing looks pasted on | 6 | C3 C4 C7 |
| V8 | the lettering type fits the simcha (his slot for it) and is not the same as the last 3 designs; a signature name if a T7 font exists | 6 | T1-T13 |

## C. Hard fails (any one = the design is capped at 80 and must be fixed)
X1 something important cut; X2 text on the object; X3 lines touching; X4 repeated concept / his picture recoloured;
X5 a prop from another simcha; X6 people, hands or letters in the picture; X7 font rules; X8 too small; X9 contrast; X10 tilted
text; X11 wrong date or spelling.

## D. Calibration (is the scorecard right?)
- Every design Moshe approves without changes should score >= 95; everything he rejects or corrects should have scored < 95.
  When they disagree, the rule that missed is fixed here and in the master brain the same day (L23), with Moshe's words.
- Automation goes on when the last 10 designs in a row (a) reached 95 inside the loop and (b) Moshe asked for no change.
