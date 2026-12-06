# PIPELINE - one design, start to finish (rules L77-L83). Written so it can run with no one checking.
1. QUEUE: take the next line of FIX QUEUE.md. Read RULES.md, CONCEPT REGISTRY.md, the category rulebook + its study file.
2. STUDY (once per category, L79): open his live category, scroll to the footer until every preview loads, view all cards
   12 at a time; write rulebooks/<nn>b <Category> study - all N cards (<date>).md: who it is for, his text stack, big/small
   lines, lettering types, how he uses front / middle / back. No study file = do this first.
3. CONCEPT (L82): pick ONE object + meaning that belongs to THIS simcha (L78) and is not in CONCEPT REGISTRY.md (no near
   cousins). Pick a composition kind (L20) and card shape (L39) not used by the last 3 designs. Write the registry line.
4. PICTURE: ChatGPT in the built-in browser (tabs 7-9, my own chats). Prompt: portrait 3:4, the card blank and big
   (60-72% width), the ONE prop overlapping ONLY a corner (<=8% of the card), "COMPLETELY inside the picture ... nothing cut by
   any edge", "No people, no text, no letters". Grab the image (canvas -> webp -> tools grab). Check: nothing cut, prop not over
   the text area, card straight. If not: one "fix: keep this exact image, only one change" prompt.
5. TEXT: config for tools/remake/build.py - SHAPE (the card's inside), BLOCK (prop + card corners/ornaments), CX (card centre),
   his text stack for the simcha, studio wording/date, 5 headline fonts from his lettering types for this simcha (never the
   same lead font as the last 3 designs, L74), body + English (David / Frank Ruhl), colours from the picture. Run until every
   pairing prints "clean".
6. OPTIONS + POST: tools/remake/post.py with a spec (labels, one-line notes, 2 colour options, changes.md row) -> design.json
   with 7 options (L81). Every option must pass tools/check_text.py. Drop competitor_image if it no longer matches the link.
7. LOG: CONCEPT LOG.md line, CONCEPT REGISTRY.md line, FIX QUEUE.md -> done. Commit "[CLAUDE-MAIN] ...", push.
8. CHECK LIVE: open https://moses699.github.io/tenoyim-studio/#<ID>, confirm the title and 7 option chips.
9. HAND OVER: send the two finished PNGs + one short line each (what changed and why). Read any pick notes (designs/*/notes).
