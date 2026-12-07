# MZ fonts v2 - how to use (162 fonts, Dec 7 2026)
Replaces MZ_fonts_complete_155.zip and batch 2 (same names; fixed and completed). 10 fonts withdrawn: see withdrawn.json.
All fonts drawn by the MazelTov font creator; no other font opened while drawing. Hebrew copy check: CLEAR for every font here.
Numbers/English copy check (vs 244 installed fonts): CLEAR for every font here.

Every font: 27 Hebrew letters, ׳ ״ (redrawn: clearer, at letter height), 0-9, A-Z a-z, | and marks : ; ! ? ( ) / & % # @ * + = - – — · •
Vertical metrics are the same in every MZ font: ascender 950, descender -340, line gap 0 (USE_TYPO_METRICS on),
so a small word over a big one ("שבת" over "אויפרוף") sits the same in every font.

catalog.json per font: name, file, kind, jobs, pairs_with_kinds, hebrew_copy_check, numbers_english_copy_check,
width_em {"אויפרוף": x, "תנאים": y}  (advance width in em; at 158px a font fits 410px when אויפרוף <= 2.6).

Mix rule: max 3 families per card (headline + body + names). No headline font twice in one round.
