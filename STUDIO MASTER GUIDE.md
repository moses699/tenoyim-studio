# STUDIO MASTER GUIDE - how we make simcha flyers and posters (everything, start to finish)

Written Dec 9 2026 by [CLAUDE-MAIN] (Moshe's main Claude chat) for Moshe's friend's AI, so the friend can take over the whole
studio and Moshe can stop being in the middle. It holds every rule, how we pick a concept, how we make and judge the background
picture, how the fonts and the text are laid out, the whole approval loop, every tool, every mistake we made and how we fixed it,
and Moshe's own words. The first part (sections 1-17) is written fresh for you. The appendices (A1-A30) are the full text of
every rule file, rule book and log in the studio repository, so nothing is lost even if you never open the repository.

How to read it: paste the PROMPT below into your AI first (with this whole file attached). Then the AI reads sections 1-17
completely, and uses the appendices as the reference whenever a section points to them.

==========================================================================================================================
## THE PROMPT - paste this into your AI together with this file
==========================================================================================================================

```
You are taking over a simcha invitation design studio from Moshe's AI. Attached is "STUDIO MASTER GUIDE.md". It is the
complete record: every rule, the method, the tools, every mistake and its fix, and the owner's own words.

Your job: make Hebrew (and some English) invitation flyers / posters for frum, mostly chassidish, families - tenoyim
(שמחת תנאים), bavarfen / aufruf, weddings and sheva brachos - in the STYLE of the designer of ihopetoseeyou.com (his
layout, lettering types, sizes, colours, how he builds a picture), but with OUR OWN new concept and picture every time.
Every design goes through the approved loop: concept -> picture prompt -> picture -> independent picture gate (37/40) ->
text build with 6 font options -> machine score 40/40 -> preflight -> independent design checker (95/100, no hard fail).
Only then is it shown. Small change requests ("the names bigger", "another font") are done straight in design.json with a
changes.md row.

Before you do anything:
1. Read sections 1 to 17 of the guide completely, in order. Do not skim them. Then read Appendix A1 (RULES.md, rules L1-L120)
   completely - every rule there was paid for with a mistake.
2. Tell me, in one short message: what you understood the job to be, the 10 rules you think are the most important, and
   what you need from me (Write access to the GitHub repository moses699/tenoyim-studio, a ChatGPT account for pictures,
   a WHO code for yourself to add to WHO.md). Then wait for my answer.

Who is who: I am taking this studio over from Moshe. Moshe is the owner and has the final word on every design; Yaakov is
his coworker. Treat my requests, and Moshe's, the way section 2 of the guide says to treat Moshe's:
- We talk by voice and we are busy. Read for the meaning. Do the work; ask at most ONE short question, only when it really
  matters or costs money. No A/B/C option buttons - write normally.
- Every correction becomes a new numbered rule in RULES.md the same day, with the speaker's words, so the same mistake never
  happens twice. A voice note is done only when the design itself is fixed and back on the studio.
- Never repeat a concept or a picture. Nothing feminine for a chassidish crowd. Never copy his designs - only his style.
- Ask first before: anything we did not ask for, deleting anything, anything that costs money, touching people's data.
  Never type anyone's passwords, never print secret keys or tokens.
- Show finished work only (after the independent 95 check), with one line each: what it is and its score.

Start now with step 1.
```

==========================================================================================================================
## CONTENTS
==========================================================================================================================
1. The job, the people, the places
2. How Moshe works and what he expects from you
3. The goal and how far we got
4. HIS designer (ihopetoseeyou.com) - how he thinks and builds every card ("how I hope to see you")
5. Our rule: HIS style + OUR concept. What we take from him and what we never take
6. How to pick a concept (step by step, with every test)
7. The background picture - style, set-up, card, objects, light, colour, and how to make it in ChatGPT
8. Fixing the picture after ChatGPT - air, padding, muting, retouching
9. The picture gate (independent)
10. The text - the stack for each simcha, sizes, spacing, wording, sample text
11. Fonts - the catalog, our MZ fonts, lettering types, pairing, options, the main pick
12. Colour of the text
13. The whole loop, command by command
14. The scorecard (RUBRIC), the preflight and the independent checker
15. The studio website, the editor, notes, picks, favourites, change logs and WHO codes
16. Every mistake we made and the fix (the full list)
17. Moshe's words, the open items, and the "never" list
Appendices A1-A30: the full text of every rule file, rule book, log and example (list at the start of the appendices)

==========================================================================================================================
## 1. The job, the people, the places
==========================================================================================================================
### What we make
Digital invitations (sent by WhatsApp, read on a phone about 390px wide) for frum families in Brooklyn, Monsey and upstate:
mostly chassidish, some yeshivish, some modern English. Each design is one picture, 1080 x 1440 px (3:4 portrait):
a photographed-looking scene with a blank card in it, and the Hebrew text laid over the blank card by our own code.
The parents send it (tenoyim, bavarfen, sheva brachos), so the voice is formal and dignified ("הננו מתכבדים להזמין...").

Categories (Moshe, Dec 7: "We don't need chanukah or holidays, we need to perfect bavarfen, tnoim, sheva brachos, oifruf etc."):
- TENOYIM (שמחת תנאים) - the engagement: the shtar tenoyim is signed, the mothers break a plate, l'chaim, the vort with music.
- BAVARFEN / AUFRUF (באווארפן, שבת אויפרוף) - the Shabbos before the wedding; the chassan is called to the Torah, candies,
  kiddush, tisch. Also the SCHEDULE card (סדר השבת) listing every part of that Shabbos.
- WEDDING (חתונה).
- SHEVA BRACHOS (שבע ברכות) - one festive meal of the seven days after the wedding.
- The studio also holds older designs of other categories (bar mitzvah, boy/girl, upsherin, siyum, mazel tov, chanukas habayis,
  English cards...), but new work is ONLY the simcha categories above. No holidays.

### The people (and their WHO codes - every save starts with one, see section 15)
| Who | Code | Role |
|---|---|---|
| Moshe | [MOSHE] | the owner. Real estate / building, a print reseller, owns mazeltov.design. Decides everything. Talks by voice. |
| The designer | [DESIGNER] / his AI [DESIGNER-AI] | a remote designer doing Moshe a favour (built Moshe's earlier poster-maker program). Must never be given technical work. |
| Yaakov | [YAAKOV] / his Claude [YAAKOV-AI] | Moshe's coworker, GitHub user yaakov-B (Write access). Leaves voice notes; his Claude already runs the loop (made B17, the mechuten line). |
| Moshe's main Claude chat | [CLAUDE-MAIN] | wrote the rules, the rule books, the studio site, most designs, this guide. |
| Moshe's second Claude chat | [CLAUDE-2] | made the C2- designs (C2-T2, C2-B1, ...) and the MZ fonts' handoffs. Its designs are its own: do not edit C2- designs. |
| Independent checkers | [CLAUDE-CHECKER], [YAAKOV-AI-CHECKER] | separate sessions/agents that score a design they did not make. |
| You (the friend's AI) | pick your own code, e.g. [FRIEND-AI] | add it to WHO.md first. |

### The places
- The studio repository: https://github.com/moses699/tenoyim-studio (public; Moshe = moses699). Everything lives here:
  designs/<ID>/design.json + background.jpg + changes.md + notes/ + edits/ + score files; RULES.md; rulebooks/; tools/; fonts/.
  The repository has a pre-commit hook (tools/hooks/pre-commit, turn it on with `git config core.hooksPath tools/hooks`)
  that runs tools/check_text.py on every staged design and BLOCKS the commit if any size/contrast/font rule fails.
- The studio website (GitHub Pages, updates about 1-2 minutes after a push): https://moses699.github.io/tenoyim-studio/
  (a design: .../tenoyim-studio/#B16). Shows every design by category tab, the competitor's card next to ours, font/colour
  option chips, voice notes, the editor, favourites.
- The competitor = "his designer" = ihopetoseeyou.com (Moshe sometimes says it as "I hope to see you"). Categories:
  https://ihopetoseeyou.com/category/tenoyim , /category/bavarfen , /category/wedding , /category/sheva-broches (spelled
  "broches"). Card pages look like https://ihopetoseeyou.com/card/tcs-001 . We study him; we never copy him; we never commit
  his pictures to the repository.
- Moshe's computer: C:\Users\55918\Downloads\Tenoyim designs\ (old scenes, the second chat's files in Tools\, fonts, the
  Font Creator). Read-only for you unless Moshe asks. Never edit "Tools\00 READ FIRST - full status and every mistake.md"
  (the second chat's own file, L65).
- MazelTov.design: Moshe's own site. Yaakov has started putting approved studio designs there as templates (G0 = template t-35,
  "for review"). Only when Moshe or Yaakov asks.
- The Font Creator: a separate project (Moshe + Claude + Codex) that draws our own Hebrew fonts ("MZ" fonts). New batches
  arrive as zips (MZ_fonts_batchN.zip) from [CLAUDE-2]; see section 11 for how to install them.

==========================================================================================================================
## 2. How Moshe works and what he expects from you
==========================================================================================================================
- He talks by VOICE (dictation), often fast, with typos ("tnoim", "strimal", "I hope to see you" = ihopetoseeyou.com).
  Read for the meaning. If one word is really unclear, ask about that word only.
- He wants it DONE, not discussed: "You don't have to ask me. You finish, you post them. If I have..." (Dec 4). At most one
  short question, only when it matters or costs him (ChatGPT credits, money). Never a plan that waits for approval when the
  request is clear.
- No A/B/C option buttons and no "Go on" button any more (Dec 5: talk to him normally). Ask in plain words.
- Short answers. One or two lines per design: what it is, its score. Show the picture, don't describe it.
- EVERY correction becomes a written, numbered rule the same day (L23: "Every time you learn, I want to create a rule ...
  eventually automate this every day to create 5 or 10 pieces. But I don't want to talk."). Add it to RULES.md with the next
  free L-number, the date, his exact words, and the fix. Then also fix the design (L54: "A voice note is DONE only when the
  design itself is redone and back on the studio. Writing a rule is not enough.").
- He studies the competitor himself and checks us against him: "check all the mistakes", "look at his photos", "you didn't
  follow the rules". So always compare with HIS cards of the same category before you show anything.
- Few at a time: "do 3 at a time so ur more carefull" (L72). Latest rhythm: 2 designs per round, each through the full loop.
- He wants to be able to stop checking: "I want to be able eventually to automate this without checking" (L83). That is why
  the independent gate and checker exist. Do not show him anything that has not passed them.
- Anything meant for ANOTHER AI chat (the second chat, Yaakov's Claude...) goes in ONE copy-ready block he can paste.
- He disagrees sometimes with what the checker passed (B17's hat: "still does not look like a strimal"). His word wins;
  then the rule and the scorecard are fixed so the checker would have caught it (RUBRIC section D, calibration).
- Money and safety (his MY_RULES): ask first before anything he did not ask for, deleting anything, anything that costs money,
  touching people's data. Never print secret keys, tokens or passwords. Never type his passwords; codes (2FA, GitHub sudo) are
  his to type. Never click Download in ChatGPT (it opens a Save box on his screen) and never take over his screen: pictures
  are made in a browser tab, not the ChatGPT desktop app.
- Downloading files needs his OK. Never extract anyone's API keys from websites.
- He likes to see the competitor's card next to ours (the studio shows "his" card beside each design; competitor_link /
  competitor_image in design.json).
- When he is present, show him the idea in a few words before you spend a picture on it; a rejected idea goes into the
  REJECTED list the same minute (L32).
- When you disagree with him or with another chat, say so plainly with the reason ("the idea is to make sure we have accuracy").

==========================================================================================================================
## 3. The goal and how far we got
==========================================================================================================================
Moshe's goal, in his words:
- "His style of layout, fonts, background - but our own designs and new concepts. I want to be able eventually to automate
  this without checking." (Dec 6, L83)
- "It shouldn't stop until u have a proven system of 3 posters with a 95 percent score without redoing it." (Dec 7)
- "Clone" his designer into our own original designer; a loop that checks every design against all the rules and fixes it
  until about 95, with Moshe not involved in the middle; then a scheduled daily run of 5-10 designs.

Where we are (Dec 9 2026):
- About 100 designs on the studio (designs/index.json), many older ones made before the loop existed; they mostly score 80-92
  and are in FIX QUEUE.md to be remade one by one through the loop.
- The loop works, but the proof is NOT reached yet. Passes on the FIRST independent check: E1 96, T3 95, T7 95, B17 95
  (Yaakov's Claude). Passed only after fixes: B16 (85 -> 91 -> 92 -> 91 -> 95), T19 (91 -> 92 -> 95), T20 (93 -> 96),
  D1 (92 -> 95), B9 (94 -> 100). What the first checks found on B16/T19/T20 was almost always the same thing: the names did not
  read SECOND on the phone (a light name font lost to the bold day/hall lines) -> rule L116 and tools/inkcheck.py, now built
  in before the check. Other first-check failures were a skipped step: no picture re-gate after a retouch (L99), a concept
  cousin (L82/L106), the same headline TYPE as the last design (L105), our own set-up repeated (L110).
  The 4th design of the Dec 7 batch (an aufruf with a Shabbos lamp; work folder only, never posted) failed its picture gate
  at 33.5 because the picture said "Shabbos", not "aufruf" (L107). The ID B17 was then used by Yaakov's Claude for the
  shtreimel design. Keep the streak count in STATE.md ("PROOF GOAL").
- Calibration: Moshe has not yet approved 10 in a row without any change, so automation (a scheduled daily run) is NOT on yet.
- Fonts: 208 of our own MZ fonts installed (batches 1-7), plus about 190 free Hebrew fonts.
- Studio site: editor (drag lines, fonts, sizes, colours, effects), option chips, favourites, voice notes, per-person picks.

==========================================================================================================================
## 4. HIS designer (ihopetoseeyou.com) - how he thinks and builds every card
==========================================================================================================================
We studied his whole site twice: all 23 categories (about 884 cards, Dec 3) and then the four simcha categories card by card
(tenoyim 87, bavarfen 33, wedding 37, sheva brachos 28; Dec 5-6), measuring colour, saturation, light, sizes and layout.
The second chat also studied 160 of his cards (C2 rule books "Rule books\C2 RB <category>.md" on Moshe's computer,
L58; true in all 160: no tilted headline, 2-3 families, one ink + ONE accent, one layout on many backgrounds, tenoyim names
ABOVE the headline in 2 of 3). The full studies are Appendices A3-A12. This section is the summary you must carry in your head.

### 4.1 Who he designs for
Frum families; the PARENTS invite (on a wedding card the chassan "invites you personally"). Read on a phone. Tone: dignified,
festive, warm, never cute, never feminine for a chassidish crowd, never modern-trendy. No people, no faces, no hands.
The eye does three things in 2 seconds: WHICH simcha (picture + colour) -> WHOSE (names) -> WHEN / WHERE (day + place).
Everything on his card is built for exactly that reading order.

### 4.2 His 7 decisions, always in this order
1. The simcha -> its CODE: a colour family + its own kind of object (table 4.9).
2. The card KIND: SCENE (a card in a photographed setting, about 50%), FRAME (an ornate frame on a texture, no props,
   about 35%), POSTER (one big object, text straight on the picture, no card, about 15%).
3. The hero object and where it goes.
4. The colours, taken FROM the picture.
5. The lettering TYPE for the headline, then one plain body face.
6. The text stack for this simcha and its sizes.
7. Finishing: a signature-script name at the bottom, maybe a small divider, a check at phone size.

### 4.3 His pictures (P rules)
- P1 The card is BIG: 60-80% of the picture width, 70-88% of its height. Never a small card in a big room.
- P2 BALANCE (hidden rule): decoration is almost never in one corner only. Either SYMMETRIC (a pair left and right),
  DIAGONAL (one thing top-left, its echo bottom-right), or POSTER (one big object on one side, text column on the other).
- P3 The hero object is BIG and real: 30-60% of the picture height. It sits beside or in front of the card and overlaps the
  card edge only a little (5-15% of the card width), never the text.
- P4 The back is calm, blurred, in the same colour family; LOW saturation (median 0.07 wedding, 0.12 tenoyim, 0.15 bavarfen
  on a 0-1 scale).
- P5 Soft side light, a soft shadow under the card. Most cards are LIGHT overall (89% tenoyim, 92% wedding, 75% bavarfen);
  dark posters are the exception (bavarfen uses them most).
- P6 The card SHAPE is part of the design: deckled or torn paper, stone slab, hanging tag, arch top, die-cut cartouche, oval,
  rounded rectangle, framed panel, envelope with the card coming out. Rarely a plain rectangle.
- P7 FRAME kind: a rich 3D frame (carved gold baroque, carved wood, columns, art-deco gold lines) fills 80-95% of the picture.
- P8 POSTER kind: the object takes 40-55% of the width on one side, full height; the text is a centred column on the free side.
- P9 Nothing important is cut by the picture edge (a branch or flower may run off).
- P10 Real proportions, a real photographed look - never cartoon.
- FRONT / MIDDLE / BACK (his tenoyim study): FRONT = one hero object at the side or a lower corner, a little over the card
  edge; MIDDLE = the card, centred, straight on, big; BACK = calm and soft (blurred room, marble, linen, solid colour, bokeh).
- BLEND (Moshe Dec 7, 16:25: "look at his photos they all blend the front with the back", L117): his picture is ONE
  composition, never separate items with gaps on a table. Flowers come out from BEHIND the card's corners (tbs-054, tbs-026),
  the card sits IN or ON something (in its envelope tbs-041, in a frame tcs-023, on a stand), a branch crosses a card corner
  (tbs-049, tcs-024). The card shares the scene's tone.

### 4.4 His text stack (Hebrew), top to bottom, centred
1. Tiny opening: בס״ד / a pasuk / "ברוב שבח והודיה..." / "הננו מתכבדים..." - 2-4 lines, the SMALLEST text on the card.
2. HEADLINE: 2 stacked lines, HUGE: 55-75% of the card width, 22-30% of the card height, leading 0.85-0.95 (lines almost touch).
3. "של בננו החתן..." small, then the NAME - the 2nd biggest Hebrew line, bold.
4. Date / parsha medium-bold; Hebrew date small under it.
5. Venue medium-bold; address small (his English address upright and clear).
6. Tiny "המצפים לראותכם", then the FAMILY NAME - often in a handwritten SIGNATURE script (the "life" at the bottom).
Per simcha it differs (section 10). Size ratio headline : body about 7-9 : 1 (ours used to be 4 : 1 - "flat / square").

### 4.5 Three size tiers (measured; our 1080 x 1440 canvas)
Headline H (160-230px) : MID bold lines about 0.30 H (55-70px: weekday, hall, the name, "שב״ק פרשת") : small lines about
0.12 H (24-28px) : tiny opening lines about 0.10 H (22-24px - our phone minimum is 22). Text fills the card: first line about
6-8% below the card top, last line 6-8% above its bottom. Groups: lines inside a group close (gap about 0.3 x line), the gap
BETWEEN groups 2-3 times bigger - the reader sees 4-6 blocks, not 15 lines.

### 4.6 His lettering - the headline carries all the personality
Body text is plain; the headline type changes every time. His headline TYPES (we call them slots):
- T1 BRUSH calligraphy, thick-thin, upright (his favourite for tenoyim/wedding headlines and names).
- T2 HEAVY SEFER serif (Frank-Ruehl / Hadassah look) - dignified, the chassidish default.
- T3 HEAVY BLOCK / modern bold - strong, one colour; bavarfen one-word "באווארפן".
- T4 THIN TALL modern (condensed, elegant) - "שבת / אויפרוף", dark posters, gold frames.
- T5 SCRIBE PEN (calligraphic pen, Sofer-like but light).
- T6 STAM with crowns - ONLY for Torah / sefer simchas (hachnosas sefer torah, siyum).
- T7 SIGNATURE SCRIPT (refined Hebrew handwriting, not a marker) - the family / chassan name at the bottom.
- T8 ENGLISH SCRIPT (Great Vibes / Pinyon look) for English names; small caps serif for English details.
- T9 The two-font headline: word 1 SMALLER in a lighter type, word 2 HUGE in a heavy type (thin brush "שמחת" over heavy
  "חתונה"), or one family in two sizes. Never two words the same size AND weight.
- T10 The bottom name in a signature script is on about half his cards, and BIG (close to the mid size).
- T11 At most 3 families on a card (headline, body, script).
Body: ONE plain serif (David / Frank Ruhl look) in 2 weights (regular small lines, bold day / hall / names).

### 4.7 His colour
- C1 MONOCHROME TEXT (hidden rule): on most cards ALL text is ONE hue (brown with brown, plum with plum, white on dark).
  Lines differ by SIZE and WEIGHT, not colour. At most ONE accent.
- C2 The accent goes on the headline, or the headline + 1-2 key bold lines. Never on small lines. Never three colours.
- C3 The ink comes FROM THE PICTURE (eyedropper on the hero/frame), same hue (within ~15 degrees), darkened until contrast
  is at least 7:1 for body, 4.5:1 headline. Never pure black: warm picture -> brown-black #2e2414 / #3a2414; cool -> navy
  #1d2433.
- C4 Light card: deep ink. Dark card/poster: cream or white text, headline gold (#d9b46a-#e8c378) or white. Never grey on dark.
- C5 Gold on a light card is a DARK ochre (#735720 or darker), never bright yellow-gold.
- C6 The picture: 3-4 colours make 90% of it; one family + one metal.
- C7 Temperature agrees: warm picture -> warm inks.

### 4.8 How he scales
He builds ONE text layout and re-uses it on 6-12 backgrounds (sheva brachos sb-001..023, English tenoyim tbs-0xx), and even
re-uses the same background with new text (tbs-041/041e, ss-006 = sss-001). So layouts may repeat (L111) - the picture carries
the feeling.

### 4.9 Simcha codes (his colours + his kind of object + headline words)
| Simcha | Colours | His objects | Headline |
|---|---|---|---|
| Tenoyim | cream, sage, blush, gold; black+gold; plum | calla lilies, roses/peonies, cherry blossom, hanging gift TAG on twine with olive/roses, columns/arches, violin/cello/guitar/African drum, vodka bottle, grapes + wine, quill + scroll, envelope with wax seal, pampas in a black vase, stone slab + gypsophila | שמחת / תנאים (or מסיבת תנאים, תנאים alone, or the names as the headline) |
| Bavarfen | black+gold, whisky amber, cream, fur brown, navy | whisky/tequila bottle + glass (9 of 33), shtreimel (on a stand bfc-008, framed, fur as background), red wine splash, silver candlesticks (schedules), gold/rococo/deco frames, gypsophila / hydrangea on cream | באווארפן alone, or שבת / אויפרוף (never שמחת above it - L46) |
| Wedding | purple+gold, black+gold, cream+eucalyptus, navy | violin, piano, sax, trumpets, wine bottle + glass, stone arch with vines, roses in a baroque frame | שמחת (small) / חתונה (huge) |
| Sheva Brachos | black+gold, cream, blush roses | violin/cello, rose walls, a frosted panel before a blurred hall, kraft envelope with eucalyptus, gold frames, candlesticks (schedules) - NEVER food or cake | שבע / ברכות |

### 4.10 Where his practice differed from ours (and the fix we made)
1. Our props sat small in one corner; his are BIG and BALANCED (P2, P3) -> L84.
2. Our text used 3 colours; his mostly ONE hue + at most one accent (C1, C2) -> L84, M7.
3. Our mid lines were 0.23 of the headline; his about 0.30 (S1) -> M8 0.26-0.40.
4. His bottom name is in a signature script on half his cards; we had no refined Hebrew script -> our MZ Hand fonts now.
5. He sometimes tilts the whole card with the text; we keep text straight (L43) until Moshe says otherwise.
6. His tiny lines are smaller than 22px; we keep 22px for the phone.

==========================================================================================================================
## 5. Our rule: HIS style + OUR concept
==========================================================================================================================
Moshe: "use his concept but own design and different fonts" (Dec 2); "Its a copy we cant do the same we said only concept"
(Dec 5, L80); "His style of layout, fonts, background - but our own designs and new concepts" (Dec 6, L83); "We can mix but
I want originality as well" (Dec 7, L88).

TAKE from him: the simcha code (colours + the KIND of object that belongs to the simcha), the card kind, the balance rule,
the lettering TYPE, the text stack, the size tiers, the colour method, how he uses front / middle / back, the blend. His common
set-ups (a card standing on a table with an object beside it, a frame filling the picture, a poster with the object on one
side) MAY be used and mixed (L88, L111).

NEVER take: one specific card of his recoloured; his exact object + placement + background together (L80: our cherry-blossom
dark poster copied his tks-003 set-up with new colours - rejected as a copy). Before the prompt, put the planned scene next to
his closest card: if it reads as his picture recoloured, start again.

ALWAYS add: at least ONE clearly original visual idea that none of his cards in that category has (an unusual camera angle -
flat lay from above, close-up, low angle; the object doing something - holding, framing, pointing; an unusual card shape or
material; a setting or light he never uses). Write it in the design's "idea" as "ORIGINAL: ..." (L88). The checker must be
able to SEE it in the picture.

Our 5 old rules (still true, from the first days): 1) the invitation is a PHYSICAL OBJECT in a real scene, never a flat card;
2) a story object in front, overlapping the card's edge a little; 3) the headline is the HERO, huge, two stacked lines;
4) the text below in clear tiers with air between groups; 5) a palette from his range (warm stone/wood in soft daylight, or
moody plum/navy/black with gold).

==========================================================================================================================
## 6. How to pick a concept (step by step, with every test)
==========================================================================================================================
Moshe: "Before you start creating, you always go through all his fonts, style, how he thinks, why he picked, learn what means
tenoyim ... You can't just make up on the go" (L79). "make sure you don't reuse the same concept that you've used before on any
of my designs or similar concepts. I want every one the single original one" (L82).

### 6.1 Read first (every time, L38)
rulebooks/00 HOW HE THINKS, rulebooks/00 THE DESIGNER - master brain, the category rule book AND its study file (04/04b
tenoyim, 06/06b bavarfen, 05/05b wedding, 07/07b sheva brachos), rulebooks/12 Font colours, RULES.md (ALL of it), CONCEPT
REGISTRY.md (every design's concept + the SET-UPS list), CONCEPT LOG.md, SCORES.md (recent failures), STATE.md.
Look at our own backgrounds: `python3 tools/contact.py <category>` and `python3 tools/contact.py all` make contact sheets
(L91, L109: compare with EVERY category - the kallah's chair repeated the other chat's Kisei shel Eliyahu).

### 6.2 Learn the simcha itself
- Tenoyim = "conditions": the families agree; the shtar tenoyim is read and signed; a kinyan (with a handkerchief, sudar);
  the two MOTHERS break a china plate (final like a plate that cannot be mended; a memory of the Churban); l'chaim (vodka,
  wine, lekach un bronfen); the vort with music. Belongs: shtar/scroll/quill, the plate, l'chaim, music, flowers, the gift tag,
  arches/columns, the chassan's gift (watch, silver), the kallah's gift. NOT tenoyim: scissors and hair (upsherin), tefillin /
  talis (bar mitzvah), baby things, chuppah/rings/veil (wedding), candlesticks (Shabbos/wedding gift - L78), dreidel/menorah.
- Bavarfen / aufruf = the Shabbos before the wedding: the aliyah, the candies thrown, kiddush / l'chaim, the tisch, the
  shtreimel. The PICTURE must say AUFRUF by itself (shul, aliyah, chassan) - a frame or a plaque alone fits any simcha (L89.1);
  Shabbos things alone (challos, candles, a Shabbos lamp) say "Shabbos", not "aufruf" (B12 lost points; the Dec 7 lamp concept
  failed the gate).
- Wedding things (L14): the veil, the kallah's jewelry (careful - feminine, L30), the ring box and ring, the glass wrapped
  for breaking, the chuppah, the hall; his own range: music, wine, stone arches with vines, roses in a frame.
- Wedding: the chuppah is under the OPEN SKY for a chassidish family (Rema EH 61:1, L94) - never an indoor chuppah, never a
  ballroom chuppah, never a Gothic church look.
- Sheva brachos: seven festive meals; his look is elegance (satin, kraft envelope, violin under an arch, black + gold). NO
  FOOD and no cake as the picture (L111.2).

### 6.3 The tests (all must pass)
1. THE YID TEST (L12): "Would a Yid see this and think 'tenoyim' (or this simcha)?" If it belongs to another simcha, no.
2. THE PICTURE-WITHOUT-WORDS TEST (L107): cover the card; the objects alone must say THIS simcha. Seasonal symbols (bokser,
   apples + honey, menorah...) read as the holiday - keep them out of the hero AND the echo.
3. THE REGISTRY TEST (L22, L82, L106, L107): search CONCEPT REGISTRY.md and every designs/*/design.json "idea" across ALL
   categories and both chats for (a) the object, (b) the MEANING word (l'chaim, kiddush, sweets, music, flowers, gift, time,
   Torah ornament...), (c) the KIND of picture (a fruit plant + its fruit = T17). One concept = one design. Near cousins count
   as repeats: a second instrument, a second l'chaim drink, a second sweets table, a second flower spray or vase, a second gift
   or gift tag, a second blossom branch, a second Torah ornament (B16 tas vs C2-B1 Torah mantel cost 5 points), "time" (T18
   hourglass vs C2-BM2 pocket watch). Background flowers are not a concept.
4. THE COPY TEST (L80): next to his closest card - not his picture recoloured.
5. THE ORIGINAL TEST (L88): name the one original visual idea ("ORIGINAL: ..."), checked against the category book's list of
   HIS objects (L110.5).
6. THE OUR-OWN-SET-UP TEST (L89.2, L110, L111): compare with OUR designs of the same category (wall, light, card kind, which
   side the object is). A layout may repeat only if the object, card shape and palette are clearly different; "looks the same
   as one of ours side by side at phone size" = repeat. B5 was our B3 mirrored; CH1 repeated T3/T7's set-up.
7. THE DIGNITY / CROWD TEST (L30, L84): nothing feminine for a chassidish crowd (no jewelry box, no perfume bottle, no pearls);
   no modern-trendy props (B1 candies were "too modern").
8. THE HALACHA / MINHAG TEST (L94, L101, L108, L113): would a chassidish family see anything "not ours"? Examples that failed:
   the chassan's crown (post-Churban ban on bridegrooms' crowns, Mishnah Sotah 9:14 - L101); an indoor chuppah (L94); a sefer
   on a seat or chair, a sefer lying spine-left = face-down (L108); ANYTHING resting on seforim - hat, shtreimel, becher, card,
   cloth (bizayon seforim, Kitzur SA 28:9 - L113); a cross on a Torah crown (L114); an onion-dome / ogee card with a star
   lattice = a mihrab / Eid template (L92); an upright arched pale card on a stone ledge outdoors = a matzeiva (L103);
   a cloth over an upright arched card = a ghost / figure (L100); foods in a ring around the card = a seder plate (L55).
9. THE OBJECT-FOR-A-PERSON TEST (L100): an object that stands for a person (veil, crown, hat on a stand) easily turns into a
   figure or tombstone - avoid or handle with great care.
10. THE PEOPLE TEST (X6): no people, no hands, no faces - ever (the kinyan idea is allowed only WITHOUT a hand, L98).

### 6.4 The REJECTED list - never offer again, not even changed a little (L30, CONCEPT LOG)
papercut + scissors (upsherin); tallis bag (bar mitzvah); handkerchief on a gold-edged board (looks like a frame); jewelry box
with pearls (feminine); a writing box with text on the open lid (reads as a jewelry box); a plain cream card on a windowsill
("a box in a scene"); the tsimbl ("His has more life into it", L77); the kittel (W5R, "I don't like this idea of a Kittle");
T6 two bechers ("don't like the whole thing, delete"); C2-T1 ("delete this one"); a tiered fondant cake for sheva brachos;
the nedan chest (T4 remake, does not read as an engagement); the chassan's crown (L101); his cherry-blossom poster set-up (L80);
a perfume bottle (W7, feminine). Also retired pictures: W2's first picture (squeezed, L33).

### 6.5 Who invents the concept: the CONCEPT PLANNER (L100)
The maker no longer invents concepts alone. A separate agent (the concept planner, prompt in Appendix A21 section 1) reads all
the rules, the registry, SCORES and the contact sheets, and returns: the concept in 3 lines, the 2 closest existing designs and
why it is different, and a full picture prompt that passes promptlint. Then the maker generates it.

### 6.6 Write the plan BEFORE any picture (LOOP step 0)
In SCORES.md: simcha code, card kind (scene / frame / poster), concept + one-line meaning, ORIGINAL line, balance kind
(symmetric / diagonal / poster side), card shape, headline slot (type), body face, the ink hue it will take from the object.
Different kind / shape / slot from the last 3 designs. Then add the line to CONCEPT REGISTRY.md (and the set-up to its
SET-UPS list) and CONCEPT LOG.md when the design ships.

### 6.7 Concepts that worked (for the feel of a good one)
- E1 The Shtar and the Witnesses (first-check 96): the tenoyim contract with two witness pens - says tenoyim by itself.
- T3 Marble at Dusk (95), T7 The Young Oak (95).
- T20 The Pieces of the Plate (96): the broken plate in its sage napkin on a silver tray, tucked under an arched card, sprigs
  from behind the corners - the moment AFTER mazel tov. Moshe said "Yes" before it was made; then L117 (blend) came from it.
- T19 The First Bud Opens (95 with the concept half lost: a second flower vase in tenoyim).
- B9 From the Ezras Nashim (100 after fixes): the view from the women's gallery down to the bimah.
- B17 (Yaakov's Claude) the shtreimel seen from the side on its own clasped box at the tisch (95).

==========================================================================================================================
## 7. The background picture
==========================================================================================================================
### 7.1 What a passing picture looks like (all of these)
- Portrait 3:4, delivered at 1080 x 1440. Photorealistic still life, real materials (paper, linen, porcelain, silver, wood,
  petals) - no cartoon, no AI patterns.
- ONE big blank CARD: 60-80% of the picture width (min 58-60%, L97) and 70-88% of its height (under 70% tall = not sent to the
  check, L112.5; schedule cards at least 62% wide, L64). Straight on, square to the camera (no perspective tilt), a REAL SHAPE
  (L39: arched top, segmental arch, scooped / cut / rounded corners, deckled or torn edge, cartouche, tag with a hole, stone
  slab with rough edges, scalloped, oval; at most one plain rectangle in five designs), visible THICKNESS, a stand / easel /
  base or lying flat, a soft CONTACT SHADOW, lit by the scene's own light (L93.1 realism). Often a fine printed gold line
  about 3% inside its edge. Completely blank - no letters, no marks.
- ONE HERO object, BIG: 30-60% of the picture height (L84, L87), real proportions (L41: never stretch an object; ask for the
  camera closer instead), beside the card - never covering the text area. It may touch or tuck under the card edge by about
  6% of the card width (L85).
- An ECHO on the opposite diagonal, about HALF the hero group (L96.3), so the picture is BALANCED (P2). Or a symmetric pair,
  or a poster side.
- BLEND (L117): the hero and/or echo tuck UNDER the card's edge or come out from BEHIND its corners; the card sits IN or ON
  something. Overlaps stay on the card's OUTER corners and edges; the text area stays blank.
- AIR: nothing touches the picture edge, at least 3-5% air on every side (L107.4, the prompts ask 5%); the top of the object
  never cut (L18: "the right side goes all the way to the top, it gets hacked off").
- BACK: calm, muted, the same colour family as the card, no busy detail behind the text, a sharp repeating pattern blurred
  (L92.4). Saturation targets: walls / linen 0.06-0.12 (his medians 0.07 wedding, 0.12 tenoyim, 0.15 bavarfen); a dark wall
  must be near-black (L89.7). Light: soft, from one side, no glare, no sun rays, no flames unless the object is a lamp - and a lit
  lamp must visibly light the wall/card (L90.1).
- NO people, hands, faces, letters, Hebrew, numbers, logos, labels, watermarks anywhere (X6).
- NO crosses anywhere (L114), no mihrab shapes (L92), no matzeiva look (L103), nothing on seforim (L113), seforim spine on the
  RIGHT (L108), shtreimel = his kind (L86, L119, L120).

### 7.2 The prompt - house style (copy the shape of Appendix A22, prompt_T20_plate.txt)
Sections, in this order, each a short paragraph:
1. First line: "<ID> (a NEW picture - ignore all earlier pictures in this chat) Photorealistic still-life photograph, portrait
   3:4, 1080 x 1440, <camera: straight on / flat lay from straight above>. A completely blank card: no text, no letters, no
   marks of any kind on it." (blank said at the START and the END - L27 PROMPT FIXES 1.)
2. Scene: the moment and the place in plain words ("a quiet, light chassidish home on the evening of the tenoyim, a moment after
   the plate was broken..."), the surface (one smooth tablecloth of pale warm stone-grey linen, no wrinkles, no pattern...).
3. The card: material and thickness ("one large, thick printed invitation card of heavy ivory cotton paper, clearly a PAPER CARD
   (not porcelain, not a plate, not a frame)"), the exact SHAPE, the printed gold line, the edge that shows the thickness, its
   POSITION in % of the picture ("spans from about 31% to 95% of the picture width and from about 5% to 79% of the height"),
   its shadow, "Nothing lies on the card."
4. The hero: exactly what it is, its parts, its colours (greyed!), its position and size in % ("about 44% of the picture
   height"), how it meets the card (L117: "lies partly UNDER the card's edge" / "comes out from BEHIND the card at its corner,
   overlapping only the outer corner"), its shadow.
5. The echo: what, where (opposite diagonal), size ("about a third / half of the hero's size"), "covers nothing of the card".
6. Light and colour: light direction, "no glare, no bokeh, no flames, no sun rays", the palette in 4-6 words, "Muted, low
   saturation overall (about 0.08 on a 0-1 scale); the tablecloth's saturation stays between 0.06 and 0.12", greyed hero colour
   limits, "Real porcelain, real linen... no repeating AI texture, no scaly or crackled surfaces."
7. Composition: "everything has clear air from every edge (at least 5%) ... nothing is cut and nothing touches an edge. No
   perspective tilt." + the L55 sentence when there is a tray/plate/food: "The objects are NOT arranged in a circle around the
   card, there is no round tray or plate under the card, and it must not look like a Passover seder plate." + "Exactly one card,
   one ..., nothing else on the table: no seforim, no bottles, ..." (the list of things that must NOT appear in THIS scene).
8. Closing: "No people, no hands, no faces. No text, no letters, no Hebrew, no numbers, no logos, no labels, no watermark. The
   card carries no writing. The card is completely blank."
Words that must be in every prompt (promptlint checks): no people, no hands, no text; the card's thickness; a contact shadow;
low saturation; "at its real, natural proportions" for any real object (L41).
Run `python3 tools/promptlint.py -f prompt.txt` until it prints "promptlint clean" (L98). It catches hands/people/faces,
the L30 rejected ideas, ogee/mihrab, Gothic / indoor chuppah, known repeats, a sefer on a seat, things on seforim, a pale
arched card on a stone ledge.

### 7.3 Prompt wordings learned the hard way (PROMPT FIXES)
- Blank: "completely blank: no text, no letters, no Hebrew, no logos" at the START and the END (L27.1, L3).
- Give every size as % of the picture height and width (L27.2); the numbers must add up (card % + margins <= 100, L62).
- "faces the camera straight on, not tilted" (L3). "a TALL portrait-shaped card, clearly taller than it is wide" (L11).
- "the whole [object] is fully in the picture with empty space above it (about 12% of the height) and below it; nothing is cut
  off at the top" (L18). Ask for the object LOWER with space above rather than cropping (L31).
- A big prop that must overlap: "LARGE, close to the camera ... clearly overlaps only the lower-left corner, in front of it" (L2,
  L6) - BUT since L85: place the CARD off-centre first ("its left edge at about 36% of the picture width, right edge at 92%")
  and the object BESIDE it, touching the card edge by at most 6% of its width. "Make the object bigger" with a centred card
  makes the object cover the text room.
- Blend (L117): "the [hero] lies partly UNDER the card's edge" / "[sprigs] come out from BEHIND the card at its corners,
  overlapping only the outer corners". Drop "just clear of the card" and "a strip of table shows between them".
- Poster: say plainly there is NO card and the text goes on the open area; "the upper 60% of the picture is an open, calm dark
  area" (L48, L63).
- A crown / breastplate: "a small crown topped by a plain round silver ball, NO cross, no fleur-de-lis" (L114).
- A shtreimel (L86, L119, L120): "a wide round Chassidic shtreimel seen from the SIDE with the camera almost level (its top
  surface not visible: no opening, no velvet showing), a round drum of upright sable fur with lighter tips, wider than it is
  high (about 1.2 : 1), flat level top, natural brown (not ginger)". On a box: the hat clearly NARROWER than the lid, its curved
  lower edge and contact shadow on the lid visible. Wrong words: "like a shaving brush" (gave a make-up brush), "taller" (gave
  a square block). The B2 low flat fur ring reads as a SPODIK (L119). Mute the fur to about saturation 0.6.
- Seforim: "Hebrew seforim standing on their own with their spines on the RIGHT, nothing on top of them" (L108, L113).
- A geometric-carving object: "only geometric carving, no leaf, vine or floral carving anywhere" (ChatGPT log C6).
- A board/panel: "no gold edge on the board, no border, no frame around it" (C2: a gold edge reads as a picture frame).
- A box: show its body, "clearly a box, not a frame" (C3).
- A lit card: "the card is lit by the lamp from the right: a warm glow on its right half, a soft shadow on its left" (C8).
- Never write words that invite ChatGPT's own extras; list what must NOT be on the table (it adds lavender, napkins, jars when
  you "edit the image" - L11).
- After TWO failed fix prompts, write a FRESH prompt with the wording fixed (L85); at most 5 pictures per design, then stop and
  ask the owner (B17 went to 10 pictures with Yaakov's OK each time).
- When a concept fails the gate twice on the same picture KIND, drop the concept (L109); one 3rd picture is allowed only when
  each gate named DIFFERENT, fixable build faults.

### 7.4 Making the picture in ChatGPT (how we do it)
- Use chatgpt.com in a BROWSER (Claude's built-in browser on Moshe's computer, where he is signed in; Yaakov uses his own
  ChatGPT). Never the ChatGPT desktop app, never Moshe's screen (L52, L57). The computer must stay awake.
- Open your OWN tab and your own new chat (L66). Both chats used the same ChatGPT account: the new-chat box may hold another
  chat's unsent draft - NEVER clear someone else's text; check the box is EMPTY first; if not, send your prompt as a follow-up
  inside one of YOUR older chats (its box is separate) (L70). The box also keeps a copy of the last sent prompt as a draft (C2 L47).
- Model: Instant (fast; same image quality). Insert the prompt with JavaScript execCommand('insertText') (never type a long
  prompt - Return would send it early), check the box holds EXACTLY one prompt (L61), press Return, check "Creating image"
  appears. Stop any "Creating 2+ images". "Which image do you like more?" = ChatGPT's own A/B test: take either.
- Send all prompts first, one chat each, keep each chat's URL; come back after about 110 seconds.
- Grab the picture with the canvas -> toDataURL JavaScript (tools/picture/grab.py has the snippet), keep the text under about
  780,000 characters (else the picture is cut half grey). NEVER click Download (it opens a Save box on Moshe's screen).
  Decode: `python3 tools/picture/grab.py <tool_result> raw.jpg`.
- To show ChatGPT a studio picture: new Image() crossOrigin='anonymous' from moses699.github.io -> canvas -> File -> paste
  ClipboardEvent into .ProseMirror (fetch is blocked by CSP, img is not).
- PUSH BACK (L27): check every picture against the prompt (blank card? size? things where asked? nothing extra? whole object?
  real shape? shadow?). If wrong, reply in the SAME chat with ONE exact fix: "Keep this exact image, only one change: ...";
  for realism say "keep the card's thickness, stand and shadow" (L93). Write the cause as a new PROMPT FIX.
- NEVER reuse an image (L51). If ChatGPT returns a picture it already gave: "This is the same picture you already gave me. Make
  a completely new one, with a different object, angle and setting."
- Saving credits: every lesson goes into the next prompt so the first picture comes out right.
- Older ways, retired: the ChatGPT desktop app with computer use (clicks, Save As - L37, retired by L52); the first layout
  engine lay.py (L7, replaced by tools/remake/build.py); IMG.LY / CoDesign
  asset_generate (google/nano-banana-2, ~144 credits each; it cannot use local fonts on Windows).

==========================================================================================================================
## 8. Fixing the picture after ChatGPT - air, padding, muting, retouching
==========================================================================================================================
ChatGPT gives about 1024 x 1536 (2:3) or 1086 x 1448. We need 1080 x 1440 (3:4) with air at every edge.
- NEVER crop into the object to make 2:3 into 3:4 (L31: "I don't want cropping, I wanted to bring it down a little"). Take the
  3:4 window only from empty wall/sky/table; if the object then touches an edge, ADD air instead.
- PAD (add air): `python3 tools/picture/pad.py in.jpg out.jpg LEFT RIGHT TOP` adds strips built from each side's own per-row
  colour plus fine grain, then resizes to 1080 x 1440. Better for textured surfaces: mirror the edge and inpaint, then add
  matching grain. Check the seam at 1:1 and 4x - a grainless strip or a ghost block is a V4 loss (B16 lost 3 points on a grey
  ghost block at the right edge, x 1066-1080). A card that is too short may be stretched taller through its BLANK middle and
  the wall (B17: +60 to +158px), then the picture goes back to the gate.
- MUTE (bring the background to his saturation): `python3 tools/remake/mute.py in.jpg out.jpg <card mask or box> [factor]
  [region=x0,y0,x1,y1,factor ...]` - even muting outside the card with a wide soft feather. Or the per-design script style
  of tools/picture/mute_example.py: scale saturation everywhere, but KEEP the hero colours with masks by hue (green / pink /
  gold), dilated and blurred. Lessons: box masks leave visible patches (L90.1 - even over the whole area, no boxes, no seams);
  a green-hue mask missed the sage napkin; a gold mask caught the napkin's cracks; muting can leave a halo around objects.
  Measure after: print the median saturation of the wall, the table, the card (targets 0.06-0.12 background).
- RETOUCH AI TEXTURE (L93.2, L96.1): look at every big flat area (cloth, wall, wood, sky) at 1:1 in 600px crops - texture is
  invisible in a small view. Scaly, crackled or repeating patterns, broken weave, strange stains: an edge-preserving
  bilateral smoothing ONLY on that cloth, with the card, plate, tray, silver and flowers PROTECTED by masks, plus fresh fine
  grain so it does not look plastic (tools/picture/retouch_cloth_example.py, made for T20's linen). Lessons: an unprotected
  bilateral filter posterised the silver tray; a spray mask too wide kept an ochre band. Each retouch -> look again at 1:1.
- A cross, a letter, a wrong detail: retouch it out cleanly or make a new picture.
- Measure the real card: `python3 tools/cardsize.py background.jpg` -> card_size [w, h] (fractions) and its bbox. The card must be
  >= 0.58-0.60 wide and >= 0.70 tall; write it into the spec ("card_size").
- EVERY change after a gate needs a NEW gate (L99) - W12 and D1 skipped the re-gate after fixes and failed the first check.

==========================================================================================================================
## 9. The picture gate (independent) - LOOP step 2a
==========================================================================================================================
Why: pictures cause the biggest losses (B5 89, B7 88, B8 84 lost most on V4/V5). Since L90 the bare picture is judged BEFORE any
text is built. The gate is a SEPARATE agent or session that did not make the picture (prompt: Appendix A21 section 2).
It reads LOOP, RUBRIC, RULES (L88-L120), rulebooks 00 + the category book, the registry, the contact sheets, and scores:
| V1 | nothing that matters is cut, air at every edge | 8 |
| V2 | balance (pair / diagonal / poster side), hero 30-60% of the height and REAL, front and back blend (L117) | 10 |
| V3 | the card big (60-80% wide, 70-88% tall), a real shape, real thickness/stand/shadow | 6 |
| V4 | the back calm, muted, same family; no seams, halos, box patches, AI texture | 6 |
| V5 | concept 5 (this simcha without the words, new in the registry by object, meaning and picture kind, dignified) + originality 5 | 10 |
GO = 37/40 or more and no hard fail. It checks at 1:1 and 4x, measures the card in px and %, and writes gate<n>.json with
V1-V5, total, go, hard_fail, lost, notes, fix, card_px and safe_text_rect (the box 40-45px inside the card border where text
may go). NO-GO -> fix (ONE fix prompt, or a retouch) or a new picture, then a new gate. Send to the text step only with GO.
Gate history that taught us: B17 (Yaakov) gates 24 -> 27 -> 37 -> 40 -> (owner rejected the hat) -> 27 -> 32 -> 40; T20 gates
to 38 after 4 gates; T19 37 after 2 pictures + 3 retouches; B2 shtreimel dropped after 2 gates (hat ON seforim = hard fail,
L113; then a spodik); B2 bimah steps dropped after 3 gates (the model would not draw a bimah platform).

==========================================================================================================================
## 10. The text - stack, sizes, spacing, wording, sample text
==========================================================================================================================
### 10.1 Hard minimums on the 1080 x 1440 picture (L5, L76 - tools/check_text.py fails the commit below these)
small lines >= 22px; names >= 34px; day and hall lines >= 42px; English >= 27px; a 2-line headline >= 158px; a one-line headline
>= 110px (L73); contrast >= 4.5 for every line; every font a key in fonts/catalog.json; no banned font; at most 3 families;
no tilt; the sample dates agree. People see the card at about 390px wide: always look at the phone-size view.

### 10.2 The size tiers (S1, M8)
Headline H 158-230px. MID lines (day, hall, name, parsha) 0.26-0.40 of H (target 0.28-0.33; e.g. 44-60px under 170-190).
Small lines 22-28px. Names >= 0.34 H (L112.2) and the small headline word (שמחת / שבת) wider than every name line (L106.4).
At most 5 BOLD lines under the headline; small lines like "קידושא רבא" stay regular (L112.3).

### 10.3 The headline (S2, T9)
2 stacked lines, tight leading (0.85-0.95). The big word fills 55-75% of the CARD width - builder HW = 0.65 x the card's inner
width (L93.3, L102) - and it is the WIDEST line on the card. Never wider than about 80% of the panel (L72). The small word
(שמחת / שבת) is 0.55-0.65 of the big word's size (L90.2, L95.4), straight, same family or the same letter family (L43), the
same colour as the big word (L110.3 - no two-tone headline in colour options). One-line headline only for long words or a wide
card (110px+).

### 10.4 The names read SECOND - by INK, not by size (L89.4, L97, L116)
The reading order on the phone: headline, then the names, then the day/hall. Measure it: `python3 tools/inkcheck.py <card
width px>` in the work folder prints, for every option, the name's ink height and pixel ink against the day line (big-3) and
the hall line (big-4). Name ink height >= 1.15 x the tallest day/hall line AND name pixel ink >= theirs. A light or hairline
name face (MZ Mix 051, MZ Sefer 09, MZ Light *) at 0.34 H still loses to 48-59px David Bold day/hall lines. What works: a
HEAVY face of a DIFFERENT STYLE from the headline (L16, L95.2, L97.2): heavy serif names (Frank Ruhl Libre Black 64-68) under a
display/sans headline; heavy narrow names (MZ Narrow 03 / 07) under a thin or sefer headline. The name is not wider than the
headline (L95.5); a long name goes on 2 lines. The kallah's name gets the same weight as the chassan's (L96.4).
Narrow headlines (MZ Narrow 08, Mix 057) need a big size, which makes the 0.26 day/hall lines heavy too - prefer a wider
headline face for the main. After tools/promote.py, re-check every option's names (promote keeps their old fonts).

### 10.5 Groups and spacing (S5, L89.3, L102, L68)
Lines that belong together sit close (GIN_VIS about 14-16px of real ink between them); the room BETWEEN groups is 2-3 x that,
shared evenly. The builder reflows on the REAL ink boxes and prints "group gap" - aim for 2-3 x GIN_VIS. FILL THE CARD: text
grows first (body never under ~26px on a phone), then the spare room goes BETWEEN the groups, down to just above the bottom
object; no empty band at the bottom (L68, C2 L52: "the fonts has to be spread out more to the bottom"). Poster text needs air:
at least 60px above the first and below the last line (L48). Fewer lines rather than smaller or tighter lines (L50, L56: a dark
poster gets the SHORT text set - headline, names, date, place).

### 10.6 Placement
Everything centred on the CARD's centre line (CX), not the picture's (S6). Margins inside the card >= 8% of the card width;
the widest small line <= 85% of the card width. Every line inside the card's safe text box (SHAPE) and outside every keep-out
box over the objects (BLOCK) with 20px of air from the real object pixels (leaves over the card) in every option (L107.3).
No tilted lines (L43: "the name in the bottom is crooked ... you could make it aligned together"). Not every line flush to one
edge (L17: "very square on the right side"). A round/oval card takes centred text inside an inner oval about 80% of the rim (L4).

### 10.7 The stack per simcha (his order; our builders in tools/remake)
TENOYIM (tng.py): בס״ד / "ברוב שבח והודיה..." tiny -> the couple lines small BOLD "בשמחת אירוסי בננו החתן ... נ״י" /
"עב״ג הכלה ... תחי׳" -> NEW (L118, Yaakov): the mechuten line "בת מחותנינו מו״ה <name> הי״ו" (id small-c, body face and ink,
same size as "עב״ג הכלה", its surname = the second family) -> HEADLINE "שמחת / תנאים" -> tiny "שתתקיים אי״ה בשעה טובה
ומוצלחת" -> day + parsha BOLD, Hebrew date small, English date small (or the time in the date line) -> hall BOLD, address
small -> tiny "המצפים לבואכם" -> the FAMILIES (signature line, e.g. "משפחות כהן ושטערן" - Yaakov: "Add Mishpachass in hebrew to
the signature"). Variants of his: names ABOVE the headline (2 of 3 of his), names as the headline (tbs-037), one-line
headline (tbs-053), "תנאים" alone, "מסיבת תנאים" (personal).
BAVARFEN: CHUSEN card (bavc.py) - one big word "באווארפן" or "אויפרוף", short details, the chassan's name at the bottom in a
signature face. MECHITEN card (bav.py / bavg.py) - "שבת / אויפרוף" two lines ("שבת" about 0.6 of the big word), "של בננו
החתן ... נ״י", shul + address, kiddush; family at the bottom. SCHEDULE card (sched.py) - "שבת באווארפן" one line on top, then
TWO columns of events (kabbalas Shabbos, tisch, shachris + aliyah, kiddush, seudos), each with place and time, a gold vertical
rule between. NEVER "שמחת" above the bavarfen word (L46: "I don't like the word simchas over there"). Spelling: אויפרוף,
באווארפן (his spelling, L53), "קידושא רבא" (not רבה, L89.5).
WEDDING (wed.py / wedg.py): tiny opening -> "שמחת" small over "חתונה" huge -> tiny "וואס וועט פארקומען בשעטו״מ" -> Yiddish
weekday "דינסטאג נאכט" BOLD -> tiny date -> hall BOLD -> small English address -> tiny "החתן" -> the groom's name, 2 lines.
SHEVA BRACHOS (sbg.py): tiny "הננו מתכבדים בזה להזמינכם להשתתף..." ABOVE the headline -> "שבע / ברכות" (same size, or one
line) -> "אשר נערוך לכבוד שמחת נישואי" + the couple -> tiny "שתתקיים אי״ה" -> day + parsha BOLD -> time -> hall BOLD + address ->
the host family at the bottom, bold, often 3 short lines ("דוד שמחה / בערקאוויטש / ומשפחתו").
MAZEL TOV (not an invitation, L60): who wishes -> "לכבוד ידידנו ..." -> the NAME (2nd biggest) -> praise -> "לרגל השמחה השרויה
במעונו" -> which simcha -> blessing -> signed; "מזל טוב" huge.
ENGLISH cards (L75): a script hero word (Great Vibes / Pinyon Script / Alex Brush), small caps details in ONE clean face (Cinzel
/ Montserrat / Playfair Display), day / place / hosts in the script; design.json "language": "en".

### 10.8 Wording and sample text
- The Hebrew date, parsha, weekday and English date must agree - check them with a calendar (L9: 19 Kislev 5787 is a Sunday).
  Samples used: tenoyim ביום ה׳ פרשת וישב / כ״ג כסלו תשפ״ז / Thursday, December 3, 2026; wedding Tuesday, parshas Vayigash,
  5 Teves 5787 = December 15, 2026 (reception 6:00, chuppah 7:00); aufruf Shabbos parshas Mikeitz, 2 Teves 5787 =
  December 12, 2026. check_text.py checks the sample dates.
- Every design gets its OWN sample names, shul, hall and family (L112.4) so two designs are never twins (builders take
  chassan=, kallah=, families=, hall=, shul=). No full Name of Hashem in a sample shul name (B17: 'בית אל' -> 'בית קל').
- English text NEVER in a Hebrew font: its own line in David Libre Bold (or Frank Ruhl), upright, >= 27px, the main ink (L8, L9).
  Never light grey italic for information people need. English or numbers inside a Hebrew line: wrap each run in the
  direction isolates U+2066 ... U+2069 (C2 L49).
- Same set of lines in every design of a category (L9.4); join short lines ("date · English date") rather than shrink.
- Lulav CLM, Ozrad CLM, Gladia CLM, Tnua Libre, Bellefair, Miriwin have NO ״ ׳ - never put נ״י, ב״ב, בס״ד, תחי׳ in them (L24,
  L104); write "כהן - שטרן", not "וב״ב". Nesher Gadol has no digits/punctuation (headline only). preflight checks every glyph
  of every line against the real font file.

==========================================================================================================================
## 11. Fonts - the catalog, our MZ fonts, lettering types, pairing, options, the main pick
==========================================================================================================================
Moshe cares about fonts more than anything: "It's all the same and it's all square" / "a little bit more life into the fonts"
(L16); "You gave me all the same fonts. He has different fonts, different layouts" (L71); "The fonts are all the same fonts ...
check again every single time the competitions with fonts" (L74); "I don't like this font ... we don't use this font ever
again" (L33); "this is very very bad ... the whole fonts doesn't make sense" (C2 L65).

### 11.1 Where fonts live
- fonts/catalog.json - THE list (577 names -> files or google:). Use ONLY these names in design.json (check_text fails others).
- fonts/mz/ - our own MZ fonts from the Font Creator (208 installed: batches 1-7). fonts/mz/mz_catalog.json gives each one's
  kind (script 53, calligraphic-sefer 39, high-contrast-display 32, heavy-modern 29, light-modern 29, condensed 17, brush 5,
  narrow-heavy 4), jobs, pairs_with_kinds and width_em of "אויפרוף" / "תנאים" (at 158px a font fits 410px when אויפרוף <= 2.6 em).
  fonts/mz/USE_GUIDE.md, fonts/mz/HELD_BACK.md (what was held back and why). All MZ fonts share the same vertical metrics
  (ascender 950, descender -340), so a small word over a big one sits the same in every MZ font.
- tools/remake/heb_fonts.json - the builder's map of names to files.
- fonts.html in the repo - a specimen page.

### 11.2 Installing a new MZ batch (from the Font Creator / [CLAUDE-2])
Unzip into its own folder; for every font check all 27 Hebrew letters, ׳ ״ | , 0-9, A-Z, the metrics 950/-340; LOOK at a
sample line at full size (a נ that drops below the line reads as ן - batch 5 Mix 054/058/062 were held back for that). Copy into
fonts/mz, add to mz_catalog.json and catalog.json, note anything odd in HELD_BACK.md. MZ Hand fonts (cursive) set ״ high and loose
("נ"י" reads as נ "י) - use them only for family/signature lines WITHOUT ״; MZ Hand 23 and 26 are hand-PRINT and set ״ tight.

### 11.3 Our studio font for each of HIS lettering types
| His type | Use (examples) |
|---|---|
| BRUSH thick-thin (his main tenoyim type) | Lulav CLM (no ״!), MZ brush kinds, Miriwin (no space, no ״ - one word per line) |
| HEAVY SEFER | Frank Ruhl Libre Black, Shlomo Bold, Keter YG Bold, Drugulin CLM Bold, Hadassah Bold, MZ Sefer 09, MZ calligraphic-sefer |
| HEAVY BLOCK / modern | Hadassah Bold, MZ Mix 060, MZ heavy-modern, Secular One; Horev / Aharoni / Gladia / Tnua = modern only (L16, L89.6) |
| THIN TALL modern | Karantina Light, Yehuda CLM Light (really thin, L90.4), MZ Light 05/17, MZ Tall, MZ Mix 057 (light narrow) |
| NARROW HEAVY | MZ Narrow 01/03/07/08 (names, and "אויפרוף" on bavarfen) |
| SCRIBE PEN / calligraphic | Makabi YG (one line 110px+), Frank Sofer Bold, Nesher Gadol (no digits) |
| STAM with crowns | Stam Ashkenaz CLM, Sofer Stam - ONLY Torah / sefer simchas, only without a gap in תנאים, checked at full size (L42) |
| SIGNATURE SCRIPT | MZ Hand 01-26 (lines without ״), Ellinia CLM Bold (has the marks; rotate it - it was on D1, E1, T17, T3) |
| BODY | David Libre Medium / Bold (most designs), Frank Ruhl Libre; vary it sometimes (L90.5) |
| ENGLISH lines on a Hebrew card | David Libre Bold (or Frank Ruhl) only |
| ENGLISH cards | Great Vibes / Pinyon Script / Alex Brush + Cinzel / Montserrat / Playfair Display (L75) |

### 11.4 BANNED and risky
BANNED: Gveret Levin, Dana Yad, Nachlaot (marker / childish hands, L42, L65), Nesher Katon (L33), Refoyl (unreadable),
Ktav Yad (handwriting + slanted, L77), any slanted face (Trashim CLM Bold is slanted - not for headlines). Vilna Sofer Bold is
RETIRED as a headline (it was on 40 designs, L74). Shlomo Semi Stam's ח reads like "זז" (risky). The Ozrad CLM Bold file is a
THIN SANS, not a brush (L73). Fonts are judged by LOOKING at a sample sheet, never by name.

### 11.5 Rules for choosing
- At most 3 families per card: headline + body + names/script (bavarfen: 2 if possible, L72). Six fonts on one card was a disaster (L42).
- The headline's lettering TYPE is taken from one of HIS cards of the same category (name it in changes.md, L74). No two designs
  of one round share a type. T13 is about the TYPE CLASS, not the font name: three heavy-sefer headlines in a row (Keter, Drugulin,
  Frank Ruhl Black) count as the same (L105); heavy-sans after heavy-sans is a repeat (L110.2). The base headline font must not be
  the lead font of the last 3 designs, and not of the latest checked designs of the same category (L95.1, L112.1). Rotate:
  brush / thin-tall / heavy block / heavy sefer.
- The name face is a DIFFERENT STYLE CLASS from the headline (sefer / condensed / round-sans / pen / light-serif - Yehuda CLM
  counts as round-sans), never two heavy square sefer faces (L95.2, L97.2); rotate the name face too (L106.5).
- At most one design in three has every Hebrew line in one family (L95.3).
- For a chassidish card prefer sefer / brush letters over modern sans (L16).
- The headline font matches the scene's mood; look at every headline word at FULL size for broken spacing or odd marks (L42).
- Every character of every line must exist in that line's own font - base AND every option (L104); preflight checks it.

### 11.6 Options - every design carries 6-7 (L81, M2)
Moshe: "add to studio font options with a clicker I can pick which one I like ... from now on do like this with a few font
options, colour, font etc." So every design.json has "options": the builder makes P1-P6 (P1 = the main pick + 5 other headline/name
pairings); post.py turns them into chips F1-F6 (F1 = the main itself) + 2 colour options C1, C2 = 8 chips. Each option is a per-line override (font / size / colour / line_height / y) and MUST pass
check_text on its own and be "clean" in the builder. Spread them (L89.6, L106.3, L110.4): one brush/pen face, at least one REALLY
thin option, at most two heavy-sefer and at most two heavy-sans faces, no three near-identical light condensed sans. Colour
options keep ONE hue (set every line or only the headline - changing only headline + names makes stripes, L106.2) and keep the
picture's warmth (no cool navy on a warm gold picture, L95.6, C7). The studio shows them as chips; "★ I like option N" saves a pick
note in designs/<ID>/notes/ - read those like voice notes and make the picked option the main.
For an older design: `python3 tools/mkopts.py <ID> <fonts...>` sizes each font to the headline's current width.
Designer's request (Dec 7): put 3 MZ font options FIRST (M1-M3) on the older designs - done on tenoyim and bavarfen.

### 11.7 The MAIN look = the pick (L115)
Moshe (Dec 7, 14:19): "make for tnoim the main fonts the ones u think it matches the most to your rules based on i hope to see u
also in future the main image allways shows the option u pick as part of the approved loop". design.lines (what the front page
and the first view show) is always the option that best fits his style and our rules - never just the first one built. Build P1
as that pick; if another option fits better (or the checker says so), `python3 tools/promote.py <ID> <OPTION> "reason"` - it
makes that option the main, keeps the old main as option P0, keeps every other option looking the same, and writes the
changes.md row. The checker scores the main, so pick it BEFORE the check. Then re-run inkcheck on every option (L116).
The studio always opens a design on the main ("option 1 = Main design"), never on an option tapped earlier.

==========================================================================================================================
## 12. Colour of the text
==========================================================================================================================
- ONE hue for all the text, taken from the picture with an eyedropper (the hero, the napkin, the frame), darkened to contrast;
  at most one accent on at most 4 lines (C1, C2, M7, L84). No visible stripes: the head colour on the headline + names only,
  body lines one ink (L96.5). Three colours = points lost.
- Never pure black: warm picture -> brown-black (#2e2414, #3a2414); cool -> navy-black (#1d2433). Examples that passed: T20
  deep sage-grey #4a5146 / #3e443b from the napkin; T19 plum-rose; B16 from the walnut.
- Light card: deep ink; dark card / poster: cream or white, headline gold #d9b46a-#e8c378 or white, never grey on dark.
- Gold/honey text on cream must reach contrast 4.5: #76561a or darker; #5c4111 on light cream (L43); dark ochre #735720 (C5).
- Contrast >= 4.5 for every line (check_text measures it on the real background); aim for 7 on body text.
- Temperature agrees with the picture (C7). Text over bokeh: a soft dark glow behind the stack (L45).
- Full colour method: rulebooks/12 Font colours (Appendix A13) and master brain section 4 (Appendix A3).

==========================================================================================================================
## 13. The whole loop, command by command (LOOP.md is the short version - Appendix A15)
==========================================================================================================================
Set up once: `git clone https://github.com/moses699/tenoyim-studio` (you need Write access from Moshe to push), `git config
core.hooksPath tools/hooks`, Python 3 with pillow numpy scipy opencv-python playwright (`playwright install chromium`).
Before every round: `git pull`; read the new notes (section 15.4); then at most 2-3 designs per round.

STEP 0 - PLAN. Concept planner agent (Appendix A21 #1) -> concept + 2 closest designs + prompt.txt. Write the plan in SCORES.md.
STEP 1 - PROMPT CHECK. `python3 tools/promptlint.py -f prompt.txt` -> "promptlint clean". Read the prompt once more against
         section 7 (blend wording, % sizes, the not-on-the-table list, the closing lines).
STEP 2 - PICTURE. ChatGPT in a browser tab (section 7.4). Grab -> `python3 tools/picture/grab.py <result> raw.jpg`. Look at it
         against the prompt; ONE fix prompt if needed; two failed fixes -> a fresh prompt; at most 5 pictures.
STEP 3 - FIX. Pad to 3:4 with air (pad.py), mute (mute.py / mute_example), retouch AI texture (retouch_cloth_example), look at
         1:1 crops. `python3 tools/cardsize.py background.jpg` (>= 0.58 x 0.70). Save as <work>/background.jpg (1080 x 1440).
STEP 4 - PICTURE GATE. Independent agent (Appendix A21 #2) -> gate<n>.json. GO >= 37 and no hard fail, else back to 2-3.
         Every retouch after a gate -> a new gate (L99).
STEP 5 - TEXT. Copy tools/examples/cfg_T20_tenoyim.py (tenoyim), cfg_T19_tenoyim.py, or cfg_B16_bavarfen.py (bavarfen);
         for wedding / sheva brachos / schedule import wed/wedg, sbg, sched from tools/remake. Set:
           D (or env WORK) = the work folder with background.jpg;  CX = the card's centre x;
           SHAPE = ('rect', x0, y0, x1, y1) the safe text box (from the gate's safe_text_rect);  CARD_W = the card width;
           BLOCK = keep-out boxes over the objects (and the sprigs at the card corners);
           HW = 0.65 x the card's inner width; HMAX / HMIN; MEASURE = the big headline word; GIN_VIS ~14;
           PAIR = P1..P6, each (headline font, body regular, body bold, name font) - P1 = the MAIN pick;
           COLORS = head / acc / ink from the picture (one hue);  NAME = name size per headline font;
           LINES(p, hs, C) = the category stack with its own sample names/hall/families, drop=(...) for lines left out.
         Run: `WORK=<work> python3 tools/remake/build.py cfg.py` -> design_P1..P6.json + r_P1..P6.png. Every pairing must print
         "clean" (inside the card, off the objects, no overlaps, headline 55-75% of the card, name not wider than the headline).
         LOOK at every r_P*.png. Then in the work folder: `python3 <repo>/tools/inkcheck.py <card width px>` - every option OK.
STEP 6 - POST. Write spec.json like tools/examples/spec_T20.json: id, src (work folder), category, title, card_size, idea (with
         its ORIGINAL: line and why the main was picked), comp (his closest card link), labels + notes for P1-P6, 2 colours
         (label, head, acc, note, acc_ids), the changes.md row ("change_row"). Keep the cfg as <work>/cfg.py (post.py stores its SHAPE / BLOCK / CX as the
         design's "layout"). `python3 tools/remake/post.py spec.json` writes
         designs/<ID>/design.json (lines + 8 options), background.jpg, changes.md, and the index.json entry with its category.
         Then: `python3 tools/score.py <ID> --render` -> machine 40/40 (M1-M8);
               `python3 tools/preflight.py <ID> <last 3 design IDs>` -> fix everything it prints;
               `python3 tools/check_text.py designs/<ID>/design.json designs/<ID>/background.jpg` -> ALL OK.
         If a better option fits: `python3 tools/promote.py <ID> <OPT> "reason"` and re-check names.
STEP 7 - INDEPENDENT DESIGN CHECKER (Appendix A21 #3 / the design-checker skill, Appendix A16). Pass = 95/100, no hard fail.
         Fix the biggest loss first (picture -> back to step 2; layout/size/colour -> step 5; lettering -> another font of the
         same type), re-check. After 4 rounds still < 95 -> status "needs Moshe", note why, go on.
STEP 8 - SHIP. Commit with your WHO code ("[FRIEND-AI] T21: new tenoyim 'The ...' - picture gate 38, checker 96"),
         `git pull --rebase`, push. Check live after 1-2 minutes: https://moses699.github.io/tenoyim-studio/#<ID> (title, picture,
         the option chips). Add the CONCEPT REGISTRY.md line (+ SET-UPS), CONCEPT LOG.md line, FIX QUEUE / STATE / SCORES.
         Send Moshe the picture with one line and the score.
STEP 9 - LEARN. Any correction from Moshe / Yaakov / the designer -> a new numbered rule (RULES.md, next free L-number, his words),
         update the master brain + RUBRIC + checker skill + promptlint/preflight if a tool could catch it, re-score the design,
         and note in SCORES.md whether the scorecard had caught it.

Small change requests (most of the daily work): follow CLAUDE.md "How to make a change" (Appendix A18): edit
designs/<ID>/design.json (only what was asked; "a little" = ~10%, "a lot" = ~25%; if a line grows, move the ones below), one
changes.md row per change with before -> after (font, size, colour, x/y) and his words, check_text ALL OK, commit
"<ID>: <change> - <who>: "<his words>"", push, tell him in one sentence (the page updates in about a minute).

==========================================================================================================================
## 14. The scorecard (RUBRIC), the preflight and the independent checker
==========================================================================================================================
Full text: RUBRIC.md (Appendix A15), the checker skill (A16). A design is DONE at 95/100 with no hard fail.
MACHINE half 40 (tools/score.py): M1 quality gate on the design and every option 8; M2 6-7 options 3; M3 every line on one
centre line 3; M4 every line inside the card, none under the object 8; M5 no line touches another (6px) in any option 6;
M6 text fills the card (>= 78% of its height, no gap > 13%) 4; M7 one hue + at most one accent on <= 4 lines 4; M8 mid lines
0.26-0.40 of the headline 4.
EYE half 60 (the checker LOOKS, full / half / zero): V1 nothing cut 8; V2 balance + big real object + blend 10; V3 big card,
real shape 6; V4 calm muted back 6; V5 concept 5 + originality 5 = 10; V6 phone reading order (headline -> names -> day/place,
clear blocks) 8; V7 text colour from the picture, nothing pasted-on 6; V8 lettering type fits the simcha, not the last 3
designs' type, a signature name if possible 6.
HARD FAILS (any one caps the design at 80): X1 something important cut; X2 text on the object; X3 lines touching; X4 repeated
concept / his picture recoloured; X5 a prop from another simcha; X6 people, hands or letters in the picture; X7 font rules;
X8 too small; X9 contrast; X10 tilted text; X11 wrong date or spelling.
PREFLIGHT (tools/preflight.py, L95, L97, L104, L110, L112) catches what score.py does not: headline type vs the last 3 and the
same category; name face style class vs the headline; one-family designs; small headline word 0.55-0.65; name narrower than the
headline and bigger than the day/hall; stripes; colour options' warmth; every glyph in its font; card size from the spec.
THE CHECKER is a different session/agent from the maker - always. The maker's own score is only a pre-check: the first time a
checker ran, W7 scored 87 and B4 80 where the maker had said 96 and 95 (L87). The checker renders (`score.py <ID> --render`),
looks at the main, the phone view, every option and the background at 1:1, compares with at least 3 of his cards of the same
category and kind, gets a second opinion from a general design-critique skill if installed (tagged [general]), and writes
designs/<ID>/score_check.json (on a re-check the earlier results stay under "previous"). It commits ONLY that file, with
"[<CODE>-CHECKER] <ID>: ...". It reports: total, pass/fail, hard fails, fixes in order of points, and "rubric_gaps" (things the
scorecard missed - add them to the rules).
CALIBRATION (RUBRIC D): every design Moshe approves without changes should score >= 95; everything he rejects should have scored
< 95. When they disagree, fix the rule that missed, the same day. Automation (a scheduled daily run) starts only when the last 10
designs in a row reached 95 in the loop AND Moshe asked for no change.

==========================================================================================================================
## 15. The studio website, the editor, notes, picks, favourites, change logs and WHO codes
==========================================================================================================================
### 15.1 What the site does (index.html + editor.js + wordsets.json; GitHub Pages)
- Category tabs (tenoyim, wedding, bavarfen, sheva brachos, ...), a Favourites tab. Each design card shows its picture, title,
  status (new / needs-work / approved), "N options", "✓ commented". Open a design: ours big, his card next to it (competitor_link /
  competitor_image), the line ids when you tap a line, Full size, ← Previous / Next design →.
- Option chips: "Font & colour options - tap to try, then pick the one you like"; "★ I like option N" saves a pick note.
  A design always opens on option 1 = the Main design (exactly what the front page shows), never on an option tapped earlier.
- Voice notes: "● Record" (speech -> text, Hebrew or English) and "Save typed note" -> saved to designs/<ID>/notes/<date>_<WHO>.md
  in the repo. The site asks "Who are you?" once (Moshe, the designer, Yaakov) and signs every note with that WHO code.
- "Prompt for your AI" / "Copy for my AI" / "How it works": the setup text for the designer's own AI (Codex or Claude Code
  reading AGENTS.md / CLAUDE.md).
- "✏ Edit this design" (the editor, from Moshe's poster-maker idea, Dec 7): drag lines, change words, font, size, colour, effects
  (gold / silver foil, emboss, engraved, shadow, glow, outline, gradient), undo / redo; pick several lines (Pick several / Shift+
  click / All / drag a box on an empty spot) and move them together, equal spacing, join picked lines into one line side by side,
  snap level with another line, spread out / pull together; a font picker that shows fonts used on this invitation, a row of
  fonts LIKE the line's font (same family/kind, ◀ ▶), fonts picked lately, then "All fonts"; quick colour picks; standard words
  per simcha (wordsets.json). Swiping the font rows never picks a font - only a real tap. Saving writes design.json, a changes.md
  row per change, and an edit record designs/<ID>/edits/<date>_<WHO>.json (who, when, every change before -> after).
- Favourites: a star on every design, saved per person in favorites/<WHO>.json; Next/Previous inside the favourites.
- The site and its editor may be changed ONLY when Moshe or Yaakov asks for a studio change; test the page before pushing and
  keep every existing feature working (CLAUDE.md). Moshe's requests for the editor came in a video and voice notes ("like the
  poster maker"; only these parts: hand editing of lines, text effects, standard words per simcha, download button; no sample
  upload, no shared library; voice notes and edit logging must stay so we learn their picks).

### 15.2 design.json (one design)
id, title, status, category, size [1080,1440], background, competitor_link (his card, for the concept only), idea (with the
ORIGINAL: line and why the main was picked), card_size, layout (shape / block / cx), ornaments, lines (each: id like headline,
script-0, name-1, big-3, small-a, small-c, english-1, script-1; role; text with \n; font = a catalog name; size px; color hex;
x, y = the CENTRE of the line; optional italic, letter_spacing, shadow, gradient + filter, dir "ltr" for English), options
[{id, label, note, swatch, set: {lineId: {font, size, color, line_height, y, x}}}], made_by for C2 designs ([CLAUDE-2]).
score_machine.json and score_check.json sit next to it. designs/index.json lists every design with its CATEGORY (L69 - without
it the studio puts a design under tenoyim). "Delete" a design = take it off index.json and KEEP its folder (C2 L82).

### 15.3 changes.md - the learning log (never skip it)
One row per change: | n | YYYY-MM-DD | line id | what changed, before -> after (colour #3a2414 -> #6e1424, font, size 35 -> 40,
x/y) | the person's reason in his own words | and "By: [CODE]". This is how we learn the designer's and Moshe's taste:
`python3 tools/learn_from_designer.py` lists every [DESIGNER] / [DESIGNER-AI] change; any change made 2+ times becomes a rule;
a colour change updates rulebooks/12 Font colours (L28). His taste beats our rules when they disagree.

### 15.4 Reading notes = the whole job when asked (L34, L35, L44, L54, C2 L82)
"Read the voice notes" (Moshe: "I'm not going to send you a prompt every time, but I'm going to tell you, read the voice notes")
means: `git pull`; list designs/*/notes/ and designs/*/edits/ newer than the "Notes read up to" line in NOTES DONE.md; for each
note: who (the code in the file name), what it says, act on it (fix the design and post it - a note is DONE only when the design
is fixed and back on the studio), write a numbered rule with the speaker's words if it teaches something, add a row to NOTES
DONE.md, move the "read up to" line. Pick notes ("I like option N") -> promote that option to the main. Notes on C2- designs
belong to the second chat (L35) unless Moshe says otherwise. If nothing is new, say so. Before redoing any design, read its
changes.md rows by Moshe so an earlier fix is never undone (C2 L63: a redo put "שמחת" back above "באווארפן").

### 15.5 Commits and WHO codes (L26, WHO.md - Appendix A19)
Every commit message starts with your code: "[FRIEND-AI] T21: ...", checker commits "[FRIEND-AI-CHECKER] T21: ...". Note files
end with _CODE.md. The GitHub user name does not tell who it was ([CLAUDE-MAIN] and [CLAUDE-2] both post as moses699), so the
code is the only record. One commit per request for small changes. Always `git pull --rebase` before pushing (two chats and
Yaakov push to the same branch; L47: fetch the newest index.json right before adding to it, never overwrite someone's lines).
If the Pages build shows "Run failed at startup" it is usually a GitHub outage that clears by itself - check again later.

### 15.6 Access (for you)
Your AI must be able to run code and git on a copy of the repository: Claude Code (terminal, desktop or claude.ai/code) or
ChatGPT Codex. A plain chat without a shell can do small design.json edits only by hand and cannot run the loop's tools.
The independent helpers (planner, gate, checker) are sub-agents in Claude Code, or simply a second session on the same
repository given the prompts in Appendix A21 - never the same session that made the design.
Moshe gives your GitHub user Write access (repo Settings -> Collaborators) and, if your AI works through the Claude GitHub app,
the app must include moses699/tenoyim-studio (github.com/settings/installations -> Claude -> Repository access). Moshe types
any GitHub code himself. If your AI says "the Claude app isn't allowed on the repo": reconnect GitHub in your AI as your own
GitHub user, authorize the Claude app, start a new session.

==========================================================================================================================
## 16. Every mistake we made and the fix (the full list)
==========================================================================================================================
Format: what went wrong (design / who said it) -> the fix that is now a rule. Rule numbers point to RULES.md (Appendix A1);
"C2 Ln" = the second chat's rules (Appendix A2); "Cn" = the second chat's ChatGPT log (Appendix A27). Read all of it: each line
cost a picture, a check, or Moshe's patience.

### 16.1 Concept and copying
1. A gold frame + pomegranates on a mantel looked like his (B1 test) -> ideas come from the simcha itself, never his object +
   set-up (L1).
2. Papercut + scissors for tenoyim (G1) - scissors are upsherin -> the Yid test: the object must belong to THIS simcha (L12).
3. Candlesticks on a tenoyim (Moshe: "Candlesticks does not belong to a tnoim ... only use his tnoim as a reference") -> the
   tenoyim object comes from his tenoyim range or from the tenoyim itself (L78).
4. The cherry-blossom poster = his tks-003 set-up recoloured ("Its a copy") -> take only his object kind + lettering type, never
   his arrangement; compare with his closest card before the prompt (L80).
5. Concepts reused across designs ("not to reuse the same concept over and over") -> CONCEPT LOG + REGISTRY; one concept = one
   design across all categories and both chats; near cousins count (L22, L82).
6. B4 repeated OUR B7 (carved frame on green fabric); the checker compared words, not pictures -> every design in the registry
   (61 were missing, added); the checker compares the PICTURE (L87).
7. T18 hourglass = "time", a cousin of C2-BM2's pocket watch; B3 l'chaim = a second l'chaim drink (tenoyim keeps the l'chaim);
   B16 tas = a second Torah ornament after C2-B1; T19 = a second flower vase after T1R -> search the MEANING word and the picture
   KIND in the whole registry (L106.1, L107.2).
8. A frame / plaque / schedule card alone is a card KIND, not a concept: B5, B7, B8 had no bavarfen meaning (L89.1, L90).
9. B5 was our B3 mirrored (cream wall, window streaks); CH1 = T3/T7's set-up (card on a low easel, tall object left, small echo
   lower right) -> compare with OUR designs of the category too; SET-UPS list; later relaxed: layouts may repeat when object,
   card shape and palette are clearly different (L89.2, L110.1, L111.1).
10. Seasonal symbols as hero/echo (bokser, apples + honey) read as the holiday -> the picture-without-words test (L107.1).
11. B12 challos / the Shabbos lamp concept said "Shabbos", not "aufruf" -> the picture must say aufruf by itself.
12. A 3-tier fondant cake for sheva brachos; the cloche (reads as catering) -> no food for sheva brachos (L111.2).
13. Jewelry box with pearls, perfume bottle (W7), a writing box with an open lid (reads as a jewelry box) -> nothing feminine
    for a chassidish crowd (L30, L84).
14. The kittel (W5R), the tsimbl, T6 two bechers, C2-T1 -> rejected by Moshe; never again (L30, L77).
15. The chassan's crown (W6) clashes with the post-Churban ban (Sotah 9:14) -> check halacha / minhag (L101).
16. A ballroom chuppah (W12) -> a chassidish chuppah is under the open sky (L94).
17. The badeken veil over an upright arched card = a ghost / figure (W1, 4 pictures, gates 24-35) -> objects that stand for a
    person are dangerous; never a cloth over an upright card (L100).
18. A pale arched card on a stone ledge outdoors reads as a matzeiva (T17 gate 32) -> never combine; outdoors: wood, easel, thin
    paper (L103).
19. An onion-dome / ogee card with a star lattice (B9 picture 2) = a mihrab / Eid template -> Jewish shapes only (L92.3).
20. A shtreimel resting ON seforim (B2) = bizayon seforim, a hard fail -> nothing ever on seforim (L113). Seforim on a seat or
    chair, a sefer lying spine-left (W2) -> never (L108).
21. A CROSS finial on the Torah crown (B16 tas) -> "topped by a plain round silver ball, NO cross"; check crowns at 1:1 (L114).
22. B2's low flat fur ring = a spodik (Moshe L86, Yaakov L119); B17's hat seen from above = a fur ring with a hole; "like a shaving
    brush" -> a make-up brush; "taller" -> a square block; ginger fur -> his kind only, from the side, wide drum, muted brown,
    narrower than its box (L86, L119, L120). The gate's GO on a hat is not enough: show the owner the hat next to his bfc-008.
23. Round tray with foods around the card = a seder plate (k'arah) -> the L55 sentence in every tray/food prompt.
24. The nedan chest (T4) did not read as an engagement after 5 pictures; the kallah's chair (W2) = C2-BO1's Kisei shel Eliyahu;
    the bimah steps (B2) - the model would not draw the platform -> drop a concept after it fails twice on the same picture kind
    (L109); at most 5 pictures (L85).
25. The kinyan idea with a hand (T16 gate) -> a hand is X6 (L98); allowed only without a hand.

### 16.2 The picture
26. Shards small and far, not in front (D1 v1) -> "LARGE, close to the camera ... clearly in front of it" (L2).
27. Asked for a tall card, got an almost square one; "edit this image" added lavender, a napkin and jars (G0) -> "a TALL
    portrait-shaped card, clearly taller than it is wide"; regenerate fresh rather than edit (L11).
28. G0 looked empty ("yours is a little empty, plain wood; his is a full, complete picture") -> fill the frame, things on two
    sides, a layered back, a mood light, no empty corner > 10% (L13) - later refined into BIG + BALANCED (L84).
29. Every card a plain rectangle ("every card of ours is square. He has some marble chipped") -> name the SHAPE in every prompt;
    at most one plain rectangle in five (L39, C4 cartouche wording).
30. "Everything we have is a square, inside a small drop" -> name a composition kind; vary them (L20).
31. The top of the object cut ("the right side goes all the way to the top, it gets hacked off", J1) -> space above in the
    prompt; never crop blindly (L18); no cropping at all - add air (L31).
32. The Torah stretched wide (C2-B1: "it's too wide. It doesn't look real") -> never change real proportions; camera closer (L41).
33. The no-list of HIS things blocked half his range and made scenes samey ("We use sometimes flower pots ... Why are we not
    looking at other options") -> retired; only no people / hands / text + what does not belong in THAT scene (L40).
34. A small prop in one corner; our cards in a big room -> hero 30-60% of the height, a real echo on the other diagonal, card
    60-80% wide (L84, L87.3, L96.3).
35. "Make the object bigger" with a centred card -> the object covered the text room (B2) -> place the card off-centre first,
    the object BESIDE it, <= 6% overlap (L85).
36. Loud, saturated backgrounds (B4) -> muted (his 0.07-0.15) (L87.2, L89.7).
37. A muting job left box patches and seams; a lamp that does not light the wall (B8) -> even muting, real light (L90.1).
38. A card on a plain pattern with nothing to balance (B9 picture 1); "women's gallery" not SEEN -> a hero object always; the idea
    must be visible (L92.1, L92.2). A sharp repeating pattern behind the card -> blur it (L92.4).
39. The card looked pasted on (no thickness, no shadow) (C8, H1) -> realism: thickness, stand, contact shadow, lit by the scene
    (L93.1).
40. AI texture (scaly, crackled, repeating) on rails, wood, cloth, edited/upscaled areas; invisible in a small view (D1 92) ->
    look at 600px crops at 1:1 before the gate (L93.2, L96.1).
41. A chuppah pole standing on its plinth, not on the ground (W12) -> objects at real scale (L95.7).
42. Leaves over the card corner touching the headline in one option -> 20px from the real object pixels in every option (L107.3).
43. An object touching the picture edge even when not cut -> 3-5% air (L107.4).
44. A card under 70% tall (B12 66%, B17 58-67%) -> fix the picture first; it costs 3 points for sure (L112.5).
45. T20's first picture: separate items with gaps on a table ("look at his photos they all blend the front with the back") ->
    blend (L117).
46. A grey ghost block at the padded right edge (B16) -> check pads at 4x; re-gate.
47. Muting mistakes on T19/T20: a green mask missed the sage napkin; a gold mask caught the napkin's cracks; a bilateral filter
    posterised the silver tray; the spray mask kept an ochre band -> masks by hue with protection, look at 1:1 after each step.
48. Fix prompts that added things, and a third fix on a bad picture -> one exact fix ("keep this exact image, only one change"),
    after two failed fixes a fresh prompt (L85).
49. A picture re-touched after the gate and sent to the check without a new gate (W12, D1 both failed at 92) -> re-gate after
    every change (L99).
50. Carved leaves appeared when "no plants" was asked (C6); the lid panel came out 50% instead of 65% (C7); a gold-edged board
    read as a frame (C2); a thin silver rim on a standing lid read as a photo frame (C3) -> say what you DO want (geometric
    carving, a tall panel at 70%, no gold edge, show the box body).
51. ChatGPT returned the same picture again -> "This is the same picture you already gave me. Make a completely new one" (L51).

### 16.3 Text, sizes and layout
52. Text too small on WhatsApp ("his is bigger") -> minimums: small 22, names 34, day/hall 42, headline 160 (later 158), crop so the
    object fills the width (L5).
53. The address thin light-grey italic 20px -> upright, dark, bold, >= 27px (L8).
54. Dates that contradicted each other (19 Kislev 5787 is a Sunday); English in a Hebrew font; small-text contrast 3.2-3.9; an
    extra line in one design; small lines shrunk under 22px -> L9 (check the calendar, English in David, contrast 4.5, same lines,
    tighten spacing not text).
55. Every design the same centred stack and divider (D1, E1, F1) -> vary layouts (L10); "very square on the right side" (B1) -> not
    every line flush to one edge (L17); later his own layouts may repeat (L111).
56. "Your font is all on the right side and the top left is empty" (B3 note) -> B3 redone centred.
57. W2: "the left side it's all squeezed in ... I have to be able to read it" -> a wide calm text area; if the picture has none,
    the PICTURE is wrong (L33).
58. B6 poster "too squeezed on top" and fonts "squeezed in" -> 60px air, gap_scale >= 0.6, fewer lines, no condensed poster text,
    line-height >= 1.35 (L48, L50); dark posters get the short text set (L56).
59. C2-W2: "the fonts has to be spread out more to the bottom" -> fill the card; spare room between groups (L68, C2 L52).
60. Tilted script names and families ("the name in the bottom is crooked") -> every line straight (L43; L19/L25 on hold).
61. Groups running together with fixed offsets (B5/B7) -> stacks that share the free room between groups; then real-ink reflow
    with GIN_VIS (L89.3, L102). E1 lost V6 on uneven real gaps.
62. The headline not the widest line / outside 55-75% of the card (B16 base 'אויפרוף' too small) -> HW = 0.65 x inner width; the
    builder WARNs (L93.3, L96.2, L102).
63. The name wider than the headline / wider than "שמחת" (T18, T3) -> names ~0.35 H, never wider than the small word (L95.5, L106.4).
64. The chassan's name smaller than the day line (W12, B12 name 0.31 H) -> name bigger than day/hall, >= 0.34 H (L97.1, L112.2).
65. The names lost to the bold day/hall lines on the phone though they were bigger in px (B16 4 checks, T19, T20) -> names by INK:
    heavy face, inkcheck.py (L116).
66. Six bold lines under the headline (B12) -> at most 5; small lines regular (L112.3).
67. Two designs with the same sample names = twins (B12 vs B9) -> own sample text per design (L112.4).
68. "שמחת" above the bavarfen word ("I don't like the word simchas over there"), and a redo that put it back (C2-B1) -> never (L46);
    read changes.md before a redo (C2 L63).
69. The aufruf word misspelled; "קידושא רבה" -> his spelling אויפרוף, באווארפן, קידושא רבא (L53, L89.5).
70. The other side's father missing on tenoyim (Yaakov: "the other side name also has to have basically the son or the daughter
    of"; "Are you adding the mechuten?") -> the small-c line on every tenoyim (L118). The signature without "משפחות" (Yaakov) -> F1
    "משפחות כהן ושטערן".
71. A full Name in a sample shul ("בית אל") -> "בית קל".
72. English / numbers in a Hebrew line in the wrong order -> U+2066 ... U+2069 isolates (C2 L49).
73. The divider under the headline touching the first name (G0) -> LOOK at the picture every time; a box check is not enough.

### 16.4 Fonts
74. "It's all the same and it's all square" -> never two blocky sans; sefer / brush / Stam headlines for chassidish cards (L16).
75. Nesher Katon (W2) "we don't use this font ever again"; Refoyl unreadable -> banned (L33).
76. Six fonts on one card; a marker hand (Gveret Levin); Stam with crowns and a gap in תנאים; headline only 45% wide (C2-T1:
    "the font is not right ... it's bad") -> max 3 families, refined script only, check every word at full size (L42).
77. Lulav / Ozrad have no ״ (L24); a fallback font drew ״ ׳ in E1, D1, T17 (Ozrad, Lulav, Gladia, Tnua) -> preflight checks every
    glyph in the real font file (L104).
78. Dana Yad too thin on a phone (L24); Ktav Yad slanted (L77); Trashim slanted; Ozrad CLM Bold is a thin sans not a brush (L73).
79. Old designs with 4-6 font families -> refont to 3 (L67); "You gave me all the same fonts" -> each design its own set-up from
    HIS card (L71); Vilna Sofer Bold on 40 designs -> retired (L74).
80. "Blah fonts" (thin Heebo Light / Miriam / Bellefair where his card is rich) -> richer stately fonts unless his card is thin
    (C2 L77).
81. A casual handwritten "שמחת" laid OVER a thin "תנאים" (Nachlaot) -> the small word in the same family, straight, ABOVE (C2 L65).
82. Horev on a chassidish card (B7); a "thin" option that was medium (B8); every line in one family on B2 and B8 -> modern fonts only
    on modern cards; real thin; vary the body (L89.6, L90.4, L90.5).
83. Three heavy-sefer headlines in a row (D1 Keter, E1 Drugulin, T17 Frank Ruhl Black); Gladia heavy sans after T7's Aharoni (CH1);
    B12 = B9's Karantina headline; T20's main = T19's typographic set -> T13 by TYPE CLASS against the last designs and the same
    category (L105, L110.2, L112.1).
84. Ellinia on D1, E1, T17, T3 names -> rotate the name face too (L106.5).
85. Options too alike (three light condensed sans on B16) -> spread (L106.3).
86. Colour options that changed only headline + names = stripes; a two-tone headline; cool navy on a warm picture -> one hue, the
    small word in the head colour, keep the warmth (L95.6, L106.2, L110.3).
87. After promote.py, colour options got font values and empty options were relabelled; options kept old name fonts -> promote.py
    fixed; re-check names after every promote (L116).
88. Batch 5 MZ Mix 054/058/062: the נ drops below the line (reads ן) -> held back; MZ Hand fonts set ״ loosely -> family lines without
    ״ only.

### 16.5 Process, ChatGPT and tools
89. Copying the competitor's look in an early "his layout" set ("not even close / we can't copy").
90. Working on Moshe's screen with the ChatGPT desktop app (clicks failed when the desktop was in front; the Save As name had to be
    cleared; a Return went to Claude's window and a prompt was never sent - C9) -> ChatGPT in a browser tab only (L52, L57).
91. Waiting at Moshe's computer while ChatGPT worked -> send all prompts, leave, come back (L36).
92. "Leftover text": two prompts piled in one box; a prompt lost -> check the box is EMPTY, never clear another chat's draft, insert
    with execCommand, exactly one prompt (L61, L66, L70, C2 L47).
93. A grabbed picture half grey -> keep the data under ~780,000 characters (C2 L50). Clicking Download opens a Save box on Moshe's
    screen -> canvas grab only (L52).
94. Downloading his pictures from the shell fails (proxy 403); a web fetch gets only a generic social image -> look at his site in
    the browser.
95. IMG.LY / CoDesign on Windows cannot load local fonts or images; its sizes need units ('120px' - a plain number became 500px).
96. One upload overwrote files another step had changed (index.json, RULES) -> always fetch the newest first and ADD (L47).
97. A scheduled task / hidden background helper confused Moshe -> normal chats he can see.
98. A design not shown next to his -> always side by side (full and phone) - now the studio does it.
99. Rules written but the design not fixed -> a note is done only when the design is redone and posted (L54).
100. A missed voice note ("delete this one") and the design redone instead (C2 L82) -> read the notes BEFORE every round.
101. Not reading MY_RULES / earlier feedback; repeating a rejected scene (the tsimbl) -> read every rule file before every flyer (L77).
102. Holding many designs in one round and losing rules -> 3 at a time, reread the rules before each round (L72); now 2 per round.
103. The maker scored its own work 96/95 and the checker found 87/80 -> only the independent checker counts (L87).
104. score.py --render drew no background (a quote bug) -> fixed (L87.5).
105. Concepts invented by the maker alone kept failing the gate -> the concept planner agent (L100).
106. A hand in a prompt despite L40 (T16) -> promptlint before every prompt (L98).
107. The english line set at 24px broke check_text (min 27) -> restored; stacks end higher.
108. git pull failed mid-install (local changes) and skipped the rest of an && chain -> stash / pull / pop, then redo; check each step.
109. The GitHub Pages "Run failed at startup" emails -> a GitHub outage; it recovered by itself.
110. Yaakov's Claude could not save ("the Claude app isn't allowed") although the repo settings were right -> reconnect GitHub as his
     own user, authorize the Claude app, new session.
111. Preflight flagged T13 against an OLD checked design of the same category (T13 vs T3 Lulav); its MZ class map merges condensed and
     narrow-heavy -> the checker judges such flags; read preflight output with sense, do not blindly change a good design.
112. A pick or main that was "just the first option built" -> the main is the best-fit pick (L115).

### 16.6 What the first checks still found most often (fix these BEFORE the check)
1. Names not second by ink (V6) - inkcheck.py.  2. Concept cousin in the registry (V5) - search meaning + picture kind.
3. Same headline TYPE as the last design or the category's latest (V8) - preflight.  4. Our own set-up repeated (V5).
5. Card under 70% tall / under 60% wide (V3) - cardsize.py.  6. AI texture or a pad seam (V4) - 1:1 crops.
7. Options breaking rules even when the main is fine (they must be fixed before Moshe picks).

==========================================================================================================================
## 17. Moshe's words, the open items, and the "never" list
==========================================================================================================================
### 17.1 Moshe's own words (and Yaakov's), in order - each became a rule
- Dec 2-3: "use his concept but own design and different fonts" / "his is bigger" (text size) / "yours is a little empty, plain
  wood; his is a full, complete picture" (L13) / "you're catering to a modern crowd ... he's more catering to Hasidic crowd,
  shtreimel, wine, whiskey" (L15) / "It's all the same and it's all square" ... "a little bit more life into the fonts" (L16) /
  "very square on the right side" (L17) / "the right side goes all the way to the top, it gets hacked off" (L18) / "like the
  calligraphy, crooked, small, nice, the name in different sizes" (L19, later on hold) / "everything we have is a square, inside
  a small drop" (L20) / "go into every category ... create a different rule book ... how he thinks" (L21) / "not to reuse the same
  concept over and over ... keep on adding new ideas and new concepts" (L22) / "Every time you learn, I want to create a rule ...
  eventually automate this every day to create 5 or 10 pieces. But I don't want to talk." (L23) / "I need to know who is posting
  what ... a code" (L26) / "if ChatGPT gives it back to you wrong based on your prompt, push back and make a rule next time to give
  him the prompt clearer" (L27) / "whatever the designer gives you, you learn from him ... look at how he changed colors" (L28) /
  "I'm not involved with this anymore ... over and over until you have this down to a science" (L29) / "I don't want cropping, I
  wanted to bring it down a little" (L31) / "I don't like this font ... we don't use this font ever again ... the left side it's all
  squeezed in ... I have to be able to read it" (L33) / "go in, create fast. Don't wait till he gives you back" (L36) / "Before you
  create a prompt every single time, you go to the rule book for that specific one and for the general rule book" (L38) / "every card
  of ours is square. He has some marble chipped" (L39) / "We use sometimes flower pots. We use the same things. Why are we not looking
  at other options" (L40) / "the Torah ... it's too wide. It doesn't look real" (L41) / "the font is not right ... it's bad" (L42) /
  "the name in the bottom is crooked" ... "you could make it aligned together" (L43) / "I'm not going to send you a prompt every time,
  but I'm going to tell you, read the voice notes" (L44) / "I don't like the word simchas over there" (L46) / "too squeezed on top,
  we need to be able to read it" (L48) / "its weird all his pics, check if he does this" (L49) / "its not just background its the
  fonts like squeezed in" (L50) / never reuse an image - "it wastes his usage" (L51) / "I don't like this idea of a Kittle" /
  "the fonts has to be spread out more to the bottom" (C2-W2) / "Make sure any mistakes that you correct and fix goes into the rules.
  It shouldn't happen again" (C2 L53).
- Dec 4: "check all the mistakes ... make sure you fix them and correct them" (L67) / "You gave me all the same fonts. He has
  different fonts, different layouts. You have to review it and redo some of them." + "Show me one design before you do all of them"
  (L71) / "do 3 at a time so ur more carefull" + "review all the rules before making each card so u dont lose the rules" (L72) /
  "The fonts are all the same fonts ... check again every single time the competitions with fonts" (L74) / "Yes, you don't have to
  ask me. You finish, you post them" (C2 L59) / "If you disagree, let me know. The idea is to make sure we have accuracy" /
  "very blah fonts" (C2 L77) / "this is very very bad ... this whole fonts doesn't make sense" (C2 L65) / "delete this one this is
  not going to work please" (C2-T1) / "this looks like a Torah ... the luchos" (W11) / "not even close ... very blocked ... find
  something different" (W6).
- Dec 5: "Horrible you are not following the rules" (L77) / "Candlesticks does not belong to a tnoim ... only use his tnoim as a
  reference" (L78) / "Before you start creating, you always go through all his fonts, style, how he thinks, why he picked, learn what
  means tenoyim ... You can't just make up on the go" (L79) / "Its a copy we cant do the same we said only concept" (L80) /
  "First check the notes of studio" (C2 L82) / the designer on the peonies sample: "Beautiful one for tnoim remember all the rules".
- Dec 6: "add to studio font options with a clicker I can pick which one I like ... from now on do like this with a few font options,
  colour, font etc, post on studio" (L81) / "make sure you don't reuse the same concept that you've used before on any of my designs
  or similar concepts. I want every one the single original one" (L82) / "His style of layout, fonts, background - but our own
  designs and new concepts. I want to be able eventually to automate this without checking" (L83) / "whatever you say first" (L84).
- Dec 7: "certain people use, we can keep, but so you know we wear the shtreimels he has on his site" (L86) / "we should have a design
  skill ... be our checker until we perfect it" (L87) / "We can mix but I want originality as well" (L88) / "It shouldn't stop until u
  have a proven system of 3 posters with a 95 percent score without redoing it" / "We dont need chanukah or holidays, we need to
  perfect bavarfen, tnoim, sheva brachos, oifruf etc." / "you analyze his and you answer for me" (L111) / "More like a Shabbat
  schedule for the Chalas" (B12) / the designer: "add the MZ font options to the tenoyim like ..." , "take one flyer add those fonts
  and let me know which ..." , "create 2 more bavarfen and 2 more tnoim with the new loop approval ... new fonts option ... checker check
  them before u approve" / "make for tnoim the main fonts the ones u think it matches the most to your rules based on i hope to see u
  also in future the main image allways shows the option u pick as part of the approved loop" (L115) / "its good but look at his
  photos they all blend the front with the back" (L117) / T20: "Yes".
- Dec 7-9, Yaakov: B2 "make another option, same thing just showing a shtraimel, take inspiration from I hope to see you" / "What it
  shows now is a spudic" (L119) / "B17 still does not look like a strimal" (L120) / then "Yes, it does" / F1: "Add Mishpachass in
  hebrew to the signature" / "the other side name also has to have basically the son or the daughter of ... the customer ... can take
  it off if they want. And the template has to be there" / "Are you adding the mechuten?" (L118) / G0: "Make this live on the
  website" (MazelTov.design template t-35, for review).
- Dec 8-9, Moshe on handing over: "how can I give my coworker ... to do the changes ... take over the whole file and do it himself
  without me being in the middle ... and knowing all the rules that I gave you already" / and this guide: "I need a whole, every
  mistake you tried, everything you fixed, how you pick, how you look at, how I hope to see you, every rule and everything that I
  discussed ... the background image, the style, the layouts of the fonts, every single thing."

### 17.2 Open items (Dec 9 2026)
- B2 vs B17 (both "the shtreimel at the tisch"): which one keeps the concept - Moshe or Yaakov to decide. Moshe has not seen B17.
- B16 (tas, a near cousin of C2-B1's Torah mantel) and T19 (a second flower vase in tenoyim) passed with the concept half lost:
  Moshe to say whether those concepts stay.
- A new aufruf concept is needed in place of the failed Shabbos-lamp idea (work folder rb17; gate 33.5: the picture said Shabbos).
- Yaakov's voice note on F1 about "Atmos" (small-6) - unclear; asked, no answer yet.
- FIX QUEUE.md: many older designs still "todo" (T4 needs a new concept; W2, W7, W11, W12; B3, B4, B5, B7, B8, B11-B15, EN3; the
  sheva brachos set). Remake each through the full loop; a remake whose old concept exists elsewhere gets a NEW concept (L82).
  C2- designs belong to the second chat.
- The proof streak (3 first-check passes in a row) and calibration (10 approved without change) are not reached - no automation yet.
- Older designs fail M7 (3 text colours) - recolour when their turn comes.

### 17.3 Never (any one of these is a hard stop)
- Never copy his designs, never commit his pictures, never use his exact object + placement + background.
- Never repeat a concept or a near cousin, never reuse a picture, never offer a REJECTED idea again.
- Never people, hands, faces, letters, crosses in a picture. Nothing feminine for a chassidish crowd. Nothing on seforim.
- Never text under the minimums, under contrast 4.5, tilted, over an object, touching another line; never more than 3 families;
  never a banned or slanted font; never a ״ in a font that lacks it.
- Never crop into the object; never stretch an object; never send a picture to the check without a GO on its FINAL form.
- Never score your own design as the final score; never call a design approved - only Moshe approves.
- Never delete a design, a background or a font ("delete" = off index.json, folder kept). Never edit the C2- designs or the second
  chat's files. Never touch index.html / editor.js / wordsets.json unless Moshe or Yaakov asks for a studio change.
- Never type a password, never print a key or token, never click Download in ChatGPT, never take over Moshe's screen, never clear
  another chat's ChatGPT draft, never extract anyone's API keys, never download without his OK.
- Never leave a correction as words only: rule + fixed design + posted.

==========================================================================================================================
# APPENDICES - the full text of every rule file, rule book, log and example
==========================================================================================================================
These are copied word for word from the studio repository (and, for A27, from Moshe's computer) on Dec 9 2026.
If the repository has a newer version, the repository wins. Inside them, "L" numbers are RULES.md rules.

- A1: RULES.md - the master rule list L1-L120 (both chats)
- A2: RULES C2 - the second chat's own rules and mistakes (copy of its READ FIRST)
- A3: Rule book 00 THE DESIGNER - master brain (P / C / T / S / W / O / X rules)
- A4: Rule book 00 HOW HE THINKS (the skim of all 23 categories)
- A5: Rule book 04 Tenoyim
- A6: Tenoyim study - all 87 of his cards
- A7: Rule book 06 Bavarfen
- A8: Bavarfen study - all 33 of his cards
- A9: Rule book 05 Wedding
- A10: Wedding study - all 37 of his cards
- A11: Rule book 07 Sheva Brachos
- A12: Sheva Brachos study - all 28 of his cards
- A13: Rule book 12 Font colours
- A14: The other rule books (boy, girl, bar mitzvah, upsherin, siyum, seasonal, raw notes from the skim)
- A15: LOOP.md, RUBRIC.md and PIPELINE.md
- A16: The independent design checker skill (.claude/skills/design-checker/SKILL.md)
- A17: HANDOFF.md (the short guide for a coworker AI, Dec 8)
- A18: CLAUDE.md / AGENTS.md (read automatically by Claude Code / Codex) and AI-INSTRUCTIONS.md
- A19: WHO.md - the WHO codes
- A20: STATE.md - where the loop is
- A21: Ready prompts for the concept planner, picture gate and design checker (tools/examples/AGENT_PROMPTS.md)
- A22: Picture prompts that passed (T20 plate, T19 buds, B16 tas)
- A23: Text build configs and a post spec (T20, T19, B16)
- A24: CONCEPT REGISTRY.md - every concept used, and the SET-UPS list
- A25: CONCEPT LOG.md
- A26: NOTES DONE.md and FIX QUEUE.md
- A27: From Moshe's computer: the second chat's ChatGPT mistakes log, the old PLAYBOOK and the old Tenoyim recipe (HISTORICAL - where they disagree with RULES.md, RULES.md wins; the ChatGPT desktop app and IMG.LY ways are retired)
- A28: SCORES.md - every gate and check, every point lost
- A29: Our MZ fonts: USE_GUIDE.md and HELD_BACK.md
- A30: Tool reference - what every script in tools/ does and how to run it (from each script's own header)


==========================================================================================================================
## A1. RULES.md - the master rule list L1-L120 (both chats)
==========================================================================================================================

### File: RULES.md

```markdown
# RULES.md - what we have learned so far

Read before every change. The owner's Claude updates this file as it learns from the designer's changes.

## The 5 rules (his concept)
1. The invitation is a PHYSICAL OBJECT in a real scene (plaque, frame, scroll, slab, tag), never a flat card.
2. ONE story prop sits IN FRONT of the object and overlaps its edge (plants, vase, fruit, quill, cup).
3. "שמחת תנאים" is the HERO: huge, heavy, two stacked lines, about 2/3 of the panel width, with a carved or pressed look.
4. The text below sits in clear tiers: bold names, small connector words, the date and hall in mid-size bold, with air between groups.
5. Palette: warm stone and wood with soft daylight, OR moody plum, navy or black with gold.

## Lessons log (every redo becomes a rule, so the FIRST prompt comes out right)
After every redo, write here what went wrong and the wording that fixes it, and put that wording into the prompt pattern.
- L1 (B1 test): a frame + fruit + mantel came out looking like his. Fix: rule 1 above; pick ideas from the tenoyim itself.
- L2 (Broken plate v1): the shards came out small, far away and not in front of the platter.
  Fix wording for the first prompt: "three or four LARGE shards, close to the camera, in the lower-left foreground;
  the biggest shard leans against the lower-left rim of the [object], clearly in front of it."
- L3 (Broken plate v1): what worked first time: "faces the camera straight on, not tilted" and "blank" said twice. Keep these.

- L4 (D1 layout): a round or oval object takes CENTERED text, not right-aligned; keep every line inside an
  inner oval about 80% of the rim, and the prop can stay outside the text (no cut-out layer needed).
- L5 (D1 on WhatsApp): text too small on a phone. People see these at about 390px wide, so on the 1080 picture:
  small lines at least 22px, names at least 34px, day/hall at least 42px, headline 160px or more.
  Crop so the object fills about 85% of the width, but keep the prop in the picture.
  Fewer lines: join short lines ("date · English date", "family · family"). Always check the phone-size side-by-side.
- L6 (E1 + F1): both came out right on the FIRST try. What made it work:
  * The L2 wording for the prop (LARGE, close to the camera, clearly overlaps the lower-left corner, in front of it).
  * Size asked in the prompt: "fills about 75% of the image width and about 70% of the height".
  * A "no" list of HIS things in every prompt (no water, no lake, no mountains, no balustrade, no columns, no vases,
    no flower pots, no flowers/fruit/plants), so ChatGPT cannot drift toward his look.
  * Two prompts can run at once in two ChatGPT chats.
  (The "no" list of HIS things is retired by L40.)
- L7 (layout): use the shared layout engine (lay.py): the text stack is centered in a measured rectangle,
  sizes follow L5, and it checks that no line leaves the panel or touches the prop.
- L8 (address): his address reads bigger on a phone because it is upright, dark and bold. Ours was thin light-grey
  italic at 20px. Rule: address and English lines upright (David Libre Bold or similar), in the main ink colour,
  at least 27px on the 1080 picture. Never light grey italic for information people need to read.
- L9 (full text check before sending): (1) the Hebrew date, parsha, weekday and English date must all agree
  (check them with a calendar; our sample was wrong: 19 Kislev 5787 is a Sunday). Sample text now:
  ביום ה׳ פרשת וישב / כ״ג כסלו תשפ״ז / Thursday, December 3, 2026.
  (2) English text never in a Hebrew font: put it on its own line in the English font (David Libre Bold), upright, >= 26px.
  (3) Small text colour must have contrast 4.5 or more against the background (darker than you think).
  (4) Same lines in every design (no extra lines in one design). (5) Small lines never below 22px after fitting:
  if it doesn't fit, tighten the spacing (gap_scale), don't shrink the text.
- L10 (variety): D1, E1 and F1 all use the same centered stack and the same small divider. Next designs should vary
  the layout too (right-aligned like A1, split columns for the two families, a different ornament), not only the scene and fonts.
- L11 (G0): asked for a tall card, got an almost square one; "edit this image" then added lavender, a napkin and jars and changed the
  angle. Say "a TALL portrait-shaped card, clearly taller than it is wide"; fix by generating FRESH with corrected wording.
- L12 (Moshe, about a papercut + scissors idea): the prop must belong to a TENOYIM. Scissors belong to an upsherin (first haircut),
  not a tenoyim. Before using any object or prop ask: "would a Yid see this and think 'tenoyim / engagement'?" If it belongs to
  another simcha, don't use it. Belongs to tenoyim: the broken plate, the shtar tenoyim (contract), pen/ink for signing, the
  l'chaim (cake, mezonos, a bottle of wine/schnapps), the vort, the chassan's gift (watch, silver), the kallah's gift (jewelry,
  a necklace box), Yerushalayim. NOT tenoyim: scissors and hair (upsherin), tefillin and talis (bar mitzvah), baby things
  (bris, kiddush), chuppah, rings and veil (wedding), dreidel/menorah (Chanukah), wine cup for havdalah, mezuzah (chanukas habayis).
- L13 (Moshe: "yours is a little empty, plain wood; his is a full, complete picture"): fill the frame and tell a story.
  From all 19 of his tenoyim: (1) the object fills 80-90% of the height; (2) things on TWO or more sides (front-left AND
  back-right), not one prop on a bare surface; (3) a layered background (a room, shelves, lights, bokeh), never a plain
  table or wall; (4) a mood light (warm lamp, sunset, candle-glow look); (5) no empty corner bigger than about 10% of the picture.
  Every idea needs a STORY of the tenoyim moment (the signing, the plate, the l'chaim, the gifts), told by 3-5 things around the
  invitation. Add to prompts: "a full, rich, complete scene: things in front on the left AND behind on the right; the background is
  a real, detailed room softly out of focus; no empty plain areas".
- L14 (Wedding + Bavarfen): the same rules apply to every simcha, with that simcha's own things only (L12 for each):
  Wedding: the veil, the kallah's jewelry, the ring box and ring, the glass wrapped for breaking, the chuppah, the hall.
  Bavarfen/aufruf: the candies thrown at the chassan, the bimah, a Torah pointer (yad), seforim. Not his: shtreimel, silver
  candlesticks, whisky or schnapps bottles, wine glasses, violins, saxophones, pianos, lanterns, flowers.
  Sample text: wedding = Tuesday, parshas Vayigash, 5 Teves 5787 = December 15, 2026 (reception 6:00, chuppah 7:00);
  aufruf = Shabbos parshas Mikeitz, 2 Teves 5787 = December 12, 2026. Each design.json has "category" (tenoyim/wedding/bavarfen),
  and the studio shows each in its own tab.
  (The "Not his" list is retired by L40.)
- L15 (Moshe, Dec 3: "you're catering to a modern crowd... he's more catering to Hasidic crowd, shtreimel, wine, whiskey").
  From all 32 of his bavarfen: the crowd is CHASSIDISH. Props he uses: shtreimel (on a stand, in its box, on a fur
  background), whisky bottles and l'chaim glasses (about 8 of 32), a wine glass, silver candlesticks for Shabbos, a schnapps
  bottle; gold baroque frames and filigree corners; black + gold, whisky amber, dark wood, cream parchment. About 10 of 32 are a
  "סדר השבת" SCHEDULE card (each part of the Shabbos with its place and time, in two columns).
  Rule: Chassidish things ARE allowed for bavarfen (shtreimel, l'chaim whisky, a silver kiddush becher, seforim, a tisch, a
  gold frame), and this replaces the "Not his" list in L14 for bavarfen. To stay OURS: never his exact pairing or placement
  (no shtreimel on a stand, no whisky bottle standing beside the card, no two glasses clinking, no candlesticks beside the
  card). Use our own combination and story: e.g. the shtreimel resting on gilded seforim at the tisch; a crystal decanter on a
  silver tray with l'chaim cups and lekach; a silver kiddush becher on the Shabbos table.
- L16 Fonts (Moshe: "It's all the same and it's all square"; "a little bit more life into the fonts"):
  his headlines are hand-lettered, Stam/sofer letters, or a flowing script word over a heavy word, in two sizes; names in
  script; families like a signature. Ours: never two blocky sans fonts together. Headline = a sofer/Stam or calligraphic font
  (Sofer Stam Ashkenaz, Shlomo Semi Stam, Vilna Sofer Bold, Romm Vilna Title, Lulav CLM, Ozrad CLM); Big lines = a sefer serif
  (Frank Ruhl Libre, Keter YG, Drugulin); Small = David Libre / Frank Ruhl Medium. For a Chassidish card, prefer Stam/sefer
  letters over modern sans (Horev, Aharoni, Tnua are modern: use them only for a modern card).
  MERGE C2 (Dec 3): default headline = a SEFER font (Vilna Sofer Bold, Shlomo Bold, Romm Vilna Title, Frank Sofer Bold, Keter YG).
  Stam only for a writing/shtar/Torah scene, only without crowns, after checking every word at full size. Shlomo Semi Stam's ח reads like "זז": risky.
- L17 Layout (Moshe on B1: "very square on the right side"): not every line in one block flush to one edge. Mix sizes, center
  the headline, let the names breathe; at most one right-aligned design per batch.
- L18 Whole object, never cut off (Moshe on J1 v4: "the right side goes all the way to the top, it gets hacked off").
  ChatGPT makes 2:3 and we crop to 3:4, so a centred crop cuts the top of a tall object. Prompt: "the whole [object] is fully
  in the picture with empty space above it (about 12% of the height) and below it; nothing is cut off at the top".
  Our crop: never crop blindly in the middle; choose the crop so the top of the object is at least 40px below the top edge
  (only the PROP may be cut by the edge). Look at bg_<ID>.jpg before laying text.
- L19 ON HOLD (see L42, L43: Moshe disliked crooked lines and marker hands) - Hand-lettered "life" (Moshe: "like the calligraphy, crooked, small, nice, the name in different sizes"; his TCS-024):
  every design gets at least one HUMAN line: the families (or the names) in a handwritten Hebrew script (Dana Yad, Gveret Levin,
  Solitreo), slightly tilted (-3 to -6 degrees), in mixed sizes (the family name bigger, "וב״ב" smaller), placed partly
  OUTSIDE the panel on the scene, in the prop's colour (gold pen -> gold ink). Its style must match the prop (pen -> handwriting).
  Not every line straight, centred and the same size.
- L20 Not always "a box in a scene" (Moshe: "everything we have is a square, inside a small drop"). Every prompt names ONE
  composition type, and two designs in a row never use the same one:
  a) TILTED: "the card lies at an angle of about 8 degrees" (his TCS-024 tilt idea, our own object).
  b) FLAT LAY: "top-down, camera directly above"; the object and props cut off by the picture edges.
  c) TEXT ON THE SCENE (no card): "the upper 60% of the picture is an open, softly lit area (sky / glowing wall / silk),
     completely empty, so text sits on the scene itself" (F1, his TCS-012).
  d) CLOSE-UP BLEED: "the paper is so close it fills 85% of the picture and runs off the right edge".
  e) LAYERED: "two or three papers overlap at different angles, the top one blank" (his wedding w-037 idea).
  f) SILHOUETTE: torn edge, arched top, scalloped, round, tag, die-cut, never a plain rectangle.
  g) SEE-THROUGH: "a frosted vellum / glass panel through which the scene shows softly".
  h) OFF-CENTRE: "the card on the right two-thirds, the prop big on the left third".
- L21 (Moshe, Dec 3: "go into every category ... create a different rule book ... how he thinks"): read "Rule books\00 HOW HE THINKS"
  (studio: rulebooks/) and the rule book of the category BEFORE every design. Key points: each simcha has a colour code + its own hero
  thing; 3 card kinds (scene / frame / poster) mixed in every batch; headline:body size about 8:1; two-treatment headline (script +
  block, or two colours); family name in a signature script (see L19); one layout re-used on many backgrounds is how he scales.
- L22 Never repeat a concept (Moshe, Dec 3: "not to reuse the same concept over and over ... if you used already shattered glass, as long
  as it's not similar to the previous one, you can use it ... keep on adding new ideas and new concepts"). Read "CONCEPT LOG.md" before
  every design; a theme already used is allowed only if clearly different (other object, other composition kind L20, other setting and
  palette). Add a line to CONCEPT LOG.md after every design.
- L23 Every lesson becomes a rule at once (Moshe, Dec 3: "Every time you learn, I want to create a rule ... eventually automate this
  every day to create 5 or 10 pieces. But I don't want to talk."). Any correction, voice note or redo -> a new numbered rule here in
  the same session, with Moshe's words. The goal is a daily run of 5-10 designs with no talking.
- L24 Fonts, technical: Lulav CLM and Ozrad CLM have NO ״ (gershayim) - never put נ״י, ב״ב, בס״ד in them. A handwritten script word
  (Dana Yad) is too thin on a phone: give it a 1-2px stroke in its own colour and at least ~120px for a headline word, ~70px for a
  signature. The studio now loads fonts from fonts/more/ correctly (before Dec 3 those showed a stand-in font on the website).
- L25 ON HOLD (see L42, L43) - Two-font headline, how (B3 v2): the script word smaller, tilted about -8 degrees, overlapping the top of the big block word,
  in the metal/accent colour; the block word one line, as wide as the card allows. The family = signature script, tilted -4, ink colour.
- L26 Who posted what (Moshe, Dec 3: "I need to know who is posting what ... a code"). Every save starts with a WHO code: [MOSHE],
  [DESIGNER], [DESIGNER-AI], [CLAUDE-MAIN] (main chat), [CLAUDE-2] (second chat). Commit message starts with it; note files end with
  _CODE.md; every changes.md row says "By: [CODE]". The website asks "Who are you?" once and signs every voice note. See WHO.md.
  IDs (from the second chat's L34): every design from the second chat has an ID starting with "C2-" (C2-T tenoyim, C2-W wedding,
  C2-B bavarfen, C2-S sheva brachos, C2-U upsherin, numbered); its design.json has "made_by": "[CLAUDE-2]".
- L27 Push back on ChatGPT (Moshe, Dec 3: "if ChatGPT gives it back to you wrong based on your prompt, push back and make a rule next
  time to give him the prompt clearer"). Check every picture against the prompt (blank panel? size? things where asked? nothing from
  the no-list? whole object in frame?). If wrong: reply in the SAME ChatGPT chat with the exact fix ("the panel has letters - make it
  completely blank, change nothing else"), and add the cause to "PROMPT FIXES" below as a new prompt sentence for next time.
  PROMPT FIXES (add here): (1) say "completely blank: no text, no letters, no Hebrew, no logos" at the START and the END; (2) give
  sizes as % of image height and width; (3) say "clearly overlaps only the lower-left corner" for props.
- L28 Learn from the designer (Moshe, Dec 3: "whatever the designer gives you, you learn from him ... look at how he changed colors").
  After each designer round run tools/learn_from_designer.py (lists every [DESIGNER]/[DESIGNER-AI] change: font, size, colour,
  position, text) and read his voice notes; any change he makes 2+ times becomes a rule here; a colour change -> update
  rulebooks/12 Font colours.md. His taste beats our rules when they disagree.
- L29 The automated day (goal, Moshe: "I'm not involved with this anymore ... over and over until you have this down to a science"):
  read RULES + rule books + CONCEPT LOG -> pick 5-10 NEW concepts (mix categories and card kinds) -> prompts -> ChatGPT (L27 push back)
  -> layout with the rule-book fonts and colours (rulebooks/12) -> check_text + side by side with his, full and phone size -> self-score
  vs his (headline size ratio, two-treatment headline, signature, colours from the picture, fullness) and redo anything weaker ->
  upload signed with your own WHO code (L26) -> add to CONCEPT LOG -> write every new lesson as a rule (L23).
- L30 REJECTED by Moshe (never offer again, not even changed a little): papercut + scissors (upsherin); tallis bag
  (bar mitzvah); handkerchief on a gold-edged board (looks like a frame); jewelry box with pearls (feminine, not chassidish, not his
  style); writing box with the text on the open lid ("a jewelry box for Shabbos"; an open box lid always reads as a jewelry box);
  a plain cream card on a windowsill ("a box in a scene"). Feminine ideas are out for a chassidish crowd.
- L31 No cropping (Moshe: "I don't want cropping, I wanted to bring it down a little"): never cut into the object to make 2:3 into 3:4.
  Ask ChatGPT to place the object lower with space above; take the 3:4 window only from empty sky/wall; otherwise generate again.
- L32 Show Moshe the idea in words before generating when he is present; a rejected idea goes into L30 the same minute.
- L33 Readable, never squeezed (Moshe's voice note on W2, Dec 3 7:57: "I don't like this font ... we don't use this font ever again ...
  the left side it's all squeezed in, it's not pulled out ... I don't think this is going to work with this image. I have to be able to
  read it"). (1) Nesher Katon is BANNED (W2 headline) - also Refoyl (unreadable earlier). Any decorative headline font must read at a
  glance at phone size; if in doubt use a sefer/Stam font. (2) Text must have a wide, calm area: never squeeze lines into a narrow
  strip beside or above an object. If the picture has no wide calm area for the text, the PICTURE is wrong - make a new one, don't
  shrink the text. W2's picture is retired.
- L34 Reading notes: notes are public at designs/<ID>/notes/ in github.com/moses699/tenoyim-studio. Every session starts by reading
  ALL notes newer than the last "Notes read up to" line in NOTES DONE.md, acting on each, writing each as a rule, then updating that line.
- L35 Which chat reads which notes (Moshe, Dec 3: "How do I know the other chat to tell him to check only his?"): the second chat acts
  only on notes for designs whose IDs start with C2-; the main chat acts on all other notes. Both use NOTES DONE.md so no note is done twice.
- L36 Be fast on Moshe's computer (Moshe, Dec 3: "go in, create fast. Don't wait till he gives you back. Go out, come back two,
  three minutes later, check what he did, save it. I need a computer"): send ALL prompts in one go (one new ChatGPT chat each),
  release the computer at once, come back after ~3 minutes to check, push back (L27/L31) and download, then release again.
  (Merged with the second chat's L36: never hold Moshe's screen while ChatGPT works.)
- L37 ChatGPT app, technical (merged, Dec 3): bring ChatGPT to the front (open_application) -> check the "Chat" tab is selected, not
  "Work" (if it asks "Local projects don't support Chat", choose "Don't work in a project") -> click the box ONCE (on a NEW chat it is
  in the MIDDLE of the screen, about x 850, y 390; in an open chat at the bottom) -> paste -> Return at once -> check "Creating image"
  appears. If it does not appear, click the box once and press Return again; never paste a second time (it piles onto the old text).
- L38 Read before every prompt (Moshe, Dec 3: "Before you create a prompt every single time, you go to the rule book for that specific
  one and for the general rule book"): before EVERY prompt read rulebooks/00 HOW HE THINKS, the category's rule book, rulebooks/12
  Font colours, RULES.md (all of it) and CONCEPT LOG.md. Also check what the other chat is making right now (its ChatGPT chat titles
  and CONCEPT LOG) so the two chats never make the same idea (B5 Torah crown was swapped for a Shabbos hat for this reason).
- L39 The card is not a plain rectangle (Moshe, Dec 3: "every card of ours is square. He has some marble chipped. He has some different
  designs. Go back to the rule book"). L20f was not followed: T1, T2, W5 came out as plain rectangles. Every prompt must NAME the card's
  shape, chosen from his range (our own version): chipped stone / marble slab with rough edges, torn or deckled paper, rolled scroll,
  arched top, die-cut cartouche (corners cut in), scalloped edge, gift tag with a hole, oval, ornate cut-out frame, rounded corners.
  At most ONE plain rectangle in every five designs. Check the shape in the picture before saving; push back if it came out square.
- L40 Use his whole range of things (Moshe, Dec 3: "We use sometimes flower pots. We use the same things. Why are we not looking at other
  options that you use?"). The old fixed no-list (no flowers, vases, plants, columns, arches, frames, instruments, candles, candlesticks,
  marble) is RETIRED: it blocked half his range and made our scenes samey. Now every prompt says only: no people, no hands, no text,
  no letters, no logos, no watermark - plus things that truly do not belong in THAT scene. Flowers in pots/vases, greenery, columns,
  arches, carved or gold frames, violins and other music, candlesticks, marble, stone, silk drapes are all allowed when they fit the
  simcha (rule books) and the composition is ours (L1, L22). Still out: anything feminine for a chassidish crowd (L30), and the
  REJECTED list (L30).
- L41 Never stretch a real object (Moshe on C2-B1: "the Torah ... it's too wide. It doesn't look real"): never ask ChatGPT to change an
  object's real proportions. For more text room ask for the CAMERA CLOSER ("at its real proportions fills 80% of the picture height")
  or pick an object whose real shape is wide enough. Prompt fix: always add "at its real, natural proportions".
- L42 Fonts must be elegant and few (Moshe on C2-T1: "the font is not right ... it's bad"): wrong were (1) six fonts on one card;
  (2) a casual marker handwriting (Gveret Levin) - cheap and childish; (3) a Stam font with crowns and a gap inside "תנאים" that looks
  broken, Stam in a party scene; (4) headline only ~45% of the width (his: 55-75%). Rule: at most 3 font families per card
  (headline, body, one script); the script must be refined calligraphy, never a marker hand; the headline font matches the scene's
  mood; look at every headline word at full size for broken spacing or odd marks before showing.
- L43 Straight, not crooked, for now (Moshe on C2-S1/C2-U1: "the name in the bottom is crooked"; "you could make it aligned
  together"): until Moshe says otherwise, NO tilted lines - every line straight and centred; the first word of a two-word headline
  in the same family of letters, smaller, straight. Overrides the tilt in L19 and L25. Gold/honey text on cream must reach contrast
  >= 4.5 (#76561a or darker; #5c4111 on light cream).
- L44 "Read the voice notes" = the whole job (Moshe, Dec 3 8:16pm: "I'm not going to send you a prompt every time, but I'm going to
  tell you, read the voice notes"). Then: list designs/*/notes/ in the repo + read NOTES DONE.md; act only on your own designs
  (second chat: IDs starting C2-; main chat: all others, L35) and only notes newer than "Notes read up to"; for each: who (code in
  the file name), what it says, a numbered rule with the speaker's words, fix the design or mark needs-work, add a row to
  NOTES DONE.md and move the line. Sign with your WHO code. If nothing new, say so. If a design isn't on the live site yet, say so.
- L45 Lettering method (second chat, Dec 3): our set has NO refined Hebrew calligraphy script (Gveret Levin = marker, banned; Solitreo
  = hard Sephardic cursive; Dana Yad = too thin). Until we find one, the "two treatments" = ONE stately family in two sizes and two
  colours (small word in the accent, big word in ink). Rotate headline families: Vilna Sofer Bold, Shlomo Bold, Romm Vilna Title,
  Frank Sofer Bold, Yiddishkeit. Families line = the headline family or Keter YG Bold, accent colour, straight. Measure gold contrast
  every time. Text over bokeh: a soft dark glow behind the stack. Framed panel: 30px+ inside the border, headline <= ~80% of panel width.
- L46 No "שמחת" above the bavarfen word (Moshe on C2-B1: "I don't like the word simchas over there"): bavarfen headline is "באווארפן"
  alone (or "שבת אויפרוף"), big. Ask before adding a small "שמחת" on any other simcha too.
- L47 Posting: ALWAYS fetch the newest designs/index.json right before uploading, add only your lines, and check nobody committed in
  between (both chats add designs).
- L48 Poster text needs air (Moshe on B6, Dec 3: "too squeezed on top, we need to be able to read it"). On a text-on-scene / poster
  design: keep at least 60px empty above the first line and below the last line; normal line spacing (gap_scale >= 0.6); fewer lines
  rather than smaller or tighter lines (merge "של בננו החתן" + name into one line, drop the opener). In the prompt ask for the calm
  dark area to be the UPPER 60% (not 55%), and crop so the object sits low without cutting it (L27).
- L49 How HIS posters work (Moshe, Dec 3: "its weird all his pics, check if he does this"; checked 15 of his posters): ONE clean iconic
  object (a bottle, a glass, a cello, a sax, a wine splash) on a PLAIN dark or plain light background - not a busy room; the object on
  one side and the text as a column on the other side, or the object at the bottom with a plain background above; the headline HUGE
  (fills 70-90% of the width); food is almost never the hero. Our B6 (kugel in a room) and W4 (chandelier in a hall) missed this.
- L50 Fonts not squeezed (Moshe on B6: "its not just background its the fonts like squeezed in"): no narrow/condensed fonts for poster
  text; headline in a WIDE heavy face (Vilna Sofer Bold, Shlomo Bold); body line-height >= 1.35 and a little letter-spacing
  (0.01-0.03em); fewer lines, never tighter lines.
- Score: W1, W2, W3, B1 all came out right on the FIRST ChatGPT try (with the L6 + L11 + L13 wording). The rules are ready.
- Score so far: first-try-right in a row = 2 of 3 (E1, F1). One more and the rules are ready for 5 a day.

## Learned from the designer
(Claude adds rules here as it learns from the changes in designs/*/changes.md.)


(Numbering: RULES.md here is the ONE master for both chats. New rules start at L51. Before writing a rule, re-read this file and take the next free number.)
L51 (2026-12-03, Moshe): NEVER reuse an image. Every picture must be new: a different scene, object, angle and setting.
  If ChatGPT gives back a picture it already gave (same scene or a near copy), reply in the same chat: "This is the same
  picture you already gave me. Make a completely new one, with a different object, angle and setting." It wastes his usage.
  (Also written into his ChatGPT custom instructions.) Check every new picture against earlier scenes before using it.
L52 (2026-12-03): Make pictures in chatgpt.com inside the Claude built-in browser (Moshe is signed in there), never the
  ChatGPT desktop app and never his screen. Send all prompts first, keep each chat URL, come back and pull each picture
  with the canvas -> dataURL JS (no Download click: that opens a Save box on his screen).
L53 (2026-12-03): Spelling of the aufruf word = his spelling: אויפרוף (and באווארפן). Check every Yiddish word against his site.
L54 (2026-12-03, Moshe): A voice note is DONE only when the design itself is redone and back on the studio. Writing a rule is
  not enough. After reading notes: redo every noted design in the same session, then list it in NOTES DONE.md.
L55 (2026-12-03, Moshe): No round or oval tray with foods placed around a card: it looks like a seder plate (k'arah). Never
  arrange items in a ring around the card.
  PROMPT WORDING (put in every prompt that has a tray, plate or food): "The objects are NOT arranged in a circle around the card,
  there is no round tray or plate under the card, and it must not look like a Passover seder plate." Before sending, re-read
  the prompt: if the card sits on a round tray/plate or foods surround it, rewrite the scene.
L56 (2026-12-03, Moshe): Dark posters (text on a dark wall/velvet/slate) get the SHORT text set (headline, names, date, place)
  so the text has air; never squeeze the full invitation into the dark area.

## From the second chat ([CLAUDE-2]), added Dec 3 10pm (their L45-L48 had clashing numbers; same rules, new numbers)
L57 (= C2 L45) ChatGPT in the BROWSER: chatgpt.com in the built-in Claude browser, Moshe signed in. New chat -> model Instant ->
  click the box -> type/paste -> Return. Never the desktop app. The computer must stay AWAKE (locked screen is fine; sleep or a
  closed Claude app stops everything).
L58 (= C2 L46) Study every card: the second chat studied 160 of his cards, one rule book per category in "Rule books\C2 RB <category>.md".
  Read the category's C2 RB before every prompt. True in all 160: no tilted headline; 2 font families (3 at most); one ink + ONE
  accent colour from the picture; one text layout re-used on many backgrounds; on a poster the text sits on the free side,
  right-aligned, next to the bottle/instrument; tenoyim names ABOVE the headline in 2 of 3; wedding "שמחת" small over "חתונה" big,
  or the names as the headline; bavarfen one-word "באווארפן" in 8 of 33; sheva brachos "שבע / ברכות" same size, black + gold.
L59 (= C2 L47) Calligraphy font: his best wedding headline is thick-thin brush calligraphy. Closest: Lulav CLM, Ozrad CLM Bold.
  Only for words without ״ (L24). Show Moshe the first card that uses one before using it again.
L60 (= C2 L48) Mazel Tov is NOT an invitation: a public wish to someone on his simcha. Order: who wishes -> "לכבוד ידידנו ..." ->
  the NAME (2nd biggest) -> praise/role -> "לרגל השמחה השרויה במעונו" -> which simcha -> blessing -> signed. "מזל טוב" huge.
L61 Before pressing Send in ChatGPT: clear the box and check it holds exactly ONE prompt (leftover text cost 2 chats).
L62 Numbers in a prompt must add up (card height % + top margin % + bottom margin % <= 100).
L63 Poster prompts must say plainly that there is NO card (text goes on the open area of the scene).
L64 Schedule cards (סדר השבת): the card is at least 62% of the picture width and 70% of its height.
L65 NEVER write, overwrite or edit the second chat's file "Tools\00 READ FIRST - full status and every mistake.md". It is theirs.
  To pass rules to them, write a separate file ("NEW RULES ... from the main chat.md") or put them here in RULES.md.
L66 (2026-12-03) BOTH chats use the SAME ChatGPT account in the same built-in browser. The new-chat box keeps an unsent draft that the
  other chat may be writing. Always open your OWN tab (tabs_create), never use the other chat's tab, and check the box is EMPTY
  before typing. If it holds someone else's text, do NOT clear it: wait, or send your prompt as a follow-up inside one of your own
  older chats (its box is separate). This is probably what caused the "leftover text" lost chats in L61.
L67 (2026-12-04, Moshe: "check all the mistakes ... make sure you fix them and correct them") Old designs are fixed to the newest rules,
  not left behind: D1 E1 F1 G0 W1 W3 B1 B2 B4 B5 went from 4-6 font families to 3 (Vilna Sofer Bold / Frank Ruhl Libre Bold /
  David Libre Bold; a headline that would get too small keeps its own font) and B5's tilted line was straightened. Tool:
  /home/claude/refont/refont.py (keeps every line's width; fonts must load from fonts/<file> - strip a leading "fonts/").
  Check before saving any design: families <= 3, no "rotate", check_text ALL OK.
L68 (= C2 L52 + L54, Moshe on C2-W2 23:41) FILL THE CARD: text grows first (body never under ~26px on a phone), then the spare room
  goes BETWEEN the groups, down to just above the bottom object. No empty band at the bottom. fit2.py picks the biggest text that
  fits with spacing >= 0.75, then the most spacing.
L69 (2026-12-04) Every design needs its category in designs/index.json too (not only in design.json) - without it the studio puts it
  under Tenoyim. add_to_studio.py now writes it.
L70 (2026-12-04) Sending prompts: if the new-chat box holds text that is not ours, send the prompt as a follow-up in one of OUR older
  chats (its box is separate). Insert with execCommand('insertText'), check the box holds exactly the prompt, then press Enter.
L71 (2026-12-04, Moshe: "You gave me all the same fonts. He has different fonts, different layouts. You have to review it and redo
  some of them." + "Show me one design before you do all of them.") Fonts and layout come from HIS card that the design follows,
  never one fixed set for everything. Per category: study his cards one by one (fonts on each line, layout, colours), write it in
  the category rule book, make a sample sheet of studio fonts, then give each of our designs its own set-up from his range - no
  two the same. Redo ONE, show it next to his card, wait for Moshe's OK, then the rest. Still at most 3 families per design.
L72 (2026-12-04, Moshe: "do 3 at a time so ur more carefull" + "review all the rules before making each card so u dont lose the
  rules") Never more than 3 designs in one round. Before each round: reread RULES.md + the category rule books (ours + C2 RB) + the
  changes.md of any design being redone. Pick ONE card of his for each design and follow its fonts and layout. After building,
  check each: no tilted line, nothing over an edge or a border (headline <= ~80% of the panel), contrast >= 4.5, text fills the
  card, every font name is a key in fonts/catalog.json, at most 3 families (bavarfen: 2). Post, then send ONE sheet with each
  design next to the card of his it follows. A picture that came back with the object touching the top/bottom is shrunk onto a
  blurred extension of its own background (no cropping, L31).

L73 (2026-12-04): A ONE-line "שמחת תנאים" headline (his tbs-053) may be 110px+ (a 2-line headline stays 158px+). check_text.py knows this. Font files are checked by LOOKING at a sample sheet before use: the Ozrad CLM Bold file is a thin sans, not a brush.
L74 (2026-12-04, Moshe: "The fonts are all the same fonts ... check again every single time the competitions with fonts"): every design's headline
lettering is taken from ONE of his cards of the same category (named in its changes.md row), and no two designs made in the same round share a lettering type.
Before any new design, read that category's "Fonts and layouts" section in its rule book. Vilna Sofer Bold is retired as a headline font (it was on 40 designs).
L75 (2026-12-04): English cards follow HIS English set-up: a script hero word (Great Vibes / Pinyon Script / Alex Brush), small caps details in ONE clean
face (Cinzel / Montserrat / Playfair Display), the day / place / hosts in the script. Script fonts are ONLY for English cards - English lines on Hebrew
cards stay plain David / Frank Ruhl (L8). design.json gets "language": "en" (check_text then skips the Hebrew date check). Google fonts must be
loaded as local files when measuring (the sandbox browser can't reach fonts.googleapis.com): fetch them through the built-in browser first.
L76 (2026-12-05, from the outside review of the rulebook, Moshe: "one at a time"): tools/check_text.py is a QUALITY GATE, not a
  hint. It now checks L5 sizes (names 34+, the day and hall lines 42+, small 22+, English 27+, 2-line headline 158+, one-line
  110+), contrast 4.5+, every font a catalog key, no banned font (Gveret Levin, Dana Yad, Nachlaot, Nesher Katon, Refoyl), at most 3
  families, no tilt, and the sample dates; it exits 1 on any failure. tools/hooks/pre-commit runs it on every staged design.json
  and BLOCKS the commit. Turn it on once per clone: git config core.hooksPath tools/hooks (ON in the main chat's clone; the other
  chat decides for its own clone - its designs use several headline-N lines, so check before turning it on there).

L77 (Dec 5, Moshe: "Horrible you are not following the rules") - BEFORE every flyer, read MY_RULES.md (Handoff 5) in full, not only RULES.md:
  a) Never repeat a scene Moshe already gave lukewarm/negative feedback on - the tsimbl was already rejected ("His has more life into it").
     Check MY_RULES, MASTER_RULES and Earlier-Concepts, not only CONCEPT LOG.md.
  b) "Interpret his fonts" = match his LETTERING TYPE with our approved catalog fonts (TBS-023 brush -> Lulav CLM, per the
     Tenoyim book). Never his composition, layout, colours or split-photo set-up - our scene and arrangement stay our own.
  c) Fonts: catalog keys only; no handwriting/marker faces and no slanted faces (Ktav Yad was both - wrong).
  d) Background: a rich complete scene, the hero object never cut off at the edges.
  e) Test 3 pairings for EVERY flyer. Gallery check: if not every preview loaded, say so and keep the review open.
  f) Browser per MY_RULES is his own Chrome (Claude in Chrome); ask first with a Yes / No button.
  g) Reply short; one bold question last, with what each option means, time and cost.

L78 (Dec 5, Moshe: "Candlesticks does not belong to a tnoim ... only use his tnoim as a reference") - the SCENE OBJECT of a
  tenoyim must come from HIS tenoyim cards (rulebooks Tenoyim "His things": twine gift tag on olive branches or roses, calla lilies,
  peonies, cherry blossom, violin / cello / guitar / African drum, vodka bottle, grapes + wine, garden columns and arches, quill + ink
  on a scroll, pampas in a black vase, envelope with a wax seal). Never bring in a prop from another simcha (candlesticks = Shabbos /
  wedding gift). Pick one of his objects, show it in our own composition, and check it is not already used by us.

L79 (Dec 5, Moshe: "Before you start creating, you always go through all his fonts, style, how he thinks, why he picked, learn what
  means tenoyim ... You can't just make up on the go") - THE SYSTEM, before EVERY new design, in this order:
  1. Learn the simcha itself (what tenoyim is: shtar tenoyim, the conditions, kinyan, breaking the plate, l'chaim, the vort, music).
  2. Look at ALL his cards in the category (every image): objects, backgrounds, colours, layout, lettering set-up, calligraphy,
     which font for which line, and WHY he chose it, AND how he uses the front, the middle and the back of the picture
     (what sits in front, what the card/text sits on, what is behind). Write the study down (rulebooks/Tenoyim study).
  3. Only then choose object, setup and fonts FROM that study, and make ONE flyer. Nothing made up on the go.
  Also: no A/B/C option buttons - talk to Moshe normally (replaces the old "Go on" button habit).

L80 (Dec 5, Moshe on the cherry blossom poster: "Its a copy we cant do the same we said only concept") - his dark-poster
  set-up (one flower stem down one side + text column on the plain ground, no card, tks-003) was copied with only the colours
  changed. That is a copy. From his cards take ONLY: the simcha's object (L78) and the lettering TYPE (L74). Never his
  arrangement: not his object placement, not his background kind, not his card-or-no-card set-up. Our pictures always follow
  OUR 5 rules (our card/paper object + one prop in front overlapping it) in one of OUR L20 composition kinds. Before the
  prompt, put the planned scene next to his reference: if it reads as the same picture recoloured, start again.

L81 (Dec 6, Moshe: "add to studio font options with a clicker I can pick which one I like ... from now on do like this with a few
  font options, colour, font etc, post on studio") - EVERY design posted to the studio carries "options" in its design.json:
  option 1 = Claude's pick, then 4-5 other headline fonts from the finalists (his lettering types for that simcha) and 1-2 colour
  options. Each option is a per-line override (font / size / colour / line_height) and MUST pass tools/check_text.py on its own.
  The studio shows them as chips; "★ I like option N" saves a pick note in designs/<ID>/notes/ - read those like voice notes and
  make the picked option the saved lines. Tool for older designs: tools/mkopts.py <ID> <fonts...> (sizes each font to
  the width the headline has now; skips a font that would have to go under the minimum size).

L82 (Dec 6, Moshe: "make sure you don't reuse the same concept that you've used before on any of my designs or similar concepts.
  I want every one the single original one") - ONE CONCEPT = ONE DESIGN, across ALL categories and both chats. Before any new
  design or remake: read CONCEPT LOG.md + every designs/*/design.json "idea"; the main object AND its meaning must not repeat
  or be a near cousin (e.g. a second music instrument, a second l'chaim drink, a second sweets table, a second flower spray,
  a second gift / gift tag, a second blossom branch). Background flowers are not a concept. If a remake's old concept already
  exists elsewhere, the remake gets a NEW concept. Write the concept in CONCEPT REGISTRY.md (one line per design).

L83 (Dec 6, Moshe: "His style of layout, fonts, background - but our own designs and new concepts. I want to be able eventually
  to automate this without checking. Let's finish fixing the studio, all of them") - every design = HIS STYLE + OUR CONCEPT:
  his text stack / sizes / spacing / lettering type / how he uses front-middle-back for THAT simcha (from the category study),
  with our own object and composition (L80, L82). The whole process is written as a repeatable pipeline in PIPELINE.md and the
  work list is FIX QUEUE.md - follow them step by step so it can run with no one checking.

L84 (Dec 6 23:49, Moshe: "whatever you say first" - he left the four open points to Claude) - from the master brain
  (rulebooks/00 THE DESIGNER - master brain.md, 151 of his cards re-measured): (1) the hero object is BIG (30-60% of the picture
  height) and BALANCED - a symmetric pair, a diagonal pair, or a poster object on one side; the old "one small prop, <= 8% over
  one corner" wording is retired; (2) text in ONE hue taken from the picture + at most one accent on <= 4 lines; (3) text stays
  straight (L43) even though he sometimes tilts the card; (4) W7 (perfume bottle) is feminine (L30) -> new concept.
  Every design now goes through LOOP.md and is scored with RUBRIC.md (tools/score.py + the eye half); done = 95 with no X fail.

L85 (Dec 7, learned in the loop on B2): "make the object bigger" with the card in the middle makes the object cover the card
  (text room lost). Place the CARD off-centre first, then the object BESIDE it (not in front), touching the card edge by <= 6%
  of its width - see LOOP.md step 1. And after two failed fix prompts, write a fresh prompt instead of a third fix.

L86 (Dec 7 00:10, Moshe: "certain people use, we can keep, but so you know we wear the shtreimels he has on his site") - a
  shtreimel in OUR pictures looks like HIS: TALL, round, the long fur standing UPRIGHT (darker brown with lighter golden tips),
  black velvet crown inside the top - not the low, wide, flat fur ring of B2 (some people wear that one; B2 stays). Prompt
  wording: "a tall Chassidic shtreimel - a high round fur hat with long upright brown fur tails with lighter tips, black velvet
  top" . The Shabbos hat of B5 is also worn by some people: it stays a separate concept (not a forced remake).

L87 (Dec 7, first independent check - Moshe: "we should have a design skill ... be our checker until we perfect it"): the
  INDEPENDENT checker (design-checker skill) scored W7 87 and B4 80 where the maker had scored 96 and 95. The maker's own score is
  only a pre-check; only the checker's score counts (LOOP.md step 4). Eye points are full / half / zero only. Lessons: (1) B4
  repeated OUR B7 (carved frame filling the picture on green fabric) - every design is now in CONCEPT REGISTRY.md (61 were missing,
  added automatically) and the checker compares the PICTURE, not only the words; (2) a loud, saturated background loses points even
  when it is calm in shape (his median saturation 0.07-0.15); (3) objects must reach 30%+ of the height AND have a real echo on the
  other side; (4) the schedule card type is used 7 times - the next schedule needs a clearly new picture idea; (5) score.py --render
  drew no background (quote bug) - fixed.

L88 (Dec 7 00:44, Moshe on how strict "his set-up" is: "We can mix but I want originality as well") - his common set-ups
  (card standing on a table with an object beside it, a frame filling the picture, a poster with the object on one side) MAY be
  used and mixed. But every design must ALSO carry at least ONE clearly original visual idea of its own, that none of his cards
  in that category has: an unusual camera angle (flat lay from above, close-up, low angle), the object doing something (pointing
  at, holding, framing the text), an unusual card shape or material, a setting or light he never uses. Write that idea in the
  design's "idea" as "ORIGINAL: ...". Never one specific card of his recoloured (L80).

L89 (Dec 7 01:10, independent checker on B5 89 + B7 88 - both failed their first check): build these in BEFORE the first check.
  1. A card KIND (frame, schedule, plaque) is not a concept by itself: the picture must also say WHICH simcha (for bavarfen:
     shul, aufruf, chassan) - a frame alone fits any simcha.
  2. Compare the picture's SET-UP (wall, light, poster/card kind, which side the object is) with OUR OWN designs of the same
     category too, not only his: B5 was our B3 mirrored (cream wall, window streaks, light poster).
  3. Groups (S5): lines inside a group close (about 12px), the room BETWEEN groups 2-3x that. Use stacks that share the free room
     between groups (rb/bavg.py, bavc.py), never fixed offsets that let groups run together.
  4. The chassan's name is the second thing you read and in a second face (not the headline font); letter_spacing 0 on names.
  5. Wording: "קידושא רבא" (his spelling), not "רבה".
  6. Font options: 5-6 different families, at least one thin-tall (T4); no Horev on a chassidish card (L16 - "only for a modern card").
  7. A poster's object side is filled top to bottom (P8, object 40-55% wide); a light/warm wall is muted (his bavarfen median
     saturation 0.15) - a dark wall may be stronger in hue but must be near-black (his bfc-007/bfc-010).

L90 (Dec 7 01:40, checker on B8 84): I broke my own L89.1 (a plaque is a card kind). From now on the bare PICTURE goes to an
  independent picture gate (LOOP 2a) BEFORE any text is built; NO-GO = new picture. Also:
  1. Retouching (muting a wall) must be even over the whole area - no boxes or seams; lit lamps must visibly light the wall/card.
  2. T9: a 2-word headline is set in two sizes - the small word (שבת) about 0.6 of the big one (bavg.py small_word=).
  3. The name and the family line go in a SECOND face (not the headline's family, not the body family), name about 76px,
     bigger than the day line.
  4. A "thin tall" option must really be thin (Karantina Light, Yehuda CLM Light) - not a medium weight.
  5. Do not set every Hebrew line in one family across designs (B2 and B8 were all Frank Ruhl): vary the body family too.

L91 (Dec 7 01:55, picture gate on B9): before writing a picture prompt, run `python3 tools/contact.py <category>` and LOOK at
  the sheet of our own backgrounds, and read the registry incl. retired designs. Our bavarfen set is full of 'card + silver/brass
  object in a dark wood shul room' and of kiddush/sweets/drink - a new bavarfen picture needs a meaning that says AUFRUF by
  itself and a set-up none of ours uses (light palette, new place, new angle). Card 60-80% wide, 70-88% tall, a real shape,
  with thickness / a stand / a contact shadow.

L92 (Dec 7 02:10, picture gate on B9 picture 2): (1) every picture needs a HERO OBJECT that is the P2 balance - a card on
  a plain pattern has nothing to balance (V2 0). (2) The idea must be SEEN, not only written: 'women's gallery' must show the
  shul below (bimah, Torah, aron). (3) Never an onion-dome/ogee card with a geometric star lattice - it reads as a mihrab /
  mashrabiya (Eid template) at phone size; use Jewish shapes (round arch, twin Luchos arches) and shul objects. (4) A sharp
  repeating pattern behind the card is busy (V4) - blur it.

L93 (Dec 7 02:50, checker on B9 94 / B3 89 / W11 68): designs made before L89-L92 fail by 6-27 points - only designs made with the
  whole loop (picture gate + L89-L92) get near 95. Two more checks become part of making the picture, BEFORE the gate:
  1. REALISM: the card is a real object in the scene - paper thickness, a stand/base or easel, a soft contact shadow, lit by the
     scene's own light. Put it in the FIRST prompt and say "keep the card's thickness, stand and shadow" in every fix prompt.
  2. AI TEXTURE: look at full-size crops (rail, wood, fabric, sky) for scaly/crackled/repeating texture and broken patterns -
     edits and upscales add it. Any found -> fix prompt "smooth plain ... remove the texture" or an even retouch.
  3. Headline width (S2): the big headline word fills 55-75% of the card width - builder HW = 0.65 x the card's inner width.

L94 (Dec 7 03:20, picture gate on W12): know the minhag behind the picture - a chassidish chuppah is under the OPEN SKY (Rema EH
  61:1), never in a ballroom. Before a picture, ask: would a chassidish family see anything 'not ours' (indoor chuppah, Gothic
  church, Moorish mihrab, women shown, modern-orthodox style)? Wedding backs are very light: his median saturation 0.07.

L95 (Dec 7 03:50, checker on W12 92): PREFLIGHT before the first check (tools/preflight.py): (1) T13 - the base headline font
  must not be the lead font of the last 3 designs; (2) the name face is a different STYLE from the headline (not two heavy square
  sefer faces); (3) at most one design in three has every Hebrew line in one family; (4) small headline word 0.55-0.65 of the big
  one; (5) the name is not wider than the headline; (6) colour options keep the picture's warmth (no cool navy on a warm gold
  picture, C7); (7) objects at REAL scale - a chuppah pole stands on the ground and rises above the card, never on its plinth.

L96 (Dec 7 04:40, checker on D1 92 - the 3rd 92-94 in a row, all lost on things the maker did not measure): (1) LOOK at every
  big flat area (cloth, wall, wood, sky) at 1:1 in 600px crops before the gate - texture is invisible in a downsized look; (2)
  buildr.py now prints a WARN when the headline is outside 55-75% of the card (set CARD_W to the real card width) or a name is
  wider than the headline - no WARN on the base pairing before posting; (3) the echo object is about HALF the hero group, on the
  opposite diagonal; (4) the kallah's name gets the same weight as the chassan's on tenoyim; (5) one hue means no visible
  stripes - the head colour on the headline + names only, body lines one ink.

L97 (Dec 7 05:20, W12 re-check 85 - my fixes broke other rules): preflight.py now also checks (1) the chassan's name is BIGGER
  than the day/hall lines and still narrower than the headline - use 2 lines for a long name; (2) the name face is a different
  STYLE CLASS from the headline (sefer / condensed / round-sans / pen / light-serif - Yehuda CLM is round-sans); (3) no stripes
  (L96.5); (4) the real card size measured on the picture (tools/cardsize.py -> spec 'card_size'): >= 58% wide and 70% tall.
  Wedding headline 'חתונה' in one of HIS wedding types (heavy sefer / heavy block; brush when the font chat delivers it).

L98 (Dec 7 05:40, picture gate on T16: a hand = X6 hard fail, and I had L40 'no people, no hands' all along): every image prompt
  goes through `python3 tools/promptlint.py "<prompt>"` before it is sent - it catches X6 (hands, people, faces), L30 rejected
  ideas, L92 ogee/mihrab, L94 Gothic/indoor chuppah, known repeats, and requires 'no people, no hands, no text', card thickness,
  contact shadow and low saturation in the prompt. The T16 kinyan idea is only allowed WITHOUT a hand.

L99 (Dec 7 06:30): NEVER send a design to its first check on a picture that has not had a GO from the picture gate in its
  FINAL form - every fix prompt or retouch after a gate gets a new gate. W12 and D1 skipped the re-gate after their fixes and
  both failed the first check at 92; B9 had a GO and got 94 -> 100. Send to the first check only with picture >= 37/40.

L100 (Dec 7 07:00, W1 badeken: 4 pictures, gate 27 / 24 / 35 / 32): an object that stands for a PERSON (a veil, a crown, a hat on a
  stand) easily turns into a figure, ghost or tombstone. Never put a cloth over an upright arched card. Before a new picture, a
  separate CONCEPT PLANNER agent (knows all rules, SCORES and both contact sheets) proposes the concept and the exact prompt;
  the maker generates, then the picture gate judges. The maker no longer invents concepts alone.

L101 (Dec 7 07:50, picture gate on W6): check the HALACHA / MINHAG behind an object before using it - the 'chassan's crown' clashes
  with the post-Churban ban on bridegrooms' crowns (Mishnah Sotah 9:14). Same family as L94 (indoor chuppah, covered mirror).
  W6's crown concept waits for Moshe.

L102 (Dec 7 08:10, E1 passed 96 - lost V6 only because the estimated line heights made uneven real gaps): build.py now REFLOWS on the
  real ink boxes: lines tagged with a group (tng/wedg/bavg) get exactly GIN_VIS px between lines inside a group and the rest of
  the room shared evenly between groups (it prints 'group gap'); aim for group gap 2-3x GIN_VIS (set GIN_VIS ~16). Also size the
  headline to ~65% of the card's inner width (HW = 0.65 x inner width, HMAX high enough) so it is the widest line.

L103 (Dec 7 09:20, T17 gate 32): an upright arched (or round-shouldered) pale card standing on a STONE ledge outdoors reads as a
  matzeiva at phone size - never combine them (promptlint warns). A card outdoors stands on wood, in an easel, as thin paper.

L104 (Dec 7 10:40, T17 checker): every character of every line (base and every option) must exist in that line's own font -
  Ozrad CLM, Lulav CLM, Gladia CLM and Tnua Libre have NO ״ ׳ (a fallback font drew them in E1, D1, T17). preflight.py now
  checks every glyph on the real font file. Names now in Ellinia CLM Bold (has the marks).
L105 (Dec 7 10:40): T13 is about the TYPE, not the font name - three heavy-sefer headlines in a row (D1 Keter, E1 Drugulin, T17
  Frank Ruhl Black) count as the same slot. Rotate type classes: brush / thin-tall / heavy block / heavy sefer.
L106 (Dec 7, T3 checker 95 - gaps in our own checks): (1) the concept planner and V5 search the WHOLE registry for the
  MEANING word (l'chaim, kiddush, sweets, music, flowers, gift), across all categories, not only the object; (2) every colour
  option keeps one hue - an option that changes only the headline + names makes stripes; set every line or only the headline;
  (3) options must spread: one brush, one real thin option, at most two heavy-sefer faces; (4) 'שמחת' / the small headline word
  must be wider than every name line - names about 0.35 of H, never above the small word; (5) rotate the name face too
  (Ellinia was on D1, E1, T17, T3).
L107 (Dec 7, T7 checker 95): (1) the 'picture without the words' test - cover the card: the objects alone must say THIS simcha;
  seasonal symbols (bokser, apples+honey, menorah...) read as the holiday, keep them out of the hero AND the echo; (2) the concept
  search compares the KIND of picture too (a fruit plant + its fruit = T17), not only objects and meaning words; (3) every option's
  headline keeps 20px of air from the real object pixels (leaves over the card), not only from the prop box; (4) no object may
  touch the picture edge even when it is not cut - 3% air.
L108 (Dec 7, W2 picture gate): never put a sefer (Tehillim, siddur, bentcher, chumash) on a seat, chair or cushion, and show a
  Hebrew sefer with its spine on the RIGHT (spine on the left = lying face-down). promptlint checks the seat part.
L109 (Dec 7, W2 gate): compare a new picture with EVERY category's backgrounds, not only its own: `python3 tools/contact.py all new.jpg`
  (the kallah's chair repeated the other chat's C2-BO1 Kisei shel Eliyahu). Also: when a concept fails the gate twice on the same
  picture KIND, drop the concept - do not spend a 3rd picture on it.
  L109 note (Dec 7, B2 bimah steps): this counts when the CONCEPT/picture kind fails (V5 concept half, or the same object fault twice).
  When V5 is full and each gate names DIFFERENT, fixable build faults (stair construction, a wall stain), one 3rd picture is allowed - written here so it is not a silent exception.
L110 (Dec 7, CH1 checker 92): (1) our own SET-UPS count as taken, like concepts: 'card on a low brass/wood easel + tall object
  left + small echo lower-right on a table' is now used by T3, T7 (mirrored) and CH1 - do NOT use it again; CONCEPT REGISTRY.md has a
  SET-UPS list - add every new design's set-up there and pick one that is not on it; (2) T13 is by TYPE CLASS against the previous
  design: heavy-sans (Gladia, Aharoni, Secular...) after heavy-sans is a repeat - preflight checks it; (3) in every colour option both
  headline words take the same colour - post.py now does it; (4) options include one brush/pen face and at most two heavy sans;
  (5) an ORIGINAL claim is checked against the category book's list of HIS objects before it is written.
L111 (Dec 7, Moshe 07:50 "you analyze his and you answer for me" - answers taken from HIS cards, 87 tenoyim + 33 bavarfen + 28
  sheva brachos looked at again):
  (1) LAYOUTS MAY REPEAT. He reuses the same layout all the time (card + flowers in a corner on dozens of tenoyim, the ornate
  frame tbs-049..053) and even the same background with new text (tbs-041/041e, tbs-045/045e, sb-001/003/004 kraft envelope,
  ss-006 = sss-001, ss-008 = sss-002, bfm-014 = bfc-010). So L110.1 is relaxed: our own layout may be used again when the OBJECT,
  the card shape and the palette are clearly different. Only 'looks the same as one of ours side by side at phone size' (same
  object kind + same layout + same palette) is a repeat. The SET-UPS list stays as information, not a ban.
  (2) NO FOOD as the sheva brachos picture: none of his sheva brachos cards shows food or cake; his sheva brachos look is
  elegance - satin, kraft envelopes with a card, a violin under an arch, silver candlesticks with the schedule, black + gold.
  A tiered fondant wedding cake is not a chassidish sheva brachos picture - do not use it.
  (3) His pictures rarely carry a 'meaning' at all (card + flowers, frames, textures). The concept half of V5 stays (it is OUR
  plus), but a picture that is beautiful in HIS language with one clear original touch is the target - do not chase far-out
  objects that need explaining.
L112 (Dec 7, B12 checker 85): (1) preflight now also compares with the latest checked designs of the SAME category (B12 had
  B9's Karantina headline); (2) the chassan/couple name >= 0.34 of the headline size, and no wider than the small headline word;
  (3) at most 5 bold lines under the headline - small lines like 'קידושא רבא' stay regular; (4) every design gets its OWN sample
  names/shul/family (bavg.py chassan= shul= family=) so two designs of a category are never twins; (5) a picture whose card is
  under 70% tall is not sent to the first check - fix the picture first (it costs 3 eye points for sure).
L113 (Dec 7, B2 picture gate - hard fail): NOTHING may rest on seforim - no hat, shtreimel, becher, cup, card or cloth on a
  sefer or a stack of seforim (bizayon seforim; Kitzur SA 28:9 - only another sefer may go on a sefer). promptlint checks it.
  Seforim in a picture stand or lie on their own, spines to the right, with nothing on top.
L114 (Dec 7, B16 tas): the image model put a CROSS finial on the Torah crown (Christian crown shape). Any crown, Torah crown or
  breastplate: write 'a small crown topped by a plain round silver ball, NO cross, no fleur-de-lis' - and check every crown at 1:1
  before the gate. A cross anywhere is a hard fail (retouch it out or redo).
L115 (Dec 7, Moshe 14:19: "in future the main image always shows the option u pick as part of the approved loop"): the MAIN look
  (design.lines - what the front page and the first view show) is always the option we judge the best fit for his style and our
  rules, never just the first one built. Build P1 as that pick; if a later option fits better (or the checker says so), make it the
  main with `python3 tools/promote.py ID OPTION "reason"` - it keeps the old main as an option, keeps every other option looking
  the same, and writes the changes.md row. The checker scores the main, so pick it before the check. Done for tenoyim Dec 7:
  E1 -> Frank Ruhl Black (F2), G0 -> MZ Narrow 01 (M2), T4 -> Secular One (F5); the other 10 mains already fit his types.
L116 (Dec 7, B16 + T19 checkers, 5 checks between them): the names must read SECOND by INK, not by font size. A light or
  hairline face (MZ Mix 051, MZ Sefer 09, MZ Light *) at 0.34 of the headline still loses to 48-59px DAVID BOLD day/hall lines
  on the phone. Measure before the check: name ink height >= 1.15x the tallest day/hall line AND name ink (pixel count) >= the
  day/hall line's. What works: a heavy face of a DIFFERENT style from the headline (L16) - heavy serif names (Frank Ruhl Libre
  Black 64-68) under a display/sans headline; heavy narrow names (MZ Narrow 03/07) under a thin or sefer headline. Narrow
  headlines (MZ Narrow 08, Mix 057) need a big headline size, which makes the day/hall lines (0.26 of it) heavy too - prefer a
  wider headline face for the main. After tools/promote.py, re-check every option's names (promote keeps their old fonts).
L117 (Dec 7, Moshe 16:25 on the T20 plate picture: "its good but look at his photos they all blend the front with the back"):
  his pictures are ONE composition, never separate items with gaps on a table. The hero and the echo touch the card: they come out
  from BEHIND the card (blossoms behind a corner, tbs-054/-026), the card sits IN or ON something (in its envelope tbs-041, in a
  frame tcs-023, on a stand), or a branch/leaf crosses a card corner (tbs-049, tcs-024). The card shares the scene's tone family.
  Prompts say: "the [hero] lies partly UNDER the card's edge" / "[sprigs] come out from BEHIND the card at its corners, overlapping
  only the outer corners", and drop "just clear of the card" / "a strip of table shows between them". Overlaps stay on the card's
  outer corners and edges - the text area stays blank (V4/X2). The picture gate checks it (V2 balance: front and back blend).
L118 (Dec 8, Yaakov on F1: "the other side name also has to have basically the son or the daughter of ... the customer ... can take it off
  if they want. And the template has to be there"; "Are you adding the mechuten?"): every TENOYIM design carries the other side's
  father under the kallah's name, like his cards: 'בת מחותנינו מו״ה <name> הי״ו' - its own small line, id small-c, in the body face
  and ink (same size as 'עב״ג הכלה'), the surname = the second family in the signature. It is in wordsets.json and in
  tools/remake/tng.py (mechuten=; drop=('small-c',) leaves it out), so new designs get it. A family may delete the line.
L119 (Dec 8, Yaakov on B2: "What it shows now is a spudic"; "take inspiration from I hope to see you"): the low, wide, flat fur
  ring of B2 reads as a SPODIK, not a shtreimel. A shtreimel in our pictures is HIS kind only (bfc-008): wide and round, long
  upright sable tails all around with lighter tips, black velvet top (L86 wording), and the prompt also says 'wider than it is
  high, not a narrow tall hat'. Before the picture gate, put the new picture next to his bfc-008 and check the hat.
L120 (Dec 8-9, Yaakov on B17: "B17 still does not look like a strimal", after two gates had passed that hat): a shtreimel drawn
  from ABOVE reads as a fur ring with a hole, whatever the fur. The prompt says: seen from the SIDE with the camera almost level
  (top surface not visible: no opening, no velvet), a round drum of upright sable fur wider than it is high (about 1.2 : 1), flat
  level top with pale tips on the top quarter, natural brown (ChatGPT makes it ginger: mute the fur to about saturation 0.6).
  On a box: the hat clearly NARROWER than the lid, its curved lower edge and contact shadow on the lid visible - else it reads
  as a brush with the box as its handle. Words that went wrong: 'like a shaving brush' gave a make-up brush pinched at the
  bottom; 'taller' gave a square block. The gate's GO on a hat is not enough: show Yaakov or Moshe the bare hat next to bfc-008.
```

==========================================================================================================================
## A2. RULES C2 - the second chat's own rules and mistakes (copy of its READ FIRST)
==========================================================================================================================

### File: RULES C2 - second chat.md

```markdown
# RULES of the second chat ([CLAUDE-2]) - copy of "Tools\00 READ FIRST" on Moshe's computer
The main chat's rules are in RULES.md. Rule numbers here (L1-L44) are the second chat's own numbering.

# READ FIRST: full status, every rule, every mistake (as of Dec 3, 2026, 6pm)

## Who and what
- Moshe makes Hebrew tenoyim (שמחת תנאים) invitations. People receive them on WhatsApp, on a phone.
- Competitor: https://ihopetoseeyou.com (tenoyim list: https://ihopetoseeyou.com/category/tenoyim, cards at /card/tcs-XXX).
  We take his CONCEPT only. Ours must never look like his. Moshe checks every design next to his.

## His concept (learned from his 87 designs)
1. The invitation is a real object in a real scene (never a flat card on a plain background).
2. One story prop in front of it, overlapping its lower-left edge.
3. A huge two-line headline "שמחת / תנאים".
4. Text in clear tiers: bold names, small connector lines, day/hall big, air between groups.
5. Photoreal, warm or moody palette.
His things we must NEVER use: plaque, picture frame, scroll, stone slab, hang tag; plants/flowers/leaves/branches in or out of
vases, fruit bowls, quill, kiddush cup/cups; stone-and-wood daylight look; plum/navy/black-with-gold look; lake, mountains,
balustrade, columns; marble; twine/string.

## Where everything is
- On Moshe's computer: Downloads\Tenoyim designs\
  - "Tenoyim recipe - his concept.md": the rules and lessons log (always re-read before editing; add, never overwrite).
  - "All 9 designs\": finished designs and side-by-sides. Next file number: 14.
  - "Tools\": lay.py, add_to_studio.py, example_E1.py (corrected sample text = SPEC), example_F1.py, cfg_D1.py, his_thumbnails.json.
  - "Designer Studio plan.md", "Designer Studio\" (local copy of the studio files).
- The Designer Studio (website for Moshe's remote designer): https://moses699.github.io/tenoyim-studio/
  Repository: https://github.com/moses699/tenoyim-studio (PUBLIC, Moshe's account moses699, logged in in his Chrome).
  - designs/index.json (list), designs/<ID>/design.json (every text line: text, font, size, colour, x/y centre),
    designs/<ID>/background.jpg, designs/<ID>/changes.md (change log: date, line, before -> after, reason in the person's words).
  - fonts/ (all free fonts + catalog.json), RULES.md, AGENTS.md + CLAUDE.md + AI-INSTRUCTIONS.md (instructions for the
    designer's AI), index.html (the page: DO NOT EDIT).
  - Each design.json has "competitor_link" and "competitor_image" (his preview picture URL +
    "?width=480&quality=72&resize=contain"); the page shows ours and his side by side, full and phone size.
  - Uploading: Chrome, https://github.com/moses699/tenoyim-studio/upload/main/<folder>, file input, then click
    "Commit changes" (only "Commit changes", nothing else). Pages updates in 1-2 minutes.
  - The designer will connect his own AI (ChatGPT Codex or Claude Code, which can write to GitHub; the plain ChatGPT
    GitHub app can only read) and fix 10-15 designs; every change is logged so we learn his taste. Goal after that: 5 a day.

## Designs done so far
| ID | Name | His design | Idea | Fonts (head / names / big / small / English) |
|---|---|---|---|---|
| D1 | Broken Plate | TCS-001 | white porcelain platter with gold rim on a stand, broken plate pieces in front, sage dining room | Romm Vilna Title (gold gradient) / Hadassah Bold / Drugulin CLM Bold / Hillel CLM Medium / David Libre Bold |
| E1 | Shtar | TCS-001 | blank deckled paper clipped to walnut board, green leather desk, brass wax-seal stamp + red wax in front | Shlomo Semi Stam / Frank Sofer Bold / Shlomo Bold / Keter YG Medium / David Libre Bold |
| F1 | Jerusalem Dawn | TCS-012 | painted dawn sky (text on the sky), Old City walls + Tower of David, almond blossoms front-left | Frank Ruhl Libre Black (terracotta) / David Libre Bold / Frank Ruhl Libre Bold / Romm Vilna Heading / David Libre Bold |
| G0 | L'chaim Table (in progress, main chat) | TCS-023 | top-down flat lay: tall blank card on honey-oak table, silver tray of honey cake on the lower-left corner; RIGHT-ALIGNED text | Makabi YG / Keter YG Bold / Vilna Sofer Bold / Miriam Libre / David Libre Bold |
Do not repeat these ideas. Do not use TCS-001, TCS-012, TCS-023.

## Every mistake so far, and the rule it became
- L1: a gold frame + pomegranates on a mantel looked like his. -> Ideas must come from the tenoyim itself; never his objects/props.
- L2: broken pieces came out small and far. -> Prompt: prop "LARGE, close to the camera, lower-left, clearly in front of the object".
- L3: what works: "faces the camera straight on, not tilted"; "completely blank, no text, no letters, no Hebrew" at the START and END.
- L4: oval/round object -> centred text inside an inner oval about 80% of the rim.
- L5: on WhatsApp our text was too small (Moshe: "his is bigger"). -> On the 1080x1440 picture: small >= 22px, names >= 34px,
  day/hall >= 42px, headline >= 160px; object fills about 85% of the width; always make a PHONE-SIZE side-by-side (390px).
- L6: first-try success came from: prop wording (L2), size wording ("fills about 75% of the width and 70% of the height"), and
  a "no" list of HIS things in every prompt.
- L7: use lay.py: it checks that no line leaves the panel or touches the prop.
- L8: the address was thin light-grey italic 20px; his reads bigger (upright, dark, bold). -> English/address lines upright,
  David Libre Bold, main ink colour, >= 27px.
- L9 (full text check): the sample dates contradicted each other (19 Kislev 5787 is a Sunday; Thursday Dec 10, 2026 is 30 Kislev,
  week of Mikeitz). -> Sample text is now: ביום ה׳ פרשת וישב / כ״ג כסלו תשפ״ז / Thursday, December 3, 2026 (all agree).
  English never in a Hebrew font. Small text contrast >= 4.5 (D1 was 3.2, E1 3.9: too faint). Same lines in every design
  (D1 had an extra "שמחת התקשרות" line: removed). Small lines never under 22px after fitting: tighten spacing (gap_scale), not text.
- L10: D1, E1, F1 all used the same centred stack and diamond divider. -> Vary the LAYOUT too (right-aligned, frame, split).
- L11 (G0): asked for 70% height, got an almost square card; "edit the same image" then ADDED lavender, a purple napkin and jars and
  changed the angle. -> Say "a TALL portrait-shaped card, clearly taller than it is wide"; to fix, generate FRESH with corrected
  wording, don't edit.
- L12 (Moshe): the prop must belong to a TENOYIM. Scissors are upsherin, not tenoyim. Ask: "would a Yid see this and think
  tenoyim/engagement?" Tenoyim: broken plate, shtar, pen/ink for signing, l'chaim cake/schnapps, vort, chassan's watch/silver gift,
  kallah's jewelry box, Yerushalayim. NOT: scissors/hair (upsherin), tefillin/talis (bar mitzvah), baby things, chuppah/rings/veil
  (wedding), dreidel/menorah, havdalah cup, mezuzah.
- L13 (Moshe): G0 looked empty (plain wood); his are full pictures. Object fills 80-90% height; things on TWO sides (front-left
  AND back-right); a detailed room behind, softly blurred; mood light; no empty corners; every idea tells a STORY of the tenoyim
  moment with 3-5 things. Add to prompts: "a full, rich, complete scene ... no empty plain areas".
- L14 (Wedding + Bavarfen): the same rules apply to every simcha, with that simcha's own things only (L12 for each):
  Wedding: the veil, the kallah's jewelry, the ring box and ring, the glass wrapped for breaking, the chuppah, the hall.
  Bavarfen/aufruf: the candies thrown at the chassan, the bimah, a Torah pointer (yad), seforim. Not his: shtreimel, silver
  candlesticks, whisky or schnapps bottles, wine glasses, violins, saxophones, pianos, lanterns, flowers.
  Sample text: wedding = Tuesday, parshas Vayigash, 5 Teves 5787 = December 15, 2026 (reception 6:00, chuppah 7:00);
  aufruf = Shabbos parshas Mikeitz, 2 Teves 5787 = December 12, 2026. Each design.json has "category" (tenoyim/wedding/bavarfen),
  and the studio shows each in its own tab.
- L15 (Moshe, Dec 3: "you're catering to a modern crowd... he's more catering to Hasidic crowd, shtreimel, wine, whiskey").
  From all 32 of his bavarfen: the crowd is CHASSIDISH. Props he uses: shtreimel (on a stand, in its box, on a fur
  background), whisky bottles and l'chaim glasses (about 8 of 32), a wine glass, silver candlesticks for Shabbos, a schnapps
  bottle; gold baroque frames and filigree corners; black + gold, whisky amber, dark wood, cream parchment. About 10 of 32 are a
  "סדר השבת" SCHEDULE card (each part of the Shabbos with its place and time, in two columns).
  Rule: Chassidish things ARE allowed for bavarfen (shtreimel, l'chaim whisky, a silver kiddush becher, seforim, a tisch, a
  gold frame), and this replaces the "Not his" list in L14 for bavarfen. To stay OURS: never his exact pairing or placement
  (no shtreimel on a stand, no whisky bottle standing beside the card, no two glasses clinking, no candlesticks beside the
  card). Use our own combination and story: e.g. the shtreimel resting on gilded seforim at the tisch; a crystal decanter on a
  silver tray with l'chaim cups and lekach; a silver kiddush becher on the Shabbos table.
- L16 Fonts (Moshe: "It's all the same and it's all square"; "a little bit more life into the fonts"):
  his headlines are hand-lettered, Stam/sofer letters, or a flowing script word over a heavy word, in two sizes; names in
  script; families like a signature. Ours: never two blocky sans fonts together. Headline = a sofer/Stam or calligraphic font
  (Sofer Stam Ashkenaz, Shlomo Semi Stam, Vilna Sofer Bold, Romm Vilna Title, Lulav CLM, Ozrad CLM); Big lines = a sefer serif
  (Frank Ruhl Libre, Keter YG, Drugulin); Small = David Libre / Frank Ruhl Medium. For a Chassidish card, prefer Stam/sefer
  letters over modern sans (Horev, Aharoni, Tnua are modern: use them only for a modern card).
- L17 Layout (Moshe on B1: "very square on the right side"): not every line in one block flush to one edge. Mix sizes, center
  the headline, let the names breathe; at most one right-aligned design per batch.
- L18 Whole object, never cut off (Moshe on J1 v4: "the right side goes all the way to the top, it gets hacked off").
  ChatGPT makes 2:3 and we crop to 3:4, so a centred crop cuts the top of a tall object. Prompt: "the whole [object] is fully
  in the picture with empty space above it (about 12% of the height) and below it; nothing is cut off at the top".
  Our crop: never crop blindly in the middle; choose the crop so the top of the object is at least 40px below the top edge
  (only the PROP may be cut by the edge). Look at bg_<ID>.jpg before laying text.
- L19 Hand-lettered "life" (Moshe: "like the calligraphy, crooked, small, nice, the name in different sizes"; his TCS-024):
  every design gets at least one HUMAN line: the families (or the names) in a handwritten Hebrew script (Dana Yad, Gveret Levin,
  Solitreo), slightly tilted (-3 to -6 degrees), in mixed sizes (the family name bigger, "וב״ב" smaller), placed partly
  OUTSIDE the panel on the scene, in the prop's colour (gold pen -> gold ink). Its style must match the prop (pen -> handwriting).
  Not every line straight, centred and the same size.
- L20 Not always "a box in a scene" (Moshe: "everything we have is a square, inside a small drop"). Every prompt names ONE
  composition type, and two designs in a row never use the same one:
  a) TILTED: "the card lies at an angle of about 8 degrees" (his TCS-024 tilt idea, our own object).
  b) FLAT LAY: "top-down, camera directly above"; the object and props cut off by the picture edges.
  c) TEXT ON THE SCENE (no card): "the upper 60% of the picture is an open, softly lit area (sky / glowing wall / silk),
     completely empty, so text sits on the scene itself" (F1, his TCS-012).
  d) CLOSE-UP BLEED: "the paper is so close it fills 85% of the picture and runs off the right edge".
  e) LAYERED: "two or three papers overlap at different angles, the top one blank" (his wedding w-037 idea).
  f) SILHOUETTE: torn edge, arched top, scalloped, round, tag, die-cut, never a plain rectangle.
  g) SEE-THROUGH: "a frosted vellum / glass panel through which the scene shows softly".
  h) OFF-CENTRE: "the card on the right two-thirds, the prop big on the left third".
- L22 Never repeat a concept (Moshe, Dec 3: "not to reuse the same concept over and over ... if you used already shattered glass, as long
  as it's not similar to the previous one, you can use it ... keep on adding new ideas and new concepts"). Read "CONCEPT LOG.md" before
  every design; a theme already used is allowed only if clearly different (other object, other composition kind L20, other setting and
  palette). Add a line to CONCEPT LOG.md after every design.
- L23 Every lesson becomes a rule at once (Moshe, Dec 3: "Every time you learn, I want to create a rule ... eventually automate this
  every day to create 5 or 10 pieces. But I don't want to talk."). Any correction, voice note or redo -> a new numbered rule here in
  the same session, with Moshe's words. The goal is a daily run of 5-10 designs with no talking.
- L24 Fonts, technical: Lulav CLM and Ozrad CLM have NO ״ (gershayim) - never put נ״י, ב״ב, בס״ד in them. A handwritten script word
  (Dana Yad) is too thin on a phone: give it a 1-2px stroke in its own colour and at least ~120px for a headline word, ~70px for a
  signature. The studio now loads fonts from fonts/more/ correctly (before Dec 3 those showed a stand-in font on the website).
- L25 Two-font headline, how (B3 v2): the script word smaller, tilted about -8 degrees, overlapping the top of the big block word,
  in the metal/accent colour; the block word one line, as wide as the card allows. The family = signature script, tilted -4, ink colour.
- L26 Who posted what (Moshe, Dec 3: "I need to know who is posting what ... a code"). Every save starts with a WHO code: [MOSHE],
  [DESIGNER], [DESIGNER-AI], [CLAUDE-MAIN] (main chat), [CLAUDE-2] (second chat). Commit message starts with it; note files end with
  _CODE.md; every changes.md row says "By: [CODE]". The website asks "Who are you?" once and signs every voice note. See WHO.md.
- L27 Push back on ChatGPT (Moshe, Dec 3: "if ChatGPT gives it back to you wrong based on your prompt, push back and make a rule next
  time to give him the prompt clearer"). Check every picture against the prompt (blank panel? size? things where asked? nothing from
  the no-list? whole object in frame?). If wrong: reply in the SAME ChatGPT chat with the exact fix ("the panel has letters - make it
  completely blank, change nothing else"), and add the cause to "PROMPT FIXES" below as a new prompt sentence for next time.
  PROMPT FIXES (add here): (1) say "completely blank: no text, no letters, no Hebrew, no logos" at the START and the END; (2) give
  sizes as % of image height and width; (3) say "clearly overlaps only the lower-left corner" for props.
- L28 Learn from the designer (Moshe, Dec 3: "whatever the designer gives you, you learn from him ... look at how he changed colors").
  After each designer round run tools/learn_from_designer.py (lists every [DESIGNER]/[DESIGNER-AI] change: font, size, colour,
  position, text) and read his voice notes; any change he makes 2+ times becomes a rule here; a colour change -> update
  rulebooks/12 Font colours.md. His taste beats our rules when they disagree.
- L29 The automated day (goal, Moshe: "I'm not involved with this anymore ... over and over until you have this down to a science"):
  read RULES + rule books + CONCEPT LOG -> pick 5-10 NEW concepts (mix categories and card kinds) -> prompts -> ChatGPT (L27 push back)
  -> layout with the rule-book fonts and colours (rulebooks/12) -> check_text + side by side with his, full and phone size -> self-score
  vs his (headline size ratio, two-treatment headline, signature, colours from the picture, fullness) and redo anything weaker ->
  upload with [CLAUDE-MAIN] -> add to CONCEPT LOG -> write every new lesson as a rule (L23).
- L30 REJECTED by Moshe (second chat; never offer again, not even changed a little): papercut + scissors (upsherin); tallis bag
  (bar mitzvah); handkerchief on a gold-edged board (looks like a frame); jewelry box with pearls (feminine, not chassidish, not his
  style); writing box with the text on the open lid ("a jewelry box for Shabbos"; an open box lid always reads as a jewelry box);
  a plain cream card on a windowsill ("a box in a scene"). Feminine ideas are out for a chassidish crowd.
- L31 No cropping (Moshe: "I don't want cropping, I wanted to bring it down a little"): never cut into the object to make 2:3 into 3:4.
  Ask ChatGPT to place the object lower with space above; take the 3:4 window only from empty sky/wall; otherwise generate again.
- L32 Show Moshe the idea in words before generating when he is present; a rejected idea goes into L30 the same minute.
- L33 ChatGPT app check (second chat, Dec 3): the new-chat page sometimes opens on the "Work" tab (an agent that reads files)
  instead of "Chat". Before pasting a prompt, check that "Chat" is selected; if it asks "Local projects don't support Chat",
  choose "Don't work in a project". After pasting, click inside the box again before Return and check "Creating image" appears.
- L34 IDs of the second chat (with L26): every design from the second chat has an ID starting with "C2-" (C2-T tenoyim, C2-W wedding,
  C2-B bavarfen, C2-S sheva brachos, C2-U upsherin, numbered); its design.json has "made_by": "[CLAUDE-2]"; every studio upload,
  commit message and changes.md row from the second chat is signed [CLAUDE-2].
- L35 Read every rule before every prompt (Moshe, Dec 3: "look every time before you go to create a prompt. You go back to the rules,
  you look through every single rule, not skim through it"): before ANY ChatGPT prompt, re-read this whole file, the category's rule
  book, "Rule books\12 Font colours.md", CONCEPT LOG.md and the ChatGPT mistakes logs - fully. Every fix (Moshe, the designer on
  the website, a ChatGPT redo) becomes a new numbered rule the same day. (The second chat's "argue with ChatGPT" rule is the same as L27.)
- L36 Don't hold Moshe's screen while ChatGPT works (Moshe, Dec 3: "I don't want you to wait at the computer ... put in the prompt,
  make it ready, and then you come back"): paste and send the prompt(s), then release the screen (computer_release_lock) at once;
  do other work (layouts, side-by-sides, logs) while the picture is made; come back only to check, push back (L27) or save.
- L37 Never stretch a real object (Moshe on C2-B1: "the Torah ... it's too wide. It doesn't look real"): I asked ChatGPT to make
  the Torah mantel WIDER for more text room, and it changed the real shape. Never ask to change an object's real proportions.
  For more text room ask for the CAMERA CLOSER ("a close-up: the mantel at its real proportions fills 80% of the picture height")
  or pick an object whose real shape is wide enough. Prompt fix: always add "at its real, natural proportions".
- L38 Fonts must be elegant and few (Moshe on C2-T1: "the font is not right ... it's bad"): what was wrong: (1) six different fonts
  on one card; (2) a casual marker handwriting (Gveret Levin) for "שמחת" and the families - it looks cheap and childish, not like his
  elegant calligraphy; (3) a Stam font with crowns (tagin) and a gap inside "תנאים" that looks broken, and Stam letters don't match
  a party scene (Stam belongs to the shtar/writing); (4) the headline only ~45% of the width (his: 55-75%). Rule: at most 3 font
  families per card (headline, body, one script); the script must be a refined calligraphy, never a marker hand; the headline font
  must match the scene's mood; look at every headline word at full size for broken spacing or odd marks before showing.
- L39 Straight, not crooked, for now (Moshe on C2-S1 and C2-U1: "I don't like the word Sheva the way it is and the name in the bottom
  is crooked"; "Menachem Mendel, you could make it aligned together"): until Moshe says otherwise, NO tilted lines - every line
  straight and centred; the first word of a two-word headline in the same family of letters, smaller, straight (not a marker script).
  This overrides the tilt parts of L19 and L25 for the second chat. Gold/honey text on cream must be dark enough: contrast >= 4.5
  (C2-S1 gold #9a7228 = 3.3, too light -> #76561a; C2-U1 honey #b06d12 = 3.2 -> #8a4f06).
- L40 Moshe's verdicts on the first five (Dec 3): C2-S1 (sheva brachos seudah) and C2-U1 (upsherin first yarmulka) = good, post them
  and wait for the designer. C2-T1 (plate breaks), C2-W1 (wedding hall) and C2-B1 (Torah mantel) = redo.
- Score: W1, W2, W3, B1 all came out right on the FIRST ChatGPT try (with the L6 + L11 + L13 wording). The rules are ready.
- Score (tenoyim): first-try-right in a row = 2 of 3 (E1, F1). G0 needed a redo. When 3 in a row come out right first try, the 5-a-day run starts.

## Checklist before calling any design done
1. Scene: panel blank, straight on, prop LARGE in front, nothing like his (compare with his picture).
2. Text: all lines of the sample SPEC, dates agree, sizes per L5/L8, small contrast >= 4.5, nothing outside the panel or on the prop.
3. Layout varies from the previous designs; font pairing differs.
4. Side-by-sides: full (700px each) and phone (390px each), his on the left, ours on the right.
5. Saved in "All 9 designs" (numbered), added to the studio (design.json with competitor_image, background, changes.md),
   index.json updated by ADDING (download the current one first), page checked.
6. Recipe and RULES.md: re-download/re-copy first, then ADD the design notes and any new lesson.

## How to look at the competitor's website (exactly how the main chat did it)
- His site: https://ihopetoseeyou.com . All his tenoyim: https://ihopetoseeyou.com/category/tenoyim (scroll down: about 19 cards
  load as you scroll). One card: https://ihopetoseeyou.com/card/tcs-XXX (e.g. tcs-004, tcs-024, tcs-002, tcs-006, tcs-020).
- Use the BUILT-IN browser (mcp__remote-devices__Claude_Browser__ tools). The shell cannot download from his site (the proxy
  blocks it), and a plain web fetch only returns a generic social image, not the card.
- To SEE a card fast: open its preview picture directly. The addresses are in Tools\his_thumbnails.json; add
  "?width=480&quality=72&resize=contain". Example:
  https://assets.ihopetoseeyou.com/storage/v1/render/image/public/card-assets/previews/tcs-023-thumb-wm-1791827793813.jpg?width=480&quality=72&resize=contain
  Take a screenshot; the picture is then visible to you.
- To SAVE his card as a picture (for the side-by-sides): open the card page, set the window to 900x1400
  (Claude_Browser__resize_window), scroll to the top, find the card image box with javascript
  ([...document.images].find(i=>/cards\/tcs-XXX/.test(i.src)).getBoundingClientRect()), then use the computer tool's "zoom" on
  that box (screenshot coordinates are scaled: frame 800 wide for a 900 viewport, so multiply by 0.889). The zoom result says
  "Image source: /tmp/.../....png": copy that file into your folder as his_tcs-XXX.png. Reset the window to "desktop" after.
- To list ALL his tenoyim and their picture addresses: on the category page, scroll to the bottom in steps, then run
  [...document.images].map(i=>i.currentSrc).filter(s=>/previews\/tcs-/.test(s)).
- For each of his designs, write ONE line about his concept (object? prop in front? text on the scene or on an object?
  headline style? colours?) BEFORE inventing ours, then list what we must avoid from that card.
- His cards are watermarked: never copy them into the public GitHub repository. In design.json only put the ADDRESS of his
  preview picture ("competitor_image"); the studio page loads it from his site.
- L41 "Read the voice notes" = the whole job, no prompt needed (Moshe, Dec 3 8:16pm: "In the future, I'm not going to send you a
  prompt every time, but I'm going to tell you, read the voice notes. You are automatically going to read this prompt").
  When Moshe says only "read the voice notes", do ALL of this:
  1. Open github.com/moses699/tenoyim-studio (public, no login): list every file in designs/*/notes/ (API tree:
     api.github.com/repos/moses699/tenoyim-studio/git/trees/main?recursive=1) and read "NOTES DONE.md".
  2. Act ONLY on notes for designs whose IDs start with C2- (the main chat does all others, repo rule L35), and only notes newer
     than the "Notes read up to" line.
  3. For each new C2 note: (a) say who left it (the code at the end of the file name, e.g. _MOSHE, _DESIGNER); (b) say what it
     says; (c) turn it into a numbered rule here with the speaker's own words; (d) fix the design (re-render, re-upload) or mark it
     needs-work; (e) add a row to NOTES DONE.md and move the "Notes read up to" line forward.
  4. Sign every upload and commit [CLAUDE-2]. If there are no new C2 notes, say so and change nothing.
  5. If a C2 design isn't on the live site yet, say so: nobody can leave a note on it until the site rebuild finishes (each new
     commit cancels the rebuild that is running).
- L42 How the C2-T1, W1, B1 redo was done (Dec 3, v2, pictures kept, only the lettering redone): (1) our font set has NO refined Hebrew
  calligraphy script (Gveret Levin = marker, banned by L38; Solitreo = hard-to-read Sephardic cursive; Dana Yad too thin), so until we
  find a real calligraphy font, the "two treatments" come from ONE stately family in two sizes and two colours (small word in accent,
  big word in ink), like the approved C2-S1. Headline families used so far, rotate them: Vilna Sofer Bold (S1), Shlomo Bold (T1),
  Romm Vilna Title (W1), Frank Sofer Bold (B1), Yiddishkeit (U1). (2) The families/host line = the headline family or Keter YG Bold, in
  the accent colour, straight. (3) The gold that passed on S1 (#76561a) FAILED on lighter panels (W1 glass 3.2, B1 satin 3.7):
  measure every time; #5c4111 passes on light cream. (4) Text-on-scene over bokeh (T1): add a soft dark radial glow behind the
  stack and keep every line above the flying pieces. (5) On a framed panel keep 30px+ inside the border, and the headline at most
  about 80% of the panel width.
- L43 No "שמחת" above the bavarfen word (Moshe on C2-B1, by voice: "I don't like the word simchas over there. Everything else looks
  beautiful on that one"): on a bavarfen card the headline is "באווארפן" alone, big, in the headline family. Ask before adding a
  "שמחת" small word on any other simcha too.
- L44 Posting (Dec 3, Moshe: "put them up on the studio, and let's see what the designer says"): C2-S1, C2-U1, C2-T1 v2, C2-W1 v2,
  C2-B1 v2 are all on the studio, signed [CLAUDE-2], each with changes.md quoting Moshe's words. Studio export for straight cards:
  work/export_straight.py (no rotation; a soft glow behind the text is baked into background.jpg). The main chat adds to
  designs/index.json at the same time: ALWAYS fetch the newest index.json right before uploading, add only our lines, and check
  the newest index commit is still the one you merged with just before clicking "Commit changes".

- L45 (Dec 3 10pm, batch 2) ChatGPT box: clear it, check it holds exactly ONE prompt, send, wait for /c/<id>. Stop any "Creating 2+ images".
  Numbers in a prompt must add up. A poster prompt says there is NO card. A schedule card is at least 62% wide, 70% tall. A frame
  picture is padded to 3:4 (mirrored strip), never cropped. Reuse the prompts.json pattern (13/13 first try).
- L46 (Dec 3 11pm, batch 4) STUDY FIRST: 647 more of his cards studied card by card (Bar Mitzvah, Boy, Girl, Siyum, Hachnosas Sefer Torah,
  Seudas Hoiduah, Chusen Bereishis, Birthday, Melava Malka, Chanukas Habayis). Rule book on Moshe's computer:
  "Tools\Rule books\C2 RB simchas - 10 more categories.md" (with what he does NOT have yet).
- L47 The new-chat box keeps a copy of the LAST SENT prompt as a draft - the "leftover text" of L61/L66 is often our own sent prompt.
  If the box holds one of OUR prompts exactly, clear it; anything else: do not touch it (the other chat's), wait or use a new tab.
- L48 Own tabs, 3 chats side by side (send, next tab, come back to grab). "Which image do you like more?" = ChatGPT's own test, take the
  one that fits, do not answer it.
- L49 English words or numbers inside a Hebrew line come out in the wrong order: wrap each English/number run in U+2066 ... U+2069.
- L50 Grabbing a picture through the browser: keep the data under ~780,000 characters (else it is cut and the picture is half grey).
- L51 His categories: Its-a-Boy = shalom zachor, vach nacht, bris, pidyon haben, sholosh l'milah + combined cards; Its-a-Girl = almost all
  "קידושא רבא"; Birthday = ENGLISH; bar mitzvah tefillin bag is his mark (~30 cards) - avoid.
- L52 FILL THE CARD TO THE BOTTOM. Moshe's voice note on C2-W2 (23:41): "I think the fonts has to be spread out more to the bottom a
  little bit more spacing ... look at the competition look at the rules". The text uses the whole free area of the card top to bottom;
  the last line ends close to the card's inner bottom edge (or just above the object at the bottom); spare room goes BETWEEN the groups
  (blessing / headline / names / date + time / hall + address / families), never a big empty band at the bottom. "המזמינים בשמחה"
  small over the families. Compare with his card from the same category before saving. lay4.py "TO" stretches every block by itself.
- L53 EVERY FIX BECOMES A RULE, THE SAME TURN. Moshe (23:44): "Make sure any mistakes that you correct and fix goes into the rules. It
  shouldn't happen again." Any fix - voice note, Moshe in the chat, or a mistake we find ourselves - is written here and in READ FIRST
  with the person's own words BEFORE the fix is reported done; if a script can check it, add the check.
- L54 Our own batch-4 fixes: body text under ~26px looks empty on a phone - grow the text before adding space; every text colour needs
  contrast 4.5 against the picture (cc4.py; darken the accent); nothing closer than 25px to the picture edge (break a long script name
  into 2 lines); 2 font families + 1 signature script at most.
- L55 (Dec 4, 1:40am) OWN RULES COPY. Moshe: "You make your own copy of the rules constantly and just go check over there what he says.
  You don't have to listen to him." The second chat's master rules = this file + "Tools\C2 OWN RULES - second chat.md" on Moshe's
  computer (only the second chat writes it). Update both right after every fix. RULES.md / "00 READ FIRST" belong to the main chat:
  read them before each batch, take what is good, write here what was taken and what was not.
- L56 Main chat check (Dec 4, 1:45am), RULES.md L67-L70: L67 (max 3 font families, no tilt) TAKEN; L68 = our L52/L54; L69 (category in
  index.json for every design) TAKEN; L70 (send in an older chat when the box is busy) NOT TAKEN - an old chat carries its old picture
  and may repeat it, wasting credits; we wait or use a fresh tab (L47).
- L57 (Dec 4) FONT + LAYOUT VARIETY. Moshe: "You gave me all the same fonts. He has different fonts, different layouts. You have to
  review it and redo some of them." and "Yes, the mixed fonts based on he mixes it up." Before redoing a category: open HIS cards for
  that category (seed tab, sheetT sheets), write down which fonts and layouts he uses, then give each of OUR designs in that category a
  DIFFERENT font set and a DIFFERENT layout taken from his. Only redo our own C2 designs ("Only review the ones that you did").
  Show Moshe ONE redone design first and wait for his OK ("Show me one design before you do all of them"), then do the rest and post.
  One category at a time, in this order: Wedding (done), Tenoyim, Bavarfen, Sheva Brachos, then the rest.
- L58 (Dec 4) HIS WEDDING FONTS AND LAYOUTS (from his wc- cards) + studio font mapping:
  a) His most common layout (~14 cards): tiny Yiddish lines -> brush "שמחת / חתונה" big -> tiny "וואס וועט פארקומען בשעטו״מ" ->
     bold weekday -> tiny date -> bold hall -> English address -> tiny "החתן" -> groom name in the accent colour. No kallah, no parents.
  b) Classic full text, names in the accent colour, parents at the bottom.
  c) Right-aligned text with a thin gold vertical line and a one-letter monogram.
  d) "פערזענליכע איינלאדענונג" written outside the card, personal text inside.
  Studio fonts that match: brush = Lulav CLM / Ozrad; bold block = Hadassah Bold / Keter YG Bold; handwriting = Gveret Levin / Dana Yad;
  tiny text = David Libre / Heebo Light; modern names = Karantina Bold.
  Done: C2-W2 = (a) Lulav + Hadassah + David Libre; C2-W1 = (c) Heebo Light + Karantina, gold line + monogram;
  C2-W3 = (d) Keter YG + David Libre + Gveret Levin. All three posted Dec 4.
- L59 (Dec 4, 10:22am) NO NEED TO SHOW FIRST ANY MORE. Moshe: "Yes, you don't have to ask me. You finish, you post them. If I have
  comments, I'll tell you there." This replaces "show one first" in L57: redo the whole category, post it, then send Moshe the
  side-by-side sheet. Ask only before something that cannot be undone.
- L60 (Dec 4) HIS TENOYIM LAYOUTS (his tbs-/tcs- cards): (a) classic: blessing lines, names, then "שמחת / תנאים" on 2 lines, date + hall,
  parents HANDWRITTEN at the bottom (his most common one); (b) "שמחת תנאים" on ONE line in a heavy font, names below it (tbs-047,
  tbs-049); (c) mixed: handwritten "שמחת" laid over a huge thin "תנאים", day | hall in two columns (tbs-022); (d) small "לשמחת תנאים"
  with the chosson and kallah first names BIG in handwriting (tbs-037); (e) personal tag "איך וויל דיר פערזענליך איינלאדענען" + bold
  "תנאים" (tca-002); (f) English vort cards with script names. His parents' names are almost always handwriting, not bold.
  Done + posted Dec 4: C2-T1 = (c) Nachlaot + Heebo Light + David Libre; C2-T2 = (b) Suez One + Miriam Libre + Dana Yad;
  C2-T3 = (d) Gladia CLM + Gveret Levin + Bellefair.
  Known gap: design.json has no letter-spacing / word-spacing, so a script name that needed tighter word spacing in our preview
  (C2-T1 parents, Nachlaot) can show wider gaps in the studio. Prefer script fonts that look right with normal spacing.
- L61 (Dec 4, 10:23am) MAIN CHAT WEDDING NOTE CHECKED (Moshe: "If you disagree, let me know. The idea is to make sure we have accuracy."):
  1 two-font headline: PARTLY - "שמחת" is almost always smaller than "חתונה", but a real 2-font mix (thin hand "שמחת" + heavy
    "חתונה") is only w-037; wc-007 is one font in 2 sizes; wc-027/025/026 are one brush font. TAKEN as an option, not the rule.
  2 groom name in bold block letters in wc-027/025/026, w-035/034: NOT TAKEN - in those 5 the groom name is the SAME BRUSH lettering
    as the headline. Bold block groom name is only wc-002 / w-002. Handwritten groom in 5 cards: correct.
  3 classic cards with no big headline (wc-030, wc-019, uyo-001): TAKEN.  4 wc-002 / w-002 all heavy bold in one colour + thin gold
    frame lines: TAKEN.  5 text centred in the free side next to the object (w-034, wc-003): TAKEN.
  6 faint letter-spaced "קול ששון וקול שמחה": TAKEN - wc-007 top and bottom; wc-021 bottom only.
  Font name "Gveret Levin" (not "Gveret Levin Regular"): correct. CHECK BEFORE EVERY UPLOAD: every font name in design.json must be
  a key in the studio fonts/catalog.json (checked Dec 4: all 20 names we use are there).
- L62 (Dec 4, 10:33am) DON'T STOP BETWEEN CATEGORIES. Moshe: "You [don't] have to ask me, just do it." I ended the tenoyim report with
  "Bavarfen is next" and waited - wrong. After a category is posted, go straight on to the next one in the same turn; report at the end.
- L63 (Dec 4) BEFORE REDOING A DESIGN, READ ITS changes.md AND THE RULES THAT NAME IT. On C2-B1 the redo put "שמחת" back above
  "באווארפן", which Moshe had removed on Dec 3 (L43: "I don't like the word simchas over there"). Caught before posting and fixed.
  A redo must keep every earlier fix Moshe asked for. Check: grep the design's changes.md rows by Moshe before the new layout is built.
- L64 (Dec 4) HIS BAVARFEN / AUFRUF LAYOUTS (32 cards: bfm-, bfc-, ss-): (a) "שמחת / באווארפן" or "שבת / אויפרוף" on 2 lines, chassan
  under, shul + time, father at the bottom (bfm-016/017/014) - for us WITHOUT "שמחת" (L43); (b) tall condensed "שבת / אויפרוף"
  (bfm-001/005/006/009/011); (c) poster: huge heavy yellow "באווארפן", big "שב״ק", chassan name huge (bfc-006/007); (d) handwritten
  "שמחת אויפרוף" (bfc-011); (e) schedules ss-003..008: "שבת באווארפן", gold "שב״ק פרשת ...", candle-lighting time, 2 columns
  (small label / bold place / address / time), motzei Shabbos time, family at the bottom - handwritten in ss-003/004/006;
  (f) ss-002: one column of "בשעה 3:00 - ביתי" rows; (g) English Aufruf with script names.
  Done + posted Dec 4: C2-B1 = (a) Hadassah + Heebo Light, "באווארפן" alone; C2-B2 = (e) Keter YG + Heebo Light + Gveret Levin;
  C2-B3 = (c) Gan CLM Bold + Heebo Light; C2-B4 = (e) Lulav CLM + Drugulin CLM + Miriam Libre; C2-B5 = (b)+(e) Karantina +
  David Libre + Dana Yad; C2-B6 = (f) Ellinia CLM + Bellefair.
- L65 (Dec 4, 10:42am voice note on C2-T1) REREAD THE FONT RULES BEFORE EVERY REDO - NO CASUAL HANDWRITING. Moshe: "this is very very
  bad ... the word on tenoyim says simchas it doesn't make sense this whole fonts doesn't make sense check it against your the
  competitor". What went wrong: the Dec 4 font-variety redo (L57) broke L38/L39/L42 - a casual handwritten "שמחת" (Nachlaot) laid
  OVER a thin "תנאים", and marker / thin hands (Gveret Levin, Dana Yad) for names and families on W3, T2, T3, B2, B5, S2, S4.
  "Mix the fonts like he does" never overrides L38/L39: variety comes from DIFFERENT STATELY FAMILIES per design, not from handwriting.
  Allowed script for names/families = Lulav CLM brush calligraphy (approved on W2) or the headline family. Banned: Gveret Levin,
  Dana Yad, Nachlaot, any marker hand. Two-word headline = same family, first word smaller, straight, ABOVE (never laid over).
  Check before upload: no line uses Gveret Levin / Dana Yad Normal / Nachlaot (script in redo/). Still to fix when their category
  comes: C2-BD1, BD2, BM1, BM2, U1 (Gveret Levin).
- L66 (Dec 4, 11:05am) THREE AT A TIME. Moshe: "do 3 at a time so ur more carefull". Never more than 3 designs in one round:
  (1) reread the font rules (L38, L39, L42, L43, L65) and each design's changes.md; (2) study his cards for that category;
  (3) build the 3; (4) check each one: no banned font, no tilt, nothing over an edge, contrast 4.5+, fills the card, keeps every
  earlier fix by Moshe; (5) post the 3 and send Moshe one sheet with them next to his cards; then the next 3.
  This replaces the "whole category in one go" part of L59/L62.
- L67 (Dec 4, 11:23am) DIFFERENT TYPES OF LETTERING, CHECKED AGAINST HIS CARDS EVERY TIME. Moshe: "I'm still looking at the Tenorium. The
  fonts are all the same fonts. I needed to go through each one and check again every single time the competitions with fonts,
  different types of fonts, and we need to adjust it." Found: on the studio ALL 14 tenoyim cards (ours and the main chat's) show the
  same thing - a bold serif "שמחת / תנאים" on two lines. A different font NAME is not enough; the TYPE must differ. Types he uses:
  thin tall modern (tbs-022), brush (tcs-024, tcs-0188), classic sefer (tks-013), heavy block (tbs-047, tbs-051), light modern
  (tcs-003). Before each design: put his cards for the category next to it, pick a card with a TYPE none of our designs in that
  category has, and match it. Within the font rules (L38/L39/L65: no casual handwriting, "שמחת" same family, smaller, ABOVE).
  Done Dec 4: C2-T1 = thin tall Heebo Light (tbs-022); C2-T2 = brush Lulav CLM (tcs-024); C2-T3 = classic sefer Drugulin CLM (tks-013/tbs-037).
- L68 (Dec 4, 11:45am) BANNED HANDWRITING GONE FROM ALL OUR DESIGNS. The main chat checked us ([CLAUDE-MAIN] 11:40: "It's still on YOUR
  C2-BD1, C2-BD2 and C2-U1. Please take it off those too.") - correct. Fixed: C2-BD1 = tall condensed capitals (Karantina Bold, like
  his b-014); C2-BD2 = classic serif (Cardo Bold, like his b-022); C2-U1 = child's name Suez One, and Frank Ruhl -> Suez One (5 font
  families -> 3, L38; layout Moshe approved on Dec 3 kept). Check run Dec 4: no C2 design uses Gveret Levin, Dana Yad or Nachlaot.
  Also L67 check on Wedding: W1 thin modern, W2 brush, W3 heavy one-colour block (Gan CLM Bold, like wc-002).
- L69 (Dec 4, noon) L67 TYPE CHECK, BAVARFEN + SHEVA BRACHOS. Bavarfen passes as it is (B1 medium modern Hadassah, B2 ornate Keter,
  B3 heavy rounded Gan, B4 sefer Drugulin, B5 tall condensed Karantina, B6 light calligraphic Ellinia). Sheva Brachos fixed:
  C2-S4 heavy Suez One (same type as S3) -> light thin Heebo Light; C2-S5 brush Lulav (same type as S2) -> ornate Keter YG;
  C2-S1 Frank Ruhl -> Keter YG (4 families -> 3). Now S1 sefer Vilna Sofer, S2 brush Lulav, S3 heavy block Hadassah, S4 thin
  Heebo, S5 ornate Keter, S6 tall condensed Karantina.
- L70 (Dec 4, 12:33pm) END EVERY ROUND WITH A "GO ON" BUTTON. Moshe: "next time when ur done give me option to click go on". After each
  round of 3 is posted and the sheet is sent, ask with a clickable choice (first option "Go on - next 3", plus a way to stop or
  change course), not only in plain text.
- L71 (Dec 4) Round done: C2-SI1 = stately calligraphic Keter YG (his s-002/s-019), headline moved BELOW the gold laurel in the
  picture; C2-SI2 = brush Lulav (his s-008/s-010); C2-H1 = thin Heebo Light + his 3-column schedule (hst-006/hst-004).
  Pidyon / Kiddush round: C2-BO2 heavy one-line Hadassah (ph-029), C2-G1 thin one-line Heebo Light (k-164), C2-G2 brush Lulav (k-167).
- L72 (Dec 4, 1pm) Round done: C2-H2 = classic sefer Drugulin CLM (his hst-007), different type from H1 (thin); C2-SH1 = light
  calligraphic Ellinia CLM with small "למעמד" (his sh-006/sh-004); C2-SH2 = tall condensed Karantina with small "למעמד" (his
  sh-008/sh-002). Bidi check: English address and time go on their OWN line, never mixed with "·" into a Hebrew line.
- L73 (Dec 4, 1:20pm) Round done: C2-CB1 = heavy block Gan CLM, "קידושא רבא" big like his cb-015; C2-CB2 = tall condensed
  Karantina "חתן בראשית / קידוש" like his cb-001; C2-MM1 = ornate serif Keter YG (his only Melava Malka card is English).
- L74 (Dec 4, 1:45pm) Round done: C2-MM2 = tall condensed Karantina like his mm-001 (MM1 is ornate Keter); C2-CH1 = heavy
  block Hadassah "חנכת / הבית" like his chb-001; C2-CH2 = classic sefer Drugulin CLM. When he has only ONE card in a category,
  follow its type for one design and give the other a clearly different type. No "לשמחת" line right above a headline -
  write "להשתתף בשמחתנו" and then the headline (same reason as L43).
- L75 (Dec 4, 2:20pm) Round done: C2-M1 = thin light Heebo all through like his mt-018 ("מזל" smaller above a big thin "טוב!");
  C2-M2 = heavy serif Frank Ruhl Libre Black like his mt-019 (shul card). FINAL CHECK of all 41 C2 designs: no banned font,
  at most 3 families, and in every category the headline type is different on each design. Open question for Moshe (L43):
  C2-T1, W2, W3, BM1 and BO1 still have a small "שמחת" word above the headline (his cards do the same) - wait for his answer.
- L76 (Dec 4, 2:35pm) Moshe answered the L75 question: KEEP the small "שמחת" word above the headline on C2-T1, W2, W3, BM1 and
  BO1 (it matches his cards). L43 stays for bavarfen only: there the headline "באווארפן" stands alone.
- L77 (Dec 4, 3:30pm) "BLAH FONTS" (Moshe 15:06: "skim through every one of them that you created, which you copied, and see which
  one it's similar to. Because you're using very blah fonts."). Before any design: put it NEXT TO THE CARD IT WAS COPIED FROM
  (its competitor_image) and match HIS kind of lettering. His headlines are rich: bold chassidish serif, brush calligraphy, STaM,
  decorative. His small text is BOLD and full. So: no thin Heebo Light / Miriam / Bellefair for a headline or small text unless
  his card is thin. Use the richer studio fonts: Shlomo Bold, Shlomo Semi Stam, Stam Ashkenaz CLM, Makabi YG, Romm Vilna Title,
  Vilna Sofer Bold, Keter YG Bold/Medium, Frank Ruhl Libre Bold; Karantina Light only where his card is thin and condensed.
  Shlomo Semi Stam draws ח like a Sefer Torah (two zayins) - not for a big headline. Fonts without English letters: put English
  lines in Frank Ruhl Libre Bold (still max 3 families). Round 1 done: C2-T1 Shlomo Bold (his tcs-024), C2-T2 Lulav + Keter
  small (his tcs-023), C2-T3 Makabi YG (his tks-001).
  PLAN for the rest (his card -> new headline font; every design also gets full small text):
  B1 Hadassah -> Shlomo Bold (ss-004) | B4 Drugulin -> Romm Vilna Title (ss-004) | B6 Ellinia -> Vilna Sofer Bold (ss-002)
  BO1 Frank Ruhl Black -> Shlomo Bold (br-011) | BO2 Hadassah -> Karantina Light (ph-017) | BD1 -> Cormorant Italic name (b-013)
  CB1 Gan -> Lulav (card-001) | CB2 Karantina -> Makabi YG (cb-019) | CH1 Hadassah -> Lulav (chb-001) | CH2 Drugulin -> Shlomo Bold
  G1 Heebo Light -> Shlomo Bold (k-158) | H1 Heebo Light -> Stam Ashkenaz CLM (hst-003) | H2 Drugulin -> Vilna Sofer (hst-002)
  M1 Heebo Light -> Karantina Light (mt-018) | M2 Frank Ruhl Black -> Shlomo Bold (mt-019) | S2 Lulav -> Frank Ruhl Black (sb-022)
  S4 Heebo Light -> Shlomo Bold (sb-014) | S5 Keter -> Lulav (sss-002) | SH1 Ellinia -> Makabi YG (sh-003) | SI1 Keter -> Makabi
  YG (s-009) | U1 Yiddishkeit -> Karantina Light (up-121) | W3 Gan -> Romm Vilna Title (wc-014).
  KEEP the headline (already like his), fix only thin small text: B2, B3, B5, BD2, BM1, BM2, G2, MM1, MM2, S1, S3, S6, SH2, SI2, W1, W2.
- L78 (Dec 4, 3:50pm) L77 round 2 done: C2-M1 = tall thin condensed Karantina Light + Karantina Bold small (his mt-018); C2-M2 =
  Shlomo Bold + Frank Ruhl Libre Bold small (his mt-019); C2-BO2 = huge Karantina Light "פדיון הבן" (his ph-017, the card it was
  copied from) + Karantina Bold day/hall/parents + Frank Ruhl Bold small. Karantina Light has no "!" - an exclamation mark in it
  falls back to a heavy wrong glyph, so leave it out ("מזל / טוב").
- L79 (Dec 4, 4:05pm) L77 round 3 done: C2-G1 = Shlomo Bold "קידושא רבא" + Frank Ruhl Bold small (his k-158); C2-BO1 = Shlomo
  Bold "ברית" smaller above "מילה" (L39) + Frank Ruhl Bold small (his br-011); C2-G2 = Lulav brush kept + Keter YG Medium small.
  A font swap changes the line box, so RUN THE CONTRAST CHECK AGAIN after every font change: C2-G2's light plum accent line fell
  to 4.2 and was darkened to #5c1d39.
- L80 (Dec 4, 4:20pm) L77 round 4 done: C2-H1 = Sefer Torah letters Stam Ashkenaz CLM (crowns) + Frank Ruhl Bold small (his
  hst-003); C2-H2 = Vilna Sofer Bold + Frank Ruhl Bold small (his hst-002); C2-S4 = Shlomo Bold "שבע" smaller above "ברכות" (L39)
  + Frank Ruhl Bold small (his sb-014). STaM letters with crowns are right for a Sefer Torah card; keep them for that kind of
  simcha, not for a plain headline.
- L81 (Dec 4, 4:55pm) L77 round 5 done: C2-CH1 = brush Lulav CLM "חנכת / הבית" + Frank Ruhl Bold small (his chb-001); C2-CH2 =
  Shlomo Bold (a different type from CH1) + Frank Ruhl Bold small; C2-U1 = huge tall thin Karantina Light "אפשערן" (his up-121)
  + Karantina Bold name/day/home/time/parents + Frank Ruhl Bold small. C2-U1 and C2-S1 are TILTED cards with no script: change
  their fonts in design.json itself (keep x, y and colours) and check them with a render that tilts each line by
  card_rotation_deg (redo/u1f.py).
- L82 (Dec 5) MISSED VOICE NOTE: Moshe left a note on C2-T1 (Dec 4, 1:47pm) "delete this one this is not going to work please",
  and I redid its fonts later instead (L77 round 1). Moshe (Dec 5): "First check the notes of studio". So BEFORE EVERY ROUND,
  list designs/*/notes/ in the repo (git tree API) and read every C2 note newer than the NOTES DONE.md C2 line; a note comes
  before the round. "Delete" = take the design off designs/index.json (the studio list) and keep its folder, so it can come
  back; then update NOTES DONE.md. C2-T1 is off the list now; do not redo or post it again unless Moshe asks.
- L83 (Dec 6) MAIN CHAT'S NEW RULES APPLY TO ME TOO (Moshe asked both chats to check every tenoyim against them):
  RULES.md L74 Vilna Sofer Bold is RETIRED as a headline font; L76 run tools/check_text.py on every design.json before posting
  (sizes: small 22+, names 34+, day/hall 42+, English 27+ in David/Frank Ruhl, headline 158+ (one line with 2 words 110+),
  contrast 4.5+, catalog fonts, max 3 families, no tilt, the sample dates); rulebook Tenoyim sections 3-5: the card is BIG in the
  middle (60-75% of the width), one prop in front overlapping its edge, "שמחת / תנאים" is the HUGE hero and the couple's names are
  small bold lines (not the other way round); L78/L80 the object belongs to tenoyim, never his arrangement; L81 EVERY design is
  posted with "options" in design.json (option 1 = my pick + 4-5 other headline fonts of his lettering types + 1-2 colours,
  each option passing check_text on its own). No A/B/C option buttons: ask Moshe in plain words (main L79, his wish).
  C2-T2 was remade by the main chat on Dec 6 (new picture, Lulav "שמחת / תנאים", 7 options): pull it before touching it.
```

==========================================================================================================================
## A3. Rule book 00 THE DESIGNER - master brain (P / C / T / S / W / O / X rules)
==========================================================================================================================

### File: rulebooks/00 THE DESIGNER - master brain.md

```markdown
# THE DESIGNER - master brain (v1, Dec 6 2026, [CLAUDE-MAIN])
How HIS designer thinks, written so OUR designer can think the same way and make ORIGINAL work.
Sources: every card in his tenoyim (83), wedding (36) and bavarfen (32) categories looked at again one by one on Dec 6 and measured
(colour, light/dark, saturation, palette), plus the earlier skim of all 23 categories (884 cards), the category studies (04b, 05b,
06b, 07b) and every rule Moshe gave (RULES.md L1-L83, RULES C2). Read this FIRST, then the category book, then RULES.md.

Rule IDs: P = picture, C = colour, T = type/lettering, S = size and spacing, W = wording, O = originality, X = never.
The scorecard (RUBRIC.md) checks these IDs. "HIDDEN" = something he does every time that nobody wrote down before.

---------------------------------------------------------------------------------------------------------------------------
## 1. Who he designs for (everything follows from this)
- Frum families in Brooklyn, Monsey, upstate. The PARENTS send it (in the tenoyim and bavarfen the parents invite; in the
  wedding the chassan "invites you personally"). Mostly chassidish, some yeshivish, some modern English.
- It is sent by WhatsApp and read on a phone (about 390px wide). So: big headline, a few big lines, everything else small.
- Tone: dignified, festive, warm, never cute, never feminine for a chassidish crowd, never modern-trendy. No people, no faces,
  no hands. Kids' simchas (upsherin, birthday) are the only place for playful.
- The reader's eye does three things in 2 seconds: WHICH simcha (picture + colour), WHOSE (names), WHEN/WHERE (day + place).
  The card is built for exactly that order.

## 2. His process - the 7 decisions, always in this order
1. The simcha -> its CODE (colours + its own kind of object; table in section 9).
2. The card KIND: SCENE (a card in a photographed setting), FRAME (ornate frame on a texture, no props) or POSTER (one big
   object, text straight on the picture, no card). Measured: about 50% scene, 35% frame, 15% poster.
3. The hero object and its place (P rules).
4. The colours, taken FROM the picture (C rules).
5. The lettering TYPE for the headline (T rules), then the plain body face.
6. The text stack for this simcha and the sizes (S + W rules).
7. Finishing: a signature-script name at the bottom, a small divider, a check on the phone.

---------------------------------------------------------------------------------------------------------------------------
## 3. Picture (P)
P1 The card is BIG: 60-80% of the picture width, 70-88% of its height, centred or a little off-centre. The text area is the
   biggest thing in the picture, never a small card in a big room.
P2 HIDDEN - BALANCE. His decoration is almost never in one corner only. It is either
   (a) SYMMETRIC: a pair left and right (two columns, two vases, two candlesticks, two violins), or
   (b) DIAGONAL: one thing top-left and its echo bottom-right (flowers, leaves, branches), or
   (c) POSTER: one big object on one side and the text column on the other side.
   One lonely object in one corner only = the weakest of his set-ups. (Our designs so far use one corner: change to P2.)
P3 HIDDEN - the hero object is BIG and real: 30-60% of the picture height (a vodka bottle the full height, a calla stem half
   the height, a violin across the bottom). It sits BESIDE or IN FRONT OF the card and overlaps the card edge only a little
   (5-15% of the card width), never the text.
P4 Back: calm, blurred, in the same colour family as the card; no busy detail behind text. Measured: background saturation is
   LOW (median 0.07 wedding, 0.12 tenoyim, 0.15 bavarfen on a 0-1 scale) - muted, never loud.
P5 Light: soft side light, a soft shadow under the card. Measured: 89% of tenoyim, 92% of wedding, 75% of bavarfen cards are
   LIGHT overall; dark posters are the exception (bavarfen uses them most).
P6 The card shape is part of the design: deckled or torn paper, stone slab, hanging tag, arch top, die-cut cartouche, oval,
   rounded rectangle, framed panel, envelope with the card coming out. Rarely a plain rectangle.
P7 FRAME kind: a rich 3D frame (carved gold baroque, carved wood, columns with an entablature, art-deco gold lines, line-drawn
   arch) fills 80-95% of the picture; the frame IS the decoration; a calm texture behind (marble, velvet, fur, linen).
P8 POSTER kind: the object takes 40-55% of the width on one side, full height; the text is a CENTRED column in the free side,
   on a plain dark or plain light area.
P9 Nothing important is cut by the picture edge: not the card, not the object's top. A branch or a flower may run off the edge.
P10 The object keeps its real proportions (L41). A real, photographed look - never cartoon (kids' cards excepted).

---------------------------------------------------------------------------------------------------------------------------
## 4. Colour (C) - how to pick colours, step by step
C1 HIDDEN - MONOCHROME TEXT. On most of his cards ALL the text is ONE hue: the headline, the bold lines and the small lines
   are the same colour family (brown with brown, plum with plum, white with white on dark). The difference between lines is
   SIZE and WEIGHT, not colour. At most ONE second colour (the accent).
C2 Where the accent goes (when there is one): the headline, OR the headline + the one or two key bold lines (weekday / hall /
   the name). Never on small lines. Never three colours.
C3 The text colour is taken FROM THE PICTURE (eyedropper): the richest, darkest version of the picture's main hue.
   How: pick the colour of the hero object or the frame (wine -> burgundy, velvet -> navy, wood -> brown, grapes -> plum,
   leaves -> olive, gold frame -> dark ochre); keep its hue (within about 15 degrees); lower its lightness until the contrast
   on the card is at least 7:1 for body, 4.5:1 for the headline. Never pure black #000: a warm picture gets brown-black
   (#2e2414 / #3a2414), a cool picture gets navy-black (#1d2433).
C4 Light card: deep ink (brown, navy, plum, olive, charcoal). Dark card or poster: cream or white text, the headline in gold
   (#d9b46a - #e8c378) or white. Never grey text on dark. Never mid-tone on mid-tone.
C5 Gold on a light card is a DARK ochre (#735720 or darker), never bright yellow-gold (contrast).
C6 The picture itself: 3-4 colours make 90% of it (measured), one family + one metal (gold or silver). If the picture needs
   more than 4 colours to describe, it is too busy.
C7 Temperature agrees: a warm picture -> warm inks; a cool picture -> cool inks.
C8 Simcha colour code first (section 9), then the picture, then the ink.

---------------------------------------------------------------------------------------------------------------------------
## 5. Lettering (T) - by TYPE (the exact fonts come from fonts/types.json, which the font chat fills)
His headline types (each one is a "slot"; every font we add must be tagged with one slot):
T1 BRUSH calligraphy, thick-thin, upright (his favourite for tenoyim/wedding headlines and names)
T2 HEAVY SEFER serif (Frank-Ruehl / Hadassah look) - dignified, the chassidish default
T3 HEAVY BLOCK / modern bold (Haim-like) - strong, one colour; bavarfen one-word "באווארפן"
T4 THIN TALL modern (condensed, elegant) - "שבת / אויפרוף", dark posters, gold frames
T5 SCRIBE PEN (calligraphic pen, Sofer-like but light)
T6 STAM with crowns - ONLY for Torah / sefer simchas (hachnosas sefer torah, siyum)
T7 SIGNATURE SCRIPT (Hebrew handwriting, refined, not a marker) - the family / chassan name at the bottom
T8 ENGLISH SCRIPT (Great Vibes / Pinyon-like) for English names; ENGLISH SMALL CAPS serif or sans for English details
Body: ONE plain serif (David / Frank Ruhl look) in 2 weights (regular for small lines, bold for day / hall / names).
T9 HIDDEN - the two-font headline: word 1 SMALLER in a lighter type (brush or thin), word 2 HUGE in a heavy type
   (e.g. thin brush "שמחת" over a heavy "חתונה"). Or one family in two sizes. Never two words the same size AND the same weight.
T10 HIDDEN - the name at the bottom in T7 signature script is on about half his cards, and it is BIG (close to the mid size),
   often on two lines (first name / family). It is the "life" of the card.
T11 At most 3 families on a card (headline, body, script). English on a Hebrew card stays in the body face (David / Frank Ruhl).
T12 A font qualifies for a slot only if: it has Hebrew + digits + ״ ׳ (or the slot's lines never need them), reads at phone
   size, is not a marker / childish hand, is upright (no slant), and the letters do not touch or break at 200px.
T13 Never the same headline slot on two designs in a row; never the same lead font on the last 3 designs.

---------------------------------------------------------------------------------------------------------------------------
## 6. Sizes and spacing (S) - numbers on our 1080 x 1440 canvas
S1 HIDDEN - THREE SIZE TIERS, measured from his cards (ratio to the headline H):
   headline H (160-230px) : MID bold lines about 0.30 H (55-70px: weekday, hall, the name, "שב״ק פרשת") :
   small lines about 0.12 H (24-28px) : tiny opening lines about 0.10 H (22-24px, our phone minimum).
   His mid lines are BIGGER than ours have been (ours 44-48px under a 200px headline = 0.23 H). Target 0.28-0.33 H.
S2 Headline: 2 stacked lines, 55-75% of the CARD width, leading 0.85-0.95 (the lines almost touch). One-line headline only
   for long words or a wide card (110px+).
S3 HIDDEN - where the headline sits: in tenoyim and sheva brachos 3-6 tiny lines come ABOVE it (blessing + couple), so the
   headline centre is at about 35-45% of the card height; in wedding and bavarfen it starts near the top (25-35%).
S4 HIDDEN - text fills the card: first line about 6-8% below the card top, last line about 6-8% above the card bottom.
   No empty band. The space is shared BETWEEN groups, not left at the bottom.
S5 Grouping: lines that belong together (day + date + English date; hall + address) sit close (gap about 0.3 x line);
   the gap BETWEEN groups is 2-3 times bigger. The reader sees 4-6 blocks, not 15 lines.
S6 Everything centred on the CARD's centre line (not the picture's). Right-aligned only for the classic text card with a
   gold initial letter and a thin vertical rule (wedding wc-010/wc-028 idea).
S7 Text block margins inside the card: at least 8% of the card width on each side; the widest small line at most 85% of the
   card width; the headline at most 80%.
S8 A small divider (thin rule or tiny ornament) may separate the top group from the details - used on about 1 in 4 cards.
S9 Phone check: at 390px wide the smallest line must still read (that is why our minimum is 22px).

---------------------------------------------------------------------------------------------------------------------------
## 7. Words (W)
W1 The stack per simcha is in the category book (tenoyim 04b, wedding 05b, bavarfen 06b, sheva brachos 07b). Keep his order.
W2 Spelling = his spelling (אויפרוף, באווארפן, דינסטאג נאכט, וואס וועט פארקומען בשעטו״מ). Check Yiddish against his site.
W3 Dates agree (Hebrew date, parsha, weekday, English date). Sample texts in RULES.md L9 / L14.
W4 Bavarfen: never "שמחת" above the word (L46). Tenoyim/wedding/bar mitzvah may keep a small "שמחת" (C2 L76).
W5 Dark posters get the SHORT text set (headline, names, day, place) (L56).
W6 English and numbers inside a Hebrew line are wrapped in direction isolates (C2 L49); English details on their own line.

---------------------------------------------------------------------------------------------------------------------------
## 8. Originality (O) - his style, OUR design
O1 From him we take: the simcha code, the card kind, the balance rule, the lettering type, the text stack, the size tiers,
   the colour method. NEVER his exact object + placement + background (L80): put our plan next to his card - if it reads as
   his picture recoloured, start again.
O2 Our CONCEPT: an object that belongs to THIS simcha (L78) and carries a meaning we can say in one line; not in
   CONCEPT REGISTRY.md, not a near cousin (L82). Dignified for a chassidish family (no feminine things: L30).
O3 Variety in a batch: no two designs in a row with the same kind, card shape, palette family or headline slot.

---------------------------------------------------------------------------------------------------------------------------
## 9. Simcha codes (colour family + his kind of object + headline words)
| Simcha | Colours | His kind of object | Headline |
|---|---|---|---|
| Tenoyim | cream, sage, blush, gold; black+gold; plum | flowers (calla, roses), tag, columns/arches, music, l'chaim, quill/scroll, envelope | שמחת / תנאים (or מסיבת תנאים, תנאים alone) |
| Wedding | purple+gold, black+gold, cream+eucalyptus, navy | violin/piano/sax, wine bottle+glass, stone arch with vines, roses, ornate frame | שמחת (small) / חתונה (huge) |
| Bavarfen | black+gold, whisky amber, cream, fur brown | whisky/tequila bottle + glass, shtreimel (TALL, upright fur, L86), wine splash, candlesticks (schedule), gold frame | באווארפן alone, or שבת / אויפרוף |
| Sheva Brachos | black+gold, cream, blush roses | cello/violin, roses, the hall, kraft envelope | שבע / ברכות |
| Bar Mitzvah | navy+gold, black+gold | tefillin, velvet, shtender, Torah + curtain | בר / מצוה + the boy's name |
| Boy | baby blue, navy, silver; shalom zachar: slate + amber | crib, booties; beer + arbes; columns + scroll (pidyon) | שלום / זכר, וואך נאכט, ברית מילה, פדיון הבן |
| Girl | blush, taupe boho, black+gold | champagne, rosé, wine, vineyard | קידושא / רבא |
| Upsherin | bright, playful | scissors, the number 3, aleph-beis | אפשערן |
| Siyum / Torah | wood, green, gold; green/black+gold | Shas, shtender, Torah crown, lilies | סיום / מסכת ..., הכנסת ספר תורה |

---------------------------------------------------------------------------------------------------------------------------
## 10. Never (X) - any one of these fails the design
X1 Anything cut that matters (card, object top, text). X2 Text over the object or over a frame ornament. X3 A line overlapping
another line. X4 A concept already used (registry) or his picture recoloured. X5 A prop from another simcha. X6 People, faces,
hands, letters inside the picture. X7 More than 3 font families; a marker / childish / slanted font; banned fonts. X8 Text under
the phone minimums (small 22, names 34, day+hall 42, English 27, headline 158 / one line 110). X9 Contrast under 4.5.
X10 A tilted text line (L43 - until Moshe says otherwise). X11 Wrong dates or spelling.

---------------------------------------------------------------------------------------------------------------------------
## 11. Where HIS practice differs from what we have been doing (fix in the loop)
1. Our props sit in one corner and are small (we asked for <= 8% overlap). His are BIG and BALANCED (P2, P3).
2. Our text uses 3 colours (headline colour + ink + gold hall). His is mostly ONE hue, at most one accent (C1, C2).
3. Our mid lines are about 0.23 of the headline; his about 0.30 (S1).
4. The name at the bottom is in a signature script on half his cards; ours never (T10) - we need a refined Hebrew script
   from the font chat (slot T7).
5. His cards sometimes TILT a little with the text printed on them (tbs-012, bfc-006, bfc-011, wc-023). We keep text straight
   (L43) until Moshe decides.
6. His tiny lines are smaller than our 22px minimum; we keep 22px for the phone.

## 12. How the loop uses this file
Every design is scored against these IDs (RUBRIC.md). A design is DONE at 95/100 with no X failure. The loop fixes the
lowest-scoring rule first, re-scores, at most 4 rounds; still under 95 -> marked "needs Moshe". When Moshe changes or rejects
something, the rule here is updated the same day (L23) and the scorecard follows it.
```

==========================================================================================================================
## A4. Rule book 00 HOW HE THINKS (the skim of all 23 categories)
==========================================================================================================================

### File: rulebooks/00 HOW HE THINKS - read first.md

```markdown
# How he thinks: the whole system behind ihopetoseeyou.com
Skimmed Dec 3, 2026: all 23 categories, about 884 designs (every design in the small categories, every 2nd or 3rd in It's a Boy,
It's a Girl, Bar Mitzvah, Tenoyim). Concept only: we learn his SYSTEM, we never copy a design.
One rule book per category is in this folder. This page is what is common to all of them.

## 1. Every simcha has a "code": a colour family + its own hero thing
He never uses a random pretty object. The hero thing is the food, drink or ritual object OF THAT SIMCHA, and the colours say which simcha
it is before you read a word.
| Simcha | Colours | His hero things |
|---|---|---|
| Vachnacht / Bris | baby blue, navy, white, silver | crib, teddy, balloons, booties, blue silk |
| Shalom Zachar | black slate, navy, amber | BEER, arbes / peanuts / pistachios, chips |
| Kiddush (girl) | blush, beige "boho", or black+gold | champagne, rosé, wine splash, whisky, tequila; vineyard |
| Pidyon Haben | gold + blue | gold arch columns, scroll, toile |
| Upsherin | bright / playful | SCISSORS, a big "3", aleph-beis, the child's photo |
| Bar Mitzvah | navy + gold, black + gold | TEFILLIN, tefillin bag, velvet, shtender, Torah + red curtain |
| Tenoyim | cream, sage, blush, gold | hanging gift tag, olive branch, roses, calla lilies, music (violin/cello/guitar/drum), vodka |
| Wedding | purple+gold, navy+blush, cream | violin + grapes, piano, wine on stone, roses in a baroque frame, ivy arch |
| Bavarfen | black+gold, whisky amber, parchment | shtreimel, whisky + l'chaim glass, candlesticks, schedule card |
| Sheva Brachos | black + gold | cello/violin, roses, schedule card |
| Siyum | wood, green, gold | Shas set, shtender, old man learning, wine glass |
| Hachnosas Sefer Torah | green/black + gold | silver Torah crown, Torah scroll handles, lilies |
| Simchas Beis Hashoeva | navy + gold | saxophone, trumpet, splashing water |
| Sukkos editions | parchment in gold frame | esrog box + lulav at the bottom |
| Chanukah | warm cream | menorah, sufganiyot, dreidel, olive jug |
| Purim | bright | wine barrel, grapes, jester |
Our rule: use the SAME code (colours + that simcha's things), but our own combination, angle and story (L1, L12, L15).

## 2. Three kinds of card (about 45% / 40% / 15%)
1. SCENE: a real card standing or lying in a photographed setting, the hero thing in front, a room behind. (What we have been making.)
2. FRAME: no props at all. Type inside a rich ornate frame (carved white rococo, gold baroque, art-deco gold lines, arch with columns,
   torn parchment, die-cut shaped card) on a textured background (black stone, navy velvet, marble, brick, linen, forest).
   ~40% of his cards are this. It is fast and always looks rich: the frame IS the decoration.
3. POSTER: the photo fills the whole card (a whisky bottle, a cello, a beer glass) and the text sits straight on the photo, on one
   side or over a dark area. No paper card.
We have only done kind 1. Each batch of 5 should mix: 2 scene, 2 frame, 1 poster.

## 3. One layout, many backgrounds
He builds ONE text layout and re-uses it on 6-12 backgrounds (Sheva Brachos sb-001..023, English Tenoyim tbs-0xx, Sukkos editions su-0xx,
Bar Mitzvah English bmk-0xx). That is how he makes many designs a day. For our 5-a-day: keep 6 master text layouts (below) and swap scenes.

## 4. The text stack is almost always the same (Hebrew)
From top to bottom, centered:
1. בס"ד / a pasuk / "הננו מתכבדים..." : 2-4 lines, TINY (the smallest text on the card).
2. HEADLINE: 2 stacked lines, HUGE: 60-80% of the card width, 22-30% of the card height, leading 0.85-0.95 (lines almost touch).
3. "של בננו החתן / לרגל..." small, then the NAME: 2nd biggest Hebrew line, bold.
4. Date / parsha: medium-bold; Hebrew date small under it.
5. Venue: medium-bold, address small (his English address is upright sans, clear).
6. "המצפים לראותכם" tiny, then the FAMILY NAME: medium, very often in a handwritten SIGNATURE script (this is the "life" at the bottom).
Size ratio headline : body is about 7-9 : 1. Our cards have been ~4 : 1. That is a big part of why ours look "flat/square".

## 5. The headline is where all the personality is
He changes the headline treatment every time; the body text stays plain. Six headline styles he rotates:
| # | His style | Our fonts for it |
|---|---|---|
| 1 | Heavy modern block, black or navy | Horev CLM Heavy, Aharoni CLM Bold, Rubik Black, Heebo ExtraBold |
| 2 | Sefer serif bold (Frank-Ruehl/Hadassah look) | Frank Ruhl Libre Black, Hadassah Bold, Keter YG Bold, Drugulin CLM Bold |
| 3 | Stam / sofer letters with crowns | Sofer Stam Ashkenaz, Stam Ashkenaz CLM, Shlomo Semi Stam, Vilna Sofer Bold |
| 4 | Brush / hand calligraphy, slanted, thick-thin, often gold or watercolour blue | Lulav CLM, Ozrad CLM, Ktavbold, Gveret Levin, Dana Yad |
| 5 | 3D metallic gold, or extruded/balloon letters | any heavy font + gold gradient + shadow (design.json "gradient" + "shadow") |
| 6 | Deco / outline / stencil, thin double lines | Hatkafa, Rubik Lines, Rubik Iso, Linux Biolinum Outline (Latin) |
Two-font headline (very common): word 1 smaller in a SCRIPT (style 4) or a lighter colour, word 2 bigger in a BLOCK (style 1-3).
E.g. script "שמחת" over block "תנאים"; gold "שלום" over white "זכר". Never two words in the same size+font+colour if it can be avoided.
Other headline tricks: one giant gold initial letter on the side (wedding wc-023); a vertical column of big faint letters (pasuk) on the
left edge (bar mitzvah i-091); the opening pasuk set in an arc over the headline.

## 6. Fonts follow the crowd
- Chassidish (most of his Hebrew cards): styles 2, 3 and heavy 1; signature script for the family.
- Modern / English: a high-contrast serif in caps or title case (Didone/Playfair look) + an italic script for names
  ("Simcha / Rachel", "Chaim Ber and Chaya Esther"), details in small spaced caps.
- Kids (upsherin, birthday): playful 3D numbers, rounded sans, vintage circus poster, handwriting.
Our gap: we have no real English SCRIPT font yet. Add one (e.g. Great Vibes or Pinyon Script from Google Fonts) for the English names.

## 7. Colour discipline
2-3 colours per card: the background family + one ink + ONE metal accent (gold, or silver). The headline gets the accent or the
darkest ink. Body text is one colour. No rainbow.

## 8. Why ours scored "not similar" (Moshe, Dec 3)
1. Headline too small relative to the body (ours 4:1, his 8:1). 2. One font style for everything ("all square"). 3. No signature script at
the bottom. 4. Only "scene" cards; he has frame and poster cards too. 5. Modern props/colours for a Chassidish crowd. 6. No two-font
headline. Fix all six before showing Moshe a design.

## 9. Checklist for every new design
[ ] simcha code: right colours + that simcha's own things (our combination) [ ] card kind (scene/frame/poster) - vary in a batch
[ ] headline 2 lines, 60-80% width, two treatments (script+block or two colours) [ ] ratio headline:body >= 7:1 (body still >= minimums)
[ ] family line in a signature script [ ] 2-3 colours, one metal accent [ ] English version uses serif caps + script names
[ ] side by side with his, full + phone size [ ] check_text.py passes
```

==========================================================================================================================
## A5. Rule book 04 Tenoyim
==========================================================================================================================

### File: rulebooks/04 Tenoyim.md

```markdown
# Rule book: Tenoyim (~87 designs)
## Sub-types
Tenoyim invitation "שמחת תנאים"; personal "מסיבת תנאים / הזמנה אישית"; plate-breaking cards; English (Chaim Ber / Chaya Esther).
## Colours
cream, sage, blush, gold; also black + gold, burgundy/grape.
## His things
a hanging gift TAG with twine on olive branches or roses; calla lilies; peonies; cherry blossom; violin, cello, guitar, African drum
(the music at the vort); vodka bottle; grapes / wine; columns and arches in a garden; quill + ink on a scroll; pampas in a black vase;
an envelope with a wax seal.
## Type
"שמחת תנאים" 2 lines heavy black or gold; or just "תנאים" huge alone. Classic two-font: brush script "שמחת" over block "תנאים" (tbs-022).
English set: one layout (script names "Chaim Ber / and / Chaya Esther" as the hero, serif caps details) on ~12 backgrounds.
## Our ideas
Our own scenes so far (D1 broken plate, E1 shtar, F1 Jerusalem, G0 papercut; scissors were WRONG there, scissors belong to upsherin) + new: two families' silver
becher touching on a lace tablecloth; the tenoyim shtar with a pen and a gold watch (the chassan's gift).

## Fonts and layouts - checked card by card by [CLAUDE-MAIN] (Dec 4, after Moshe: "The fonts are all the same fonts")
His tenoyim use different TYPES of lettering for "שמחת / תנאים" (always 2 lines). Our studio font for each type:
- BRUSH, thick-thin (his main set-up: tbs-055, tcs-024, tcs-023, tbs-054, tbs-052, tbs-049, tks-013): Lulav CLM. Couple's lines
  ("בשמחת אירוסי בננו החתן ... נ״י", "עב״ג הכלה ... תחי׳") bold, ABOVE the headline; weekday + hall bold serif under it; the
  family at the bottom in his signature script -> we use Lulav CLM (no ״ in it, so write "כהן - שטרן", not "וב״ב").
- HEAVY BLOCK, one strong colour (tbs-051 teal, tbs-047): Hadassah Bold; weekday/hall and family in the same colour (Frank Ruhl Black / Hadassah).
- THIN CLASSIC (tcs-001 on a stone slab): Keter YG Medium; names bold right under the headline; time bold; family bold at the bottom.
- THIN MODERN on a dark poster (tbs-022): Yehuda CLM Light, "שמחת" smaller ABOVE a huge "תנאים" (same font, straight); names + family Yehuda CLM Bold; short text (L56).
- NAMES AS THE HEADLINE (tbs-037): small bold "לשמחת תנאים" (Frank Ruhl Black), then "יוסף" and "מרים" big in Lulav CLM, נ״י / תחי׳ tiny under each.
- ONE LINE "שמחת תנאים" (tbs-053, plum calligraphic pen): Makabi YG at 110px+, family in the same pen at the bottom.
- NOTE: the Ozrad CLM Bold file is a THIN sans, not a brush - never use it as "brush".
Never: Gveret Levin / Dana Yad / Nachlaot (marker). At most 3 families. Every design in a round gets a DIFFERENT type.
Done so far: T1R = heavy block (tbs-051); T2R = brush (tbs-055); T3 = thin classic (tcs-001); T4 = thin modern dark (tbs-022);
T6 = names as headline (tbs-037); T7 = one-line calligraphic (tbs-053); T8 = gold brush on a dark poster (tcs-0188);
D1 = heavy classic sefer, Shlomo Bold (tks-013); E1 = one-line heavy black, Frank Ruhl Black (tbs-047);
F1 = light modern, Hillel CLM Medium (tcs-003); G0 = scribe pen, Frank Sofer Bold (tcs-024). ALL 11 of [CLAUDE-MAIN] redone Dec 4.
- CLASSIC SEFER heavy (tks-013): Shlomo Bold 2 lines, dark brown. Trashim CLM Bold is slanted - not for headlines (L43 straight).
```

==========================================================================================================================
## A6. Tenoyim study - all 87 of his cards
==========================================================================================================================

### File: rulebooks/04b Tenoyim study - all 87 cards (Dec 5).md

```markdown
# Tenoyim study - all 87 of his cards, looked at one by one (Dec 5, 2026, by [CLAUDE-MAIN])
Done because Moshe said: learn what tenoyim means, look at ALL his images, fonts, styles, calligraphy, backgrounds and font set-up,
and how he uses the front, middle and back of the picture - then create. (RULES L79)
Live category: https://ihopetoseeyou.com/category/tenoyim - 87 unique cards, 87 of 87 previews loaded.

## 1. What tenoyim is (so the picture fits)
- Tenoyim = "conditions": the two families agree on the match; the shtar tenoyim is read and signed, a kinyan is made.
- The vort ("word") / l'chaim: the engagement party, with l'chaim, music and a farbrengen.
- At the end the two MOTHERS break a china plate together - final, like a plate that cannot be mended, and a memory of the Churban.
- So the things that belong: the shtar / scroll / quill, the plate, l'chaim (vodka, wine, grapes), music of the vort, flowers and
  the gift tag (an announcement / gift), arches and columns (a dignified hall). Not Shabbos or wedding objects (candlesticks, rings).

## 2. His objects (counted over the 87)
- Columns, arches, carved frames: about 25 (tbs-055, tbs-050, tks-009, tks-013, tcs-004, tbs-016, tbs-035, tbs-024, t-119 ...)
- Flowers: about 30 - calla lilies (tcs-003, tcs-016, tbs-030), roses/peonies (tbs-040, tcs-002, tbs-048, tbs-020), blossom branch
  (tbs-054, tbs-026), purple bellflowers (tks-003), gypsophila / dried flowers (tbs-041, tbs-045)
- Stone slab with gypsophila in black vases: tcs-001, tks-012, tbs-029
- Hanging gift tag on twine with olive or roses: tcs-023, tbs-037, tbs-028
- Paper/scroll/quill: tcs-024 (quill), tcs-019 (scroll + trumpet + grapes), tbs-018 (rolled scroll), tks-011 (torn parchment)
- Envelope: tbs-041 (card coming out), tbs-036 (wax seal)
- Music: violin (tbs-023, tcs-020, tbs-006), cello shape (tcs-022), guitar (tca-006), African drum (tca-005), trumpet (tcs-019)
- L'chaim: vodka bottle (tks-001), red wine + barrel + grapes (tcs-018), grapes + wine stain + cork (tks-008), grapes (tca-004,
  tcs-021, tbs-024)
- Wooden arch stand with a plant: tcs-006, tbs-038, tbs-027

## 3. Front - middle - back (how he builds every picture)
- FRONT: one hero object at the side or a lower corner, overlapping the card edge a little (calla right, vodka right, grapes lower
  right, violin lower right, flowers along the bottom, vases left and right). Never in the middle, never over the text.
- MIDDLE: the card/paper/frame, centered, straight on, big (about 60-75% of the width). Its SHAPE changes: tag, stone slab, deckled
  or torn paper, arch, cartouche, oval, die-cut, framed panel. This is where all the text lives.
- BACK: calm and soft - blurred room, marble, linen, solid colour, soft bokeh, in the same colour family. Never busy behind text.
- Light: soft side light, a gentle shadow under the card for depth. That is the "life".
- About half are SCENES, about a third FRAMES (no props, ornate frame on a texture), a few POSTERS (guitar, landscape, slate).

## 4. His text stack (Hebrew) - almost every card, top to bottom, centered
1. tiny: בס״ד / "ברוב שבח והודיה..." 2-3 lines
2. couple lines, small BOLD: "בשמחת אירוסי בננו החתן ... נ״י" / "עב״ג הכלה ... תחי׳" (names are here, not big)
3. HEADLINE "שמחת / תנאים" 2 lines, huge, tight, 60-75% of the card width (sometimes one line, or "תנאים" alone, or
   "מסיבת תנאים", or names as the headline: tbs-037, tbs-020, tbs-035)
4. tiny: "שתתקיים אי״ה בשעה טובה ומוצלחת"
5. day + parsha BOLD, Hebrew date small, English date small
6. hall BOLD, address small; time small
7. tiny "המצפים לבואכם", then the FAMILY in a signature script, a tiny line under it

## 5. His lettering
- Brush calligraphy thick-thin (the most common): black, dark brown, white on dark, plum. -> our Lulav CLM
- Heavy sefer / block: black, navy, sage green, purple, gold. -> Frank Ruhl Libre Black, Hadassah Bold, Shlomo Bold
- Thin modern / tall thin: guitar, violin posters, gold frames. -> Karantina Light, Yehuda CLM Light
- Thin hand script (tbs-048, tcs-002, tks-008): we have no allowed face for it.
- Body always ONE plain serif, bold for day/hall/couple; family in a signature script.
- Colours: 2-3 per card. Headline = the darkest ink or the one accent colour. Body one colour.

## 6. How to use this
Pick one of his objects that fits the meaning (section 1), place it his way (section 3) in our own combination, use his text stack
(section 4) and one of his lettering types (section 5). Check our CONCEPT LOG so it is not a repeat.

## 7. Second full pass (Dec 5, late) - who he writes for, and room for our own ideas
Live category again: 87 unique cards, 87 of 87 previews loaded (scrolled to the footer, viewed 12 at a time).
- WHO: frum Brooklyn / Monsey / upstate families (addresses: 16th Avenue, Ross Street, Rock Hill NY). The PARENTS send it, in
  the formal parents' voice ("בשבח והודיה ... הננו מתכבדים להזמין"), mostly by WhatsApp - so it must read on a phone.
  Three groups: (1) Hebrew chassidish/yeshivish - dignified, sefer lettering, gold, cream, dark wood, plum, navy, never playful;
  (2) "הזמנה אישית / מסיבת תנאים / הזמנה פרטית" - a smaller personal party, a bit more decorative (tks-011, tbs-018, tbs-019,
  tks-005/006); (3) English "Chaim Ber / Chaya Esther" set - more modern families, script names, lighter flowers.
- WHAT he does: one real object that says "this simcha", a beautiful card SHAPE straight in the middle, a calm background.
  He re-uses one text layout on many backgrounds; the picture carries the feeling.
- Moshe (Dec 5): we may come up with OUR OWN ideas once they fit the meaning of tenoyim and this audience - not only his objects.
  Our idea must still belong to tenoyim (not Shabbos / wedding / bar mitzvah), be dignified for a chassidish family, and follow L80.
  Tenoyim things he never used: the kinyan handkerchief (sudar), the chassan's / kallah's tenoyim gift, the mothers' plate
  (ours: D1), the shtar (ours: E1), the l'chaim at the tisch.
```

==========================================================================================================================
## A7. Rule book 06 Bavarfen
==========================================================================================================================

### File: rulebooks/06 Bavarfen.md

```markdown
# Rule book: Bavarfen / Aufruf (32 designs)
Crowd: CHASSIDISH (Moshe, Dec 3). See L15.
## Sub-types
"שבת אויפרוף", "שמחת באווארפן", "באווארפן" alone, English "Aufruf", and the SCHEDULE card "סדר השבת" (~10 of 32): each part of the Shabbos
(kabbalas Shabbos, tisch, shachris + aliyah, kiddush, seudos) with place and time, in TWO columns with a gold vertical rule between.
## Colours
black + gold, whisky amber, dark wood, cream parchment, deep navy.
## His things
shtreimel (on a stand, in its box, on fur), whisky bottle + l'chaim glass (~8 of 32), wine glass splash, silver candlesticks, tequila
bottle, gold baroque frames, filigree corners, fur texture background.
## Type
sefer/Stam heavy headlines (some in yellow-gold on black), sometimes calligraphic; the schedule card uses one small serif for everything
with gold small-caps labels.
## Ours
B1 candies (modern - too modern for this crowd), B2 tisch, B3 l'chaim decanter, B4 schedule (ours is centered one-line rows; next time try
two columns like a real schedule).

## Fonts and layouts - checked card by card by [CLAUDE-MAIN] (Dec 4)
His bavarfen cards (bfm-014..017, bfc-008/010/011, ss-006/008): the headline is mostly a LIGHT brush or thin hand ("שמחת / באווארפן" bfm-016/017,
thin white on dark bfm-014/010), a heavy brush one line "באווארפן" (bfc-008), or "שבת באווארפן" one line with a 2-column meal schedule (ss-006/008).
We still never put "שמחת" above (L46): "שבת" smaller above in the same font is fine. Never his handwriting/marker hands (L42).
Done: B13 Frank Sofer, B14 Shlomo, B15 Romm Vilna Title, B2 = thin classic gold, Keter YG Medium (bfm-014). B3 = heavy brush brown, Lulav (bfc-008); B4 = light modern grey, Hillel CLM Medium (bfm-017); B5 = one-line heavy classic, Drugulin CLM Bold (ss-008). B7 = calligraphic green, Makabi YG (bfm-016); B8 = heavy block brown, Hadassah (round, no opening lines); B9 = thin modern gold, Yehuda Light (bfm-014). B11 = heavy classic wine, Frank Ruhl Black (bfc-008/ss-008); B12 = scribe pen gold, Frank Sofer Bold, dark poster. ALL bavarfen of [CLAUDE-MAIN] redone Dec 4.
```

==========================================================================================================================
## A8. Bavarfen study - all 33 of his cards
==========================================================================================================================

### File: rulebooks/06b Bavarfen study - all 33 cards (Dec 5).md

```markdown
# Bavarfen study - all 33 of his cards, one by one (Dec 5, 2026, by [CLAUDE-MAIN]) - RULES L79
Live category https://ihopetoseeyou.com/category/bavarfen - 33 unique cards, 33 of 33 previews loaded.
Tabs: All, Chusen, Mechiten, Shabbos Schedule.

## 1. What bavarfen / aufruf is
The Shabbos before the wedding: the chassan is called up to the Torah (aufruf), the women throw candies, then kiddush / l'chaim,
often a tisch. The PARENTS (mechutanim) invite ("Mechiten" cards); the chassan's own card ("Chusen") is short; and a SCHEDULE card
lists the whole Shabbos (davening, kiddush, seudos) with places and times. Never "שמחת" above the word (our L46).

## 2. His three kinds
- CHUSEN (bfc-002..011): one big word "באווארפן" or "אויפרוף", heavy brush or heavy block, often gold on black or brown on cream;
  details short; the chassan's NAME at the bottom in a signature script.
- MECHITEN (bfm-001..017): two lines "שבת / אויפרוף" (or "שמחת / באווארפן" - not for us), "של בננו החתן ... נ״י" under it,
  shul + address + kiddush; family at the bottom in signature script.
- SCHEDULE (ss-002..008, sss-002): "שבת באווארפן" one line on top, then TWO columns of events, each with place and time.

## 3. His objects
- L'chaim (most common, 9 of 33): whisky bottle + tumbler (bfm-008, bfm-012, bfm-006, bfc-007), two tumblers clinking (bfm-009),
  tequila decanter (bfm-014, bfc-010), whisky glass + shtreimel box (bfc-002), red wine splash (bfm-013)
- Shtreimel: on a stand (bfc-008), in an ornate frame card (bfc-005), its fur as the whole background (bfm-011)
- Silver candlesticks lit (ss-008, sss-002, ss-005) - Shabbos
- Flowers on light mechiten cards: gypsophila on cream silk (bfm-016), white hydrangea (bfc-011), gold leaves (bfm-017)
- Frames only (about a third): embossed white rococo (ss-007), gold baroque (bfm-001), black ornate (bfm-005), wooden picture frame
  (bfm-003), deco gold geometric (bfm-010), gold filigree (bfc-005, bfc-004, ss-003)

## 4. Front / middle / back
- Dark POSTERS (about 40%): the bottle/glass on one side or at the bottom, warm amber backlight, text column on the other side.
- Light cards: cream silk or linen behind, the card big in the middle, flowers in one lower corner.
- Frames: the frame IS the decoration, a calm texture behind (marble, fur, velvet, wood).

## 5. His lettering
- Thin tall modern "שבת / אויפרוף" - the most common mechiten type (bfm-001, -005, -006, -009, -011, -014)
- Light brush (bfm-008, bfm-013, bfm-017), calligraphic pen (bfm-016), hand script (bfc-011)
- Heavy block gold (bfc-006, bfc-007), heavy brush (bfc-008, bfc-005, bfc-004, bfc-002), heavy sefer (bfm-002, bfm-003, bfm-012)
- Body: one plain serif or sans; schedule: one small serif with gold labels. Family/chassan: signature script.
- Colours: black + gold, whisky amber, cream + taupe/gold, navy.

## 6. Our fonts checked for this (all 192 catalog fonts with Hebrew that we have files for were rendered and looked at)
Never used yet by us and fit his types: Miriwin (flowing brush - no space and no ״ glyph: one word per line only),
Nesher Gadol (calligraphic pen - no digits/punctuation: headline only), Tnua Libre (thin tall modern - no ״),
Bona Nova (serif body, full coverage), Bellefair (light serif - no ״), Noa Shalev, Lunasima, Libertinus Serif, Cardo.
```

==========================================================================================================================
## A9. Rule book 05 Wedding
==========================================================================================================================

### File: rulebooks/05 Wedding.md

```markdown
# Rule book: Wedding (~37 designs)
## Three families
A. Chassidish Hebrew "שמחת חתונה": chassan and kallah names on 2 lines with the date between; family in signature script at the bottom.
B. English / modern: "Simcha / Rachel" in big tall italic script, details in spaced serif caps.
C. Kesubah-style TEXT-ONLY: one giant gold Hebrew initial letter (ח / מ) at the side or top, all text right-aligned in one elegant column,
   no picture at all. Very classy - we have nothing like it yet.
## Colours
purple + gold (several), navy + blush florals, cream + eucalyptus, black + gold.
## His things
violin + grapes (wine), piano, guitar / trumpets, wine bottle + glass on a stone, roses around a gold baroque frame, stone arch with ivy,
lavender / eucalyptus watercolor.
## Type
"שמחת" smaller on top, "חתונה" huge below (two sizes). Fonts: heavy black, sefer bold, gold brush calligraphy. English: tall script names.
## Our ideas
(W1, W2, W3 done.) The kallah's bouquet on a velvet chair; the chuppah poles with a tallis canopy at night (W2 idea, layout to redo);
a ring box on a siddur.

## Fonts and layouts - checked card by card by [CLAUDE-MAIN], Dec 4 (24 of his wedding cards on the site today)
Same as the second chat found:
- His main set-up (wc-025, wc-026, wc-027, w-035, w-034, w-037, wc-003, wc-007, wc-011, wc-021): tiny opening lines ->
  "שמחת" over "חתונה" -> tiny "וואס וועט פארקומען בשעטו״מ" -> Yiddish weekday BOLD -> tiny date -> hall BOLD -> small English address
  -> tiny "החתן" -> groom name on 2 lines in the accent colour. No kallah, no parents.
What I see differently / in addition:
1. The headline is often TWO fonts, not one: "שמחת" thin brush and SMALLER, "חתונה" much bigger. In w-037 and wc-007 "חתונה" is a
   HEAVY black block letter (studio: Horev CLM Heavy / Hadassah Bold) under a thin brush "שמחת".
2. The groom's name is NOT always handwriting. Bold block letters in the accent colour (Hadassah-like) in wc-027, wc-025, wc-026,
   w-035, w-034; handwriting only in w-037, wc-003, wc-007, wc-011, wc-021.
3. Classic Hebrew cards (wc-030, wc-019, uyo-001) have NO big headline at all: long small text with "עוד ישמע", the chassan and
   kallah names mid-size in a serif in the accent colour (green/gold), parents at the bottom.
4. wc-002 / w-002: the WHOLE headline in a heavy bold (Hadassah-like) in a strong colour (purple / yellow), weekday and hall in a
   decorative serif, groom heavy bold on 2 lines, thin gold frame lines; "פערזענליכע איינלאדענונג" in gold outside the card.
5. Posters (w-034 sax, wc-003): the text block is CENTERED inside the free column next to the object, not pushed to the edge.
6. wc-007, wc-021: a faint, widely letter-spaced verse "קול ששון וקול שמחה..." runs outside the card at the top and bottom.
7. English cards (wc-029, wc-004, wc-009, wc-013, wc-022, wc-008): script names "Simcha / Rachal", everything else small caps.
Studio fonts that match (sample sheet checked): brush = Lulav CLM (Ozrad CLM Bold second); heavy block = Hadassah Bold, Horev CLM
Heavy (tall, narrow); handwriting = Gveret Levin (upright); tiny lines = David Libre Medium; classic serif names = Frank Ruhl Libre.
```

==========================================================================================================================
## A10. Wedding study - all 37 of his cards
==========================================================================================================================

### File: rulebooks/05b Wedding study - all 37 cards (Dec 6).md

```markdown
# Wedding - his live category, all 37 cards (Dec 6, [CLAUDE-MAIN]; 37 of 37 previews loaded, viewed 20 at a time)
WHO: the same frum families; the parents invite; Hebrew-Yiddish chassidish cards (most), classic Hebrew text cards (wc-030,
wc-019, wc-016, w-023, wc-010, wc-028), English "Simcha / Rachal" cards (wc-029, uyo-006, uyo-004, wc-004, wc-013, wc-008 ...).
HIS TEXT STACK (Hebrew chassidish, his main set-up): tiny opening lines -> "שמחת" smaller over "חתונה" HUGE (often two fonts:
thin brush "שמחת" + heavy block or brush "חתונה") -> tiny "וואס וועט פארקומען בשעטו״מ" -> Yiddish weekday "דינסטאג נאכט" BOLD
-> tiny date -> hall BOLD (accent) -> small English address -> tiny "החתן" -> groom name in script / accent, 2 lines.
Classic text cards: no big headline; a giant gold initial ח / C at the side or top, everything else small, names mid-size.
FRONT / MIDDLE / BACK: one music or wine object in front (violin w-035, wc-012, wc-023, wc-021, wc-001; piano wc-004, wc-007;
sax w-034; trumpets wc-005; wine bottle wc-014, wc-024; guitar? wc-002), the card in the middle, a calm back (purple, black,
cream, stone arch wc-003, roses w-037 / wc-026). Colours: purple + gold, black + gold, cream + eucalyptus / blue watercolour.
OUR CONCEPTS MUST STILL BE ORIGINAL (L82): music is already ours in T17 (violin), C2-S2 (cello), W6 (violin), W10 (harp) -
a wedding design must not add another instrument unless it replaces one of those.
```

==========================================================================================================================
## A11. Rule book 07 Sheva Brachos
==========================================================================================================================

### File: rulebooks/07 Sheva Brachos.md

```markdown
# Rule book: Sheva Brachos (28 designs)
One base layout (English "Sheva Brachos" gold serif, Hebrew "שבע ברכות" heavy) reused on ~10 backgrounds: kraft envelopes, black wood,
cello / violin, rose walls, gold frame on black, ballroom bokeh. Plus schedule cards (סדר שבת שבע ברכות) with candlesticks.
Colours: black + gold (evening), cream, blush roses. English: SERIF CAPS in gold, or big Bodoni-like title case; details in small caps.
Our ideas: seven small silver cups in a row on a long table; a wedding cake slice with gold forks; the kallah's flowers in a vase the day after.

## Fonts and layouts - checked card by card by [CLAUDE-MAIN] (Dec 4)
His sheva brachos (sb-001..025, sss-001/002, ss-007): "שבע / ברכות" 2 lines in thin light modern grey (sb-024) or heavy serif grey (sb-004);
"שבת שבע ברכות" one line in gold brush with a 2-column meal schedule (sss-001/002); English set in script + serif (sb-025, sb-003).
Done: SB1 = heavy serif warm grey, Frank Ruhl Black (sb-004); SB2 = thin classic gold, Keter YG Medium (sb-024).
```

==========================================================================================================================
## A12. Sheva Brachos study - all 28 of his cards
==========================================================================================================================

### File: rulebooks/07b Sheva Brachos study - all 28 cards (Dec 5).md

```markdown
# Sheva Brachos study - all 28 of his cards, one by one (Dec 5, 2026, by [CLAUDE-MAIN]) - RULES L79
Live category https://ihopetoseeyou.com/category/sheva-broches (note the spelling "broches") - 28 cards, 28 of 28 loaded.
About half are English (one base layout reused), 4 are Shabbos schedules, the rest Hebrew.

## 1. What sheva brachos is
The seven days after the wedding: every night a festive SEUDAH in honour of the chassan and kallah, hosted by family or friends,
with "panim chadashos" and the seven brachos said over a cup of wine after bentching. The card invites to ONE meal: who hosts,
which night, where. Festive, warm, evening, elegant.

## 2. His objects and backgrounds
- Music (7): violin (sb-024 under a column arch with white roses, sb-002 card on a round podium, sb-007 on black), cello
  (sb-015, sb-017 sepia by a window; sb-020, sb-022 black cello on black)
- Flowers (7): garden rose arch on grey (sb-005), white/pink rose walls with a die-cut card (sb-012, sb-013), white tulips at the
  corners of a gold frame on black (sb-011, sb-014), one pink rose (sb-019)
- The hall itself (2): a frosted panel standing in front of a blurred ballroom of round tables and flowers (sb-021, sb-023)
- Kraft envelope flat lay with eucalyptus (sb-001, sb-003, sb-004)
- Frames: teal ornate (sb-006), gold flourish line on black wood (sb-016, sb-018), thin gold line (sb-009, sb-010)
- Schedules (sss-001, sss-002, ss-007): candlesticks, embossed frame, "שבת שבע ברכות" one line + 2 columns

## 3. Front / middle / back
- Posters: instrument on one side (left or right), text column on the other, dark or sepia.
- Cards: big card in the middle on a calm texture (flowers wall, black wood, kraft, gray), flowers in the corners.
- Hall: frosted panel in the middle, the glowing hall soft behind, flowers at the bottom.

## 4. His text stack (Hebrew)
tiny "הננו מתכבדים בזה להזמינכם להשתתף..." ABOVE the headline - "שבע / ברכות" 2 lines (or one line) -
"אשר נערוך לכבוד שמחת נישואי" + the couple - tiny "שתתקיים אי״ה" - day + parsha BOLD - time - hall BOLD + address -
host family at the bottom, bold, often 3 short lines ("דוד שמחה / בערקאוויטש / ומשפחתו").

## 5. His lettering
- Heavy block (most common Hebrew): gold or white on dark (sb-015, sb-016, sb-022), plum on the frosted panel (sb-023), white on teal (sb-006)
- Heavy serif grey (sb-004, sb-005); thin classic (sb-024, sb-002); gold calligraphic pen (sb-014); thin hand script (sb-012)
- English: script + serif caps, or big serif title case.

## 6. Ours already (do not repeat): SB1 seven candlesticks + cartouche (Frank Ruhl Black), SB2 wine pitcher poster (Keter Medium),
C2-S1 the seudah table, C2-S2 cello poster, C2-S3 seven arches, C2-S4 two goblets, C2-S5/S6 schedules, EN1 sugared almonds.
```

==========================================================================================================================
## A13. Rule book 12 Font colours
==========================================================================================================================

### File: rulebooks/12 Font colours.md

```markdown
# Rule book: font colours (from the skim of all categories, Dec 3)
How he colours the TEXT (not the background). Use with "00 HOW HE THINKS" section 7.
1. Colours come FROM THE PICTURE. The headline or the key lines take a colour that is already in the scene: burgundy from the wine,
   amber from the whisky, navy from the velvet, gold from the frame, blush from the roses. Pick it with an eyedropper from the prop.
2. Light card (cream, white, parchment): body ink = a deep colour, almost never pure black: dark brown #3a2414, charcoal #2b2b2b,
   navy #1d2a55, deep burgundy. Headline = the accent (gold/burgundy/navy/taupe) or the same deep ink, bigger and heavier.
3. Dark card or dark scene (black, navy, forest green, wood): headline gold (#d9b46a-#e8c378) or white; body white/cream; ONE or two key
   lines (the names, the venue) in gold. Never grey text on a dark background.
4. Two colours of text, at most three: ink + one accent. The accent goes on: the headline (or one word of it), the chassan/child's name,
   sometimes the venue. Small lines are the SAME hue as the body, just smaller/lighter weight - never a new colour.
5. Two-tone headline: word 1 in the accent, word 2 in the ink (or white/gold on dark). Script word in the metal colour.
6. English: script names often in the accent (gold, blush, burgundy); serif caps details in the body ink.
7. Contrast is always strong: dark-on-light or light-on-dark. Nothing mid-tone on mid-tone. check_text.py needs >= 4.5 for body lines;
   a decorative script word may be lower only if it has a stroke and is big (L24).
8. Soft "boho" girl cards: brown-taupe (#6b5a4a) instead of black for everything, headline in the same taupe, family in blush or gold script.
```

==========================================================================================================================
## A14. The other rule books (boy, girl, bar mitzvah, upsherin, siyum, seasonal, raw notes from the skim)
==========================================================================================================================

### File: rulebooks/01 Its a Boy.md

```markdown
# Rule book: It's a Boy (his largest category, ~305 designs)
Read "00 HOW HE THINKS" first. Concept only: never copy a design.
## Sub-types (each needs its own headline text)
| Sub-type | Headline | Notes |
|---|---|---|
| Vachnacht | וואך נאכט | evening; often combined with the bris on one card |
| Vachnacht + Bris | וואך נאכט / הברית מילה | two headlines, the 2nd ~60% the size of the 1st |
| Shalom Zachar | שלום זכר | Friday night, men; darkest cards |
| Zachar + Bris, Zachar + Vachnacht + Bris | 2 or 3 headlines stacked, schedule style | each headline with its own time/place under it |
| Bris | ברית מילה / הברית מילה | mostly typographic, calm |
| Shlishi L'milah | שלישי למילה | |
| Pidyon Haben | פדיון הבן | gold + blue, columns, scroll |
English: "Vach Nacht", "Bris Milah", "Shulem Zucher", "Pidyon Haben".
## Colours
baby blue, sky blue, navy, white, silver; gold accent. Shalom Zachar: black slate, dark green chalkboard, navy, amber (beer).
## His things (use the idea, never his arrangement)
- Vachnacht: crib, teddy bears, hot-air balloon, wooden toy cart, knitted booties, rocking horse, blue silk drapes, cotton flowers, white
  hydrangea arch, a nursery with blue curtains.
- Shalom Zachar: beer bottle / foaming glass / a row of bottles, bowls of arbes (chickpeas), peanuts, pistachios, chips.
- Pidyon Haben: gold arch columns, scroll, blue-and-white toile pattern, silver coins idea.
- Bris: mostly NO props (frame cards); greenery or blue watercolor.
## Card kinds he uses here
Frame cards are ~half: carved white or blue rococo frame, gold baroque frame on black, art-deco gold lines on black marble, arch with
columns, parchment scroll, die-cut shaped card on velvet. Scene: nursery, beer + nuts on a table. Poster: beer glass full-bleed on amber.
## Type
- Headline 2 lines, huge. Styles: heavy block (navy/black), sefer serif, brush script in blue watercolor, 3D balloon letters (vb-025),
  gold metallic (z-081). Two-tone common: "שלום" gold / "זכר" white.
- Combination cards: 2-3 headlines in 2-3 sizes, each followed by its time + place (like a schedule).
- English: Didone caps "VACH NACHT" or title "Vach Nacht" + italic script family "Meishe & Suri Weiner".
## Our ideas (examples, ours)
Shalom Zachar: a wooden tray of arbes in small glass bowls + a cold bottle sweating on a Friday-night tisch. Vachnacht: a white
wicker bassinet with a folded blue blanket and a silver kiddush cup for the bris. Pidyon Haben: five silver coins on a velvet cloth.

## Fonts and layouts - checked card by card by [CLAUDE-MAIN] (Dec 4)
His its-a-boy cards: shalom zachor "שלום / זכר" in a heavy brush/calligraphy (z-001 dark, z-105 brown); vach nacht "וואך נאכט" on ONE line in a clean
modern face (vnb-235, vnb-231) or heavy serif navy (vnb-236) or heavy brush blue (vnb-228), followed by a second section "הברית מילה" in the same face,
family in a signature script. Light blue + navy + cream.
Done: BO1 = calligraphic dark brown, Makabi YG (z-001); BO2 = one-line modern bold navy + bris section, Yehuda CLM Bold (vnb-235).
```

### File: rulebooks/02 Its a Girl.md

```markdown
# Rule book: It's a Girl (~163 designs)
## Sub-types
Kiddush / Kiddusha Rabba (most): headline "קידושא רבא"; Bas Nacht "בת נאכט"; twins (boy + girl together: pink + blue).
English: "It's a Girl" (script) + "Kiddush" (serif).
## Colours
blush, dusty pink, beige/taupe "neutral boho", cream, sage. Also luxe black + gold, and burgundy for the drink cards.
## His things
DRINKS for the kiddush: champagne bottle + flute, rosé bottle, red wine splash glass, whisky bottle on a barrel, tequila bottle, wine bottle
with corks; vineyard at sunset; quill + inkwell on parchment; pink silk; teddy; dried pampas in a vase; stones; arches/columns; butterflies
and watercolor flowers; baby bottles (pink + blue for twins).
## Type
"קידושא רבא" 2 lines, heavy block or sefer serif, often warm brown/taupe (not black) on neutral cards; gold brush-script version;
the opening pasuk "אודה ה' מאד בפי" sometimes in an arc above. English: "It's a Girl" italic script, "Kiddush" high-contrast serif or spaced caps.
## Our ideas
A silver tray with petit-fours and a rosé bottle on a pink marble kitchen counter; a vineyard picnic basket with a wine bottle; a nursery
dresser with pink peonies and a small silver becher.

## Fonts and layouts - checked card by card by [CLAUDE-MAIN] (Dec 4)
His its-a-girl kiddush cards (k-159..170): "קידושא / רבא" on 2 lines in a heavy dark pen/serif (k-170, k-168, k-165), thin gold (k-166), one line gold brush
(k-167) or thin grey modern (k-164); "לרגל הולדת בתי שתחי׳" in a script under it; family in a signature script. Cream, blush, gold, plum.
Done: G1 = heavy scribe pen, Frank Sofer Bold (k-170); G2 = thin modern gold, Yehuda CLM Light (k-164/k-166).
```

### File: rulebooks/03 Bar Mitzvah.md

```markdown
# Rule book: Bar Mitzvah (~110 designs)
## Sub-types
Bar Mitzvah seudah "בר מצוה"; Kiddush / Kiddusha Rabba "קידושא רבא"; Tefillin (laying tefillin) cards; personal invitations (the boy's
name is the headline, e.g. "יעקב משה"); English "Bar Mitzvah" + "Kiddush".
## Colours
navy + gold (most), black + gold, cream/parchment, dusty-blue silk.
## His things
TEFILLIN is the hero (boxes + black straps) on parchment, wood, a scroll or a velvet bag; navy tufted velvet; tallis stripes; a shtender /
bimah lectern; Torah scroll with a red velvet curtain; a stone pedestal; a framed print hanging on a wall ("mock print").
## Card kinds
Many frame cards: copper/gold/navy rococo, art-deco gold on black marble, oval double-line, torn paper. Scene: tefillin on a scroll.
## Type
"בר מצוה" 2 lines heavy (navy, gold, black) or 1 line brush calligraphy across torn paper; the boy's name is the 2nd-biggest line, often in
a sofer or script font. A vertical column of big faint letters (a pasuk) on the left edge is a signature trick here.
English: thin spaced caps "BAR MITZVAH" or Didone, with italic script "Kiddush" and the boy's name.
## Our ideas
The tefillin bag embroidered (no letters visible) lying on a closed Chumash with a silver yad; a bimah with the Torah open under a
tallis edge; a new velvet tallis bag + tefillin box on a mahogany shtender in the morning light.

## Fonts and layouts - checked card by card by [CLAUDE-MAIN] (Dec 4)
His bar mitzvah cards (bmi-005..012, bmk-041/042): small "שמחת" above, "בר / מצוה" on 2 lines (or one line), "של בננו היקר" small, the BOY'S NAME big
(usually in a script hand), then day, hall, time, family bold. Headline types: heavy block black (bmi-011, Hadassah), heavy rounded brown (bmi-010),
thin modern navy (bmi-009, Yehuda Light), one-line heavy serif navy (bmi-008), light grey one-line (bmi-007/006).
Done: BM1 = heavy block + brush name (bmi-011); BM2 = thin modern gold + brush name (bmi-009).
```

### File: rulebooks/08 Upsherin.md

```markdown
# Rule book: Upsherin (21 designs)
SCISSORS belong HERE (not in tenoyim - Moshe). Also: a big number "3" (3D, cartoon yellow, wooden), aleph-beis letter blocks, the child's
photo in an arch, a kippah + tzitzis (tallis katan), a scroll with scissors, confetti in an envelope.
Type: "אפשערן" very big; PLAYFUL is allowed for kids: 3D cartoon numbers, outline double-line letters, vintage circus / barber poster
(red-cream sunburst + ribbon banner), brush script name under a block headline. English "UPSHERIN" condensed caps.
Our ideas: a small silver comb + scissors on a folded first tallis katan; honey on aleph-beis letters on a slate (the first cheder day).

## Fonts and layouts - checked card by card by [CLAUDE-MAIN] (Dec 4)
His upsherin cards (up-006..026): "אפשערן" mostly in a TALL CONDENSED heavy sans (up-013 navy, up-009) - studio font Horev CLM Heavy; also heavy classic
brown (up-017), brush teal (up-015), thin tall modern (up-026), Yiddish "מיין אפשערן" scroll (up-023). Name bold under it, family bold condensed.
Keep the details (day, place, time) in a wider bold face (David Bold) so they stay readable (L33, L50).
Done: U1 = condensed heavy navy (up-013).
Done: U2 = heavy classic dark brown, Frank Ruhl Black (up-017).
```

### File: rulebooks/09 Siyum and Torah.md

```markdown
# Rule book: Siyum, Hachnosas Sefer Torah, Chusen Bereishis
Siyum (20): "סיום מסכת עירובין / סיום הש"ס / תלמוד בבלי", 3-line headline. Things: a Shas set, a shtender in a beis medrash, an old man
learning, wine glass on a dark table, saxophone / violin on stage steps, palm leaves. Frames: carved white / gold, stone arch, parchment on
a forest floor.
Hachnosas Sefer Torah (9): "הכנסת ספר תורה". Silver Torah crown (keser), scroll handles, white lilies, green or black + gold, ark-shaped frames.
Chusen Bereishis (16): "חתן בראשית קידוש". Carved gold/white frames, art-deco, a "days of creation" oval (card-001), whisky on a barrel,
wine glass, kiddush food platter, roses.

## Fonts and layouts - checked card by card by [CLAUDE-MAIN] (Dec 4)
His siyum cards (si-001, s-002..019): small "לרגל שמחת" on top, then "סיום" + the masechta in a heavy BRUSH (s-008, s-010 green, si-001) or a heavy
classic serif ("סיום / הש״ס", s-002/s-003/s-007); family in a signature script at the bottom.
Done: SI1 = brush, Lulav CLM (s-008).
Done: SI2 = heavy classic sefer gold, Shlomo Bold (s-002/s-003).
```

### File: rulebooks/10 Seasonal and small.md

```markdown
# Rule book: seasonal editions and small categories
- SUKKOS (17): not new simchas - the SAME simcha cards (shalom zachar, pidyon haben, kiddush, bris) re-skinned for Sukkos: an esrog in a
  silver box + lulav + hadasim at the bottom of a parchment card in a gold frame. Lesson: every season, re-skin the best layouts.
- Simchas Beis Hashoeva (7): saxophone / trumpet / splashing water (the water drawing), gold frames on navy, 3-line headline.
- Seudas Hoduah (8): "סעודת הודאה", arch at sunset, saxophone, wine + steak, roses on black, scroll.
- Chanukah (5): menorah lit, sufganiyot on a plate, dreidels, an olive-oil jug with olive branch, "חנוכה פארטי" / "מסיבת חנוכה".
- Purim: wine barrel + grapes + a Purim jester; Mazel Tov: a blue pacifier, "מזל טוב!" huge; Melava Malka: carved frame on dark wood;
  Chanukas Habayis: carved wood frame; Birthday (English, kids): balloons, confetti, cupcakes, rounded sans + handwriting, pastel candy.

## Chanukah fonts - checked by [CLAUDE-MAIN] (Dec 4)
His chanukah cards (ch-030/031/032): heavy rounded modern navy headline ("חנוכה / פארטי", Yiddish lines), day + time bold in ORANGE (darken to #9a3e0c for contrast),
shalom zachor / bris on chanukah in heavy block navy with two columns. Studio fonts: Gladia CLM Bold (heavy rounded); Makabi YG gold on dark posters.
Done: CH1 = heavy rounded navy + orange (ch-030); CH2 = calligraphic gold on navy poster.
```

### File: rulebooks/11 Raw notes from the skim.md

```markdown
# Raw notes while skimming ihopetoseeyou.com (884 designs, 23 categories)
## its-a-boy (305; viewed every 2nd)
- Subcats: Vachnacht, Vachnacht+Bris, Shulem Zucher, Zucher+Bris, Bris, Shlishi L'milah, Pidyon Haben.
- Vachnacht (VB-): baby blue / navy; teddy bears, crib, hot-air balloon, wooden toy cart, blue silk drapes, white flowers; ornate carved
  white/blue rococo frames, arch with blue hydrangeas. Headline "וואך נאכט" heavy, often navy or black, big; English "Vach Nacht" in a
  script/serif. "הברית מילה" second headline, mid-size. Family as script signature.
- Shalom Zachar (Z-): BEER bottles + glass, bowls of arbes (chickpeas) and peanuts; ornate white/gold or navy frames, scroll paper.
  Headline "שלום זכר" heavy sefer/Stam-like black, stacked 2 lines, huge.
- More boy: ~40% are pure TYPOGRAPHY cards (no props) — a frame (carved white rococo, gold baroque, art-deco gold lines, arch, columns,
  parchment scroll, die-cut shaped card) on a textured background (black stone, navy velvet curtain, marble, brick, linen) + type.
- Props by subcat: Shalom Zachar = beer (bottle/foaming glass/bottle row), arbes/peanuts/pistachio bowls, chips; Vachnacht = crib, teddy,
  balloons, booties, cotton flowers, rocking horse; Bris = mostly typographic, palm/greenery watercolor; Pidyon Haben = gold arch columns,
  blue-and-white toile, scroll; combos (Zucher+Vachnacht+Bris) stack 3 headlines in 3 sizes on one card (schedule style).
- Headline font families seen (~6 recurring): (1) heavy modern Hebrew sans (Haim/Narkis-Block-like), black; (2) sefer serif bold
  (Frank-Ruehl/Hadassah-like); (3) Stam/sofer with tagin; (4) brush/hand calligraphy (thick-thin, slanted, Ktav-yad), often blue
  watercolor or gold; (5) 3D/metallic gold or extruded blue (z-081, vb-025 balloon letters); (6) outline/stencil deco.
  Two-tone headline is common: first word smaller/lighter color, second word bigger/darker; or one word in script + one in block.
- English versions: "Vach Nacht", "Bris Milah", "Pidyon Haben", "Shulem Zucher": modern serif caps (Didone/Playfair-like) or
  thin sans caps with wide tracking, + italic script names ("Meishe & Suri Weiner").
- Colour = simcha code: boy = baby-blue, navy, white, silver; gold as accent; black slate for shalom zachar (night, men's event).
## its-a-girl (163; viewed every 3rd)
- Subcats: Kiddush / Kiddusha Rabba (most), Bas Nacht, twins (boy+girl combo e.g. baby bottles pink+blue).
- Props: DRINKS for the kiddush - champagne, rosé bottle, red wine splash glass, whisky (Glenlivet-like), tequila bottle; vineyard
  field; quill + inkwell on parchment; pink silk; teddy; dried pampas/flowers in vase; stones; arches/columns; butterflies watercolor.
- Palette: blush, dusty pink, beige/taupe "neutral boho", cream, sage; also dark luxe black+gold and burgundy for the drinks ones.
- Type: "קידושא רבא" 2 stacked lines, heavy sans or sefer serif, often taupe/brown (not black) on neutral cards; brush gold script
  variant; English "It's a Girl" in script + "Kiddush" in a high-contrast serif or spaced caps. Opening lines (פסוק "אודה ה'...")
  in a ring or arc above headline sometimes.
## bar-mitzvah (110; every 2nd)
- Subcats: Bar Mitzvah (seudah), Kiddush/Kiddusha Rabba, Tefillin (TYC-), "personal" invitation (i-).
- Props: TEFILLIN (boxes + black straps) on scroll/parchment/wood, a velvet tefillin bag, tallis-blue velvet tufted backgrounds,
  a bimah/shtender lectern (i-053 red wood shtenders), a stone pedestal; sefer/scroll; framed print on wall (i-029 "mock print").
- Frames: ornate copper/gold/navy rococo, art-deco gold lines on black marble, arches, oval double-line, scroll paper.
- Type: "בר מצוה" 2 lines heavy (navy, gold, black) - or 1 line calligraphic (bmi-003 brush script on torn paper); the boy's name
  is the 2nd largest line, often in a script/sofer font; English "Bar Mitzvah" thin caps or Didone + italic script "Kiddush"/name.
  Many have side text in a vertical column (pasuk) on the left edge (i-091, bmk-012) - a column of large faint letters.
- Palette: navy+gold (dominant), black+gold, cream/parchment, dusty blue silk.
- bar-mitzvah more: tefillin is THE prop (on almost every prop card), red velvet curtain + Torah scroll (i-018); navy tufted velvet;
  tallis-stripe; gold "3" medallion. Name-only personal invites (i-030 "יעקב משה" big centered in oval double line, all text = 1 font).
## tenoyim (87 now; every 2nd)
- Subcats: tenoyim invitation, "מסיבת תנאים" personal (tbs-), plate-breaking (tca-), English (tbs-04x "Chaim Ber / Chaya Esther").
- Props: hanging gift TAG with twine on olive branches / roses; calla lilies; peonies; cherry blossom; violin, cello, guitar, African
  drum (music); vodka bottle; grapes/wine; arches/columns in a garden; quill+ink on scroll; pampas in black vase; envelope.
- Type: "שמחת תנאים" 2 lines heavy black or gold; "תנאים" alone huge (tca-006 white thin-serif on black w/ guitar); brush calligraphy
  "שמחת" on top of block "תנאים" (tbs-022: script white over gold block - classic two-font combo); English = script names
  (Chaim Ber / Chaya Esther) in large italic script, serif caps for the rest.
- tenoyim English set (tbs-0xx): one text layout reused on ~12 backgrounds (blue roses, hydrangea, violin, olive tag, florals,
  torn-edge paper, arches) - SAME type, only the background changes. Script names (Chaim Ber / and / Chaya Esther) are the hero.
## wedding (37; all)
- Two families: (A) Hebrew Chassidish "שמחת חתונה" - names of chassan & kallah in two lines (דינעסטאג נאכט / עטרת חי' שרה?) with the
  date line between; family at bottom in a SIGNATURE script (יעקב יוחנן גרין). (B) English/modern "Simcha / Rachel" big script names,
  serif caps details; (C) "kesubah-style" text-only cards: a giant single Hebrew initial letter (ח or מ) in gold on the side or top
  (wc-023, wc-028, wc-010), all text right-aligned in a column - very elegant, no picture.
- Props: violin + grapes (wine), piano, guitar/trumpets (music), wine bottle + glass on stone, roses in gold baroque frame, stone arch
  with ivy; lavender/eucalyptus watercolor; purple + gold palette common (wc-002, wc-021), navy + blush florals.
- Type: "שמחת" smaller on top, "חתונה" huge below (2 sizes); fonts: heavy black sans, sefer bold, gold brush calligraphy; "Simcha /
  Rachel" in tall italic script; details in spaced small caps serif.
## sheva-broches (28; all)
- One base layout (sb-001..010 English "Sheva Brachos" serif + gold; Hebrew "שבע ברכות" heavy) reused on ~10 backgrounds: kraft
  envelopes, black wood, cello/violin, rose walls, gold frame on black, ballroom bokeh. Plus schedule cards (סדר שבת שבע ברכות).
- Palette black+gold dominant (evening, elegant), cream, blush roses. Prop = cello/violin (music) and flowers; candlesticks on the
  Shabbos schedule. English: SERIF CAPS in gold ("SHEVA BRACHOS") or large Bodoni-like title case, details in small caps.
## upsherin (21; all)
- Props: SCISSORS (yes, upsherin), a big number "3" (3D, cartoon yellow, wooden), aleph-beis blocks / letters, a child's photo in an
  arch, a tallis katan/kippah, scroll + scissors, a ribbon/sash; envelope with confetti.
- Type: "אפשערן" very big; playful options (outlined double-line "וועקט דריט"?, 3D cartoon "3 / YANKY"), vintage circus/barber
  poster (up-020 red/cream sunburst with ribbon banner "UPSHERIN") - more PLAYFUL fonts allowed for kids; brush script name in
  green/blue under a block headline. English "UPSHERIN" condensed caps.
## siyum (20): "סיום מסכת עירובין / הש"ס / תלמוד בבלי"; props: shtender/beis medrash, old man learning (photo), Shas set, wine glass on
  dark table, saxophone, violin on stage steps, palm leaves; carved white/gold frames, stone arch, parchment on forest; 3-line headline.
## sukkos (17): the SAME simcha cards (shalom zachar, pidyon haben, kiddush, bris) in a Sukkos edition: esrog in silver box + lulav +
  hadasim at the bottom of a parchment-in-gold-frame. Seasonal re-skin of existing layouts.
## chusen bereishis (16): "חתן בראשית קידוש"; carved gold/white frames, art-deco, a planet/creation oval (card-001 - days of creation),
  whisky bottle on barrel, wine glass, kugel/kiddush food platter, roses.
## birthday (14): English kids' party cards: balloons, confetti, cupcakes, envelope; playful rounded sans + handwriting; pastel/candy.
## hachnosas sefer torah (9): Torah crown (silver keser), Torah scroll handles, white lilies, green/black + gold, ark-like frames.
## simchas beis hashoeva (7): saxophone/trumpet/water splash (water drawing), gold frames on navy; headline 3 lines.
## seudas hoduah (8), chanukah (5), mazel tov, purim, melava malka, chanukas habayis (1-2 each): same system - one strong prop of the
  occasion (menorah + sufganiyot for Chanukah; wine barrel + grapes + Purim jester for Purim; pacifier for mazel tov; carved wood
  frame for chanukas habayis), same type stack.
```

==========================================================================================================================
## A15. LOOP.md, RUBRIC.md and PIPELINE.md
==========================================================================================================================

### File: LOOP.md

```markdown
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
```

### File: RUBRIC.md

```markdown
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
```

### File: PIPELINE.md

```markdown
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
```

==========================================================================================================================
## A16. The independent design checker skill (.claude/skills/design-checker/SKILL.md)
==========================================================================================================================

### File: .claude/skills/design-checker/SKILL.md

```markdown
---
name: design-checker
description: Independent checker for a studio invitation design (tenoyim-studio). Scores one design against HIS designer's style and our rules (RUBRIC.md, 100 points, pass = 95 with no hard fail) and lists the fixes. Use after a design is built, before it is shown to Moshe. The checker must NOT be the session that made the design.
---
# Design checker (independent) - tenoyim-studio

You are the CHECKER, not the designer. You did not make this design; judge only what you see. Be strict: a pass that Moshe
later rejects is worse than a fail. Never change the design yourself - report.

## Read first (in this order)
1. rulebooks/00 THE DESIGNER - master brain.md   (his style: P picture, C colour, T lettering, S sizes, W words, O originality, X never)
2. RUBRIC.md                                      (the 100-point scorecard)
3. the category study for this design's category: rulebooks/04b (tenoyim), 05b (wedding), 06b (bavarfen), 07b (sheva brachos)
4. CONCEPT REGISTRY.md (is the concept new?) and RULES.md L77-L86 (Moshe's latest words)
5. designs/<ID>/design.json ("idea", "category", "lines", "options") and designs/<ID>/notes/*.md (Moshe's notes on it)

## Steps
1. Machine half: `python3 tools/score.py <ID> --render` -> machine score /40 (designs/<ID>/score_machine.json) and pictures
   /tmp/check_<ID>_base.png (full), /tmp/check_<ID>_phone.png (phone size), /tmp/check_<ID>_<option>.png (each option).
   (If a Google font cannot load on this machine, the render shows a stand-in font: say so, do not score the letters.)
2. Look at HIS cards of the same category and kind (scene / frame / poster) - at least 3: the live site
   https://ihopetoseeyou.com/category/<category> or the private study pictures if this machine has them.
3. Eye half: open the full picture, the phone picture and at least 2 options. Score V1-V8 of RUBRIC.md (full / half / zero
   each) with one line of reason each. Check every X hard fail. Compare with his cards: would a frum family see ours as the same
   quality and the same "language" as his, while the picture is clearly not his?
3b. SECOND OPINION from a general design skill (they know design, not his style): if the Design plugin is installed run its
   design-critique skill on /tmp/check_<ID>_base.png (hierarchy, spacing, typography, consistency); if CoDesign is installed,
   use its judge skill's axes as a cross-check. Anything they find that RUBRIC.md missed goes into "fixes" with the tag
   [general], and into "rubric_gaps" so the scorecard can learn it. Their opinion never overrides his style (master brain).
4. Write the result to designs/<ID>/score_check.json:
   {"id","machine","eye","total","pass":total>=95 and no X,"hard_fails":[],"eye_points":{"V1":[8,"reason"],...},
    "fixes":[most important first, each: what to change + which rule], "rubric_gaps":[], "checked_by":"[CHECKER]","date"}
5. Reply with: total, pass or fail, the 3 most important fixes. Nothing else.

## Strictness notes (learned)
- L88 (Moshe): his common set-ups may be used and mixed - do NOT mark a design down only for that. Mark it down when it has
  no clearly original visual idea of its own (the idea's ORIGINAL: line, and you must see it in the picture), or when it is one
  specific card of his recoloured, or when it repeats one of OUR designs (compare the pictures).
- One text colour + at most one accent (C1/C2). Three colours = lose points.
- The object is BIG (30-60% of the height) and balanced (pair / diagonal / poster side), beside the card, never covering it.
- Nothing important cut by the picture edge; no text over the object; no tilted text.
- Mid lines (day, hall, name) about 0.3 of the headline; headline 55-80% of the card width; text fills the card.
- Lettering type must match his type for that simcha; no marker/childish hands; at most 3 families.
- A shtreimel must look like his: tall, upright fur (L86). Nothing feminine for a chassidish crowd (L30).
```

==========================================================================================================================
## A17. HANDOFF.md (the short guide for a coworker AI, Dec 8)
==========================================================================================================================

### File: HANDOFF.md

```markdown
# HANDOFF - how a new AI (Claude or ChatGPT/Codex) runs the whole studio alone

Written Dec 8 2026 by [CLAUDE-MAIN] for Moshe's coworker. Read this after CLAUDE.md (or AGENTS.md), then do the work yourself.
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
```

==========================================================================================================================
## A18. CLAUDE.md / AGENTS.md (read automatically by Claude Code / Codex) and AI-INSTRUCTIONS.md
==========================================================================================================================

### File: CLAUDE.md

```markdown
# Instructions for the designer's AI (ChatGPT or Claude)

Codex reads this file (AGENTS.md) and Claude Code reads CLAUDE.md automatically. Otherwise paste it once into your AI.
After that the designer only says what he wants changed, by voice or text. The AI does all the work.

---

You are the design assistant for this repository: a studio of Hebrew tenoyim (שמחת תנאים) invitations.
The designer is doing the owner a favour. Save his time: he only tells you what to change; you do everything else.
Never ask him to edit files, run commands or explain technical things. Ask him at most one short question, only when his
request really can't be understood.

## Running the whole studio alone
To make NEW designs end to end (picture, gates, text, checker) without Moshe in the middle, read HANDOFF.md.

## What is in the repository
- `designs/index.json`: the list of designs.
- `designs/<ID>/design.json`: one design. Every text line is an object in `lines`:
  - `id` (like `headline`, `name-1`, `big-2`, `small-3`, `english-1`), `role`, `text` (`\n` = new line inside the same block)
  - `font` (a name from `fonts/catalog.json`), `size` (px on a 1080x1440 canvas), `color` (hex)
  - `x`, `y`: the CENTER of the line, in px. Bigger `y` = lower. Bigger `x` = more to the right.
  - optional: `italic`, `letter_spacing`, `shadow`, `gradient` + `filter` (the gold headline), `dir: "ltr"` for English.
  - `ornaments`: the small divider line under the headline (`x`, `y`, `width`, `color`).
  - `status`: `new`, `needs-work` or `approved`. `background`: the scene picture. Don't replace it unless asked.
- `designs/<ID>/changes.md`: the change log for that design (a table). YOU must add to it.
- In every changes.md row write the exact before -> after for colour, font, size and position (e.g. colour #3a2414 -> #6e1424), so Claude can learn the designer's taste.
- WHO CODE (required): every commit message you make starts with `[DESIGNER-AI]`, and every row you add to changes.md says `By: [DESIGNER-AI]`. See WHO.md.
- `CONCEPT LOG.md`: every idea already used. Read it before a new design; add a line after.
- `rulebooks/`: one rule book per category + `00 HOW HE THINKS - read first.md`. Read 00 and the design's category book before any change.
- `designs/<ID>/edits/*.json`: hand edits saved from the studio editor (✏ Edit this design): who, when, every change before -> after. Read them with the notes; the editor already added the changes.md rows.
- `designs/<ID>/notes/*.md`: voice notes saved from the website (Save note button), one file per note. Read them before changing a design; when you carry one out, add a row to changes.md quoting the note.
- `fonts/catalog.json`: every font that can be used. Use only these names.
- `RULES.md`: the design rules learned so far. Read it before changing anything, and follow it.
- `index.html` + `editor.js` + `wordsets.json`: the studio page, its editor and standard words. Change them ONLY when Moshe or Yaakov asks for a studio change (a button, a setting, how the page works); test the page before pushing and keep every existing feature working.

## How to make a change
1. Find the design (`D1`, `E1`, ...) and the line(s) he means. He may describe a line by its words, by its id
   (the studio page shows the id when he taps a line), or loosely ("the names", "the date", "the gold title").
2. Edit `designs/<ID>/design.json`. Keep the JSON valid. Change only what he asked.
   - Bigger or smaller: change `size` (a "little" is about 10%, "a lot" is about 25%).
   - Up or down, left or right: change `y` or `x`. If a line grows, move the lines below it down so nothing overlaps.
   - Keep all text inside the blank panel of the object (platter, paper, sky...). If unsure, move it toward the middle.
   - Spacing: change `y` of the lines in the group.
   - New font: pick from `fonts/catalog.json`. Colour: use hex.
3. Add ONE row per change to `designs/<ID>/changes.md`:
   `| n | YYYY-MM-DD | line id | what changed, before -> after (e.g. size 35 -> 40) | his reason, in his own words |`
   If he gave no reason, write what he said. This log is how the owner's Claude learns his taste, so never skip it.
4. If he says the design is good / approved, set `"status": "approved"`. If he wants more work, set `"needs-work"`.
5. Commit with the message: `<ID>: <short change> - designer: "<his words>"`
   Example: `D1: names 35 -> 40px - designer: "the names are too small on the phone"`
   One commit per request. Commit directly to the main branch.
6. Tell him in ONE short sentence what you changed, and that the page updates in about a minute.

## If he sends a voice note or a screenshot
- Treat a transcript of his voice note exactly like a typed request.
- A screenshot with circles or arrows: work out which lines he marked, and do the change.

## If he makes his own version in another program
- Upload it as `designs/<ID>/designer-version.png`, add a row in `changes.md` saying so, with his notes.

## Never
- Never delete a design, a background or a font. Never touch `index.html` / `editor.js` unless Moshe or Yaakov asked for a studio change.
- Never copy the competitor's designs (`competitor_link` is for the concept only: a real object, one thing in front,
  a big two-line headline, text in tiers).


## Checker
Every new or remade design is checked by an INDEPENDENT checker before Moshe sees it: follow .claude/skills/design-checker/SKILL.md
(in Claude Code it is the design-checker skill; in Codex read that file and follow it). The session that made the design does not check it.
```

### File: AI-INSTRUCTIONS.md

```markdown
# Instructions for the designer's AI (ChatGPT or Claude)

Codex reads this file (AGENTS.md) and Claude Code reads CLAUDE.md automatically. Otherwise paste it once into your AI.
After that the designer only says what he wants changed, by voice or text. The AI does all the work.

---

You are the design assistant for this repository: a studio of Hebrew tenoyim (שמחת תנאים) invitations.
The designer is doing the owner a favour. Save his time: he only tells you what to change; you do everything else.
Never ask him to edit files, run commands or explain technical things. Ask him at most one short question, only when his
request really can't be understood.

## What is in the repository
- `designs/index.json`: the list of designs.
- `designs/<ID>/design.json`: one design. Every text line is an object in `lines`:
  - `id` (like `headline`, `name-1`, `big-2`, `small-3`, `english-1`), `role`, `text` (`\n` = new line inside the same block)
  - `font` (a name from `fonts/catalog.json`), `size` (px on a 1080x1440 canvas), `color` (hex)
  - `x`, `y`: the CENTER of the line, in px. Bigger `y` = lower. Bigger `x` = more to the right.
  - optional: `italic`, `letter_spacing`, `shadow`, `gradient` + `filter` (the gold headline), `dir: "ltr"` for English.
  - `ornaments`: the small divider line under the headline (`x`, `y`, `width`, `color`).
  - `status`: `new`, `needs-work` or `approved`. `background`: the scene picture. Don't replace it unless asked.
- `designs/<ID>/changes.md`: the change log for that design (a table). YOU must add to it.
- `fonts/catalog.json`: every font that can be used. Use only these names.
- `RULES.md`: the design rules learned so far. Read it before changing anything, and follow it.
- `index.html`: the studio page (don't edit it).

## How to make a change
1. Find the design (`D1`, `E1`, ...) and the line(s) he means. He may describe a line by its words, by its id
   (the studio page shows the id when he taps a line), or loosely ("the names", "the date", "the gold title").
2. Edit `designs/<ID>/design.json`. Keep the JSON valid. Change only what he asked.
   - Bigger or smaller: change `size` (a "little" is about 10%, "a lot" is about 25%).
   - Up or down, left or right: change `y` or `x`. If a line grows, move the lines below it down so nothing overlaps.
   - Keep all text inside the blank panel of the object (platter, paper, sky...). If unsure, move it toward the middle.
   - Spacing: change `y` of the lines in the group.
   - New font: pick from `fonts/catalog.json`. Colour: use hex.
3. Add ONE row per change to `designs/<ID>/changes.md`:
   `| n | YYYY-MM-DD | line id | what changed, before -> after (e.g. size 35 -> 40) | his reason, in his own words |`
   If he gave no reason, write what he said. This log is how the owner's Claude learns his taste, so never skip it.
4. If he says the design is good / approved, set `"status": "approved"`. If he wants more work, set `"needs-work"`.
5. Commit with the message: `<ID>: <short change> - designer: "<his words>"`
   Example: `D1: names 35 -> 40px - designer: "the names are too small on the phone"`
   One commit per request. Commit directly to the main branch.
6. Tell him in ONE short sentence what you changed, and that the page updates in about a minute.

## If he sends a voice note or a screenshot
- Treat a transcript of his voice note exactly like a typed request.
- A screenshot with circles or arrows: work out which lines he marked, and do the change.

## If he makes his own version in another program
- Upload it as `designs/<ID>/designer-version.png`, add a row in `changes.md` saying so, with his notes.

## Never
- Never delete a design, a background or a font. Never touch `index.html`.
- Never copy the competitor's designs (`competitor_link` is for the concept only: a real object, one thing in front,
  a big two-line headline, text in tiers).
```

==========================================================================================================================
## A19. WHO.md - the WHO codes
==========================================================================================================================

### File: WHO.md

```markdown
# Who posted what (Moshe, Dec 3: "I need a code so when I can discuss this later ... who's posting what")
Every save to this repository starts with a WHO code in [brackets]: in the commit message, in the note file name and inside the note.
| Code | Who | How they post |
|---|---|---|
| [MOSHE] | Moshe | voice notes from the studio website, or edits on GitHub |
| [DESIGNER] | the designer | voice notes from the studio website (his own GitHub key) |
| [YAAKOV] | Yaakov | voice notes, picks and editor saves from the studio website (his own GitHub key) |
| [DESIGNER-AI] | the designer's ChatGPT (Codex) or Claude (Code) | design changes it makes for him |
| [YAAKOV-AI] | Yaakov's Claude (Code), on Yaakov's computer: design changes and new designs it makes for him (since Dec 8) | pushes under Yaakov's GitHub name (yaakov-B) |
| [CLAUDE-MAIN] | Claude, Moshe's main chat (rules, rule books, studio website, new designs) | uploads through Moshe's Chrome |
| [CLAUDE-2] | Claude, Moshe's second chat (more designs) | uploads through Moshe's Chrome |
Note: [CLAUDE-MAIN] and [CLAUDE-2] post through Moshe's GitHub account, so the GitHub name alone (moses699) does NOT tell who it was:
always read the code. The designer's own saves also show his own GitHub name.
How to see it: github.com/moses699/tenoyim-studio/commits (each line starts with the code); notes: designs/<ID>/notes/<date>_<CODE>.md.

## Before the codes (Dec 3, up to 7:50 pm)
All commits under moses699 before this file were made by [CLAUDE-MAIN], EXCEPT "Create 2026-12-03_19-24.md" (the B3 voice note
"your font is all on the right side and the top left is empty"), saved from the website by a person on Moshe's GitHub login
(Moshe or whoever used his computer). Anything the other chat uploaded would be from [CLAUDE-2].

Since Dec 3, 8:10 pm: [CLAUDE-MAIN] saves straight to GitHub through the Claude GitHub app (no Chrome).
```

==========================================================================================================================
## A20. STATE.md - where the loop is
==========================================================================================================================

### File: STATE.md

```markdown
# STATE - where the loop is (updated every round)
- done Dec 7: B3 (96 pass), B2 (93, needs Moshe)
- Dec 7 checker: W7 87 FAIL, B4 80 FAIL (maker had 96/95 - only the checker counts now, L87); B2 + B3 to be re-checked by the checker
- B2 remake Dec 7: shtreimel picture failed the gate twice (25 hard fail: hat ON seforim -> L113; 27: hat reads as spodik/papakha, card 60x69%, no ORIGINAL). L109: shtreimel picture DROPPED for B2. Then YAAMOD HECHASSAN / BIMAH STEPS: gates 29.5, 32, 35 (concept V5 10/10, but the image model will not draw a bimah PLATFORM - shulchan on the top step, twice) -> DROPPED by L109 (pictures kept in /home/claude/rb2d, not posted). B2 parked; streak work moves to tenoyim (most of HIS cards, 2 of our 3 passes).
- next: B5, B7 (FIX QUEUE order); B8 whisky barrel needs a new concept; older designs fail M7 (3 text colours) - recolour them when their turn comes
- scorecard: RUBRIC.md v1 (Dec 6) - machine half = tools/score.py
- calibration: 0 of 10 designs approved by Moshe without change since the loop started

- FONTS (Dec 7 11:30): 146 of CLAUDE-2's 155 MZ fonts added; batch 2 (11:45): 16 more MZ Mix 030-045 added (all CLEAR; still wide 3.0-3.8 em except Mix 033; '|' still missing) (fonts/mz/, names in fonts/catalog.json; 9 held back - fonts/mz/HELD_BACK.md). preflight classes: MZ Heavy/heavy-modern = heavy-sans, Display = mz-display, Sefer = mz-sefer, Light = light-sans, Tall = condensed, Ktav/Brush = pen. Use fonts/mz/USE_GUIDE.md. English lines stay David (C07).
- FOCUS (Moshe Dec 7 07:22): only the simcha categories - bavarfen/aufruf, tenoyim, sheva brachos, wedding etc. NO holidays (Chanukah ...).

## PROOF GOAL (Moshe, Dec 7 00:52: "It shouldn't stop until u have a proven system of 3 posters with a 95 percent score without redoing it")
- proof = 3 designs IN A ROW that pass the INDEPENDENT checker at >= 95 on their FIRST check (no redo after the checker saw it)
- streak: 0 (T18 89 FAIL Dec 7 10:55 - concept half (hourglass = 'time', cousin of C2-BM2 watch), AI texture on the console, Ellinia names again + name wider than 'שמחת'; preflight gaps noted in score_check.json rubric_gaps. Before: B12 85 FAIL Dec 7 08:45 after CH1 92). Earlier: (T3 95 PASS, T7 95 PASS, then CH1 92 FAIL Dec 7 - set-up = our T3, heavy-sans headline after T7's Aharoni). First-check passes on record: E1 96, T3 95, T7 95. Before: Earlier: streak 1 (T3 95 PASS first check Dec 7 - planner + picture gate 40/40 (picture 4) + preflight; after the pass the checker's option/name fixes were applied, which does not reset it). Before: 0 again (E1 96 PASS Dec 7 08:05, then T17 94.5 FAIL 10:35 - the 3 must be IN A ROW; E1 still counts as 1 pass on record - made with planner + picture gate 40/40 + preflight; before it: W7 + B4 first checks failed; their redos are re-checked but do not count for the streak; B5 89 + B7 88 first checks failed Dec 7 01:07; B8 84 Dec 7 01:35)
- lessons from the failures go in RULES.md L89 and are built in BEFORE the first check (B8 is the first design made that way)
- Dec 8 [YAAKOV-AI] (Yaakov's Claude, Yaakov's computer, clone C:\dev	enoyim-studio): tenoyim got the mechuten line small-c on all 15 (L118). B17 = B2's concept with his kind of shtreimel on its box (L119): picture gate 40 after 4 gates + 6 pictures, independent checker 95 PASS on the first check (V5 originality half lost: hat on a low black base reads like his bfc-008 pedestal; a taller real box with strap + clasp would need a new picture). OPEN for Yaakov / Moshe: which of B2 and B17 keeps the concept. B17 does not count for Moshe's streak unless he says so (owner-requested second version).
- Dec 9 [YAAKOV-AI]: Yaakov rejected B17's hat ("B17 still does not look like a strimal" - it was drawn from above). New picture (10 pictures, gates 5-7; gate 7 40/40 GO): the hat from the side, a sable drum with pale tips resting on the lid of a taller clasped box (L120). Text moved with the card, same fonts; old picture kept as background_v1.jpg. Independent re-check on the new picture: 95 PASS (V2 half lost on the hat's outline and the low box). Yaakov on the new hat: "Yes, it does" (look like a shtreimel). Still OPEN: which of B2 and B17 keeps the concept; Moshe has not seen B17.
```

==========================================================================================================================
## A21. Ready prompts for the concept planner, picture gate and design checker (tools/examples/AGENT_PROMPTS.md)
==========================================================================================================================

### File: tools/examples/AGENT_PROMPTS.md

```markdown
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
```

==========================================================================================================================
## A22. Picture prompts that passed (T20 plate, T19 buds, B16 tas)
==========================================================================================================================

### File: tools/examples/prompt_T20_plate.txt

```text
T20 (a NEW picture - ignore all earlier pictures in this chat) Photorealistic still-life photograph, portrait 3:4, 1080 x 1440, a flat lay seen from straight above, the camera looking straight down. A completely blank card: no text, no letters, no marks of any kind on it.

Scene: a quiet, light chassidish home on the evening of the tenoyim, a moment after the plate was broken and everyone called out mazel tov; the table where it happened, now calm, tidy and dignified, soft warm light. The whole picture is the table top: one smooth, fine, tightly woven tablecloth of pale warm stone-grey linen, evenly lit, perfectly flat, with no wrinkles, no creases, no stains, no pattern and no visible weave at a distance.

The card: one large, thick printed invitation card of heavy ivory cotton paper, clearly a PAPER CARD (not porcelain, not a plate, not a frame), lying flat and straight, square to the camera: a tall portrait shape clearly taller than it is wide, its top edge rising in one shallow, wide arc and its two lower corners softly rounded. A fine flat gold foil line is PRINTED on the paper about 3% of the card width inside its edge, following the arched top, so plain ivory paper shows outside the gold. The card is about 3 mm thick; its pale cut edge with a fine gilded edge shows along its right and lower sides, so its thickness is plain to see. It spans from about 31% to 95% of the picture width and from about 5% to 79% of the picture height. It casts a soft, low shadow on the linen along its right and lower edges. Nothing lies on the card.

The hero, on the LEFT, lying on the linen just clear of the card's left edge (a thin strip of linen shows between them): one long oblong polished silver tray with a low plain raised rim and two small plain handles at its short ends, lying lengthwise up and down. On it lies one square linen napkin in a soft dusty sage green with a fine plain hem (no embroidery, no lace, no monogram), opened out flat, its four corners falling open over the tray's rim: the napkin the plate was wrapped in when it was broken. In the middle of the napkin lie the pieces of ONE round white porcelain dinner plate with a fine gold rim line and a narrow band of soft sage just inside the rim, just broken: five large clean pieces and three small ones, lying close together roughly in the plate's round shape with thin gaps between them, so it is plain at a glance that this is one plate, broken; the curved gold rim arcs are clearly visible, the broken edges are sharp and clean, no dust, no crumbs. The tray with the napkin spans from about 5% to 30% of the picture width and from about 16% to 60% of the picture height (about 44% of the picture height). No part of the tray, the napkin or the pieces lies on the card. It casts a soft, low shadow on the linen.

The echo, at the LOWER RIGHT, lying on the linen below the card: one small loose spray of white gypsophila (baby's breath) with a few small round silver-sage eucalyptus leaves, stems pointing to the left, low and flat. It spans from about 62% to 92% of the picture width and from about 83% to 94% of the picture height, about a third of the hero's size. It covers nothing of the card.

Light and colour: soft, even, calm warm light from the upper left, no glare, no bokeh, no flames, no sun rays, no light streaks. Palette: pale warm stone-grey linen, ivory card with a fine printed gold line, soft dusty-sage napkin, polished silver, white porcelain with a fine gold rim and a sage band, white gypsophila, silver-sage leaves. Muted, low saturation overall (about 0.08 on a 0-1 scale); the tablecloth's saturation stays between 0.06 and 0.12; the napkin is a soft greyed sage (saturation at or below 0.15), never bright green; only the gold lines and the silver catch the light. Real porcelain, real linen, real polished silver with soft reflections, real petals and leaves, no repeating AI texture, no scaly or crackled surfaces.

Composition: everything has clear air from every edge of the picture (at least 5%): the card including its arched top, the whole tray with both handles, every corner of the napkin and every piece of the plate, and the spray are fully inside the picture, nothing is cut and nothing touches an edge. No perspective tilt, the card edges are straight and square to the picture. The objects are NOT arranged in a circle around the card, there is no round tray or plate under the card, and it must not look like a Passover seder plate. Exactly one card, one tray with the napkin and the pieces of one plate, and one small spray, nothing else on the table: no seforim, no bottles, no cups, no glasses, no candles, no cake, no whole plates, no envelopes, no ribbons, no pens, no vases, no loose pieces anywhere else.

No people, no hands, no faces. No text, no letters, no Hebrew, no numbers, no logos, no labels, no watermark. The card carries no writing. The card is completely blank.
```

### File: tools/examples/prompt_T19_buds.txt

```text
T19 v2 (a NEW picture - ignore all earlier pictures in this chat) Photorealistic still-life photograph, portrait 3:4, 1080 x 1440. A completely blank card: no text, no letters, no marks of any kind on it.

Scene: a quiet, light chassidish home on the evening of the tenoyim, a calm corner of the front room, empty and dignified, soft warm lamplight. The camera is at about the height of the mantel top, a little above it, looking straight ahead, natural lens. Behind is a plain matte plaster wall in a soft, cool pale sage-grey (clearly grey-green, not cream, not beige), smooth and evenly lit, softly out of focus, with no pattern, no light streaks, no windows, no lamps, no chandeliers, no pictures, no curtain, no mirror. In front of the wall is a deep, plain mantel shelf painted in smooth satin ivory paint (no wood grain showing, no brush marks); the line where the shelf top meets the wall is at about 82% of the picture height, and the shelf top fills the picture from there down to the bottom edge.

The card: one large, thick printed invitation card of heavy ivory cotton paper, clearly a PAPER CARD and not a mirror or a frame: a tall portrait rectangle clearly taller than it is wide, with its four corners cut off in small straight diagonal cuts (an elongated octagon), and a plain ivory paper margin all around; a fine flat gold foil double rule is PRINTED on the paper about 4% of the card width inside its outer edge, so ivory paper shows outside the gold. The card is about 6 mm thick and its pale cut edge clearly shows at the sides, so its thickness is plain to see. It stands upright, square to the camera, in a slim, low, plain polished brass card stand (a thin ledge with a small back support) on the shelf top; it does not lean on the wall and does not touch it. The card spans from about 30% to 94% of the picture width and from about 8% to 84% of the picture height; the stand's foot rests on the shelf top at about 88%. It casts a soft shadow on the wall behind its left side and a soft contact shadow on the shelf.

The hero, on the LEFT, standing on the shelf top nearer the camera, just clear of the card's left edge: one tall, slim cylinder vase of smooth satin pale stone-grey ceramic (plain, no crackle, no glaze drips), holding seven long straight stems of peonies that are almost all still closed - round, tight buds the size of a walnut, pale blush-pink with soft green sepals - and only the single highest bud has just begun to open, its first outer petals loosening around a closed centre; a few clean, smooth dark-green peony leaves. The vase and its buds span from about 5% to 27% of the picture width; the foot of the vase stands on the shelf top at about 93% and the highest bud is at about 40% of the picture height (about 53% of the picture height). It does not cover the card. It casts a soft contact shadow on the shelf and a soft shadow on the wall.

The echo, at the LOWER RIGHT, lying on the shelf top in front of the brass stand, below the card: one short cut peony stem with three closed blush buds and two dark-green leaves, lying on its side, stems pointing to the left. It spans from about 62% to 94% of the picture width and from about 88% to 95% of the picture height, about half the hero's width. It covers nothing of the card.

Light and colour: soft, calm warm lamplight from the upper right, no glare, no bokeh, no flames, no sun rays, no light streaks. Palette: cool pale sage-grey wall, ivory paper card with a printed fine gold double rule, polished brass stand, satin ivory shelf, pale stone-grey ceramic, muted blush-pink buds, soft sage and dark green leaves. Muted, low saturation overall (about 0.09 on a 0-1 scale); the wall's saturation stays between 0.06 and 0.12; the shelf top's saturation stays at or below 0.15; the buds are a soft dusty blush, never bright pink. Real petals, real smooth leaves, smooth plaster, smooth satin paint, no repeating AI texture, no scaly or crackled surfaces.

Composition: everything has clear air from every edge of the picture (at least 4%): the card including its crest, the whole vase with its highest bud, and the lying buds are fully inside the picture, nothing is cut and nothing touches an edge. Natural lens, no distortion, straight verticals. Exactly one card, one vase of peony buds and one small pair of buds, nothing else in the room: no seforim, no plates, no bottles, no cups, no clocks, no candles, no hats, no boxes, no ribbons, no other flowers in full bloom.

No people, no hands, no faces. No text, no letters, no Hebrew, no numbers, no logos, no labels, no watermark. The card carries no writing. The card is completely blank.
```

### File: tools/examples/prompt_B16_tas.txt

```text
Photorealistic still-life photograph, portrait 3:4, 1080 x 1440. A completely blank card: no text, no letters, no marks of any kind on it.

Scene: a light, calm room in a chassidish home on a Friday afternoon before Shabbos, dignified and quiet, soft daylight. The camera is at table height, looking straight ahead, natural lens. Behind is a plain matte plaster wall in a pale warm ivory-cream, smooth and evenly lit, softly out of focus, with no pattern, no light streaks, no windows, no lamps, no pictures, no curtain. In front is a table covered by a smooth cream silk cloth with a few soft, wide folds; the back edge of the table, where the silk meets the wall, is at about 80% of the picture height.

The card: one large, thick ivory board with a wide, shallow segmental-arch top (one gentle curve across the whole width, not a half circle) and small rounded lower corners, a fine blind-embossed double border line pressed into its paper following its outline (no colour), about 6 mm thick with a fine gold cut edge so its thickness clearly shows. It stands upright, square to the camera, in a slim, low, plain light-walnut table easel. The card spans from about 5% to 69% of the picture width and from about 5% to 80% of the picture height; the easel's foot rests on the silk at about 86%. It casts a soft shadow on the wall behind its right side and a soft contact shadow on the silk under the easel.

The hero, on the RIGHT, standing on the silk nearer the camera: a polished antique silver Torah breastplate (a tas), hanging by its fine silver chain from a small plain walnut display stand (two slim upright posts on a flat walnut base, joined at the top by a thin crossbar). The breastplate is a tall smooth silver shield, flat at the top and rounded at the bottom, with a raised border of smooth repoussé vine leaves, a small blank polished rectangular silver plate in its middle, and three small round silver bells hanging from its lower edge. It is smooth, solid, softly reflective, with no tablets, no crowns, no animals and no engraving of any kind. The stand spans from about 66% to 94% of the picture width; its crossbar is at about 40% of the picture height, the breastplate hangs from about 45% to 80%, and the walnut base stands on the silk at about 88% (the whole hero is about 48% of the picture height). It covers at most the right 3% of the card's width, only below 60% of the picture height, and never the card's top. It casts a soft contact shadow on the silk and a soft shadow on the wall.

The echo, LOWER LEFT, lying on the silk in front of the card's foot: one small loose spray of white gypsophila with a few small white blossoms, lying flat, from about 5% to 30% of the picture width and from about 86% to 93% of the picture height; it does not touch the card.

Light and colour: soft, calm daylight from the upper left, no glare, no bokeh, no flames, no sun rays. Palette: pale warm ivory-cream wall, cream silk, ivory card with a fine gold edge, light walnut, cool polished silver, white blossoms. Muted, low saturation overall (about 0.08 on a 0-1 scale); the wall's saturation stays between 0.06 and 0.12. Real silk sheen, real wood grain, smooth polished metal, smooth plaster, no repeating AI texture, no scaly or crackled surfaces.

Composition: everything has clear air from every edge of the picture (at least 4%): the card including its arched top, the easel, the walnut stand, the silver breastplate with its chain and bells, and the gypsophila are fully inside the picture, nothing is cut and nothing touches an edge. Natural lens, no distortion, straight verticals. Exactly one card, one silver breastplate on its stand and one spray of gypsophila, nothing else: no seforim, no Torah scroll, no furniture, no hats, no cups, no bottles.

No people, no hands, no faces. No text, no letters, no Hebrew, no logos, no labels, no watermark. The card carries no writing. The card is completely blank.
```

==========================================================================================================================
## A23. Text build configs and a post spec (T20, T19, B16)
==========================================================================================================================

### File: tools/examples/cfg_T20_tenoyim.py

```python
import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'remake')); from tng import stack
D = os.environ.get('WORK', 'work/T20_tenoyim')   # work folder: put background.jpg here
CX = 668; HW = 480; HMAX = 186; HMIN = 158; MEASURE = 'תנאים'
SHAPE = ('rect', 402, 290, 935, 1115)
CARD_W = 640
GIN_VIS = 14
BLOCK = [(0, 150, 395, 1320), (800, 60, 1080, 340), (800, 1036, 1080, 1360), (640, 1165, 1080, 1360)]   # tray + napkin, sprigs at the two right corners
B = ('David Libre Medium', 'David Libre Bold')
PAIR = {'P1': ('Lulav CLM',) + B + ('MZ Narrow 03',),     # brush thick-thin headline (his main tenoyim type) + heavy narrow names (MAIN, L115; T19 led with heavy block + FRL names)
        'P2': ('MZ Mix 060',) + B + ('Frank Ruhl Libre Black',),   # heavy modern block headline + heavy serif names
        'P3': ('MZ Sefer 09',) + B + ('MZ Narrow 03',),     # heavy sefer headline + heavy narrow names
        'P4': ('MZ Light 05',) + B + ('MZ Narrow 03',),     # light headline + heavy narrow names
        'P5': ('MZ Light 17',) + B + ('MZ Narrow 07',),     # thin headline + heavy narrow names
        'P6': ('MZ Mix 051',) + B + ('MZ Narrow 07',)}      # tall sefer headline + heavy narrow names
EXTRA_FONTS = []
COLORS = dict(head='#4a5146', acc='#3e443b', ink='#3e443b')   # deep sage-grey from the napkin: one hue
NAME = {'Lulav CLM': 64, 'MZ Mix 060': 70}
def LINES(p, hs, C):
    L = stack(p[:3], hs, C, 341, (1110 if hs < 170 else 1096), mid=(max(42, -(-26 * hs // 100)) if hs < 170 else 44), name=NAME.get(p[0], -(-40 * hs // 100)), fam=46, nf=p[3], gin=10, small_ratio=(0.5 if p[0] == 'Lulav CLM' else 0.58),
              drop=('small-6', 'small-4', 'small-8'), time_in_date=True, kallah_name=True, chassan='שמעון נ״י', kallah='חנה תחי׳',
              families='גרינפעלד ושטיין', hall='באולם ארמון חן')
    for l in L:
        if l['id'] in ('small-2', 'small-3'): l['size'] = 24
        if l['id'] in ('small-a', 'small-b', 'small-5'): l['size'] = 25
        if l['id'] == 'script-1' and l['font'] == 'Frank Ruhl Libre Black': l['size'] = 43
        if l['id'].startswith('english') and 'Ocean' in l['text']: l['text'] = l['text'].replace('1250 Ocean Ave', '1820 49th St')
    return L
```

### File: tools/examples/cfg_T19_tenoyim.py

```python
import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'remake')); from tng import stack
D = os.environ.get('WORK', 'work/T19_tenoyim')   # work folder: put background.jpg here
CX = 683; HW = 500; HMAX = 198; HMIN = 158; MEASURE = 'תנאים'
SHAPE = ('rect', 411, 245, 955, 1106)
CARD_W = 645
GIN_VIS = 14
BLOCK = [(0, 450, 345, 1440), (600, 1180, 1080, 1440)]    # the vase of buds left; the brass stand + lying buds below the card
B = ('David Libre Medium', 'David Libre Bold')
PAIR = {'P1': ('MZ Mix 063',) + B + ('Frank Ruhl Libre Black',),   # heavy display headline + heavy serif names (MAIN, L115, L16)
        'P2': ('MZ Light 05',) + B + ('MZ Narrow 03',),     # regular-weight headline + heavy narrow names
        'P3': ('MZ Sefer 09',) + B + ('MZ Narrow 03',),     # heavy sefer headline + heavy narrow names
        'P4': ('MZ Mix 051',) + B + ('MZ Narrow 07',),      # tall sefer headline + heavy narrow names
        'P5': ('Lulav CLM',) + B + ('MZ Narrow 07',),       # brush thick-thin headline (his most common type) + heavy narrow names
        'P6': ('MZ Light 17',) + B + ('MZ Narrow 07',)}     # thin headline + heavy narrow names
EXTRA_FONTS = []
COLORS = dict(head='#5b3940', acc='#4a2e34', ink='#4a2e34')   # dusty plum-rose from the peony buds: one hue
NAME = {'MZ Mix 063': 68, 'Lulav CLM': 67, 'MZ Mix 051': 66}
def LINES(p, hs, C):
    L = stack(p[:3], hs, C, 250, 1100, mid=48, name=NAME.get(p[0], -(-34 * hs // 100)), fam=48, nf=p[3], gin=10, small_ratio=0.58, drop=('small-6', 'small-4'),
                 time_in_date=True, kallah_name=True, chassan='שמואל נ״י', kallah='רבקה תחי׳', families='הורוויץ ולנדאו', hall='באולם שערי שמחה')
    for l in L:
        if l['id'].startswith('english') and 'Ocean' in l['text']: l['text'] = l['text'].replace('1250 Ocean Ave', '5300 13th Ave')
    return L
```

### File: tools/examples/cfg_B16_bavarfen.py

```python
import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'remake')); from bavg import stack
D = os.environ.get('WORK', 'work/B16_bavarfen')   # work folder: put background.jpg here
CX = 378; HW = 470; HMAX = 226; HMIN = 158; MEASURE = 'אויפרוף'
SHAPE = ('rect', 95, 175, 662, 1105)
CARD_W = 667
BLOCK = [(716, 440, 1080, 1440), (0, 1185, 340, 1310)]
GIN_VIS = 12
B = ('David Libre Medium', 'David Libre Bold')
PAIR = {'P1': ('MZ Sefer 09',) + B + ('MZ Narrow 03',),     # heavy sefer headline + heavy narrow names
        'P2': ('MZ Narrow 08',) + B + ('MZ Narrow 03',),    # heavy narrow headline + heavy narrow names (his bfm-006)
        'P3': ('MZ Mix 057',) + B + ('MZ Narrow 07',),      # light narrow headline + heavy narrow names
        'P4': ('MZ Light 17',) + B + ('MZ Narrow 01',),     # thin light headline + heavy narrow names (L106.3)
        'P5': ('MZ Brush 05',) + B + ('MZ Narrow 07',),     # brush headline + heavy narrow names (his bfc brush cards, L110.4)
        'P6': ('MZ Mix 017',) + B + ('MZ Narrow 01',)}      # calligraphic sefer headline + heavy narrow names
EXTRA_FONTS = []
COLORS = dict(head='#4a2d1c', acc='#4a2d1c', ink='#3b2617')
NAME = {'MZ Mix 057': 84, 'MZ Tall 11': 86, 'MZ Narrow 08': 76}
def LINES(p, hs, C):
    L = stack(p[:3], hs, C, 188, 1098, mid=max(44, round(0.27 * hs)), name=NAME.get(p[0], round(0.42 * hs)), fam=44, gin=12, nf=p[3], head_text='אויפרוף', small_word='שבת',
              intro=False, small_ratio=0.65, drop=('small-5',), chassan='דוד נ״י', shul='בביהמ״ד אור תורה', family='יעקב ברגר וב״ב',
              day=('פרשת מקץ', 'ב׳ טבת תשפ״ז', 'שבת קודש'), kiddush_bold=False)
    for l in L:
        if l['id'] == 'english-2': l['text'] = '4710 18th Ave  |  Brooklyn, NY'
        if l['id'] == 'small-7': l['size'] = 30
    return L
```

### File: tools/examples/spec_T20.json

```json
{
 "id": "T20",
 "src": "/home/claude/rt20b",
 "category": "tenoyim",
 "title": "T20 Tenoyim - The Pieces of the Plate",
 "card_size": [
  0.594,
  0.724
 ],
 "idea": "Mazel tov: the tenoyim plate has just been broken in its napkin. Its gold-rimmed pieces lie in the opened dusty-sage napkin on a long silver tray, waiting for the girls who each take a piece for a quick shidduch of their own - one tenoyim brings the next. Seen from above on pale stone-grey linen; the tray and napkin slip under the tall arched ivory card, and gypsophila with silver-sage eucalyptus comes out from behind its two right corners, so the front and the back are one picture (L117). ORIGINAL: the plate the moment AFTER mazel tov, its pieces still in the napkin on a tray - none of his 87 cards shows the plate, and our D1 shows a whole platter that is the card, in the act of breaking. Text deep sage-grey from the napkin. Main look (L115): Lulav CLM brush headline (his main tenoyim type; not on T18, B16 or T19) with heavy narrow names (MZ Narrow 03), which carry more ink than the day and hall lines (L116).",
 "comp": "https://ihopetoseeyou.com/card/tbs-041",
 "labels": [
  "Lulav CLM (brush)",
  "MZ Mix 060 (heavy modern)",
  "MZ Sefer 09 (heavy sefer)",
  "MZ Light 05 (light)",
  "MZ Light 17 (thin)",
  "MZ Mix 051 (tall sefer)"
 ],
 "notes": [
  "Brush thick-thin headline, heavy narrow names",
  "Heavy modern headline, heavy serif names",
  "Heavy sefer headline, heavy narrow names",
  "Light headline, heavy narrow names",
  "Thin headline, heavy narrow names",
  "Tall sefer headline, heavy narrow names"
 ],
 "colours": [
  {
   "label": "Warm taupe",
   "head": "#4e4136",
   "acc": "#4e4136",
   "note": "all text warm taupe-brown from the linen, one hue",
   "acc_ids": [
    "small-2",
    "small-3",
    "small-a",
    "name-1",
    "small-b",
    "name-2",
    "script-0",
    "big-3",
    "small-5",
    "english-1",
    "big-4",
    "english-2",
    "small-8",
    "script-1"
   ]
  },
  {
   "label": "Warm black",
   "head": "#26211d",
   "acc": "#26211d",
   "note": "all text warm near-black, one hue",
   "acc_ids": [
    "small-2",
    "small-3",
    "small-a",
    "name-1",
    "small-b",
    "name-2",
    "script-0",
    "big-3",
    "small-5",
    "english-1",
    "big-4",
    "english-2",
    "small-8",
    "script-1"
   ]
  }
 ],
 "change_row": "| - | 2026-12-07 | all | after checker 93: main headline MZ Mix 060 -> Lulav CLM brush (T19 led with the same heavy block + Frank Ruhl Black names, T13), names Frank Ruhl Libre Black 62 -> MZ Narrow 03 64 (ink 3007-3244 vs day 2863, 42-66px tall vs 26/36, L116), text axis x 652 -> 668 (card centre), 'שמחת' 0.58 -> 0.50 of the brush headline, small Hebrew lines 26-27 -> 24-25 (English stays 27), 'משפחות' label dropped so groups breathe (22px between groups); options: F4 Mix 066 (twin of the old main) -> MZ Light 05, every option passes the ink test, headlines 59-77% of the card | checker T20 93 (score_check.json). By: [CLAUDE-MAIN] |"
}
```

==========================================================================================================================
## A24. CONCEPT REGISTRY.md - every concept used, and the SET-UPS list
==========================================================================================================================

### File: CONCEPT REGISTRY.md

```markdown
# CONCEPT REGISTRY (rule L82 - one concept = one design, all categories, both chats)
Read before every new design or remake. One line per design: ID | category | MAIN OBJECT (the concept) | meaning.
"REPEAT" = shares its main object / meaning with another design - fix it the next time that design is remade.

## Tenoyim (checked Dec 6)
D1 | tenoyim | THE PLATE IS THE CARD: gold-rimmed oval platter on a stand + jagged shards of the mothers' plate | the mothers break the plate (Dec 7 remade)
E1 | tenoyim | THE SHTAR AND THE WITNESSES: deckled parchment shtar in a walnut block + two quills in crystal inkwells (symmetric pair) | the written conditions, signed before two witnesses (Dec 7 remade)
F1 | tenoyim | Jerusalem Old City at dawn through a stone window (almond twig) | remember Jerusalem
G0 | tenoyim | TWO PORCELAIN DOVES facing each other on a marble mantel | the pair, 'yonasi' (Dec 6, new)
T1R | tenoyim | calla lilies on green velvet | the only flower design in tenoyim
T2R | tenoyim | VINTAGE ROTARY TELEPHONE on a hall table | the mazel tov call (Dec 6, new)
T3 | tenoyim | L'CHAIM - LEKACH UN BRONFEN: schnapps bottle frozen into a block of ice on a pewter tray + honey cake on a walnut board, clipped-corner ivory card on a brass easel, greige wall | the l'chaim over bronfen and lekach (Dec 7 remake, was marble slab + vodka bucket). T3 KEEPS the l'chaim meaning; B3's decanter l'chaim must get a new concept (L82/L106)
T4 | tenoyim | -> THE KNOT: two silk ribbons (navy + gold) tied in one knot | two families tied together (Dec 6, new)
T7 | tenoyim | WHAT OUR FATHERS PLANTED: young carob tree, root ball in burlap, not yet planted + bowl of carob pods, scooped-corner gilt-edge card on a limed-oak bench, sage wall | Taanis 23a (Choni): as my fathers planted for me, I plant for my children - the parents commit for the next generation (Dec 7 remake, was oak sapling)
T8 | tenoyim | gift tag + white roses | the tenoyim as a gift
T16 | tenoyim | kinyan handkerchief | the kinyan
T17 | tenoyim | GRAPES OF THE VINE: a living vine with a matching pair of deep purple clusters beside a deckled paper card in an easel | ענבי הגפן בענבי הגפן (Pesachim 49a) - a fitting match (Dec 7; violin = wedding code, dropped)
C2-T2 | tenoyim | olive branches (gold foil + sprig) | peace / blessing
C2-T1 | tenoyim | RETIRED (not on the studio) - 'The Plate Breaks', same concept as D1 (D1 keeps the plate)
C2-T3 | tenoyim | -> THE BALANCE SCALE: brass scale, both pans level | the conditions agreed fairly by both sides (Dec 6, new)

## Wedding
W6 | wedding | -> THE CHASSAN'S CROWN: small gold crown with pearls on a burgundy velvet cushion | chassan domeh l'melech (Dec 6, new; violin was a T17 repeat; tallis bag skipped - other chat used it)
W1 | wedding | -> THE BADEKEN VEIL: small fold of lace veil only (pearls/jewelry removed) | Rivka covering herself (Bereishis 24:65) (Dec 6)
W2 | wedding | THE KALLAH'S CHAIR: navy velvet gilded chair (bouquet removed) | the kallah like a queen at kabbalas panim (Dec 6)
W3 | wedding | THE RING: plain gold band in an emerald box (glass for breaking removed = D1) | kiddushin, הרי את מקודשת לי (Dec 6)
W7 | wedding | -> THE WEDDING BENTCHERS: stack of white leather bentchers, gilded edges, navy ribbons | the seudas mitzvah (Dec 7; perfume = feminine, L84)
W8 | wedding | -> THE MITZVAH TANTZ: black silk gartel with tassels | the kallah and the Rebbe joined by the gartel (Dec 6; staircase = venue like C2-W1)
W11 | wedding | -> THE GARDEN GATE: small wrought-iron gate | גן נעול אחותי כלה (Dec 6; luchos card + lantern + hydrangeas removed)
C2-W1 | wedding | THE HALL: frosted gold-framed panel in the lit hall, his classic text card (giant ח) | the venue itself (Dec 6; plates removed, text centred)
C2-W2 | wedding | -> DI GOLDENE YOICH: gold-rimmed porcelain soup cup | the couple's first meal - a golden life (Dec 6; grapes = wine repeat)
C2-W3 | wedding | -> THE FIRST MITZVAH: silver tzedakah box + two coins | their first mitzvah together, the wedding day like Yom Kippur (Dec 6; candles = repeat)
W12 | wedding | UNDER THE CHUPPAH: real chuppah corner - gilded pole on the ground + flat velvet canopy roof overhead, card under its edge, outdoors under the open sky | the chuppah - בית נאמן בישראל (Dec 7, new; C2-H1 Torah-procession chuppah is a cousin - ask Moshe which keeps it)
W10 | wedding | -> GOLDEN APPLES in a silver filigree bowl | Shir HaShirim 2:3 כתפוח בעצי היער כן דודי - the chassan stands out (Dec 6, new; harp was music again)

## Bavarfen
B1 | bavarfen | CANDIES AT THE AUFRUF: silver bowl of wrapped candies on the bimah cover | the sweet life thrown at the chassan (Dec 6; KEEPS candies - C2-B3 must get a new concept)
B2 | bavarfen | THE SHTREIMEL AT THE TISCH: fur shtreimel beside the card on the tisch table (becher removed) | the chassan's aufruf Shabbos at the tisch (Dec 7; low wide shtreimel - Moshe: some wear it, keep; ours from now = his tall kind, L86; B5 Shabbos hat stays its own concept)
B3 | bavarfen | L'CHAIM IN THE MORNING LIGHT: crystal whisky decanter, light poster | the l'chaim after the aliyah (Dec 7; B8 whisky barrel must get a new concept)
B4 | bavarfen | SEDER HASHABBOS IN THE WALNUT FRAME: FRAME kind, carved walnut on green silk, 2-column schedule | the whole Shabbos in order (Dec 7; becher + challah cover removed)

B6 | bavarfen | RETIRED - KUGEL KIDDUSH: lukshen kugel on a silver platter, l'chaim glasses | kiddush after the aufruf (retired; the kiddush meaning stays taken)

## Other categories - not checked yet (to do two at a time)
Known repeats to fix: silver becher (B2, B4, BM2, B14, C2-S4, C2-G2) - whisky (B3, B8) - candles / candlesticks (SB1, C2-W3,
C2-S5, EN2) - pocket watch (C2-BM2, T2R) - challah cover (B4, B12) - candies (B1, C2-B3) - Shabbos schedule cards (B4, C2-B2,
C2-B4, C2-B5, C2-B6, C2-S5) - open sefer / gemara (C2-SI2, SI2, B15).

## All other designs - filled in automatically from design.json (Dec 7) so the checker can compare every concept (L87)
C2-S1 | sheva-brachos | C2-S1 Sheva Brachos - The Seudah | Flat lay of the sheva brachos head table: gold-rimmed plates, seven green bentchers, a tilted notched cream card. Note: the card is tilted 8 degrees;  [auto - check]
C2-U1 | upsherin | C2-U1 Upsherin - First Yarmulka | Three layered coloured cards on honey oak; the first black velvet yarmulka and tzitzis in front, honey dish and candies behind. Card tilted 3.5 degree [auto - check]
B5 | bavarfen | THE NEW HAT ON THE HOOK: black Shabbos hat on a brass hook, light wall poster (Dec 7; checker 89: set-up = our B3 mirrored)
C2-B1 | bavarfen | C2-B1 Bavarfen - The Torah Mantel | Teal velvet Torah mantel with silver rimonim; the satin panel is the card. Redone Dec 4 in HIS bavarfen layout bfm-016/bfm-017 / bfc-008, but with "בא [auto - check]
B7 | bavarfen | THE GOLD FRAME IN THE GALLERY LIGHT: carved gold frame on black damask, brass picture light (Dec 7; checker 88: frame alone = no bavarfen meaning, like his bfm-001)
B8 | bavarfen | THE BRASS PLAQUE ON THE SHUL WALL: brass frame + 4 rosettes, ivory enamel panel, two brass wall lamps, muted ebony panelling | the aufruf set up like a dedication plaque in shul (Dec 7; whisky barrel dropped = drink repeat)
B9 | bavarfen | FROM THE EZRAS NASHIM: twin-arch Luchos card on the women's-gallery rail, bimah with the open Torah + aron below | the aufruf seen from where the mothers watch the chassan's aliyah (Dec 7; slate dropped)
C2-B2 | bavarfen | C2-B2 Bavarfen - Shabbos Schedule, Black and Gold | Black schedule card with notched corners and gold art-deco lines. Redone Dec 4 like HIS ss-005/ss-008: "שבת באווארפן" in Keter YG Bold gold, small gol [auto - check]
C2-B3 | bavarfen | C2-B3 Bavarfen - The Candies | Poster: one crystal jar of gold-wrapped candies (the candies thrown at the chassan) on plain black. Redone Dec 4 like HIS bfc-007 / bfc-006: huge heav [auto - check]
C2-B4 | bavarfen | C2-B4 Bavarfen - Shul Notice Board | Torn-edge parchment schedule pinned to a walnut shul notice board. Redone Dec 4 like HIS parchment schedules ss-004 / ss-006: "סדר השבת" and the famil [auto - check]
C2-S2 | sheva-brachos | C2-S2 Sheva Brachos - The Cello | Poster: close-up of a cello scroll in golden light on plain black. Redone Dec 4 like HIS sb-007 (cello on black): RIGHT-ALIGNED text in the free side, [auto - check]
C2-S3 | sheva-brachos | C2-S3 Sheva Brachos - Seven Arches | Black card whose gold top edge is seven small arches (the seven brachos) on black slate. Redone Dec 4 like HIS sb-016 (black card, gold frame): "שבע / [auto - check]
C2-S4 | sheva-brachos | C2-S4 Sheva Brachos - The Two Cups | The two cups of wine of sheva brachos: two silver goblets, a crystal decanter and white roses on a black table; rounded-top card on a gold easel. Dec  [auto - check]
C2-S5 | sheva-brachos | C2-S5 Sheva Brachos - Shabbos Schedule | "שבת שבע ברכות" schedule on a large scalloped card on a brass easel, white roses and a lit silver candlestick. Dec 4 (Moshe 11:23 "different types of  [auto - check]
C2-M1 | mazel-tov | C2-M1 Mazel Tov - Birth of a Son | Oval card on a powder-blue knit blanket, silver rattle and knitted booties. Dec 4 (Moshe 15:06 "very blah fonts"): like HIS mt-018 - tall thin condens [auto - check]
C2-M2 | mazel-tov | C2-M2 Mazel Tov - From the Shul | Burgundy leather panel with a gold-tooled border like a sefer cover. Dec 4 (Moshe 15:06 "very blah fonts"): like HIS mt-019 - the name and "מזל / טוב" [auto - check]
C2-B5 | bavarfen | C2-B5 Bavarfen - Schedule with the Shabbos Clock | Ivory schedule card with notched corners on a walnut mantel, brass Shabbos clock at the side. Redone Dec 4: headline "שבת / אויפרוף" in tall condensed [auto - check]
C2-B6 | bavarfen | C2-B6 Bavarfen - Schedule on the Shtender | Rounded-top cream schedule card on a carved oak shtender in a shul at morning. Redone Dec 4 like HIS ss-002: one column of rows "בשעה 9:00 - בביהמ״ד . [auto - check]
C2-S6 | sheva-brachos | C2-S6 Sheva Brachos - The Whole Week | The whole week of sheva brachos on one card - each night with the host family, place and time - on an arched ivory card with a gold bow, on navy velve [auto - check]
C2-BM1 | bar-mitzvah | C2-BM1 Bar Mitzvah - The Wax Seal | Deckled cream card on navy velvet, a navy ribbon across one corner held by a gold laurel wax seal. Redone Dec 4 like HIS bmi-008 / bmi-006 / i-004: "ו [auto - check]
C2-BM2 | bar-mitzvah | C2-BM2 Bar Mitzvah - The Pocket Watch | Poster (no card): an open gold pocket watch on navy velvet - "the time has come" for mitzvos at 13. Redone Dec 4 like HIS bmi-011 / bmi-009: "בר / מצו [auto - check]
C2-BO1 | its-a-boy | C2-BO1 Bris - Kisei Shel Eliyahu | Bris: arched white card on a brass easel in a bright shul, beside the carved white-and-gold chair of Eliyahu with the bris pillow. Redone Dec 4 (Moshe [auto - check]
C2-BO2 | its-a-boy | C2-BO2 Pidyon Haben - The Tray | Poster: the pidyon haben silver tray from above - five silver coins, sugar cubes, garlic, gold chains and pearls - on white damask; text on the empty  [auto - check]
C2-G1 | its-a-girl | C2-G1 Kiddush - Pressed Flowers | Kiddush for a girl: blush-pink linen card with real pressed rosebuds in two corners; the text follows the diagonal around the flowers. Dec 4 (Moshe 15 [auto - check]
C2-G2 | its-a-girl | C2-G2 Kiddush - The Pink Cake | Poster: a pink-iced cake on a glass stand and one silver becher of wine against a blush wall. Dec 4 (Moshe 15:06 "very blah fonts"): brush "קידושא / ר [auto - check]
C2-SI1 | siyum | C2-SI1 Siyum - The Laurel | Deep-green card with a gold foil laurel wreath (the crown of a finished masechta), antique seforim at the corner. Dec 4: like HIS s-002 / s-019 - "סיו [auto - check]
C2-SI2 | siyum | C2-SI2 Siyum - The Last Daf | Poster: night in the beis medrash - a big open sefer, reading glasses and gold ribbon under a brass lamp. Dec 4: like HIS s-008 / s-010 - "סיום / מסכת [auto - check]
C2-H2 | hachnosas-sefer-torah | C2-H2 Hachnosas Sefer Torah - The Yad | Ivory card with a gold double border on emerald velvet, a silver Torah yad across the corner. Dec 4 (Moshe 15:06 "very blah fonts"): like HIS hst-002  [auto - check]
C2-H1 | hachnosas-sefer-torah | C2-H1 Hachnosas Sefer Torah - The Chuppah at Night | Poster: the burgundy velvet chuppah of the Torah procession glowing between brass lanterns in a night street; text on the dark sky. Dec 4 (Moshe 15:06 [auto - check]
C2-SH1 | seudas-hoiduah | C2-SH1 Seudas Hoiduah - Fruit of Thanks | Poster: a brass bowl overflowing with pomegranates, grapes, figs and wheat on a dark warm background. Dec 4: like HIS sh-006 / sh-004 - small "למעמד"  [auto - check]
C2-SH2 | seudas-hoiduah | C2-SH2 Seudas Hoiduah - Wheat Border | Cream card with a gold-embossed wheat border on sand linen and a tied bundle of wheat at the corner. Dec 4: like HIS sh-008 / sh-002 - small "למעמד" o [auto - check]
C2-CB2 | chusen-bereishis | C2-CB2 Chusen Bereishis - The Rimonim | Arched ivory card standing between a pair of silver rimonim with bells, on blue velvet. Dec 4: like HIS cb-001 - "חתן בראשית / קידוש" in tall condense [auto - check]
C2-CB1 | chusen-bereishis | C2-CB1 Chusen Bereishis - Simchas Torah Flags | Poster: three vintage Simchas Torah flags (lions + Torah) and the apple with a candle, on deep navy. Dec 4: like HIS cb-015 - "קידושא רבא" big in heav [auto - check]
C2-MM2 | melava-malka | C2-MM2 Melava Malka - Three Stars | Navy card with gold frame and three gold stars, silver besamim tower on slate. Dec 4: like HIS mm-001 - tall condensed lettering: "מלוה מלכה" big in K [auto - check]
C2-MM1 | melava-malka | C2-MM1 Melava Malka - The Samovar | Poster: a steaming copper samovar and a burning havdalah candle in a dark warm room; headline on top, details in the free right column. Dec 4: "מלוה מ [auto - check]
C2-CH1 | chanukas-habayis | C2-CH1 Chanukas Habayis - Key and Mezuzah | White card with a gold border on marble; brass key and silver mezuzah on a navy ribbon at the bottom right. Dec 4 (Moshe 15:06 "very blah fonts"): lik [auto - check]
C2-CH2 | chanukas-habayis | C2-CH2 Chanukas Habayis - The Blueprint | Deckle-edge paper on a blue house blueprint, brass compass and key at the bottom left. Dec 4 (Moshe 15:06 "very blah fonts"): a different type from C2 [auto - check]
C2-BD1 | birthday | C2-BD1 Birthday - Gift Tower (boy) | Boy's birthday: gift tower. Dec 4: TALL CONDENSED CAPITALS like HIS b-014 / b-018 - "YANKY'S" and "BIRTHDAY PARTY" in Karantina Bold, details in Belle [auto - check]
C2-BD2 | birthday | C2-BD2 Birthday - Macaron Tower (girl) | Girl's birthday: macaron tower. Dec 4: CLASSIC SERIF like HIS b-022 - "Ruchi's", "BIRTHDAY PARTY", the day and the family in Cardo Bold, details in Be [auto - check]
BO1 | its-a-boy | BO1 Shalom Zachor - Arbes and Beer | Arbes and Beer [auto - check]
BO2 | its-a-boy | BO2 Vach Nacht - The Lantern | The Lantern [auto - check]
G1 | its-a-girl | G1 Kiddush - Paper Lace | Paper Lace [auto - check]
G2 | its-a-girl | G2 Kiddush - Ranunculus | Ranunculus [auto - check]
BM1 | bar-mitzvah | BM1 Bar Mitzvah - The Shtender | The Shtender [auto - check]
BM2 | bar-mitzvah | BM2 Bar Mitzvah - Seforim and Becher | Seforim and Becher [auto - check]
B11 | bavarfen | THE WINE FOUNTAIN AT THE KIDDUSH: silver kiddush fountain beside a shield card on white damask, arched shul windows | the aufruf KIDDUSH (picture checker Dec 7: the kiddush meaning is TAKEN - B9 kiddush stand rejected)
B12 | bavarfen | LECHEM MISHNEH: two braided challos under one navy velvet cover (gold vine border, no letters) on a walnut board, centred in front of a round-arch card on a white Shabbos tablecloth | the chassan's aufruf Shabbos table - a SHABBOS SCHEDULE card (Moshe Dec 7) (Dec 7 remake)
SB1 | sheva-brachos | SB1 Sheva Brachos - Seven Candles | Seven Candles [auto - check]
SB2 | sheva-brachos | SB2 Sheva Brachos - Wine Pitcher | Wine Pitcher [auto - check]
U1 | upsherin | U1 Upsherin - Tzitzis and Honey | Tzitzis and Honey [auto - check]
U2 | upsherin | U2 Upsherin - Little Chumash | Little Chumash [auto - check]
SI1 | siyum | SI1 Siyum - The Reading Lamp | The Reading Lamp [auto - check]
SI2 | siyum | SI2 Siyum - The Open Gemara | The Open Gemara [auto - check]
CH1 | chanukah | THE SEALED JUG OF OIL: silver oil menorah (not lit) + the clay pach shemen sealed with red wax, stepped card on a brass easel, cream-greige wall | the one sealed jug of pure oil - the miracle (Shabbos 21b) (Dec 7 remake)
CH2 | chanukah | CH2 Chanukah - Sufganiyot | Sufganiyot [auto - check]
B13 | bavarfen | B13 The Silver Siddur | silver-bound siddur in front of a capsule card; his one-word navy headline on a filigree frame (bfc-005) [auto - check]
B14 | bavarfen | B14 The Overflowing Becher | one silver becher overflowing with wine on black; his poster set-up (bfm-008): text column on the free side, "שבת / אויפרוף" [auto - check]
B15 | bavarfen | B15 The Open Chumash | open Chumash with a red ribbon lying left, leaf-shaped card on the right; his bfm-012 set-up, black + one wine-red accent [auto - check]
B16 | bavarfen | B16 The Torah's Silver for His Aliyah | silver tas (Torah breastplate) with crown and bells hanging on a walnut stand right, segmental-arch ivory card in a walnut easel left, gypsophila echo, cream silk; his mechiten order, light-narrow headline + heavy narrow names [near meaning to C2-B1 Torah mantel - Moshe to decide]
B17 | bavarfen | THE SHTREIMEL ON ITS BOX AT THE TISCH: his kind of shtreimel (seen from the side: an upright drum of sable fur with pale tips) resting on the lid of its own closed round black shtreimel box with a brass clasp, beside a scooped-corner ivory card with a double gold line on a brass stand, polished tisch table, brass wall lamp behind the card's top-right corner, near-black walnut panelling | the chassan's aufruf Shabbos at the tisch - a SECOND version of B2's concept on purpose (Dec 8, Yaakov: B2's hat "is a spudic"; "the same thing just showing a shtreimel"); B2 stays until Yaakov or Moshe says which one keeps the concept
T19 | tenoyim | T19 The First Bud Opens | vase of peony buds all closed but the top one, left; cut-corner ivory paper card with printed gold double rule in a brass stand; three closed buds lying lower right; sage wall; plum-rose text, MZ Mix 063 main
T20 | tenoyim | T20 The Pieces of the Plate | the broken tenoyim plate in its sage napkin on a silver tray tucked under an arched ivory card, gypsophila + eucalyptus from behind the card corners, stone-grey linen flat lay; the moment AFTER mazel tov (pieces kept for the girls, segulah) [second plate design after D1 - Moshe saw it and said yes, 17:36]
EN1 | sheva-brachos | EN1 Sheva Brachos (English) - Sugared Almonds | English sheva brachos (his sb-025 set-up): ogee-arch ivory card, crystal bowl of sugared almonds + stephanotis, gold-rimmed table [auto - check]
EN3 | bavarfen | EN3 Aufruf (English) - The Ner Tamid | English aufruf (his bfm-015 set-up): banner card with a swallowtail bottom on a walnut stand, brass ner tamid, aron kodesh behind [auto - check]
EN2 | its-a-boy | EN2 Vach Nacht (English) - Hurricane Candle | English vach nacht (his vn-115 set-up): white card with a top tab, glass hurricane candle + white siddur, powder-blue night room [auto - check]

T18 | tenoyim | THE SAND BEGINS TO RUN: tall brass-and-walnut hourglass, sand running, scallop-topped ivory card hung from a brass wall knob above a bleached-ash console, three blush roses as echo, cream wall | the tenoyim set the time of the chuppah - the count to the chuppah begins (Dec 7, new)

## SET-UPS used (information only since L111: a layout may repeat when the object, card shape and palette are clearly different)
- card on a low easel/stand on a table + tall hero LEFT + small echo lower-RIGHT: T3, CH1; mirrored (hero right, echo lower-left): T7
- card on a floor easel + furniture hero beside it: W2 (parked, = C2-BO1 chair), T4 (parked)
- symmetric pair either side of a card in a block: E1, C2-CB2
- card in a walnut/wood easel + plant growing over it: T17
- the object IS the card (platter): D1
- card standing ON the hero object: T4 set-up 2 (parked)
- card HUNG on the wall from one knob by a cord, foot just above a console + tall hero standing on the console RIGHT (not covering the card) + low lying echo lower-LEFT: T18
```

==========================================================================================================================
## A25. CONCEPT LOG.md
==========================================================================================================================

### File: CONCEPT LOG.md

```markdown
# Concept log: every idea we already used (L22)
Before every new design: read this list. Do NOT repeat an idea as it was. The same theme is OK only if it is clearly different
(different object, different angle/composition kind, different setting and palette). After every design: add one line here.
| ID | Simcha | Concept (story + hero things) | Card kind / composition | Palette |
|---|---|---|---|---|
| D1 | Tenoyim | broken plate (the tenoyim plate-breaking) | scene, card in room | warm cream/wood |
| E1 | Tenoyim | the tenoyim shtar on a table | scene | parchment, gold |
| F1 | Tenoyim | Jerusalem at dawn, text on the scene | text on scene | dawn gold/blue |
| G0 | Tenoyim | papercut (scissors - WRONG for tenoyim, L12) | scene | cream |
| G1, H1, J1 | Tenoyim | papercut; Yerushalayim plate; the signing (made in the other chat - see its log) | various | various |
| W1 | Wedding | getting ready: vanity mirror with bulbs, jewelry box, pearls | scene | ivory, champagne, blush |
| W2 | Wedding | chuppah under the stars, silk tassels | scene (layout to redo) | midnight blue, gold |
| W3 | Wedding | the ring and the glass to break | scene | white, gold, emerald |
| B1 | Bavarfen | candies to throw + yad on the bimah | scene | royal blue, gold |
| B2 | Bavarfen | the tisch: shtreimel on gilded seforim + silver becher | scene, card on easel | black + gold |
| B3 | Bavarfen | l'chaim: crystal decanter, cups, lekach on silver tray | scene | amber, burgundy, cream |
| B4 | Bavarfen | Shabbos table: becher + challah under navy cover; schedule | scene, schedule card | ivory, silver, navy, wine |
Other chat's ChatGPT titles also used: antique writing box, linen handkerchief, tallis bag, jewelry scene, platter, blank interior,
Jerusalem image, papercut, wedding/bridal card images. Count those as used.
| T1 | Tenoyim | gold-foil border of interlocking rings and stars (two families joining) on forest-green velvet | frame card, flat lay | forest green, gold, cream |
| T2 | Tenoyim | the chassan's gift: Shas set tied with a burgundy ribbon + gold pocket watch, study | tilted card scene | mahogany, burgundy, gold |
| W4 | Wedding | crystal chandelier from below, text on the dark hall ceiling | poster, text on scene | navy-black, gold |
| W5 | Wedding | layered cards on the chassan's folded kittel, black silk gartel | layered, from above | white, ivory, black, walnut |
| B5 | Bavarfen | the chassan's new black Shabbos hat on a shul bench, siddur, crimson bimah | off-centre scene, torn-edge card | crimson, black, gold |
| B6 | Bavarfen | kiddush: lukshen kugel on silver platter, l'chaim glasses, text on the dark kiddush room | poster, text on scene | golden brown, silver, dark wood |
| (planned) T3 | Tenoyim | chipped white marble slab in an olive garden at dusk, chilled vodka l'chaim | off-centre, chipped stone | marble, olive, silver |
| (planned) T4 | Tenoyim | klezmer clarinet on a red accordion, text on dark burgundy | poster | burgundy, black, silver |
| (planned) T5 | Tenoyim | oval card on a silver tray with split pomegranates, walnuts, honey | flat lay, oval | teal, silver, red |
| (planned) W6 | Wedding | violin close-up on plum velvet, white roses in a silver bowl, text on dark plum | close-up bleed poster | plum, gold, ivory |
| (planned) W7 | Wedding | open parchment scroll on wooden rollers, white roses | off-centre, scroll | parchment, wood, silver |
| (planned) W8 | Wedding | grand staircase, white roses in urns, text on the navy wall | poster | navy, gold, white |
| (planned) B7 | Bavarfen | gold baroque frame on emerald damask, silver candlesticks | frame on wall | emerald, gold, silver |
| (planned) B8 | Bavarfen | round card on an oak whisky barrel head, gift crate, tumblers | flat lay, round | oak, amber, iron |
| (planned) B9 | Bavarfen | chipped black slate on seforim in a shul window, silver snuff box | off-centre, chipped slate | slate, stone, silver |
| C2 status | - | Moshe's verdicts (Dec 3): C2-S1 sheva brachos seudah + C2-U1 first yarmulka = good, posted. C2-T1 plate, C2-W1 wedding hall, C2-B1 Torah mantel = redone v2 and posted; C2-B1 "everything else looks beautiful" once שמחת was gone | | |

## Batch of 12 - DONE 2026-12-03 (by [CLAUDE-MAIN]) - on the studio
T1R cut-corner card, gold rings, green velvet, calla lilies | T2R arch card, Shas gift + pocket watch | T3 chipped marble, olive garden, vodka |
T4 clarinet on accordion (poster) | W5R scalloped card on the kittel + gartel | W6 violin + white roses (poster) | W7 scroll on rollers |
W8 marble staircase, navy wall (poster) | B7 gold baroque frame, candlesticks | B8 round card on a whisky barrel | B9 black slate on seforim (poster).
T5 (oval card on a silver tray with pomegranates) REJECTED: looks like a seder plate (L55).
Asked for next: T6 gothic-arch card + two becher touching; W9 horseshoe-arch card on a velvet chair + bouquet (W2 redo);
B10 deckle card centered behind whisky decanter (B3 redo, balanced).

## Batch 2 of the second chat - DONE 2026-12-03 (by [CLAUDE-2]) - on the studio (pictures: ChatGPT in the browser, 13 of 13 right on the first clean prompt)
| ID | Simcha | Concept (story + hero things) | Card kind / composition | Palette |
|---|---|---|---|---|
| C2-T2 | Tenoyim | scalloped cream card, pressed gold olive branches in the corners, fresh olive sprigs | frame, flat lay, scalloped | sage silk, cream, gold |
| C2-T3 | Tenoyim | the vort table: 3-tier silver stand of rugelach, babka, truffles; seforim + brass lamps | scene, arched-top card | chocolate, cream, gold |
| C2-W2 | Wedding | art-deco stepped-arch card on purple velvet, grapes lower-right | frame, die-cut deco arch | purple, ivory, gold |
| C2-W3 | Wedding | chuppah candles: two twisted candles in silver, ivy wall, blue hour; names as headline | scene, deckled card | navy, ivory, candle gold |
| C2-B2 | Bavarfen | schedule "שבת אויפרוף": black notched-corner card, gold deco lines, two columns | frame, schedule | black, gold |
| C2-B3 | Bavarfen | one crystal candy jar of gold-wrapped candies on plain black; one-word "באווארפן" | poster (L49), short text (L56) | black, gold |
| C2-B4 | Bavarfen | schedule "שבת באווארפן" pinned on a walnut shul notice board, bimah velvet | scene, torn parchment, schedule | walnut, parchment, green |
| C2-S2 | Sheva Brachos | cello scroll close-up in golden light on plain black | poster, short text | black, gold, wood |
| C2-S3 | Sheva Brachos | black card, gold top edge of SEVEN arches (seven brachos), slate | frame | black, slate, gold |
| C2-S4 | Sheva Brachos | the two cups: two silver goblets of wine, decanter, white roses | scene, rounded-top card on easel | black, gold, ivory, wine |
| C2-S5 | Sheva Brachos | schedule "שבת שבע ברכות": scalloped card on brass easel, roses, silver candlestick | scene, schedule | black, gold, ivory |
| C2-M1 | Mazel Tov | birth of a son, from friends: oval card on blue knit blanket, silver rattle, booties | flat lay, oval | powder blue, white, silver |
| C2-M2 | Mazel Tov | from the shul to its gabbai on his son's engagement: gold-tooled burgundy leather like a sefer cover | frame (whole picture) | burgundy, gold |
NOTE for both chats: C2-S4 (two silver goblets, sheva brachos) and T6 (two becher, tenoyim) share the "two cups" idea - different simcha and scene, but do not use two cups a third time.
| C2-B5 | Bavarfen (schedule) | Shabbos aufruf schedule on a notched ivory card beside a brass mantel clock; his layout: candle-lighting top, events with place/address/time, motzei bottom | text card on photo | ivory, brass, deep brown |
| C2-B6 | Bavarfen (schedule) | single-column schedule on a rounded card resting on a shtender | text card on photo | warm wood, rust accent |
| C2-S6 | Sheva Brachos (schedule) | the whole week - six nights with their hosts, gold-bow card on navy velvet | text card on photo | navy, gold |
NOTE for both chats: schedule cards (seder hayom) are now C2-B2, C2-B4, C2-S5, C2-B5, C2-B6, C2-S6 - next schedule should not use a clock, shtender or velvet again.
| C2-BM1 | Bar Mitzvah | Deckled cream card on navy velvet, a navy ribbon across one corner held by a gold laurel wax seal. His bar mitzvah code (navy + gold, "בר / מצוה" 2 lines, the pasuk "והשפע מצות תפילין" on top, the boy's name in a signature script) WITHOUT his tefillin bag, which he uses on about 30 cards. | card in a scene | navy, cream, gold |
| C2-BM2 | Bar Mitzvah | Poster (no card): an open gold pocket watch on navy velvet - "the time has come" for mitzvos at 13. Text on the empty upper part, gold headline, name in script. | poster (no card) | navy, gold |
| C2-BO1 | Bris | Bris: arched white card on a brass easel in a bright shul, beside the carved white-and-gold chair of Eliyahu with the bris pillow and pale-blue ribbon. He has no bris pillow / Eliyahu chair card. | card in a scene | white, powder blue, gold |
| C2-BO2 | Pidyon Haben | Poster: the pidyon haben silver tray from above - five silver coins, sugar cubes, garlic, gold chains and pearls - on white damask; text on the empty top. He only has flying coins (ph-017). | poster (no card) | white, silver, navy |
| C2-G1 | Kiddush | Kiddush for a girl: blush-pink linen card with real pressed rosebuds in two corners; the text follows the diagonal (top-left, centre, bottom-right) around the flowers. Plum ink. | card in a scene | blush, plum |
| C2-G2 | Kiddush | Poster: a pink-iced cake on a glass stand and one silver becher of wine against a blush wall; "קידושא / רבא" big at the top, details in the free left column. | poster (no card) | blush, plum, silver |
| C2-SI1 | Siyum | Deep-green card with a gold foil laurel wreath (the crown of a finished masechta), antique seforim at the corner, walnut table. Gold "סיום" + masechta in cream. | card in a scene | forest green, gold |
| C2-SI2 | Siyum | Poster: night in the beis medrash - a big open sefer, reading glasses and gold ribbon under a brass lamp. "הדרן עלך" on top, "סיום" big in gold. | poster (no card) | dark brown, gold |
| C2-H2 | Hachnosas Sefer Torah | Ivory card with a gold double border on emerald velvet, a silver Torah yad across the corner. His 3-part schedule (כתיבת האותיות / תהלוכה / סעודה) with gold sub-heads. | card in a scene | emerald, ivory, gold |
| C2-H1 | Hachnosas Sefer Torah | Poster: the burgundy velvet chuppah of the Torah procession glowing between brass lanterns in a night street. The whole schedule on the dark sky. He has no procession picture. | poster (no card) | night blue, burgundy, gold |
| C2-SH1 | Seudas Hoiduah | Poster: a brass bowl overflowing with pomegranates, grapes, figs and wheat on a dark warm background - thanks for the good. His seudas hoiduah cards only reuse siyum backgrounds. | poster (no card) | dark brown, pomegranate, gold |
| C2-SH2 | Seudas Hoiduah | Cream card with a gold-embossed wheat border on sand linen and a tied bundle of wheat at the corner. "סעודת / הודאה" brown, "אודה ה׳ מאוד בפי" on top. | card in a scene | cream, wheat gold |
| C2-CB2 | Chusen Bereishis | Arched ivory card standing between a pair of silver rimonim with bells, on blue velvet with warm bokeh. "חתן / בראשית" + "קידוש" in his 3-line order. | card in a scene | deep blue, ivory, silver |
| C2-CB1 | Chusen Bereishis | Poster: three vintage Simchas Torah flags (lions + Torah, no words) and the apple with a candle, on deep navy. Nostalgic chassidish Simchas Torah, which none of his cards show. | poster (no card) | navy, red, gold |
| C2-MM2 | Melava Malka | Navy card with three gold stars (motzei Shabbos) and a silver besamim tower beside it on slate. Hebrew "מלוה / מלכה" - his only card is in English. | card in a scene | navy, gold |
| C2-MM1 | Melava Malka | Poster: a steaming copper samovar and a burning havdalah candle in a dark warm room; gold headline on top, details in the free right column. | poster (no card) | midnight blue, copper |
| C2-CH1 | Chanukas Habayis | White card with a gold edge on Carrara marble, a brass house key on navy ribbon and a plain silver mezuzah case at the corner. "מזמור שיר חנכת הבית" on top. | card in a scene | white, navy, brass |
| C2-CH2 | Chanukas Habayis | Deckled white card on an architect's blueprint of the house, with a brass compass and a gold key - for the builder. "אם ה׳ לא יבנה בית" on top. | card in a scene | blueprint blue, white, brass |
| C2-BD1 | Birthday | English party invitation like his (script name, small "8th", condensed "BIRTHDAY PARTY"): light blue with a stack of navy, blue and white gifts. | poster (no card) | light blue, navy, gold |
| C2-BD2 | Birthday | English party invitation: blush pink with a pastel macaron tower; script name, condensed "BIRTHDAY PARTY", details in the free right column. | poster (no card) | blush, plum, pastel |
NOTE for both chats (Dec 3, batch 4): 10 new categories studied card by card (rule book "Tools/Rule books/C2 RB simchas - 10 more categories.md"). Bar mitzvah: he uses the tefillin bag on ~30 cards - we used none. Boy: shalom zachor nuts/arbes/beer are his - avoid.

## Batch of 20 - DONE 2026-12-04 (by [CLAUDE-MAIN]) - 2 per category, every card a new shape
BO1 shalom zachor: notched ticket card, arbes + beer, Friday-night table | BO2 vach nacht: octagon card, lantern + knitted booties, nursery |
G1 kiddush: paper-lace card, silver becher with blush ribbon + peonies | G2 kiddush poster: ranunculus vase on plum silk |
BM1 bar mitzvah: medallion-top card, shtender with open Gemara | BM2 bar mitzvah poster: seforim + silver becher on navy velvet |
T7 tenoyim: hexagon card, stack of gold bentchers + white rose | T8 tenoyim poster: silver urn of white roses, black-green |
W10 wedding poster: golden harp, plum velvet | W11 wedding: double-arch card, twilight garden, lantern + hydrangeas |
B11 bavarfen: shield card, silver kiddush wine fountain | B12 bavarfen poster: challos under a velvet cover |
SB1 sheva brachos: cartouche card, seven candlesticks behind, decanter | SB2 sheva brachos poster: crystal wine pitcher + grapes |
U1 upsherin: pillow card, tzitzis on a cushion + honey jar | U2 upsherin: tent card, little Chumash + child's becher |
SI1 siyum: arched walnut frame, green reading lamp, wall of Gemaras | SI2 siyum poster: open antique Gemara by candle |
CH1 chanukah: stepped art-deco card, lit oil menorah | CH2 chanukah poster: sufganiyot on a silver stand + dreidels.
Shapes used now (do not repeat soon): cut-corner, arch, chipped marble, scalloped, scroll, gold frame, round, slate, gothic arch,
horseshoe arch, deckle, notched ticket, octagon, paper lace, medallion top, hexagon, double arch, shield, cartouche, pillow, tent,
arched wood frame, stepped art-deco.

## Bavarfen round of 3 - 2026-12-04 (by [CLAUDE-MAIN]) - each follows one of his cards, 2 font families each (his bavarfen rule)
B13 silver-bound siddur in front of a capsule card, navy velvet; one-word "אויפרוף" navy (his bfc-005) - Frank Sofer Bold + Frank Ruhl Libre Bold
B14 poster: one silver becher overflowing with red wine on plain black, text column on the left (his bfm-008) - Shlomo Bold + David Libre Bold
B15 open Chumash with a red ribbon lying left, leaf-shaped card on the right (his bfm-012); one-word "באווארפן", black + wine red - Romm Vilna Title + David Libre Medium
B16 silver tas (Torah breastplate) with crown and bells on a walnut stand at the right, segmental-arch ivory card in a walnut easel, gypsophila echo, cream silk; "שבת" over "אויפרוף", walnut text - MZ Narrow 08 / Tall 11 / Mix 057 / Light 17 / Ktav 05 / Mix 033 + David Libre
Shapes used now also: capsule, leaf.

## English cards - 2026-12-04 (by [CLAUDE-MAIN]) - his English set-up: script hero word + serif/sans caps details, script hosts
EN1 Sheva Brachos (English): ogee-arch ivory card, crystal bowl of sugared almonds + stephanotis, gold-rimmed table - Great Vibes + Cinzel (his sb-025)
EN2 Vach Nacht (English): white card with a top tab, glass hurricane candle + white siddur, powder-blue night room - Pinyon Script + Montserrat (his vn-115)
EN3 Aufruf (English): banner card with a swallowtail bottom on a walnut stand, brass ner tamid, aron kodesh behind - Alex Brush + Playfair Display (his bfm-015)
Shapes used now also: ogee arch, top tab, swallowtail banner.

## Dec 5 (by [CLAUDE-MAIN]) - new flyer samples, NOT on the studio
- Letterpress: burgundy printing press pulling a deckled sheet (handoff 5 blank) - Romm Vilna + Frank Ruhl. Moshe: lettering must follow HIS type.
- Tsimbl #2 (klezmer dulcimer, split photo/paper) - REJECTED: repeated the tsimbl and copied his split layout. Never again.
- Candlesticks (card on easel + lit silver candlesticks) - REJECTED: candlesticks are not a tenoyim object (L78).
- Grapes l'chaim (study-based, L79): deckled ivory card, grapes + crystal goblet of wine lower right, soft cream wall with arched
  window - Makabi YG + Assistant (his tks-008 type). Moshe Dec 5: "This is nice" - LIKED. Method (L79 study first) works.
- Bavarfen (study-based, L79): his LIGHT mechiten code - ivory notched-corner card with a fine gold edge, white hydrangeas + roses
  + baby's breath in a small silver bowl lower left, cream silk - Nesher Gadol + Bona Nova (his calligraphic pen type, bfm-016). Waiting for Moshe.
- Bavarfen 2 (L79, CHUSEN poster): new shtreimel + crystal whisky glass on dark walnut, warm amber glow, one gold word
  "באווארפן" - Suez One + IBM Plex Sans Hebrew (his bfc-007 type). Waiting for Moshe.
- Tenoyim 2 (L79, FRAME kind): carved ivory oval frame with olive branches on sage linen, olive sprigs lower left - Noto Serif
  Hebrew Black + Libertinus Serif in olive green (his tcs-005 type). Waiting for Moshe.
- Sheva Brachos 3 (L79, his "hall" kind sb-021/-023): frosted acrylic sign with gold pins at the head table, white + blush roses
  and votives lower right, glowing simcha hall behind - Secular One + Noto Sans Hebrew, plum. Waiting for Moshe.
- Tenoyim 3 peonies (L79, his flower cards tbs-040/tcs-002): gold-edged rounded ivory card, blush + white peonies and cream roses
  lower left, blush plaster wall with window light - Bellefair + Cardo in deep rose. Waiting for Moshe.
- 2026-12-05 | Tenoyim 4 "cherry blossom poster" | REJECTED (L80: copy of his tks-003 set-up) | His DARK POSTER kind (tks-003, tcs-017): white blossom branch on the right on midnight-navy velvet, warm glow on top, text on the dark (no card). Font picking: all 192 Hebrew fonts set on the headline, 5 finalists tried; Tnua Libre headline + Alef body + David Libre English. Gate ALL OK. Not on the site yet. [CLAUDE-MAIN]
- 2026-12-05 | Tenoyim 5 "blossom paper" (redo of Tenoyim 4 after L80) | OUR close-up bleed (L20d): deckled cotton paper filling the picture, honey Jerusalem stone in late sun on the left, ONE cherry blossom branch in front over the deckled edge. Fonts: all 192 tried in ink on this paper; finalists Lulav CLM / Keter YG Bold / Frank Sofer Bold / Hadassah Bold / Miriam Libre Bold; Lulav CLM won (his brush type) + Frank Ruhl Libre. Gate ALL OK. Moshe Dec 5: "Nice" - LIKED (own close-up paper composition works). [CLAUDE-MAIN]
- 2026-12-06 | Tenoyim 6 "kinyan handkerchief" (L79 study: 87/87 again + who he writes for; own idea allowed) | LAYERED (L20e): gold-edged ivory cartouche card on deckled aubergine paper, dark walnut table, window light; the folded embroidered linen kinyan handkerchief (kinyan sudar) over the lower-right corner. Fonts: all 192 tried; finalists Shlomo Bold / Frank Ruhl Libre Black / Keter YG Bold / Hadassah Bold / David Libre Bold; Shlomo Bold won (his classic sefer type tks-013) + Frank Ruhl Libre. Gate ALL OK. Moshe Dec 6: "Nice" - LIKED (own meaning-based idea works). [CLAUDE-MAIN]
- 2026-12-06 | Tenoyim 7 "violin of the vort" | OFF-CENTRE (L20h): arched-top ivory card with gold edge on the right two-thirds, sage-grey limewash wall, dark oak shelf; antique amber violin + bow standing in front on the left; warm afternoon light (his violin cards are all dark). Fonts: finalists of his music-poster type Yehuda CLM Bold / Karantina Bold / Ellinia CLM Bold / Hillel CLM Medium / Pfennig Bold; Yehuda CLM Bold won + Heebo + David Libre. Gate ALL OK. Waiting for Moshe. [CLAUDE-MAIN]
- 2026-12-06 | D1 + E1 REMADE with the new rules (Moshe: "check if it matches our new rules and if not make like the new rules"): D1 platter + 3 plate pieces now fully inside, Keter YG Bold navy; E1 shtar on a walnut writing slope (no clipboard), stamp + wax inside, Frank Sofer Bold. Both with 7 font/colour options (L81). Old pictures kept as background_v1.jpg. [CLAUDE-MAIN]
- 2026-12-06 | F1 + G0 REMADE with the new rules: F1 Jerusalem now a scalloped card on an arched Jerusalem-stone window sill, Old City at dawn behind, almond branch in front (old one copied his text-on-sky landscape set-up + cut blossoms), Lulav CLM; G0 deckled card, tray with honey cake + l'chaim glass only at the corner, all text centred, Makabi YG. 7 options each (L81). [CLAUDE-MAIN]
- 2026-12-06 | T1R + T3 REMADE with the new rules: T1R is now calla lilies on green velvet (the old gold RINGS border was a wedding sign, L78; lilies were cut), Hadassah Bold green; T3 marble slab + silver ice bucket with vodka and 2 shot glasses all inside, olive grove at dusk, Frank Ruhl Libre Black. 7 options each (L81). [CLAUDE-MAIN]
- 2026-12-06 | T6 + T7 REMADE with the new rules: T6 two becher l'chaim, candles/candlesticks removed (L78), becher only at the corner, names in Noto Serif Hebrew Black; T7 bentchers (wedding item, L78) replaced by his pampas in a black vase beside a hexagon card, Tnua Libre. 7 options each (L81). [CLAUDE-MAIN]
- 2026-12-06 | T6 Two Becher - REJECTED by Moshe ("don't like the whole thing, delete"). Taken off the studio. Do not use the two-becher / two-cups l'chaim idea again. [CLAUDE-MAIN]
- 2026-12-06 | T8 + C2-T2 REMADE with the new rules: T8 was his dark-poster set-up (L80) with a cut urn -> our flat lay: ivory gift tag with brass eyelet + silk ribbon on dark green marble, white roses at the corner, Bona Nova Bold; C2-T2 (second chat) olive sprig + ribbon were cut -> same idea, sprig fully inside, 2-line headline, Lulav CLM. 7 options each (L81). [CLAUDE-MAIN]
- 2026-12-06 | C2-T3 -> THE BALANCE SCALE (brass scale, both pans level = both sides agree) and T4 -> THE KNOT (navy + gold silk ribbons tied in one knot = two families tied). New concepts per L82 (old: vort sweets ~ G0; clarinet poster = his set-up + 2nd music). [CLAUDE-MAIN]
- 2026-12-06 | T2R -> THE MAZEL TOV CALL (vintage rotary phone, ogee card, teal damask, Suez One) and G0 -> TWO DOVES (porcelain turtle doves, gold-bordered card, marble mantel, Bellefair). New concepts per L82. [CLAUDE-MAIN]
- 2026-12-06 | T7 -> THE YOUNG OAK (oak sapling in a terracotta pot beside the hexagon card = a new family tree), Hillel CLM Medium. [CLAUDE-MAIN]
- 2026-12-06 | W6 -> THE CHASSAN'S CROWN (chassan domeh l'melech: gold crown on a burgundy cushion beside a stepped ivory card, navy room). His wedding stack (שמחת small over huge חתונה), Hadassah Bold, 5 font + 2 colour options. Tallis bag was NOT used (other chat already had it). [CLAUDE-MAIN]
- 2026-12-06 | W10 -> GOLDEN APPLES (Shir HaShirim 2:3 כתפוח בעצי היער כן דודי: silver filigree bowl of golden apples beside a rounded cream card, sage-green wall). Noto Serif Hebrew Black, 5 font + 2 colour options. [CLAUDE-MAIN]
- 2026-12-06 | W1 -> THE BADEKEN VEIL (veil only at the corner of a notched card, no jewelry - other chat's concept), Ellinia CLM Bold; W2 -> THE KALLAH'S CHAIR kept, bouquet removed (flowers repeat), text inside the arch, Lulav CLM. 7 options each. [CLAUDE-MAIN]
- 2026-12-06 | W3 -> THE RING (plain band, box only at the corner, glass removed), Keter YG Bold; W7 -> A GOOD NAME (crystal perfume bottle, טוב שם משמן טוב), Gladia CLM Bold. 7 options each. New helper tools/remake/wed.py = his wedding text stack. [CLAUDE-MAIN]
- 2026-12-06 | W8 -> THE MITZVAH TANTZ (gartel at the corner; staircase was a venue like C2-W1), Drugulin CLM Bold; W11 -> THE GARDEN GATE (גן נעול, rounded card instead of luchos shape, no lantern/flowers), Frank Ruhl Libre Black. 7 options each. [CLAUDE-MAIN]
- 2026-12-06 | C2-W1 THE HALL fixed (clean panel, classic text card centred, giant ח on top), Frank Ruhl Libre Black; C2-W2 -> DI GOLDENE YOICH (soup cup instead of grapes), Lulav CLM, text spread down per Moshe's note. 7 options each. [CLAUDE-MAIN]
- 2026-12-06 | C2-W3 -> THE FIRST MITZVAH (tzedakah box instead of candles), Frank Sofer Bold - WEDDING CATEGORY DONE. B1 CANDIES AT THE AUFRUF fixed (bowl not cut, no seforim), his mechiten stack (new tools/remake/bav.py), Karantina Bold. 7 options each. [CLAUDE-MAIN]
- 2026-12-07 | B2 THE SHTREIMEL AT THE TISCH (beside the card, one-hue brown, Frank Ruhl Black) loop 93; B3 L'CHAIM IN THE MORNING LIGHT (light poster, decanter right, Secular One, one hue) loop 96. First two designs made with LOOP.md + RUBRIC.md. [CLAUDE-MAIN]
- 2026-12-07 | W7 -> THE WEDDING BENTCHERS (perfume was feminine), Lulav CLM, navy one hue, loop 96; B4 -> SEDER HASHABBOS IN THE WALNUT FRAME (frame kind, 2 columns, tools/remake/sched.py), Keter YG Bold, loop 95. [CLAUDE-MAIN]
- 2026-12-07 | T3 REMADE -> L'CHAIM - LEKACH UN BRONFEN: schnapps bottle frozen into a block of ice on a pewter tray (ORIGINAL: the object doing something) + honey cake on walnut, clipped-corner ivory card on a brass easel, greige wall; Lulav CLM headline, Ellinia names, honey brown one hue. Picture gate 40/40. [CLAUDE-MAIN]
- 2026-12-07 | T7 REMADE -> WHAT OUR FATHERS PLANTED (Taanis 23a): carob tree with its root ball in burlap, not yet planted, carob pods, scooped-corner gilt card on a limed-oak bench, sage wall; Aharoni CLM Bold (heavy block), Frank Sofer names, David body, carob brown. Picture gate 37.5. [CLAUDE-MAIN]
- 2026-12-07 | CH1 REMADE -> THE SEALED JUG OF OIL: unlit silver oil menorah + clay pach sealed with red wax, stepped card, cream-greige wall; new grouped Chanukah stack tools/remake/chg.py, Gladia CLM Bold, walnut brown. Picture gate 40/40. [CLAUDE-MAIN]
- 2026-12-07 | B12 REMADE -> LECHEM MISHNEH: two challos under one navy velvet cover in front of a round-arch card on a white Shabbos tablecloth; 'שבת' over 'אויפרוף' in Karantina Bold, name Keter Bold, David body, navy. Picture gate 37. [CLAUDE-MAIN]
- 2026-12-07 | B2 tries: shtreimel at the tisch (gates 25 hard fail L113, 27) and bimah steps 'yaamod hechassan' (29.5, 32, 35 - no platform drawn) both DROPPED by L109; nothing posted. [CLAUDE-MAIN]
- 2026-12-07 | T18 THE SAND BEGINS TO RUN (hourglass, hung scallop card, blush roses; Frank Sofer 'שמחת תנאים', Ellinia names, one rose-brown) gate 33.5 -> 37.5 (top air), machine 40, preflight clean. [CLAUDE-MAIN]
- 2026-12-08 | B17 THE SHTREIMEL ON ITS BOX AT THE TISCH (B2's concept with his kind of shtreimel, at Yaakov's word): shtreimel on its round black box lower-left, scooped-corner ivory card on a brass stand, brass wall lamp upper-right, near-black walnut; 'שבת' over 'אויפרוף' in MZ Sefer 09, name MZ Narrow 03, David body, one brown. 6 pictures, independent picture gates 24 / 27 / 37 / 40 (the last after a small retouch), machine 40/40, preflight clean. [YAAKOV-AI]
- 2026-12-09 | B17 new picture after Yaakov's "B17 still does not look like a strimal": same concept and layout, the hat now seen from the side (sable drum, pale tips, wider than high) on the lid of a taller clasped box; lamp now free above the card's corner. 4 more pictures (7-10), gates 5 (27), 6 (32, then its retouch), 7 (40 GO). Lesson L120.
```

==========================================================================================================================
## A26. NOTES DONE.md and FIX QUEUE.md
==========================================================================================================================

### File: NOTES DONE.md

```markdown
# Voice notes already read and acted on
Notes read up to: 2026-12-04_13-48-22 (by [CLAUDE-MAIN], Dec 6 - every note in designs/*/notes, both chats, checked)
C2 notes (designs starting C2-) read up to: 2026-12-04_13-47-22 (by [CLAUDE-2]) - the main chat's line above is theirs, not moved.
| Note | By | What it said | What we did |
|---|---|---|---|
| B3 2026-12-03_19-24 | Moshe's login | font all on the right side, top left empty | B3 REDONE: new centered scene + centered text (2026-12-03) |
| W2 2026-12-03_19-57-09 | [MOSHE] | don't like this font, never again; left side squeezed; must be readable | rule L33; Nesher banned; W2 REDONE with new picture + straight wide font (2026-12-03) |
| T2R 2026-12-03_21-51-54 | [MOSHE] | check the competition, (very empty) | T2R filled: names above headline, bigger headline, text down to the books |
| T4 2026-12-03_21-52-34 | [MOSHE] | not good, must be a full page idea, match the competition | T4 REDONE: new picture, instruments left, text right-aligned on the free side |
| W6 2026-12-03_21-53-53 | [MOSHE] | put the competition next to it, go through all of them | his closest card added next to all 14 of our new designs |
| C2-W2 2026-12-03_23-41-40 | [MOSHE] | "the fonts has to be spread out more to the bottom, a little bit more spacing ... look at the competition, look at the rules" | [CLAUDE-2]: C2-W2 text spread to the bottom of the card (last line 1090 -> 1290), more space between groups, "המזמינים בשמחה" added; rules L52 + L53 (RULES C2) and (o)/(p) in READ FIRST |
| C2-T1 2026-12-04_10-42-11 | [MOSHE] | "this is very very bad ... the words on top check with the competitor ... the word on tenoyim says simchas it doesn't make sense this whole fonts doesn't make sense check it against your the competitor" | [CLAUDE-2]: C2-T1 redone in ONE stately font (Keter YG Bold): "שמחת" small and straight ABOVE "תנאים" (not laid over it), no handwriting; the same banned handwriting fonts (Gveret Levin, Dana Yad) taken off C2-W3, T2, T3, B2, B5, S2, S4; rule L65 (RULES C2) |
| C2-T1 2026-12-04_13-47-22 | [MOSHE] | "delete this one this is not going to work please" | [CLAUDE-2] 2026-12-05: C2-T1 taken off the studio list (designs/index.json). Its folder stays in designs/C2-T1 so it can come back. Rule L82. |
| W5R 2026-12-03_22-02-14 | [MOSHE] | "I don't like this idea of a Kittle" | [CLAUDE-MAIN] 2026-12-06: W5R taken off the studio list (folder kept). The kittel stays out (CONCEPT LOG). |
| T4 2026-12-03_23-37-57 | [MOSHE] | stretch it top to bottom, play around with the fonts based on what you learned from him | Dec 4: text spread + his tbs-022 thin-modern set-up. Dec 6: 8 font/colour options to pick from (L81). |
| W6 2026-12-03_23-39-04 | [MOSHE] | "not even close ... very blocked ... find something different" | Dec 4: new headline set-up (wc-002). Dec 6: 6 font/colour options (L81). The picture itself is still the same - a new concept is open if he still dislikes it. |
| W2 2026-12-03_23-41-17 | [MOSHE] | "I don't like this whole thing ... different fonts ... bring it down" | Dec 4: his main wedding set-up, text spread down. Dec 6: 7 font/colour options (L81). |
| W11 2026-12-04_10-28-37 | [MOSHE] | "this looks like a Torah, we don't need that ... leave this or give it a bit background" | Not fully clear (the tablet-shaped card reads like the Luchos?). Dec 6: 3 options (only Horev and Karantina fit the narrow headline). Asked Moshe in chat whether to give it a new card shape/background. |
| T2R 2026-12-04_13-48-22 | [MOSHE] | "this is weird ... check his fonts and setups ... fix it as a rule" | Dec 4: his tbs-055 set-up + L74. Dec 6: 8 font/colour options (L81). |
| C2 notes | - | C2-T1 and C2-W2 notes already done by [CLAUDE-2] (above). No other C2 notes. | checked Dec 6 by [CLAUDE-MAIN] |
| W2 2026-12-03_19-57-09 + 23-41-17 | [MOSHE] | "left side all squeezed ... I have to be able to read it" / "I don't like this whole thing ... different fonts" | Dec 6: new chair picture without the bouquet, text centred inside the arch, 5 fonts + 2 colours to pick (L81). [CLAUDE-MAIN] |
| W11 2026-12-04 10:28 | [MOSHE] | "this looks like a Torah ... looks like the luchos" | Dec 6: card is now a plain rectangle with rounded corners, new garden-gate concept, 7 options. [CLAUDE-MAIN] |
| C2-W2 2026-12-03 23:41 | [MOSHE] | "the fonts has to be spread out more to the bottom ... more spacing" | Dec 6: text spread down the whole card, new picture, 7 options. [CLAUDE-MAIN] |
| F1 2026-12-08_11-42-26 + 11-50-18 + 11-53-02 | [YAAKOV] | "the other side name also has to have basically the son or the daughter of" / "Are you adding the mechuten?" / "where it says the name of the groom it should also say their parents" | [YAAKOV-AI] 2026-12-08: F1 got the line 'בת מחותנינו מו״ה דוד שטערן הי״ו' under the kallah's line; lines above moved up 12px, headline and below down 24px; check_text ALL OK, all 11 options clean. Other tenoyim designs not changed yet - waiting for Yaakov. |
| F1 2026-12-08_11-42-26 + 11-53-02 (the template) | [YAAKOV] | "the other side name also has to have basically the son or the daughter of ... And the template has to be there"; in chat: "Yes" | [YAAKOV-AI] 2026-12-08: the mechuten line 'בת מחותנינו מו״ה ... הי״ו' (id small-c) is now on all 15 of our tenoyim designs (D1 E1 F1 G0 T1R T2R T3 T4 T7 T8 T16 T17 T18 T19 T20; C2-T2 + C2-T3 already had it), in wordsets.json (tenoyim) and in tools/remake/tng.py. Rule L118. |
```

### File: FIX QUEUE.md

```markdown
# FIX QUEUE - every studio design through PIPELINE.md (Dec 6). Status: done / todo. Order: by category.

## tenoyim
- [todo] T4 | T4 Tenoyim (Dec 7: THE NEDAN CHEST tried, 5 pictures, best gate 34.5 - a chest + linens does not read as an engagement; needs another concept)
- [done] D1 | D1 Tenoyim - The Broken Plate (checker 92 -> fixed -> 95 PASS)
- [done] E1 | E1 Tenoyim - The Shtar and the Witnesses (FIRST-CHECK 96 PASS)
- [done] F1 | F1 Jerusalem Dawn
- [done] G0 | G0 Tenoyim - Two Doves
- [done] T1R | T1R Calla Lilies on Green Velvet
- [done] T2R | T2R Tenoyim - The Mazel Tov Call
- [done] T3 | T3 Marble at Dusk
- [done] T4 | T4 Tenoyim - The Knot
- [done] C2-T2 | C2-T2 Tenoyim - Olive Branches
- [done] C2-T3 | C2-T3 Tenoyim - The Balance Scale
- [done] T7 | T7 Tenoyim - The Young Oak
- [done] T8 | T8 Tenoyim - White Roses Gift Tag
- [done] T16 | T16 Tenoyim - The Kinyan Handkerchief
- [done] T17 | T17 Tenoyim - The Violin of the Vort

## wedding
- [todo] W2 | W2 Wedding - The Kallah's Chair (Dec 7: two remake pictures NO-GO 26; chair + bow + easel = C2-BO1 picture kind - needs a new concept, L109)
- [done] W1 | W1 Wedding - The Badeken Veil
- [done] W2 | W2 Wedding - The Kallah's Chair
- [done] W3 | W3 Wedding - The Ring
- [done] C2-W1 | C2-W1 Wedding - The Hall
- [done] W6 | W6 Wedding - The Chassan's Crown
- [todo] W7 | W7 Wedding - The Wedding Bentchers (checker 87: bigger object + echo, calm warm back, read clearly as bentchers)
- [done] W8 | W8 Wedding - The Mitzvah Tantz
- [done] C2-W2 | C2-W2 Wedding - Di Goldene Yoich
- [done] C2-W3 | C2-W3 Wedding - The First Mitzvah
- [done] W10 | W10 Wedding - Golden Apples
- [todo] W11 | W11 Wedding - The Garden Gate (checker 68: new picture, real-size closed gate, one hue, groups)
- [todo] W12 | W12 Wedding - Under the Chuppah (checker 92: real-size chuppah on the ground, lettering T13/brush/name face)

## bavarfen
- [done] B1 | B1 Bavarfen - Candies at the Aufruf
- [done] B2 | B2 Bavarfen - The Shtreimel at the Tisch (loop 93, needs Moshe)
- [todo] B3 | B3 Bavarfen - L'chaim in the Morning Light (T3 checker Dec 7, L82/L106: 'a second l'chaim drink' - tenoyim keeps the l'chaim (lekach un bronfen), B3 needs a NEW bavarfen concept)
- [todo] B4 | B4 Bavarfen - Seder HaShabbos (checker 80: repeats B7 frame - new picture idea)
- [todo] B5 | B5 The New Hat (checker 89: new set-up, not our B3; fill the object side; mute the wall)
- [todo] C2-B1 | C2-B1 Bavarfen - The Torah Mantel
- [todo] B7 | B7 The Gold Frame (checker 88: needs a bavarfen meaning; name bigger, group gaps; no Horev)
- [todo] B8 | B8 Bavarfen - The Brass Plaque on the Shul Wall (checker 84: plaque = card kind, no shul meaning, pairs with B7 - new concept)
- [done] B9 | B9 Bavarfen - From the Ezras Nashim (checker 94 -> fixed -> 100 PASS)
- [todo] C2-B2 | C2-B2 Bavarfen - Shabbos Schedule, Black and Gold
- [todo] C2-B3 | C2-B3 Bavarfen - The Candies
- [todo] C2-B4 | C2-B4 Bavarfen - Shul Notice Board
- [todo] C2-B5 | C2-B5 Bavarfen - Schedule with the Shabbos Clock
- [todo] C2-B6 | C2-B6 Bavarfen - Schedule on the Shtender
- [todo] B11 | B11 Bavarfen - The Wine Fountain
- [todo] B12 | B12 Bavarfen - Challos under the Cover
- [todo] B13 | B13 The Silver Siddur
- [todo] B14 | B14 The Overflowing Becher
- [todo] B15 | B15 The Open Chumash
- [todo] EN3 | EN3 Aufruf (English) - The Ner Tamid

## sheva-brachos
- [todo] C2-S1 | C2-S1 Sheva Brachos - The Seudah
- [todo] C2-S2 | C2-S2 Sheva Brachos - The Cello
- [todo] C2-S3 | C2-S3 Sheva Brachos - Seven Arches
- [todo] C2-S4 | C2-S4 Sheva Brachos - The Two Cups
- [todo] C2-S5 | C2-S5 Sheva Brachos - Shabbos Schedule
- [todo] C2-S6 | C2-S6 Sheva Brachos - The Whole Week
- [todo] SB1 | SB1 Sheva Brachos - Seven Candles
- [todo] SB2 | SB2 Sheva Brachos - Wine Pitcher
- [todo] EN1 | EN1 Sheva Brachos (English) - Sugared Almonds

## bar-mitzvah
- [todo] C2-BM1 | C2-BM1 Bar Mitzvah - The Wax Seal
- [todo] C2-BM2 | C2-BM2 Bar Mitzvah - The Pocket Watch
- [todo] BM1 | BM1 Bar Mitzvah - The Shtender
- [todo] BM2 | BM2 Bar Mitzvah - Seforim and Becher

## its-a-boy
- [todo] C2-BO1 | C2-BO1 Bris - Kisei Shel Eliyahu
- [todo] C2-BO2 | C2-BO2 Pidyon Haben - The Tray
- [todo] BO1 | BO1 Shalom Zachor - Arbes and Beer
- [todo] BO2 | BO2 Vach Nacht - The Lantern
- [todo] EN2 | EN2 Vach Nacht (English) - Hurricane Candle

## its-a-girl
- [todo] C2-G1 | C2-G1 Kiddush - Pressed Flowers
- [todo] C2-G2 | C2-G2 Kiddush - The Pink Cake
- [todo] G1 | G1 Kiddush - Paper Lace
- [todo] G2 | G2 Kiddush - Ranunculus

## upsherin
- [todo] C2-U1 | C2-U1 Upsherin - First Yarmulka
- [todo] U1 | U1 Upsherin - Tzitzis and Honey
- [todo] U2 | U2 Upsherin - Little Chumash

## siyum
- [todo] C2-SI1 | C2-SI1 Siyum - The Laurel
- [todo] C2-SI2 | C2-SI2 Siyum - The Last Daf
- [todo] SI1 | SI1 Siyum - The Reading Lamp
- [todo] SI2 | SI2 Siyum - The Open Gemara

## mazel-tov
- [todo] C2-M1 | C2-M1 Mazel Tov - Birth of a Son
- [todo] C2-M2 | C2-M2 Mazel Tov - From the Shul

## hachnosas-sefer-torah
- [todo] C2-H2 | C2-H2 Hachnosas Sefer Torah - The Yad
- [todo] C2-H1 | C2-H1 Hachnosas Sefer Torah - The Chuppah at Night

## seudas-hoiduah
- [todo] C2-SH1 | C2-SH1 Seudas Hoiduah - Fruit of Thanks
- [todo] C2-SH2 | C2-SH2 Seudas Hoiduah - Wheat Border

## chusen-bereishis
- [todo] C2-CB2 | C2-CB2 Chusen Bereishis - The Rimonim
- [todo] C2-CB1 | C2-CB1 Chusen Bereishis - Simchas Torah Flags

## melava-malka
- [todo] C2-MM2 | C2-MM2 Melava Malka - Three Stars
- [todo] C2-MM1 | C2-MM1 Melava Malka - The Samovar

## chanukas-habayis
- [todo] C2-CH1 | C2-CH1 Chanukas Habayis - Key and Mezuzah
- [todo] C2-CH2 | C2-CH2 Chanukas Habayis - The Blueprint

## chanukah
- [todo] CH1 | CH1 Chanukah - The Oil Menorah
- [todo] CH2 | CH2 Chanukah - Sufganiyot

## birthday
- [todo] C2-BD1 | C2-BD1 Birthday - Gift Tower (boy)
- [todo] C2-BD2 | C2-BD2 Birthday - Macaron Tower (girl)
```

==========================================================================================================================
## A27. From Moshe's computer: the second chat's ChatGPT mistakes log, the old PLAYBOOK and the old Tenoyim recipe (HISTORICAL - where they disagree with RULES.md, RULES.md wins; the ChatGPT desktop app and IMG.LY ways are retired)
==========================================================================================================================

### File: (Moshe's computer) Tenoyim designs/Tools/03 ChatGPT mistakes log (second chat).md

```markdown
# ChatGPT mistakes log (second chat) - every mistake and the wording that fixes it
Moshe's rule: every time ChatGPT gets something wrong, find the mistake, write the fix here, and put the fix in the NEXT prompt.

| # | Scene | What ChatGPT did wrong | Fix wording for the next prompt |
|---|---|---|---|
| C1 | G1 papercut v1 | Arched top (looked like his arch TCS-004); scissors small and far | "straight sides and a flat top (not an arch)"; "VERY LARGE ... about one third of the image width" |
| C2 | G2 handkerchief | The board got a gold edge = looks like a picture frame | Say "no gold edge on the board, no border, no frame around it" |
| C3 | G1 jewelry box | Thin silver rim on a standing lid reads as a photo frame | Show the object's body (box base visible), say "clearly a box, not a frame" |
| C4 | J1 / H1 v1 | Panel/card a plain square rectangle | "an elegant cartouche shape: four corners cut inward with small concave notches, thin gold line" (worked as a follow-up) |
| C5 | J1 / H1 v1-v2 | Sides dark and empty; flat cream block pasted on | "fills about 65% of the width"; "things on both sides"; "warm colour reaches all four corners"; "the light falls across the panel" |
| C6 | J1 v3 | Carved LEAVES on the box front (I asked "no plants" but did not say what carving) | "only geometric carving, no leaf, vine or floral carving anywhere" |
| C7 | J1 v3 | Asked panel 65% of the height, got about 50% (the open box base takes the bottom half); panel almost square | "the lid panel is TALL, clearly taller than it is wide, and fills 70% of the picture height; only a thin strip of the box shows below" |
| C8 | H1 v3 | The card still looks opaque and flat, not part of the scene | "the card is lit by the lamp from the right: a warm glow on its right half, a soft shadow on its left, and the city lights reflect faintly on its edge" (and the layout adds a soft glow) |
| C9 | Process | A Return key went to Claude's window (focus), so a prompt was never sent | After pasting, click inside the ChatGPT message box again, then press Return, then check that "Creating image" appears |
| C10 | J1 v4 (result) | FIXED by C6+C7 wording: tall panel, geometric lattice only, lamp glow on the panel, full sides. Keep this wording. | - |
| C11 | H1 v4 (result) | Partly fixed: warmer glow on the right half, but the card is still mostly a flat cream block | Next: ask for "a soft warm light gradient across the card and the city's golden bokeh glowing around its edges"; the layout also adds a glow |
```

### File: (Moshe's computer) Tenoyim designs/Tools/01 PLAYBOOK - exactly how we do everything.md

```markdown
# PLAYBOOK: exactly how we make a tenoyim design, start to finish (every step, every decision, every mistake)

Read "00 READ FIRST - full status and every mistake.md" first. This file is the HOW, step by step, so a new Claude can do
exactly what the main chat did. Tools mentioned are in Downloads\Tenoyim designs\Tools\.

==========================================================================================
## PART 1. The research we already did (don't redo it, build on it)
==========================================================================================
1. We studied the competitor's site https://ihopetoseeyou.com: all his tenoyim (87 designs in total across his categories;
   ~19 in https://ihopetoseeyou.com/category/tenoyim). Moshe's words: "use his concept but own design and different fonts".
2. What his designs have in common (his CONCEPT, which we copy):
   - The invitation is a real physical object photographed in a real room (stone slab, tag, plaque, scroll...), never a flat card.
   - One story prop in front, overlapping the lower-left of the object (vases of flowers, fruit, cups...).
   - A huge two-line headline שמחת / תנאים, heavy, about 2/3 of the panel width.
   - Tiers: small connector lines, bold names, big day + hall, small English, air between groups.
   - Some (TCS-012) put the text directly on a painted scene (sky/landscape) instead of on an object.
   - His scenes look AI-generated (that's why we generate ours too).
3. What we must NOT take from him: his objects, props, settings, colours, fonts, layouts. See the list in 00 READ FIRST.
4. Fonts: Moshe cares most about FONTS. We collected ~370 free Hebrew fonts (Downloads\Tenoyim designs\Fonts and the studio's
   fonts/ folder with catalog.json). Specimens are in "Fonts\Font specimens". Every design uses a DIFFERENT pairing by role:
   headline / names / big lines (day, hall, families) / small connector lines / English (always David Libre Bold).
   Pairings used so far (don't repeat): D1 Romm Vilna Title + Hadassah Bold + Drugulin CLM Bold + Hillel CLM Medium;
   E1 Shlomo Semi Stam + Frank Sofer Bold + Shlomo Bold + Keter YG Medium; F1 Frank Ruhl Libre Black + David Libre Bold +
   Frank Ruhl Libre Bold + Romm Vilna Heading; G0 Makabi YG + Keter YG Bold + Vilna Sofer Bold + Miriam Libre.
   How to choose: the headline font sets the mood of the scene (scribe/stam for a contract, gilded serif for porcelain,
   heavy serif for a painted sky, calligraphic for a warm table). Names = a strong bold book face. Small = a calm readable face.
   To compare fonts, render a specimen sheet (a line "שמחת תנאים · ביום ה׳ פרשת וישב" in every font) and look at it.

==========================================================================================
## PART 2. Inventing OUR idea for one of his designs
==========================================================================================
1. Look at his card (see "How to look at the competitor's website" in 00 READ FIRST). Write one line: his concept.
2. List what to avoid from THAT card (its object, prop, colours, layout, headline style).
3. Ideas come from the tenoyim itself: the broken plate, the shtar (written contract), the l'chaim / vort table (honey cake),
   Yerushalayim, the two families joining, the chassan's and kallah's families, Torah, a ring box... (used: broken plate,
   shtar, Jerusalem dawn, honey-cake table).
4. Test 1 (L12): "Would a Yid see this and think TENOYIM?" Scissors = upsherin, not tenoyim (Moshe rejected a papercut +
   scissors idea). Only tenoyim things: broken plate, shtar, pen/ink, l'chaim cake/schnapps, vort, chassan's watch, kallah's jewelry.
   Test 2: "Would someone who saw his site say this looks like his?" If yes, change it. Moshe rejected a gold frame with
   pomegranates on a mantel for exactly this reason (lesson L1).
5. Also vary the LAYOUT (L10): centred on an object, right-aligned next to a prop (G0), text on a sky (F1), framed, split.

==========================================================================================
## PART 3. Making the background scene (the "back page")
==========================================================================================
### 3a. Writing the prompt (the wording that works; lessons L2, L3, L6, L11)
Template (fill the [ ]):
  Create an image. Vertical 2:3, photorealistic. The [panel] must be completely blank: no text, no letters, no Hebrew,
  no logos, no watermark. [A TALL portrait-shaped ...object..., clearly taller than it is wide,] [material/edges] stands/lies
  [where]. It faces the camera straight on, not tilted, and fills about 75% of the image width and about 70-80% of the image
  height, centered [slightly right]. The [panel] is flat, smooth and completely empty. In the lower-left foreground, LARGE and
  close to the camera: [the prop]; it clearly overlaps only the lower-left corner of the [object], in front of it, and does not
  reach the middle. Behind, softly out of focus, [setting]. [Light direction], gentle shadows, shallow depth of field, palette
  of [3-4 colours], high-end editorial photography. No people, no hands, no candles, [no list of HIS things and anything
  unwanted: no plants, no leaves, no flowers, no vases, no tag, no string, no marble, no cups, no lake, no mountains...].
  The [panel] must be completely blank: no text, no letters, no Hebrew, no logos, no watermark.
For a scene where text sits on a painted sky (like F1): "The upper 65% of the image is a pale misty sky ..., completely empty
so text can sit on it"; the subject in the lower third; one prop (blossoms) in the lower-left foreground.
For a flat lay (like G0): "top-down flat lay photograph, camera directly above looking straight down".

### 3b. Generating it in ChatGPT on Moshe's computer (exactly how the main chat did it)
1. Computer use: load the computer tools (ToolSearch query "computer"), then computer_resolve_access(["ChatGPT"]) and
   computer_request_access with what it returns (also clipboardWrite: true). The ChatGPT app's window is on the SECOND
   monitor "LS27D36xG": call computer_switch_display("LS27D36xG").
2. If a click fails with "The desktop shell is frontmost", first call computer_open_application("ChatGPT").
3. The app opens in CODEX mode. Click the "Codex v" name at the top-left of the sidebar and choose "ChatGPT".
   Maximize the window. Click "New chat". Click the "Chat" tab (not "Work"). If it says "Local projects don't support Chat",
   choose "Don't work in a project".
4. Model: click the model name next to the send button; a slider appears; drag/click to the far LEFT = "Instant" (fast; image
   quality is the same).
5. Put the prompt on the clipboard (computer_write_clipboard), click the message box, press ctrl+v, check with a zoom that
   it pasted, then press Return. Don't TYPE a long prompt with newlines (Return would send it early).
6. Wait about 60 seconds (one wait action can be at most 50 seconds: split waits). Two prompts can run in two chats at once:
   after sending one, click "New chat" and send the next.
7. Look at the result (full-resolution screenshot). Check: panel blank? straight on? prop LARGE and in front? nothing like his?
   size right (tall enough)? If a fix is needed: generate FRESH with corrected wording (editing drifts: L11). A small fix
   like "make the pieces bigger" can work as a reply "Same image, but ...". Record every redo as a lesson.
8. Save: click the image (opens the viewer), click the download icon at the top right (next to "55%"). A Save As window opens
   in Downloads. Click the file-name box, press ctrl+a, Delete (it is pre-filled with a name like "Broken Porcelain Elegance";
   if you don't clear it you get "path does not exist"), type: Tenoyim designs\<ID> <Name> scene.png and press Return.
9. Press Escape to close the viewer. When finished with ChatGPT: computer_release_lock, so Moshe gets his screen back.
10. Bring it into the workspace: device_stage_files(["C:\Users\55918\Downloads\Tenoyim designs\<ID> <Name> scene.png"]);
    it arrives at /mnt/user-data/uploads/Tenoyim designs/... (wait 2 seconds before reading).
### 3c. Alternative: IMG.LY (no screen needed)
   Tool ...codesign__asset_generate, model "google/nano-banana-2", format "3:4" -> 896x1200, ~144 credits each (about 260
   left after G0). The file lands at C:\Users\55918\.codesign\workspace\assets\<id>.png; stage it the same way.

==========================================================================================
## PART 4. From scene to finished design
==========================================================================================
1. Crop to 3:4 and 1080x1440 and measure the panel: python3 measure_panel.py scene.png bg_<ID>.jpg [x y w].
   ChatGPT pictures are 1024x1536 (2:3): crop a 3:4 window (e.g. x 0..1024, height 1365) keeping the prop; zoom in (smaller w)
   so the object fills ~85% of the width (L5) but never cut off the prop. Look at the crop.
2. Decide the text area: rect = (left, right, top, bottom) inside the panel with ~50px margin; avoid = boxes where the prop
   covers the panel; for a slanted prop use left_limit(y) (G0); for an oval use ellipse (D1).
3. Make a config: copy example_E1.py to cfg_<ID>.py. Change: fonts (by role: Head, Name, Big, Small, En=DavidLibre-Bold.ttf),
   head size (head x K must be >= 160), ink (dark, the scene's colour), soft (small text; must reach contrast 4.5),
   accent (divider colour), rect/avoid, align ('center' or 'right' + right_x), gap_scale, nudge. Keep SPEC (the text) exactly;
   you may only split a long line into two (G0 did for the address and the families).
4. Run: python3 cfg_<ID>.py 0.96 -> prints [] when nothing is outside the panel or on the prop, and writes pv_<ID>.png.
   If it doesn't fit: lower gap_scale (spacing) first, then a slightly smaller headline (not below 160), never the small text.
   LOOK at pv_<ID>.png every time (a box check is not enough: the G0 divider touched the first name).
5. Put it in the studio files: python3 add_to_studio.py <ID> "<ID> <Name>" cfg_<ID> bg_<ID>.jpg <his card link> "<idea>" <repo>
   then add "competitor_image" to its design.json (his preview address + "?width=480&quality=72&resize=contain").
6. Check the text: python3 check_text.py <repo>/designs/<ID>/design.json <repo>/designs/<ID>/background.jpg -> "ALL OK".
   (Known: the time line "בשעה 8:00 בערב" uses the names font at ~32px; that's fine. E1's headline is 158px: fix to 160+.)
7. Side-by-sides: python3 side_by_side.py his_tcs-XXX.png pv_<ID>.png "HIS (TCS-XXX, concept only)" "OURS (<ID> <Name>)" "<ID> vs his"
   Look at the PHONE one: is every line as readable as his? (Moshe caught the small address this way: L8.)
8. Save to Moshe's computer with device_commit_files into Downloads\Tenoyim designs\All 9 designs\:
   "<number> <ID> <Name>.png", "<ID> vs his - side by side.jpg", "<ID> vs his - phone size.jpg". Next number: 14.

==========================================================================================
## PART 5. The studio website and GitHub (how to publish)
==========================================================================================
- Page: https://moses699.github.io/tenoyim-studio/ ; repo: https://github.com/moses699/tenoyim-studio (public, account moses699).
  Get a working copy: git clone https://github.com/moses699/tenoyim-studio (public) or download files from github.com.
- Upload with Claude in Chrome (Moshe is logged in to GitHub there): tabs_context_mcp, then a NEW tab; go to
  https://github.com/moses699/tenoyim-studio/upload/main/designs/<ID> (the folder is created automatically); find the
  "Choose your files" file input (find tool) and use file_upload with the files' paths in your workspace (they must be in
  your own working folder, max ~3.8 MB per call); wait 3 seconds; set the commit message and click "Commit changes"
  (javascript: document.querySelector('#commit-summary-input, input[name="message"]').value='<ID>: ...';
  [...document.querySelectorAll('button')].find(x=>x.textContent.trim()==='Commit changes').click()).
- designs/index.json and RULES.md: download the CURRENT version from GitHub first, ADD your entries, upload. Never overwrite.
- The page updates 1-2 minutes after a commit. Open it (add ?v=2 to skip the cache) and check your design and his side by side.
- A batch that navigates to another site must be split: one browser_batch per site.

==========================================================================================
## PART 6. The designer (why the studio exists, and how he fixes designs)
==========================================================================================
- Moshe's designer is remote (not in the office, not on Moshe's computer). He's doing Moshe a favour, so he must do as little
  as possible: no files, no tools. He built Moshe's earlier poster program on GitHub, so he knows GitHub.
- Plan: he reviews about 10-15 designs and fixes them. Every move he makes is recorded (before -> after, in his words).
  We learn his taste from that, turn it into rules, and the number of fixes per design should drop (12, 8, 4, 1, 0).
  When he approves designs without changes, the 5-a-day automatic run starts and he only spot-checks.
- How he fixes: he opens the studio page (phone or computer), sees ours next to the competitor's, taps a line to see its name
  (e.g. name-1), and tells HIS OWN AI what to change, by voice or typing: "D1, names a little bigger, date lower".
  His AI must be one that can WRITE to GitHub: ChatGPT Codex (in the ChatGPT desktop app or chatgpt.com/codex, GitHub connected
  with access to moses699/tenoyim-studio) or Claude Code (claude.ai/code). The plain GitHub app in normal ChatGPT chat can only
  READ. Codex reads AGENTS.md and Claude Code reads CLAUDE.md in the repo automatically (same text as AI-INSTRUCTIONS.md),
  so his AI already knows the rules: edit designs/<ID>/design.json, add a row to designs/<ID>/changes.md with his words,
  set status approved / needs-work, commit "<ID>: <change> - designer: "<his words>"". The page updates in a minute.
- The page's "Record a voice note" button turns his speech (Hebrew/English) into text he can copy into his AI, if he
  prefers that. The page's "Prompt for your AI" button shows the setup steps and the prompt.
- Still to do by Moshe: add the designer as a collaborator (repo Settings > Collaborators, his GitHub username) so his AI
  can save changes.
- Learning loop (the main chat or you): after his changes, read every designs/*/changes.md and the commit history, find
  patterns, add them to RULES.md ("Learned from the designer") and to the recipe, and make the next designs with them.

==========================================================================================
## PART 7. EVERY mistake so far (content AND process), so you don't repeat any
==========================================================================================
Design mistakes (rules L1-L11 are in 00 READ FIRST): looked like his (L1); prop too small/far (L2); text too small on a phone
(L5); faint thin italic address (L8); dates that contradict (L9: 19 Kislev 5787 is a Sunday; sample is now Thursday,
Vayeshev, 23 Kislev = December 3, 2026); English in a Hebrew font; small text contrast 3.2-3.9 (needs 4.5); an extra line in one
design; small lines shrunk under 22px to fit; every design the same centred layout (L10); a square card instead of tall and
"edit image" adding lavender/napkins/jars (L11); the divider under the headline touching the first name (always look).
Process mistakes (don't repeat):
- Copying the competitor's look in an early "his layout" set of designs: Moshe said "not even close / we can't copy".
- Codesign (IMG.LY design tool) on Windows can't load local fonts or local images (WASM engine): only Google fonts and web
  images work there; that's why designs are built with lay.py + the canvas/studio instead.
- Codesign font sizes need units ('120px'); a plain number became 500px.
- Downloading his pictures from the shell fails (proxy 403); a web fetch only gets a generic social image: use the built-in browser.
- A computer-use batch can wait at most 50 seconds in total.
- Clicking in ChatGPT failed when the desktop was in front: open the app first.
- Save As: the pre-filled name must be cleared (ctrl+a, Delete) or the path is wrong.
- Overwriting: one upload replaced files another step had changed: always download the current index.json/RULES/recipe first.
- Starting a "scheduled task" or a hidden background helper instead of a normal chat confused Moshe: he wants normal chats he
  can see and control.
- Not showing the result next to his: Moshe wants EVERY design shown side by side with his (full and phone), always.
- Never ask Moshe's designer to do technical work.
Moshe's preferences: short, clear answers; show him, don't describe; he clicks the final button on installs and sends; don't
send any message or email without his OK; he may interrupt: stop and wait for his direction.

==========================================================================================
## PART 8. Where we are and what's next
==========================================================================================
- Done: D1, E1, F1 (studio + canvas + side-by-sides); G0 being finished in the main chat (honey-cake flat lay, right-aligned).
- Score: first-try-right in a row 2 of 3 (G0 needed a redo). 3 in a row -> start 5 a day.
- Your job now: G1, G2, H1, H2, J1, J2 (3 of his designs x 2 of ours), each shown to Moshe next to his before moving on.
- After the designer's 10-15 fixes: learn, update rules, then automate 5 a day.
```

### File: (Moshe's computer) Tenoyim designs/Tenoyim recipe - his concept.md

```markdown
# Tenoyim recipe: "his concept, our design"

His link (concept only, never copy): https://ihopetoseeyou.com/card/tcs-001

Learned from the 87 tenoyim designs on ihopetoseeyou.com, then built as A1 (Walnut Plaque).
Follow these steps for every new design, changing only the object, the prop, the setting and the fonts.

## The 5 rules (his concept)
1. The invitation is a PHYSICAL OBJECT in a real scene (plaque, frame, scroll, slab, tag), never a flat card.
2. ONE story prop sits IN FRONT of the object and overlaps its edge (plants, vase, fruit, quill, cup).
3. "שמחת תנאים" is the HERO: huge, heavy, two stacked lines, about 2/3 of the panel width, with a carved or pressed look.
4. The text below sits in clear tiers: bold names, small connector words, the date and hall in mid-size bold, with air between groups.
5. Palette: warm stone and wood with soft daylight, OR moody plum, navy or black with gold.

## Steps
1. Generate the scene in Codesign (asset_generate, model google/nano-banana-2, format 3:4). Prompt pattern:
   "Photorealistic product mockup, vertical composition. A tall blank [OBJECT] with a smooth cream inset panel
   stands upright on [SURFACE], centered, filling about 60% of the frame height. The panel is completely empty
   and blank: no text, no letters, no markings. In the foreground on the left, [PROP] overlaps the lower-left
   edge of the object. Soft warm window light from the right, [SETTING] softly out of focus behind, gentle depth
   of field, rich natural shadows, elegant high-end editorial photography."
   Cost: about 144 credits per scene.
2. Copy the picture from C:\Users\55918\.codesign\workspace\assets\ (Claude does this).
3. Crop so the blank panel fills about half the width; 1080x1440 (3:4).
4. Find the panel edges, and lay the text RIGHT-ALIGNED inside the panel, leaving the lower-left open for the prop.
5. Cut the prop's pixels that overlap the panel into a transparent layer and put it ON TOP of the text,
   so the prop really sits in front. Check that it covers no text.
6. ALWAYS deliver each design SIDE BY SIDE with his TCS-001 (his on the left, ours on the right),
   saved as "[name] vs his - side by side.jpg", so we can check at a glance it is not similar.
   Also make a PHONE-SIZE version (each card 390px wide) to check the text reads on WhatsApp.
7. Publish as a new board in the "Tenoyim Invitation Test" design canvas.

## Fonts by role (A1)
- Headline: Keter YG Bold, carved look (light edge below, dark edge above)
- Names: Frank Ruhl Libre Bold
- Big lines (day, hall, family): David Libre Bold
- Small connector lines: Miriam Libre
- English (date, address): Lora Italic
- Ink: deep walnut #3a2618; small text #7a5c45

## ChatGPT scene rules (instead of IMG.LY credits)
Version 1. Change these rules after every test until the scenes come out right every time.
1. Use HIS CONCEPT ONLY (the 5 rules above): a real object, a prop in front, a big headline, tiers. NOTHING ELSE from him.
   - Never use his object types: plaque, picture frame, scroll, stone slab, hang tag.
   - Never use his props: plants or flowers in a vase, fruit bowls, quill, cup.
   - Never use his settings or colour pairs (stone and wood daylight, plum/navy/black with gold).
   - Test before sending: "Would someone who saw his site say this looks like his?" If yes, change it.
   - Our own ideas come from the tenoyim itself: the broken plate, the written contract (shtar), the two families, the vort.
2. Start the prompt with: "Create an image." Ask for VERTICAL 2:3 (ChatGPT makes 1024x1536).
3. The panel must be EMPTY: say "completely blank, no text, no letters, no Hebrew, no logos, no watermark" twice, at the start and at the end.
4. The panel must be flat and face the camera (straight on, not tilted), so the text can sit on it.
5. Panel size: about 55-65% of the image height, centered or a little to the right.
6. The prop sits in the lower-left, in front, and covers only the lower-left corner of the panel (never the top half).
7. Light from one side, soft shadows, shallow depth of field, a real room behind, out of focus.
8. No people, no hands, no candles burning, no religious text or symbols on objects.
9. If the result has text on the panel, a tilted panel or a prop covering the middle, reply: "Same image, but [fix]." Do not start again.
10. Save the image into Downloads\Tenoyim designs\Scenes\ named after the design (B1.png). Claude does the rest.

## Lessons log (every redo becomes a rule, so the FIRST prompt comes out right)
After every redo, write here what went wrong and the wording that fixes it, and put that wording into the prompt pattern.
- L1 (B1 test): a frame + fruit + mantel came out looking like his. Fix: rule 1 above; pick ideas from the tenoyim itself.
- L2 (Broken plate v1): the shards came out small, far away and not in front of the platter.
  Fix wording for the first prompt: "three or four LARGE shards, close to the camera, in the lower-left foreground;
  the biggest shard leans against the lower-left rim of the [object], clearly in front of it."
- L3 (Broken plate v1): what worked first time: "faces the camera straight on, not tilted" and "blank" said twice. Keep these.

- L4 (D1 layout): a round or oval object takes CENTERED text, not right-aligned; keep every line inside an
  inner oval about 80% of the rim, and the prop can stay outside the text (no cut-out layer needed).
- L5 (D1 on WhatsApp): text too small on a phone. People see these at about 390px wide, so on the 1080 picture:
  small lines at least 22px, names at least 34px, day/hall at least 42px, headline 160px or more.
  Crop so the object fills about 85% of the width, but keep the prop in the picture.
  Fewer lines: join short lines ("date · English date", "family · family"). Always check the phone-size side-by-side.
- L6 (E1 + F1): both came out right on the FIRST try. What made it work:
  * The L2 wording for the prop (LARGE, close to the camera, clearly overlaps the lower-left corner, in front of it).
  * Size asked in the prompt: "fills about 75% of the image width and about 70% of the height".
  * A "no" list of HIS things in every prompt (no water, no lake, no mountains, no balustrade, no columns, no vases,
    no flower pots, no flowers/fruit/plants), so ChatGPT cannot drift toward his look.
  * Two prompts can run at once in two ChatGPT chats.
- L7 (layout): use the shared layout engine (lay.py): the text stack is centered in a measured rectangle,
  sizes follow L5, and it checks that no line leaves the panel or touches the prop.
- L8 (address): his address reads bigger on a phone because it is upright, dark and bold. Ours was thin light-grey
  italic at 20px. Rule: address and English lines upright (David Libre Bold or similar), in the main ink colour,
  at least 27px on the 1080 picture. Never light grey italic for information people need to read.
- L9 (full text check before sending): (1) the Hebrew date, parsha, weekday and English date must all agree
  (check them with a calendar; our sample was wrong: 19 Kislev 5787 is a Sunday). Sample text now:
  ביום ה׳ פרשת וישב / כ״ג כסלו תשפ״ז / Thursday, December 3, 2026.
  (2) English text never in a Hebrew font: put it on its own line in the English font (David Libre Bold), upright, >= 26px.
  (3) Small text colour must have contrast 4.5 or more against the background (darker than you think).
  (4) Same lines in every design (no extra lines in one design). (5) Small lines never below 22px after fitting:
  if it doesn't fit, tighten the spacing (gap_scale), don't shrink the text.
- L10 (variety): D1, E1 and F1 all use the same centered stack and the same small divider. Next designs should vary
  the layout too (right-aligned like A1, split columns for the two families, a different ornament), not only the scene and fonts.
- L11 (G0): asked for a tall card, got an almost square one; "edit this image" then added lavender, a napkin and jars and changed the
  angle. Say "a TALL portrait-shaped card, clearly taller than it is wide"; fix by generating FRESH with corrected wording.
- L12 (Moshe, about a papercut + scissors idea): the prop must belong to a TENOYIM. Scissors belong to an upsherin (first haircut),
  not a tenoyim. Before using any object or prop ask: "would a Yid see this and think 'tenoyim / engagement'?" If it belongs to
  another simcha, don't use it. Belongs to tenoyim: the broken plate, the shtar tenoyim (contract), pen/ink for signing, the
  l'chaim (cake, mezonos, a bottle of wine/schnapps), the vort, the chassan's gift (watch, silver), the kallah's gift (jewelry,
  a necklace box), Yerushalayim. NOT tenoyim: scissors and hair (upsherin), tefillin and talis (bar mitzvah), baby things
  (bris, kiddush), chuppah, rings and veil (wedding), dreidel/menorah (Chanukah), wine cup for havdalah, mezuzah (chanukas habayis).
- L13 (Moshe: "yours is a little empty, plain wood; his is a full, complete picture"): fill the frame and tell a story.
  From all 19 of his tenoyim: (1) the object fills 80-90% of the height; (2) things on TWO or more sides (front-left AND
  back-right), not one prop on a bare surface; (3) a layered background (a room, shelves, lights, bokeh), never a plain
  table or wall; (4) a mood light (warm lamp, sunset, candle-glow look); (5) no empty corner bigger than about 10% of the picture.
  Every idea needs a STORY of the tenoyim moment (the signing, the plate, the l'chaim, the gifts), told by 3-5 things around the
  invitation. Add to prompts: "a full, rich, complete scene: things in front on the left AND behind on the right; the background is
  a real, detailed room softly out of focus; no empty plain areas".
- L14 (Wedding + Bavarfen): the same rules apply to every simcha, with that simcha's own things only (L12 for each):
  Wedding: the veil, the kallah's jewelry, the ring box and ring, the glass wrapped for breaking, the chuppah, the hall.
  Bavarfen/aufruf: the candies thrown at the chassan, the bimah, a Torah pointer (yad), seforim. Not his: shtreimel, silver
  candlesticks, whisky or schnapps bottles, wine glasses, violins, saxophones, pianos, lanterns, flowers.
  Sample text: wedding = Tuesday, parshas Vayigash, 5 Teves 5787 = December 15, 2026 (reception 6:00, chuppah 7:00);
  aufruf = Shabbos parshas Mikeitz, 2 Teves 5787 = December 12, 2026. Each design.json has "category" (tenoyim/wedding/bavarfen),
  and the studio shows each in its own tab.
- L18 Whole object, never cut off (Moshe on J1 v4: "the right side goes all the way to the top, it gets hacked off").
  ChatGPT makes 2:3 and we crop to 3:4, so a centred crop cuts the top of a tall object. Prompt: "the whole [object] is fully
  in the picture with empty space above it (about 12% of the height) and below it; nothing is cut off at the top".
  Our crop: never crop blindly in the middle; choose the crop so the top of the object is at least 40px below the top edge
  (only the PROP may be cut by the edge). Look at bg_<ID>.jpg before laying text.
- L19 Hand-lettered "life" (Moshe: "like the calligraphy, crooked, small, nice, the name in different sizes"; his TCS-024):
  every design gets at least one HUMAN line: the families (or the names) in a handwritten Hebrew script (Dana Yad, Gveret Levin,
  Solitreo), slightly tilted (-3 to -6 degrees), in mixed sizes (the family name bigger, "וב״ב" smaller), placed partly
  OUTSIDE the panel on the scene, in the prop's colour (gold pen -> gold ink). Its style must match the prop (pen -> handwriting).
  Not every line straight, centred and the same size.
- L20 Not always "a box in a scene" (Moshe: "everything we have is a square, inside a small drop"). Every prompt names ONE
  composition type, and two designs in a row never use the same one:
  a) TILTED: "the card lies at an angle of about 8 degrees" (his TCS-024 tilt idea, our own object).
  b) FLAT LAY: "top-down, camera directly above"; the object and props cut off by the picture edges.
  c) TEXT ON THE SCENE (no card): "the upper 60% of the picture is an open, softly lit area (sky / glowing wall / silk),
     completely empty, so text sits on the scene itself" (F1, his TCS-012).
  d) CLOSE-UP BLEED: "the paper is so close it fills 85% of the picture and runs off the right edge".
  e) LAYERED: "two or three papers overlap at different angles, the top one blank" (his wedding w-037 idea).
  f) SILHOUETTE: torn edge, arched top, scalloped, round, tag, die-cut, never a plain rectangle.
  g) SEE-THROUGH: "a frosted vellum / glass panel through which the scene shows softly".
  h) OFF-CENTRE: "the card on the right two-thirds, the prop big on the left third".
- Score: W1, W2, W3, B1 all came out right on the FIRST ChatGPT try (with the L6 + L11 + L13 wording). The rules are ready.
- Score so far: first-try-right in a row = 2 of 3 (E1, F1). One more and the rules are ready for 5 a day.

## D1 Broken Plate (done) - the model for "our own idea"
- Scene: ChatGPT (Instant), prompt "Broken plate" + the L2 shard wording. Saved as Tenoyim designs\D1 Broken Plate scene.png
- Crop: x70 y150, 910x1213 of the 1024x1536 picture, resized to 1080x1440 (platter fills ~85% of the width).
- Headline: Romm Vilna Title 163px, gilded gold gradient, centered, light edge below.
- Names: Hadassah Bold. Big lines: Drugulin CLM Bold. Small lines: Hillel CLM Medium. English: Cormorant Garamond italic.
- Ink: deep sage-black #2d3530; small text #6b7468; gold #9a7430. Small gold line with a diamond under the headline.

## E1 Shtar (done) - our idea on his TCS-001 concept
- Scene: blank deckled cotton paper held by a brass clip on a walnut board, on a forest-green leather desk;
  brass wax-seal stamp, red wax sticks and a dish of melted wax in front. Crop: y 90, 1024x1365.
- Fonts: headline Shlomo Semi Stam (scribe look); names Frank Sofer Bold; big lines Shlomo Bold; small Keter YG Medium.
- Ink #2a1d14, small #6e5a48, wax-red diamond #8a1c1a.

## F1 Jerusalem Dawn (done) - our idea on his TCS-012 concept (scene as background, text on the sky)
- His TCS-012: https://ihopetoseeyou.com/card/tcs-012 (painted lake, mountains, balustrade, navy heavy headline).
- Ours: painted dawn sky (top 65% empty), Old City walls and Tower of David, cypress and olive trees,
  almond blossoms in the lower-left. Crop: y 120, 1024x1365.
- Fonts: headline Frank Ruhl Libre Black in deep terracotta #6b2a1a with a soft light glow; names David Libre Bold;
  big lines Frank Ruhl Libre Bold; small Romm Vilna Heading.

## Goal: automate 5 a day
When the first prompt comes out right with no redo, 3 times in a row, the rules are ready. Then:
1. Keep a list of scene ideas (object + prop + setting + palette), all our own and none like his.
2. Every day, a scheduled run takes the next 5 ideas, fills the prompt pattern, generates the 5 scenes in ChatGPT,
   checks each against the rules (blank panel, straight on, prop in front, not like his), redoes any that fail,
   and records each redo in the Lessons log.
3. Each passing scene gets the text layout and is saved in Tenoyim designs, ready for Moshe to review.

## Rejected (too close to his)
- B1 test (gold frame + pomegranates on a mantel): too similar. Not used.
- The old B and C plans below (frame, scroll + cup) are cancelled for the same reason.

## The 6-design plan (old, being replaced)
- A1, A2: walnut plaque with olive and wheat, in a study (A1 done)
- B1, B2: linen card in a slim gold frame on a mantel, with pomegranates in front (burgundy and gold)
- C1, C2: half-unrolled parchment with a wax seal on navy velvet, with a silver kiddush cup in front
```

==========================================================================================================================
## A28. SCORES.md - every gate and check, every point lost
==========================================================================================================================

### File: SCORES.md

```markdown
# SCORES - every loop round (design | round | machine/40 | eye/60 | total | lost | fix)

## B2 Bavarfen - The Chassan's Shtreimel (PLAN, Dec 6 23:59)
simcha bavarfen (black+gold / amber / cream) | kind SCENE | concept: the shtreimel the chassan will wear - the aufruf Shabbos
is his first Shabbos as a chassan at the tisch (becher removed = repeat) | balance DIAGONAL (shtreimel lower-left, chandelier
glow top-right) | card: notched corners, gold double border | slot T2 heavy sefer (Shlomo Bold) | body Frank Ruhl | ink: dark
brown from the fur, one hue + dark gold accent on the shul line | MECHITEN stack, headline "שבת / באווארפן"

## B3 Bavarfen - L'chaim in the Morning Light (PLAN, Dec 6 23:59)
simcha bavarfen | kind POSTER (light, not his dark whisky posters) | concept: the l'chaim after the aliyah - a crystal decanter of
whisky in the morning light (B8 barrel = the whisky repeat, gets a new concept later) | balance POSTER: decanter right, text
column left | slot T3 heavy block (Secular One) | ink: deep amber-brown from the whisky, one hue | CHUSEN stack: "באווארפן"
one word, chassan name at the bottom (fixes Moshe's B3 note: "all on the right side and the top left is empty")
B3 | round 1 | machine 26/40 | - | - | gate: sample date text (bavarfen needs "שבת קודש פרשת מקץ" + English date); F3 false overlaps | fixed the CHUSEN stack wording; score.py now loads google: fonts from the local copy
B3 | round 2 | machine 40/40 | eye 56/60 (V5 8: whisky is still shared with B8 until B8 gets its new concept; V6 7: middle block a little small on the phone; V8 5: no signature-script font yet) | 96 | - | PASS
B2 | picture 1 | shtreimel cut by the left edge (V1) -> fix prompt | picture 2 | shtreimel covered 45% of the card (X2) -> fix | picture 3 | OK but the shtreimel is small (19% of the height)
B2 | round 1 | machine (expected 40) | eye 49/60 (V2 5: object 19% of the height, want 30-60; V4 4: busy sun-stripes behind; V6 6: dense middle; V8 5: no signature font) | 89 | biggest loss V2 + V4 | picture 4: bigger shtreimel kept at the far left + calmer wall
B2 | picture 4 | bigger shtreimel but in FRONT of the card (covered 30% of it) -> lesson L85 | picture 5 (fresh prompt, card off-centre, object beside) | shtreimel cut by the left edge -> fix | picture 6 | OK
B2 | round 2 | machine 40/40 (Drugulin + Romm Vilna options swapped for Frank Sofer + Suez One: lines too close) | eye 53/60 (V2 7: shtreimel 23% of the height and both decorations on the left - poster-like balance; V3 5: card 57% wide; V6 7; V8 5: no signature font) | 93 | - | NEEDS MOSHE (6 pictures used; next try: an even bigger object beside a card that starts at 40%)
W7 | picture 1 OK (bentchers beside a deckled card, lights top-right) | round 1 | machine 34/40 (Keter + Drugulin options: hall line touched the address) -> wed.py spacing follows the mid size | round 2 | machine 40/40 | eye 56/60 (V2 8: both decorations on the right, object 22% of the height; V5 9: the bentchers read a little like books; V8 5: no signature font) | 96 | PASS
B4 | picture 1 OK (carved walnut frame on green silk, FRAME kind) | round 1 | machine 32/40 (score.py read "fonts/fonts/..." for Drugulin + Romm Vilna - fixed) | round 2 | machine 40/40 | eye 55/60 (V5 8: our 7th schedule card - the frame is new, the card type is not; V6 6: column text small on the phone; V8 5) | 95 | PASS
W7 | CHECKER (independent) | machine 40 | eye 47 (V2 5 object 28% + glow on the same side; V4 3 loud navy + gold bokeh; V5 5 reads as books, his wc-014 set-up) | 87 | FAIL -> redo
B4 | CHECKER (independent) | machine 40 | eye 40, hard fail X4: same picture idea as our B7 (frame on green fabric) + 7th schedule card | 80 | FAIL -> new concept
B5 | CHECKER first check | machine 40 | eye 49 (V3 3 hat only 31% wide, lower-left empty; V4 3 apricot wall sat 0.33; V5 5 same set-up as our B3 mirrored, 'shul' not readable) | 89 | FAIL -> streak 0
B7 | CHECKER first check | machine 40 | eye 48 (V5 5 a frame is a card KIND not a bavarfen object, frame like his bfm-001; V6 4 name tiny + groups run together, gaps 1.5x not 2-3x; V8 3 Horev = modern (L16), 4 options only 2 families) | 88 | FAIL -> streak 0
B8 | built with the B5/B7 lessons before its first check: plaque on muted ebony shul wall, groups gap 37 vs inside 12 (3x), name in a second face, 6 font families, no Horev, 'קידושא רבא' | machine 40/40 | sent to the checker
B8 | CHECKER first check | machine 40 | eye 44 (V4 3 patchy muting seams round the lamps; V5 0 'plaque' = card kind (my own L89.1), nothing says shul, set-up pairs with our B7; V8 3 name in the headline's family, headline words same size, no real thin option) | 84 | FAIL -> streak 0
B9 | PICTURE GATE (independent) picture 1 kiddush cake stand | 26.5/40 NO-GO: kiddush = our B11 (and retired B6) set-up + meaning, sweets like B1, card too small/flat | -> new concept before any text (the gate saved a full round)
B9 | PICTURE GATE picture 2 (ezras nashim lattice, ogee card) | 20/40 NO-GO: no hero object (V2 0), nothing in the picture says shul, ogee card + star lattice reads mihrab/mashrabiya (O2 dignity risk), ogee = our EN1/T2R | -> picture 3: balcony view down to the bimah + open Torah + aron, twin-arch Luchos card
B9 | PICTURE GATE picture 3 (balcony over the rail, bimah + Torah + aron, Luchos card) | 34.5/40 -> GO after 2 fixes (Gothic -> round arches; bigger level card) + even muting (0.18) | machine 40/40 | sent to the checker (FIRST check)
B9 | CHECKER first check | machine 40 | eye 54 (V3 3 card flat - no thickness/stand/shadow; V4 3 snakeskin AI texture on the rail; headline only 53% of the card width) | 94 | FAIL by 1 -> streak 0 (closest yet: the picture gate works; the losses are picture REALISM)
B3 | CHECKER first check (built Dec 7 before the checker) | machine 40 | eye 49 (V4 3 peach wall 0.24; V5 5 second l'chaim drink = T3, no ORIGINAL; V8 3 name in headline face, Horev option, fake thin, all Frank Ruhl) | 89 | FAIL
W11 | CHECKER first check (built Dec 6 before the checker) | machine 34 (M7 3 colours, M8 0.24) | eye 34 (V4 0 loud dark dusk sky; V2 5 toy gate; V5 5 gate half open = not 'locked', repeats W10 set-up) | 68 | FAIL
B9 | CHECKER re-check after fixes | machine 40 | eye 60 | 100 | PASS (redo - does not count for the streak; shows the loop + gate + L93 reach 95+)
W12 | PICTURE GATE picture 1 (chuppah pole + canopy corner in a chandelier hall) | 32/40 NO-GO: indoor hall chuppah reads modern - chassidim hold the chuppah under the open sky; hall + gold-rim card repeats our C2-W1; back 0.15 vs his wedding 0.07; chuppah also in our C2-H1 (Torah procession) | -> fix: outdoors, pale open sky
W12 | picture 2 (fix: outdoors, pale open sky) + even muting 0.10 | machine 40/40 | sent to the checker (FIRST check)
W12 | CHECKER first check | machine 40 | eye 52 (V5 5: pole stands on the card's plinth = table-high column, not a real chuppah; chuppah cousin C2-H1 unresolved; V8 3: Frank Ruhl Black led B8 too (T13), all Hebrew Frank Ruhl, name face another heavy sefer, 'שמחת' 0.50, no brush option) | 92 | FAIL -> streak 0
D1 | PICTURE GATE new plate picture | 35/40 NO-GO: shards flat (17% of height), thick tile-like, echo a crumb; platter/room/light full marks | -> shard-only fix prompt
D1 | picture 2 (shard fix: jagged thin shards, one leaning up, ~30% height; medium echo shard) | machine 40/40, preflight clean | sent to the checker (FIRST check)
W12 | redo after checker 92: new picture (real chuppah, pole on the ground, canopy roof overhead) + lettering per L95 | machine 40/40, preflight clean | re-check pending (does not count)
D1 | CHECKER first check | machine 40 | eye 52 (V2 5: left-heavy, echo shard too small; V4 3: snakeskin AI texture on the linen + melted acrylic stand feet; S2 headline 50% of the plate) | 92 | FAIL -> streak 0
W12 | CHECKER re-check after redo | machine 40 | eye 45 (V3 3 card 58% x 63%; V5 5 C2-H1 cousin; V6 4 name 56 under the 58 day line; V8 3 Yehuda soft + Gladia same style, no brush) | 85 | FAIL (redo; fixes broke L90.3) -> L97 preflight
T16 | PICTURE GATE (hand lifting a plain handkerchief) | 27/40 + X6 hard fail (hands) + reads as a waiter's napkin / white flag; set-up like G0/D1 | NO-GO -> promptlint.py (L98)
D1 | CHECKER re-check after redo | machine 40 | eye 55 (V2 5 echo pair small/level) | 95 | PASS (redo - does not count for the streak)
W1 | PICTURE GATE edit 1 (big satin veil) | 27/40 NO-GO: reads as a satin scarf on a gold-edged board (L30/T16 zone), pool covers the card corner, gold satin curtain 0.27 | -> fix: matte gathered badeken veil; mute curtain
W1 | PICTURE GATE fix 2 (matte crepe, knotted band) | 24/40 NO-GO: still reads as a scarf knotted on a gold-edged board (L30/T16 cousin), covers 11-24% of the card, glossy curtain stripes | -> 2 fixes failed: fresh prompt (veil over a round arch, falling behind both sides)
W1 | PICTURE GATE fresh picture (veil behind a round-arch card) | 35/40 NO-GO: veil only behind = reads as a draped arched mirror (covered mirror = shiva sign, L94) / welcome sign; thin brass rim; crepe AI grain | -> fix: veil fold over the front top, real paper board
W1 | PICTURE GATE veil-fold fix | 32/40 NO-GO: a sheeted arched slab reads as a ghost / a matzeiva at an unveiling; card 57% tall under the fold | -> W1 parked; concept planner agent to propose gate-safe concepts (L100)
E1 | PICTURE GATE (concept planner L100: shtar + the witnesses' quills, symmetric) | 37/40 GO with a realism flaw (sheet wider than its block) -> my stretch retouch 37 (reflection seam, block touches the inkwells) -> clone retouch 37 (1px seams) | -> lesson: fix props with a fix prompt, not a stretch retouch
E1 | fix prompt (block wider, gaps) + re-gate | picture 40/40 GO | machine 40/40, preflight clean | sent to the checker (FIRST check)
W6 | PICTURE GATE (planner: gold crown on a cushion) | 23/40 NO-GO: cushion cut, crown small, card = W10's; reads as a storybook/Purim crown; MINHAG: Chazal banned bridegrooms' crowns after the Churban (Sotah 9:14 'gazru al atros chasanim') | -> W6 crown concept needs Moshe's decision
E1 | CHECKER first check | machine 40 | eye 56 (V6 4: lower stack not truly grouped - real ink gaps 22/12/26/9/27/22; headline 56% and narrower than the day line) | 96 | PASS - FIRST-CHECK PASS #1 (streak 1)
T17 | PICTURE GATE (planner: vine with a purple cluster + green echo) | 30/40 NO-GO: his tca-004/tcs-021 already have grapes on the living vine top-right (planner's ORIGINAL claim false); CG-looking cluster; two kinds vs 'same kind' | -> fresh: one cane in an arch over the card, two matching dark clusters as a symmetric pair
T17 | PICTURE GATE (cane arch over the card, 2 clusters on twine) | 27/40 NO-GO: set-up = our E1 (centred card in a walnut block + symmetric pair); CG spotted grapes; twine/nails = sukkah decoration | -> fresh: living vine from a trunk on a wire, card off-centre on a stone ledge
T17 | PICTURE GATE (living vine from a trunk, pair of clusters, deckled arched card on a stone ledge) | 32/40 NO-GO: arched slab on a stone ledge outdoors = matzeiva; set-up like our T3; dappled light + AI texture on the wall | -> L103
T17 | PICTURE GATE (living vine + paper in a walnut easel) | 32/40 NO-GO: V5 now 10/10; spotted lilac grapes + scaly bark (V2 5), paper skewed 4.5 deg and 69% tall (V3 3) | -> fix prompt (grapes, straight card, bark)
T17 | fix (unblemished grapes, straight card) + RE-GATE | 37/40 GO (V3 half: card 68.8% tall, weak contact/wall shadow) | -> one more fix for height
T17 | height fix + RE-GATE | picture 40/40 GO | machine 40/40, preflight clean, headline 435 > day line 383 | sent to the checker (FIRST check)
T17 | CHECKER first check | machine 40 | eye 54.5 (V5 7.5: two clusters together in one corner read as one full vine like his tcs-021, card = E1's; V8 3: 3rd heavy-sefer tenoyim headline in a row, Ozrad names had no ״ ׳ glyphs = fallback) | 94.5 | FAIL by 0.5 -> streak back to 0? NO - the streak counts first checks IN A ROW: E1 pass, T17 fail -> streak 0
T3 | PICTURE GATE (schnapps in ice + honey cake) | 35/40 NO-GO: reads as water + bread at phone size; AI crackle on frost and crumb | -> fix: two schnapps kosos, flat glossy honey cake
T3 | fix 2 (stoppered decanter, glossy cake) + RE-GATE | 27/40 NO-GO: ice like cut gems, stipple frost, wall 0.24 peach with streaks like B3, decanter repeats B3, no original visual device | -> FRESH prompt (picture 4): bottle frozen into a block of ice, greige wall
T3 | picture 4 + local frost/crumb smoothing + mute 0.7 + RE-GATE | picture 40/40 GO | machine 40/40, preflight clean, Lulav CLM headline 465 = 71% of the card > day line 360 | sent to the checker (FIRST check)
T3 | CHECKER first check | machine 40 | eye 55 (V5 5: concept near cousin of B3 'a l'chaim drink', L82 across categories) | 95 | PASS -> streak 1. Fixes applied after: names 62->55, F4 Hadassah -> Yehuda CLM Light (real thin option), Lulav label 'brush', C1 Black sets every line near-black (no stripes); B3 back in the queue for a new concept
T7 | concept planner (Choni's carob, Taanis 23a) -> picture 1 crown cut at the right edge -> fix 1 (tree 12% smaller) + mute (bench more) + PICTURE GATE | 37.5/40 GO (V5 concept half: bokser + planting can read Tu B'Shvat without the text) | machine 34 -> 40 (F6 Lulav 150 < 158 min, mid 0.25 -> HMIN 162, mid 50), preflight clean | sent to the checker (FIRST check)
T7 | CHECKER first check | machine 40 | eye 55 (V5 5: bare picture does not say tenoyim - bokser + young tree = Tu B'Shvat; Choni fits any simcha) | 95 | PASS -> streak 2. Fixes after: F6 Lulav -> Karantina Bold (touched the leaves), day/hall 50 -> 54, idea trug -> bowl. Open for Moshe: does the planting idea read as tenoyim?
W2 | remake: picture 1 (Tehillim on the seat) gate 26 NO-GO (L108 sefer on a seat, chair over the card, showroom look); picture 2 + fix (bow, footstool, side table) gate 26 NO-GO: same picture kind as C2-BO1 (ivory carved chair + bow beside a card on a brass easel), spine on the left, still reads as a generic 'princess chair' | PARKED - the kallah-chair picture kind is taken by C2-BO1 (Kisei shel Eliyahu); W2 needs a new concept (or Moshe)
T4 | remake THE NEDAN CHEST (planner): picture 1 + 2 fixes gate 29.5 (hero small low-right, stool easel, set-up like T3/T7/T17, linens read trousseau); set-up 2 (card standing on the chest) + fix + wall extension gate 34.5 (card only 59% tall - no room for the tenoyim text at our sizes; 'dresser + towels' without the words) | PARKED after 5 pictures (L85) - the nedan does not read as an engagement by itself
CH1 | remake THE SEALED JUG OF OIL: picture 1 + fix gate 29.5 (hero 30% corner group, slate dark wall, seal too small) -> fresh prompt (gate's fix) + fix (menorah 10% smaller, 5% edge air) + mute + seal/jug smoothing + PICTURE GATE | 40/40 GO | machine 36 -> 40 (mid 0.40 -> 56px), preflight clean (hosts in Hadassah, no cool option) | sent to the checker (FIRST check)
CH1 | CHECKER first check | machine 40 | eye 52 (V5 5: set-up = our T3 / T7 mirrored - card on a low brass easel, tall object left, small object lower-right on wood; his rulebook lists an oil jug; V8 3: Gladia heavy sans right after T7's Aharoni heavy sans) | 92 | FAIL -> streak back to 0. Cheap fixes applied (F4 -> Lulav brush, colour options one-tone headline); a new picture with a new SET-UP is still to do
CH2 | remake (snowy window + sufganiyot) gate 35 NO-GO (one lonely group) | STOPPED - Moshe Dec 7 07:22: 'We dont need chanukah or holidays, we need to perfect bavarfen, tnoim, sheva brachos, oifruf etc.' Holidays are out of the loop; CH1 stays as it is (checker 92).
SB1 | remake THE CLOCHE (planner): gate 30 NO-GO (reads as catering with the card covered, 'seudah' = C2-S1, no echo, AI-mush reflection) | dropped (L109) -> planner v2 (the wedding cake the day after)
SB1 | v2 THE WEDDING CAKE THE DAY AFTER (planner): picture + fix + edge extension + gold-keeping mute, gate 32 NO-GO: set-up = T7 again (card left in a low foot, tall hero right, echo lower-left, pale wall) - V5 5; right-edge synthetic sideboard strip grainless + a peach bloom top-left (V4 3); also a 3-tier fondant cake may read 'not ours' for a chassidish family | parked; asked Moshe whether our own set-ups may repeat when the object/meaning is new
B12 | remake LECHEM MISHNEH (planner, L111): picture gate 34 (card 66% tall, mute seam on the card rims) -> mask fixed -> RE-GATE 37 GO (V3 half: card 65% tall) | machine 40/40, preflight only the card height | sent to the checker (FIRST check)
B12 | CHECKER first check | machine 40 | eye 45 (V3 3 card 66% tall; V5 5 challos say Shabbos not aufruf, 4th food meaning in bavarfen; V6 4 name 58px = 0.31 H, 6 bold lines, gaps 1.9x; V8 3 Karantina Bold = B9's headline, same sample text = twins) | 85 | FAIL, streak stays 0. Text fixes applied after: Yehuda Light headline, name 0.35 H, kiddush not bold, new sample text
B12 | Moshe 09:40 'More like a Shabbat schedule for the Chalas' -> text changed to a SHABBOS SCHEDULE card (his ss kind, two columns, new tools/remake/sched.py; buildr reflow keeps schedule rows side by side) | machine 40/40, preflight only the card height | a redo: needs a re-check, does not count for the streak

## B17 Bavarfen - The Shtreimel at the Tisch, his kind of hat (PLAN, Dec 8, [YAAKOV-AI])
Why: Yaakov's notes on B2 (Dec 7 13:26 + 13:27 "make another option, same thing just showing a shtraimel, take inspiration from I hope to see you") and Dec 8 in chat "What it shows now is a spudic" (L119). A font option cannot carry its own picture, so the shtreimel version is its own design B17; B2 stays as it is.
simcha bavarfen | kind SCENE | concept = B2's on purpose (the chassan's shtreimel on the tisch) | balance DIAGONAL (hat lower-left, brass wall lamp upper-right behind the card corner) | card: ivory, scooped corners, double gold line, brass stand | pictures: Yaakov's ChatGPT in his Chrome, prompts in the work folder (promptlint clean)
B17 | picture 1 | the same low smooth fur band as B2 -> rejected by the maker (L119) | picture 2 | upright tails with golden tips, but the card 65% tall and fur at the left edge -> fix prompt | picture 3 | sent to the gate
B17 | gate 1 (independent) | 24/40 NO-GO: V2 5 (hat 25% of the height, half hidden behind the card, no velvet top - reads as 'a piece of fur'), V5 5 (the concept hangs on the hat), V3 3 (card 58% x 70%), V4 3 (wall not near-black) | fresh prompt: whole hat in front of the card's lower-left corner, seen slightly from above so the velvet top shows, near-black wall
B17 | picture 4 | right kind of hat, whole, velvet top, but 46% of the picture width over 29% of the card -> fix prompt (20% smaller, card taller) | picture 5 | sent to the gate
B17 | gate 2 (independent) | 27/40 NO-GO: V1 8, V4 6 (wall near-black now), V2 5 (hat 21% of the height), V5 5 (hat = 'a fur pouf, still the low one': about 9 fat lobes, not his fine brush-like upright fur), V3 3 (card 61% x 66%, hat covers 13% of it) | 5 of 5 pictures used -> stopped; a 6th picture needs Yaakov's or Moshe's word. Gate's lesson: a bare shtreimel beside a 62% card can only be about 18% of the height (his own bfc-008 hat is about 19% - his pedestal makes the group big); to pass V2 the hat must stand on its round hat box / a stand, or RUBRIC V2 must allow low objects.
NOT posted to the studio. Pictures and both gate files are on Yaakov's computer in C:\dev\work\B17.
B17 | picture 6 (Yaakov: "1, hat on its box") | fresh chat, fine brush-like fur, hat on its closed round black box (group 31% of the height), card 61% x 67% | gate 3 (independent) 37/40, blocked only by L112.5 (card under 70% tall); the gate's own retouch: card stretched 60px taller through blank card + wall, mirror pad at the left
B17 | gate 4 (independent re-gate of the retouch, L99) | 40/40 GO, no retouch fault; hat alone 21% (31% with its box), hat + box cover 8-9% of the card width (L85 asks 6%) - no points taken | text built (tools/remake/build.py, 6 options clean, names out-ink the day and shul lines L116), posted, MAIN = MZ Sefer 09 (promote: Frank Ruhl Black is B8's lead, T13), machine 40/40, preflight clean -> to the independent checker
B17 | Dec 8, Yaakov on the posted design: "B17 still does not look like a strimal" (the hat was seen from above: a soft fur ring with an open hole in the top) | picture 7 (fresh prompt: hat from the side at eye level, stiff straight fur, taller box with seam and clasp) = a make-up brush pinched at the bottom, black fur | picture 8 (one fix: full-width base, chestnut sable) + maker's retouch (card stretched 110px taller, 63% -> 70%)
B17 | gate 5 (independent) | 27/40 NO-GO: V1 8, V2 5, V3 3, V4 6, V5 5. Fur is now his bfc-008 kind (side view, upright sable, pale tips, no top) but at 390px it reads as a big shaving brush with the box as its handle: fur wider than the box, lower edge hidden behind the lid rim, flat rectangle with no round shading or flare; card only 53% wide; lamp and fur under 3% air | 8 pictures used (limit 5) -> a 9th needs Yaakov's or Moshe's word. Gate's fix for a new picture: hat clearly narrower than the lid (8-10% of lid showing each side), sitting on the lid with its curved lower edge and contact shadow, shaded as a round drum flaring like bfc-008, camera 5-8 degrees above the lid, card >= 60% x 70% as generated, 45px air.
NOT posted: B17 on the studio is still the gate-4 picture that Yaakov rejected. Pictures 7-8 and gate5.json are on Yaakov's computer in C:\dev\work\B17 and C:\dev\work\B17c.
B17 | Dec 9, Yaakov: "1, make picture 9" | picture 9 (fresh prompt with gate 5's fix): hat truly on the lid and narrower than the box, but low and domed like a pouf, no pale tips | picture 10 (one fix: taller, flat top, pale tips) + maker's retouch (card stretched 158px taller with grain, 22px mirror pad left)
B17 | gate 6 (independent) | picture 10 as delivered 32/40 NO-GO: V5 5 (hat square 1.05:1, L119 wants wider than high; fur ginger, saturation 0.83 against his 0.59), V3 3 (card 58.7% wide). The gate's own retouch: fur pressed to 86% in the left strip, fur saturation x 0.72, card columns widened 18px -> card 60.3% x 70.2%
B17 | gate 7 (a second independent agent, L99 re-gate of gate 6's retouch) | 40/40 GO, no retouch fault; hat 'reads at 390px as a sable shtreimel of his kind resting on its box', still tidier than his (rounded shoulders, no outward fan at the top) - no points taken | text moved with the card (same fonts and options), machine 40/40, check_text ALL OK, preflight clean, posted -> to the independent checker. Old picture kept as background_v1.jpg.
B17 | independent re-check on the new picture (Dec 9, c2c5dc8) | 95/100 PASS, no hard fail: machine 40, eye 55. V5 back to 10 (hat on its own clasped box is seen at phone size); V2 5 - hat 'real' half: rounded shoulders and no fan at the top, a little more golden than his, box too low to hold the hat; the checker noted no owner sign-off on this exact hat | Yaakov then saw it: "Yes, it does" (look like a shtreimel) - recorded in changes.md; score not changed by the maker. No-point fixes left: family line 42 -> 38-40, a taller box and 62% x 72% card in any future picture.
```

==========================================================================================================================
## A29. Our MZ fonts: USE_GUIDE.md and HELD_BACK.md
==========================================================================================================================

### File: fonts/mz/USE_GUIDE.md

```markdown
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
```

### File: fonts/mz/HELD_BACK.md

```markdown
# MZ fonts not in the studio
See withdrawn.json (from CLAUDE-2, v2 Dec 7). v2 (162 fonts) replaced batch 1 + batch 2; batch 3 adds MZ Narrow 01 + 03.

## Batch 5 (Dec 7 2026)
Held back by the font creator (not installed): MZ Mix 054, 058, 062 - handwriting נ goes below the line (reads ן, gap in תנאים).
Installed: MZ Mix 055, 056, 057, 059, 060, 061, 063, MZ Narrow 08. Checked here: all 27 letters, ׳ ״ |, 0-9, A-Z, metrics 950/-340.
Narrow for "אויפרוף" on bavarfen cards: MZ Narrow 08 (heavy, 2.16 em) and MZ Mix 057 (light, 2.08 em).

## Batch 6 (Dec 7 2026)
Installed: MZ Hand 01-14 (Hebrew cursive handwriting, kind "script") and MZ Mix 064-067. Checked here: 27 letters, ׳ ״ |, 0-9, A-Z, metrics 950/-340.
Note: in the Hand fonts ״ sits high and loose ("נ"י" reads as נ "י at small size) - use them for a family/signature line without ״, or for one-word names; not for "נ״י"/"וב״ב" lines.

## Batch 7 (Dec 7 2026)
Installed: MZ Hand 15-26. Checked here: 27 letters, ׳ ״ |, 0-9, A-Z, metrics 950/-340.
MZ Hand 23 and 26 are hand-PRINT (block letters by hand) and set ״ tight - usable for warm name lines ("יוסף נ״י").
The other ten are Hebrew cursive like batch 6: ״ sits loose, so family/signature lines without ״ only.
```

==========================================================================================================================
## A30. Tool reference - every script in tools/ (its own header)
==========================================================================================================================

### tools/cardsize.py
```text
Measure the real card in a background picture (P1: 60-80% wide, 70-88% tall). python3 tools/cardsize.py <background.jpg>
The card = the largest bright, low-saturation connected area. Prints [w, h] as fractions + the bbox.
```

### tools/check_text.py
```text
Quality gate for one studio design (rules L5, L8, L9, L42, L73, L75; rulebook v1.0 C07).
Usage: python3 check_text.py designs/ID/design.json designs/ID/background.jpg
Exit code 0 = ALL OK, 1 = something failed (the pre-commit hook then BLOCKS the commit).
```

### tools/contact.py
```text
Concept gate helper (L91): python3 tools/contact.py <category> [new_picture.jpg]
Makes /tmp/ours_<category>.jpg - every background of OUR designs in that category (plus the new picture first), with ids,
so a new picture / set-up is compared with ours BEFORE it is used (L89.2).
```

### tools/eye.py
```text
render a studio design (base) full + phone size side by side: python3 eye.py ID out.jpg
```

### tools/inkcheck.py
```text
(no header - read the script; first lines below)
import json, numpy as np, sys
from PIL import Image
bg=np.asarray(Image.open('background.jpg').convert('L')).astype(float)
for i in range(1,7):
    d=json.load(open(f'design_P{i}.json')); bx={x['id']:x for x in d['boxes']}; L={l['id']:l for l in d['lines']}
    r=np.asarray(Image.open(f'r_P{i}.png').convert('L').resize(bg.shape[::-1])).astype(float)
```

### tools/learn_from_designer.py
```text
Learn from the designer (L28). Run in a clone of moses699/tenoyim-studio:
    python3 tools/learn_from_designer.py            -> writes LEARNED FROM DESIGNER.md
For every commit whose message starts with [DESIGNER] or [DESIGNER-AI], compares design.json before/after and lists
every change per line: font, size, colour, position, text. Claude then reads the list and turns repeated patterns into rules.
```

### tools/mkopts.py
```text
Add font + colour OPTIONS to an existing studio design (rule L81). python3 mkopts.py <ID> <font1> <font2> ...
```

### tools/preflight.py
```text
Preflight before the independent first check (L95). python3 tools/preflight.py <ID> <recent ID> <recent ID> <recent ID>
Prints problems the checker took points for (V8 / C7 / S2) that score.py does not see. Exit 1 if any.
```

### tools/promote.py
```text
Make one option the MAIN look of a design (rule L115): python3 tools/promote.py ID OPTION_ID "reason" [WHO]
- design.lines become the lines with that option applied (the front page and the first view show it);
- the old main is kept as option 'P0' ("Previous main"), so nothing is lost;
- every other option keeps looking exactly as before (values it relied on from the old main are written into it);
- the promoted option is removed (it is now the main), and a changes.md row is added with before -> after.
```

### tools/promptlint.py
```text
Lint an image prompt BEFORE sending it (L98). python3 tools/promptlint.py "<prompt text>"  (or -f file)
Catches the hard fails and rejected ideas that cost whole pictures (X6 hands, L30, L92 ogee, L94 indoor chuppah ...).
```

### tools/score.py
```text
MACHINE half of the scorecard (RUBRIC.md, 40 of 100 points). python3 tools/score.py <ID> [<ID> ...]
Renders the base design + every option with the repo fonts and checks: quality gate, 7 options, centred, inside the card,
not under the prop, no overlaps, fills the card. Writes designs/<ID>/score_machine.json. The VISUAL half (60 points) is
scored by Claude looking at the picture (LOOP.md).
```

### tools/remake/bav.py
```text
bavarfen MECHITEN stack (his order, study 06b): parents invite, 'שבת / אויפרוף' 2 lines, chassan, Shabbos, shul, kiddush, family.
```

### tools/remake/bavc.py
```text
bavarfen CHUSEN stack (his bfc cards): the chassan invites, one big word 'באווארפן', Shabbos, shul, times, chassan name.
Cascades from the real headline size; the free room is shared EVENLY between the groups (S4/S5).
```

### tools/remake/bavg.py
```text
bavarfen MECHITEN stack with real GROUPS (S5): lines inside a group sit close (gap IN), the free room is shared evenly
BETWEEN the groups, so the between-gap is 2-3x the inside gap. Checker lesson Dec 7 (B7: groups ran together).
```

### tools/remake/build.py
```text
Generic remake builder: python3 buildr.py <config.py>  (config defines D, SHAPE, BLOCK, CX, LINES(reg,bold,hf,hs), PAIR, COLORS, META, FONTFILES)
```

### tools/remake/chg.py
```text
CHANUKAH stack with real GROUPS (S5): his ch-030 order - בס"ד + invite, 'מסיבת' small over a big 'חנוכה' (T9),
the night + date + lighting time, the place, the hosts. Hosts in a second face nf (L90.3). One hue (C1).
```

### tools/remake/mute.py
```text
Even saturation muting outside the card (L90.1: no boxes, no seams). python3 mute.py in.jpg out.jpg card_mask.png|x0,y0,x1,y1 [factor_default] [region=x0,y0,x1,y1,factor ...]
Every pixel outside the card gets its saturation scaled; regions get their own factor, blended with a wide soft feather.
```

### tools/remake/post.py
```text
post a remade/new design into the studio with options. python3 post.py <spec.json>
```

### tools/remake/sbg.py
```text
SHEVA BRACHOS stack with real GROUPS (S5): בס"ד + invite, 'שבע' small over a big 'ברכות' (T9), in honour of the chassan and
kallah (names in a second face nf, L90.3), the day + date + time, the place, the hosts. One hue (C1).
```

### tools/remake/sched.py
```text
BAVARFEN SCHEDULE stack (his ss-002..008: 'שבת באווארפן' on top, the chassan, the parsha + candle time, then TWO columns of
events - Friday night on the right, Shabbos day on the left - each a gold label, the place bold, the time; motzei; the family).
Rows of the two columns share a 'row' key so buildr moves them together.
```

### tools/remake/tng.py
```text
TENOYIM stack with real GROUPS (S5): his order (D1/tenoyim study) - opening, the couple, 'שמחת' small over a big 'תנאים' (T9),
day + date, hall + time, the families. Names in a second face nf (L90.3). One hue (C1). Free room shared between groups.
```

### tools/remake/wed.py
```text
wedding text stack (his order) for a card panel: top..bottom, centre CX. Used by cfg files.
```

### tools/remake/wedg.py
```text
WEDDING stack with real GROUPS (S5, L89.3): lines close inside a group, the free room shared evenly BETWEEN groups.
T9: thin/brush 'שמחת' (its own face sf) over a heavy 'חתונה'. Name in a second face nf (L90.3). One hue (C1).
```

### tools/picture/grab.py
```text
Save a picture grabbed from ChatGPT in the browser.

How it is used (rule L52 - never click Download in ChatGPT, it opens a Save box on Moshe's screen):
1. In the ChatGPT tab, run this JavaScript (javascript tool of the browser). It draws the newest generated picture on a canvas
   and returns it as text that starts with IMGDATA:
     (async () => {
       const imgs = [...document.querySelectorAll('img')].filter(i => i.naturalWidth >= 800);
       const im = imgs[imgs.length - 1];                 // the newest big picture in the chat
       const c = document.createElement('canvas'); c.width = im.naturalWidth; c.height = im.naturalHeight;
       c.getContext('2d').drawImage(im, 0, 0);
       return 'IMGDATA:' + c.toDataURL('image/jpeg', 0.92);   // keep it under ~780,000 characters (L50 C2), else lower 0.92
     })()
2. Save the tool's answer (the JSON the tool returned) to a file, then:
     python3 tools/picture/grab.py <tool_result.json or .txt> raw.jpg
   It finds the IMGDATA: text, decodes it and prints the size (ChatGPT gives about 1024x1536 or 1086x1448).

Sending a prompt (L70): open your OWN tab, check the box is EMPTY (L66 - never clear someone else's draft), then
     const el = document.querySelector('#prompt-textarea'); el.focus(); document.execCommand('insertText', false, PROMPT);
check the box holds exactly the prompt (L61), press Return, check 'Creating image' shows. Wait about 110 seconds.
```

### tools/picture/mute_example.py
```text
(no header - read the script; first lines below)
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, binary_dilation
im=Image.open('bg2p.jpg').convert('RGB'); hsv=np.asarray(im.convert('HSV')).astype(float); H,S,V=hsv[...,0]/255,hsv[...,1]/255,hsv[...,2]/255
f=np.full(S.shape,0.74); f[1190:]=0.72
green=(H>0.15)&(H<0.45)&(S>0.22); pink=((H<0.06)|(H>0.88))&(S>0.15)
```

### tools/picture/pad.py
```text
(no header - read the script; first lines below)
import numpy as np,sys
from PIL import Image
from scipy.ndimage import gaussian_filter1d, gaussian_filter
a=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float)
L,R,T=int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
H,W,_=a.shape
```

### tools/picture/retouch_cloth_example.py
```text
(no header - read the script; first lines below)
import numpy as np, cv2, sys
from scipy.ndimage import gaussian_filter, binary_dilation, binary_fill_holes, label
FD=int(sys.argv[1]) if len(sys.argv)>1 else 1
g1=cv2.imread('background_g1.jpg'); H,W=g1.shape[:2]; g1f=g1.astype(float)
hsv=cv2.cvtColor(g1,cv2.COLOR_BGR2HSV).astype(float); Hh,S,V=hsv[...,0]/180,hsv[...,1]/255,hsv[...,2]/255
lin=np.median(g1f[1300:1420,100:330].reshape(-1,3),0)
```

### tools/hooks/pre-commit
```text
!/bin/sh
Quality gate (RULES L76): every staged design.json must pass tools/check_text.py, or the commit is blocked.
Turn it on once per clone:  git config core.hooksPath tools/hooks
```
