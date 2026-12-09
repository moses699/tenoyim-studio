# HANDOFF - how a new AI (Claude or ChatGPT/Codex) runs the whole studio alone

Written Dec 8 2026 by [CLAUDE-MAIN] for Moshe's coworker. Read this after CLAUDE.md (or AGENTS.md), then do the work yourself.
The COMPLETE version (every rule, every mistake, the picture and font method, and a paste-in prompt) is
`STUDIO MASTER GUIDE.md` in the repository root - give that file to any new AI that takes over.
Moshe does not need to be in the middle: the person you work for tells you what he wants; you do everything below.

## 0. Before anything
- Read, in this order: `rulebooks/00 HOW HE THINKS - read first.md`, `rulebooks/00 THE DESIGNER - master brain.md`,
  the category rulebook (04 Tenoyim, 06 Bavarfen, ...), `RULES.md` (all of it - L1 to the newest), `LOOP.md`, `RUBRIC.md`,
  `CONCEPT REGISTRY.md`, `CONCEPT LOG.md`, `STATE.md`, `WHO.md`.
- Give yourself a WHO code in `WHO.md` (e.g. `[YAAKOV-AI]`). Every commit starts with it; every changes.md row says `By: [CODE]`.
- The competitor's study cards are NOT in the repo (never commit competitor images). Their lessons are written in the
  rulebooks (04b, 06b ...). Look at his live cards on ihopetoseeyou.com in a browser if you need to see them again.

## 1. Small changes (most requests)
Follow CLAUDE.md "How to make a change": edit `designs/<ID>/design.json`, one changes.md row per change (before -> after),
`python3 tools/check_text.py designs/<ID>/design.json designs/<ID>/background.jpg` must print ALL OK (the pre-commit hook
blocks otherwise), commit, push. Read new voice notes in `designs/<ID>/notes/` and editor records in `designs/<ID>/edits/` first.
To make another option the MAIN look: `python3 tools/promote.py <ID> <OPTION> "reason"` (rule L115).

## 2. A NEW design - the approved loop (LOOP.md is the full version)
The three independent helpers (concept planner, picture gate, design checker) have ready prompts in
`tools/examples/AGENT_PROMPTS.md` - run each in a separate agent/session. Example picture prompts that passed:
`tools/examples/prompt_T20_plate.txt`, `prompt_T19_buds.txt` (tenoyim), `prompt_B16_tas.txt` (bavarfen).
Pictures: Yaakov's own ChatGPT (image), saved at 1080x1440. Other categories: the builders for wedding (`wed.py`/`wedg.py`),
sheva brachos (`sbg.py`) and schedules (`sched.py`) are in tools/remake - copy the closest example cfg and swap the import.

1. Concept: one meaning, one object that says the simcha WITHOUT the words (L107), new in CONCEPT REGISTRY (L82),
   one ORIGINAL touch, front and back BLEND (L117: hero/echo come out from behind or tuck under the card edges).
2. Picture prompt in the house style - copy the shape of `tools/examples/prompt_T20_plate.txt`.
   `python3 tools/promptlint.py -f prompt.txt` must say "promptlint clean". Generate in ChatGPT (image), save as 1080x1440.
3. Air at every edge >= 4-5%: `python3 tools/picture/pad.py in.jpg out.jpg LEFT RIGHT TOP` if needed.
   Mute: background saturation 0.06-0.12, keep the hero colours (see `tools/picture/mute_example.py`).
   AI cloth patterns / seams: see `tools/picture/retouch_cloth_example.py` (edge-preserving smoothing, objects protected).
4. INDEPENDENT picture gate (a separate agent/session that did not make it): V1-V5 out of 40, GO needs >= 37 (RUBRIC.md).
   Every retouch after a gate needs a new gate (L99).
5. Text: copy `tools/examples/cfg_T20_tenoyim.py` (tenoyim) or `cfg_B16_bavarfen.py` (bavarfen), set D/WORK, CX, SHAPE
   (the safe text box inside the card), BLOCK (keep-out boxes over the objects), PAIR (6 font options; P1 = the MAIN, L115).
   `WORK=<folder> python3 tools/remake/build.py cfg.py` -> design_P1..P6.json + r_P1..6.png. Every option must say "clean".
   `python3 tools/inkcheck.py <card width px>` (run in the work folder): names must out-ink the day/hall lines (L116).
6. Post: write a spec like `tools/examples/spec_T20.json` (set "src" to your work folder), then
   `python3 tools/remake/post.py spec.json`, `python3 tools/score.py <ID> --render` (machine 40/40),
   `python3 tools/preflight.py <ID> <last 3 design IDs>` (fix what it says), `check_text.py` ALL OK, commit, push.
7. INDEPENDENT design checker: `.claude/skills/design-checker/SKILL.md`, run by a session that did not make the design.
   Pass = 95/100 with no hard fail. Fix what it lists, re-check. Never call a design approved below 95 - Moshe approves.
8. Add the design to CONCEPT REGISTRY.md and CONCEPT LOG.md.

## 3. Fonts
Only names in `fonts/catalog.json`. Our own MZ fonts: `fonts/mz/mz_catalog.json` (kind, jobs, width of "אויפרוף"/"תנאים"),
`fonts/mz/USE_GUIDE.md`, `fonts/mz/HELD_BACK.md` (which ones set ״ badly). New font batches come as a zip from the font
creator: check every glyph + ׳ ״ |, then copy into fonts/mz and add to both catalogs.

## 4. Never
Never delete a design, background or font. Never touch `index.html` unless asked. Never edit the C2- designs (the second
chat's, L35). Never copy the competitor's designs. Never type anyone's password or token.
