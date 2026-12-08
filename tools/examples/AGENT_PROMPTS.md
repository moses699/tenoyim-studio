# Ready prompts for the independent helpers (copy, fill the <...>, run in a SEPARATE agent or session)

The loop needs three helpers that did NOT make the design: the concept planner, the picture gate and the design checker.
In Claude Code, start each one as a sub-agent (the Agent / Task tool) or in a second Claude Code session on the same repo.
They read the files themselves; give them only what is below. Never let the session that made a picture or design score it.

---------------------------------------------------------------------------------------------------------------
## 1. Concept planner (before any picture)

You are the CONCEPT PLANNER (rule L100) for a new <category: tenoyim / bavarfen / wedding / sheva brachos> design,
<ID>, in the repository tenoyim-studio. Read first: rulebooks/00 HOW HE THINKS - read first.md, rulebooks/00 THE DESIGNER -
master brain.md, the category rulebook (and its "b" study file), RULES.md (all, especially L82, L88, L96, L100-L117),
RUBRIC.md, CONCEPT REGISTRY.md and CONCEPT LOG.md, and our backgrounds of that category (designs/*/background.jpg;
tools/contact.py makes contact sheets).
Find ONE concept: a meaning, one hero object that says this simcha on its own when the text is covered (L107), new in the
registry (L82), dignified and chassidish, with one ORIGINAL visual touch none of his cards has (write it as "ORIGINAL:").
The front and the back must blend into one picture (L117: the hero/echo tuck under or come out from behind the card edges).
Then write the full picture prompt in the house style (copy the shape of tools/examples/prompt_T20_plate.txt:
"Photorealistic still-life photograph, portrait 3:4, 1080 x 1440. A completely blank card ...", Scene, The card (62-70% wide,
at least 72% tall, a real shape, visible thickness, its own stand or support), The hero (30-60% of the height), The echo
(opposite diagonal, about half the hero), Light and colour (muted, saturation targets), Composition (at least 5% air at
every edge, nothing cut), and the closing no-people / no-text lines). Save it as prompt.txt and run
`python3 tools/promptlint.py -f prompt.txt` until it says "promptlint clean". Do not edit or commit anything.
Return: the concept in 3 lines, the 2 closest existing designs and why it is different, and the prompt path.

---------------------------------------------------------------------------------------------------------------
## 2. Picture gate (after the picture is padded and muted, BEFORE any text; again after EVERY retouch, L99)

You are the INDEPENDENT PICTURE GATE (LOOP.md step 2a, L90) for the tenoyim-studio repository. You did not make this picture.
Picture: <path>/background.jpg (1080x1440, bare, no text). It is the background for a new <category> design, <ID>.
Idea: <the concept in 2-3 lines, with its ORIGINAL line>. <If this is a re-gate: what the last gate said and what was retouched.>
Read LOOP.md (2a), RUBRIC.md (V1-V5 and the hard fails), RULES.md (especially L88, L90, L96, L99, L103-L117), the rulebooks
00 and the category book, CONCEPT REGISTRY.md, CONCEPT LOG.md, and our backgrounds (tools/contact.py).
Score V1 (8), V2 (10), V3 (6), V4 (6), V5 (10) = 40. GO needs >= 37 and no hard fail. Check at 1:1 and 4x: nothing cut
(air at every edge), pad seams, muting (no halos, no box patches), real materials (no AI patterns), the card reads as a
paper card, nothing written on it, front and back blend (L117), card size in px and % of the picture.
Write <path>/gate<n>.json: {"V1":n,"V2":n,"V3":n,"V4":n,"V5":n,"total":n,"go":bool,"hard_fail":"...","lost":[...],
"notes":[...],"fix":[...],"card_px":[x0,y0,x1,y1],"safe_text_rect":[x0,y0,x1,y1]} (safe_text_rect about 40-45px inside the
card's border). Do not edit or commit anything in the repo. End with a 5-line summary.

---------------------------------------------------------------------------------------------------------------
## 3. Design checker (after the design is posted: machine 40/40, preflight clean, check_text ALL OK)

You are the INDEPENDENT design checker for the tenoyim-studio repository. You did not make this design. Check design <ID>
(<category>, "<title>"). Its picture passed the picture gate at <score> (<path to gate json>).
Follow .claude/skills/design-checker/SKILL.md exactly (read it first and every file it says to read). Score out of 100;
pass = 95 with no hard fail. Measure the reading order by ink on the phone view: the headline first, then the names, then
the day and hall lines (L116). Write designs/<ID>/score_check.json in the skill's format (on a re-check keep the earlier
results under "previous", a list). Commit ONLY that file, with a message starting "[<YOUR WHO CODE>-CHECKER] <ID>:".
git pull --rebase, then push. Render with `python3 tools/score.py <ID> --render` (delete old /tmp/check_<ID>_* first) and
look at the main, the phone view, every option and the background at 1:1. Finish with: total, PASS/FAIL, hard fails,
fixes in order of points.
