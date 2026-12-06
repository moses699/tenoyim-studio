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
