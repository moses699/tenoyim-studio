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
L121 (Dec 9, Yaakov, shown two planner ideas in words before any picture - L32): seven envelopes for the seven nights of sheva
  brachos: "A different idea"; then mayim acharonim, with the planner's note that every object that plainly says one of our
  simchas is already used: "Peklach for aufruf". Lessons: (1) a planner idea that needs a sentence to explain (a week of
  invitations, 'the end of a seudah') is not offered - the object must say the simcha by itself with the card covered (L107,
  L111.3); (2) when every plain icon of a simcha is taken, do not go to a far-out object: tell the owner, and only on Moshe's or
  Yaakov's word make a SECOND, clearly different picture of a held icon (B17 after B2; B18 peklach after B1 / C2-B3). Write his
  words in the idea and the registry so the checker does not score it as a repeat (X4), and make it different from the earlier
  one in object form, set-up, card shape, palette and camera; (3) no exact counts above 2 in a concept (image models miscount).
L122 (Dec 9, Yaakov on B9: "We need words on the puroches. The sefer torah should not be shown oipen when noone is there, it's not
  respectful"): (1) a Sefer Torah is never shown lying open in an empty shul - with no people in our pictures (X6) that means
  never open: the bimah is closed under its cover, the Torah is in the aron. (2) A paroches carries words. The image model
  cannot write Hebrew, so the picture is made with a plain paroches and WE letter it afterwards with a real font (gold, softly
  blurred to match the focus), words with no Name: 'כתר תורה'. These words are not an X6 fail (owner's word); any other
  letters in a picture still are.
L123 (Dec 9, Yaakov on B8: "This looks like in the middle of the night ... a brown background ... Lit up nicer"): a near-black
  wall or room reads as night to him. A dark set-up is lit: lamps on, the wall a clearly visible warm brown, not ebony.
L124 (Dec 9, B19/B20/B21 picture gates 29, 26, 32 - all NO-GO; Moshe: "make a few different ones ... with a shtreimel but a different
  concept ... a real shtreimel like they have over there" with his bfc-005, bfc-002, bfc-008): (1) ChatGPT does NOT draw his kind of
  shtreimel from words, even with the L119/L120 wording: 9 pictures gave a shaggy fur ring / Russian hat, a striped fur block, a
  fur cake, a shaving or paint brush, and a fur muff with a six-panel kippah. What made it worse: a hat block with a neck under the
  hat (reads as a brush handle), 'vertical tails' (gives stripes), 'flare' (gives a brush), my own size numbers that asked for a
  2:1 shape. Next try only with the owner's OK: show ChatGPT the shape of his hat as a picture reference, not words. (2) Sister
  designs of one round must differ in CAMERA, set-up side and PALETTE, not only in the object around the hat: B20 (hat lower-left,
  card right, level camera, taupe-oak) was a twin of B19 at phone size. (3) Mute with masks cut to the real shapes; rectangles left
  a peach patch behind B20's arch and a ring around the siddur (L90.1 again). (4) A poster backdrop must be dark enough for cream
  text down to the bottom of the text area: aim for linear L about 0.08 (still brown, L123), measured on edge columns too.
L125 (Dec 9, Moshe by voice: "You're not using a realistic shtreimel like the pictures [on] I hope to see you. Can we give ChatGPT
  that actual poster? ... Not one poster, all three ... I don't want to copy that frame. I want to make exact similar, same idea.
  But exact same shtreimel."): for a shtreimel, ChatGPT gets HIS three shtreimel pictures (bfc-005, bfc-002, bfc-008, the
  text-free card backgrounds) attached as REFERENCE photos, with the first lines of the prompt saying: use them ONLY for the
  shtreimel (same shape, tails, colour, proportions); copy nothing else (no frame, slab, pedestal, roses, box, glass, marble,
  layout, watermark, text). The scene, card and layout stay our own. Attach: load each picture with crossOrigin='anonymous' into
  a canvas in the ChatGPT tab, make Files, paste them into the composer with a ClipboardEvent, then insert the prompt. Never
  commit his pictures to the repo.
L126 (Dec 9, Moshe by voice on bfc-008: "the mix of fonts ... He has the fonts laying one way on the right side, we need to be
  creative with that"): his bfc-008 puts the top block centred (Yiddish opening, a huge heavy-serif 'באווארפן' in a warm rust
  ink, the day and the shul in bold serif, the address), and the LOWER block (a small rust brush-script 'החתן' over the
  chassan's name in heavy serif, two lines) set in a column BESIDE the object, on the free side of the card, not centred under
  everything. Our shtreimel designs (and later others) carry at least one such layout: the name block beside the hero, its own
  centre line in the free side, mixed type (a script label + a heavy name), aligned to the hero's height.
L127 (Dec 9, B19/B20/B21 checker 96 / 97 / 97.5 - gaps it found): (1) a MECHUTEN card (the parents invite: 'הננו מתכבדים')
  always ends with the parents' family line (B20 had none - 3 points). (2) An L126 side column must read as deliberate: its centre
  at least 10% of the card width away from the card's centre line, or flush to a margin (B19 at 6% read as a stack slightly off
  centre - 4 points). (3) A small script label ('החתן', 'בננו החתן') is a thick-thin brush/script at about 50-56px, never the
  faintest line on the card. (4) An ORIGINAL that only shows as a faint effect at 390px (B21's walnut mirror) earns half the
  originality points - ask for it boldly in the prompt. (5) A poster (design.json "kind": "poster") has no card: preflight and
  post.py now accept that; V3 then scores the dark text area's room and contrast.
L128 (Dec 9, 18:51, Moshe by voice on B19/B20/B21: "You're not following the rules that we have. And I hope to see you the
  shtreimel is not even close to the picture. That's number one. Number two, you constantly bring me for the center picture
  ... the arch. Always using the same. He has more like stones of different things. How he sets it up. The font is okay over
  there. The one on the right is very plain. You need to be more colorful, more in details."): (1) Giving ChatGPT his whole
  posters as references was not enough - it still drew a sleek fur drum. Give it a CROP OF HIS HAT ONLY and ask for that exact
  shtreimel (the long glossy tails fanning outward, the black velvet top), then put ours next to his hat before the gate; if it
  is not close, it does not go on. (2) No more arched cards for a while (B20, T20, W-, many others used it): his cards are
  STONE and other materials - a chipped marble or limestone slab, a rough stone tablet, torn thick paper, a framed panel -
  each design a different one (L39 again). Never a stone tablet that reads as luchos or a matzeiva (L103). (3) His pictures are
  RICHER and more colourful than our muted ones: flowers (cream roses, hydrangea), warm bokeh, gold, layered detail in front,
  middle and back. Our muting went too far: keep the background around saturation 0.15-0.22 (his bavarfen median 0.15, never
  our grey 0.10), keep the flowers and gold in colour, and do not grey a whole picture down. (4) A poster may not be a plain
  backdrop with one object (B21 "very plain"): it needs his richness - a setting, light, a second element, colour.
L129 (Dec 9, 18:52, Moshe: "Go through again all his Shabbos Ofrufs ... the background, which is the real photo looking, and then
  ... where the words ... the setup and the style ... and the types of fonts. I need you to create all these rules again ...
  reset the rules ... you're missing it"): the new bavarfen study is rulebooks/06c (all 33 cards, photo layer and words layer).
  It wins over 06/06b. Headlines may be two EQUAL heavy lines; posters set the text in a FLUSH-RIGHT column beside a big object
  (design.json "align": "right", x = the right edge - the studio, build.py and score.py all support it); warm, coloured,
  festive pictures; rich card materials; the chusen card's name big on 2 lines in the headline colour.
L130 (Dec 9, B22-B24 gates): (1) The shtreimel works only from HIS hat crop (bfc-005, source rect 410,640,480,560) pasted into
  ChatGPT with the prompt - B22 and B24 came out as his hat at once. Keep that reference and wording for every shtreimel.
  (2) Never lift or mute a backdrop with RECTANGLE masks (B22 gate 2 = 34: dark box patches behind the bottle). Use one tone
  curve over the whole frame (lift the darks, back to unchanged by luma ~150) or a mask cut to the real shapes (L124.3).
  (3) A black card lying flat on a field of fur is HIS bfm-011 (B23 gate 1 = 18, hard fail X4) - never that set-up.
  (4) preflight now accepts an equal-size 2-line headline (0.95-1.05, 06c C1) as well as the 0.55-0.65 small word.
L131 (Dec 9, checkers on B22-B24): (1) Sister designs must not reuse the same hero rendering in the same pose - B22, B23 and B24
  all show his bfc-005 hat tipped on its side because the reference crop is tipped. Next time ask in words for a different
  pose per design ("standing level on its rim", "seen from the side") and check it against the reference before the gate.
  (2) A bavarfen main headline must be a HEAVY face of his type (06c C1/C2): narrow heavy, heavy sefer, heavy block - not a
  medium display face (B23 lost V8 with MZ Display 18). (3) Sister designs get their own sample name, shul and address.
L132 (Dec 9, 20:21, Moshe: "the Strymel is a little too skinny ... compare it to what he has"): (1) His hat is a LOW, WIDE drum,
  tilted toward the camera, with a flat wide top rim, long pale-tipped tails and a big velvet opening. (2) We now have our OWN
  studio shtreimel photo (made in ChatGPT on white, no watermark; /home/claude/hat/our_hat1.jpg - keep a copy with the work).
  Give THAT as the model ("replace the shtreimel with EXACTLY the attached one") instead of his watermarked crop. (3) Never
  cut-and-paste a hat into a picture by hand: it failed three gates (old hat peeking out, grey halo, soft, wrong light).
  Let the image model redraw it in the scene, then gate. (4) The Shutterstock photo his designer uses (1341582254, Cheskygo)
  costs money - ask Moshe before buying any stock photo, never copy or clean a watermarked preview.
L133 (Dec 9, 21:13, Moshe: "the triangle [shtreimel] is not proportion big enough for the picture. Also, the place where we
  put the fonts ... we need different concepts. Go back to I Hope to See You and look what he does"): read rulebooks/06d.
  (1) The shtreimel is the hero: >= 40% of the picture width on card designs, 55-70% on posters. (2) The text holder changes
  per design - sculpted cartouche, columns/facade, hanging tag, torn paper, scroll, embossed card, envelope set, stand/podium,
  flower arbor, graphic frame, or a poster - never again only plain/arched/framed rectangles.
L134 (Dec 9, gates on B25-B27): a BIG shtreimel (L133) must still leave the words room. Put it at one LOWER CORNER, about
  40-50% of the picture width, covering at most the holder's outer 15-20% (never its centre or widest part) - B25-B27
  overshot to 50-67% wide and covered a third of the holder. Ask for each design's hat in its OWN pose in words (level on its
  rim / seen from the side / turned), not "the same tilt" - B22-B27 all came out in our_hat1's one pose. Round holders (a lid,
  a plate) cannot be 70% tall: test that the full text fits before the gate.
L135 (Dec 10, Moshe, after several rounds: "you can't squeeze the shtreimel like that", "you can't make the shtreimel
  higher on one side", and choosing the level hat: "A is better ... but it's still raises in the back"): a shtreimel is a
  firm, EVEN cylinder - straight upright sides, the fur the SAME HEIGHT all the way round (the back as high as the front,
  the left as high as the right), the top rim a flat level ellipse, a small velvet crown (~30% of the width) in the centre.
  Never round, bulging, squashed, lopsided, or rising at the back or on one side. Model photo:
  assets/shtreimel/our_shtreimel_level.jpg. (assets/shtreimel/our_shtreimel_back_higher.jpg was a misreading - do not use it.)

L136 (Dec 10, Moshe on tcs-025 -> T21 and tbs-055 -> T22, by voice: "same layout, different background", "this font is not close
  similar to his ... what other fonts are similar", "the top three lines shouldn't be copy paste ... find something else that he
  uses somewhere else ... mix that in", "I'm going to do a few of them with you ... then a prompt that you can make automatically
  five or 10"): the HIS-LAYOUT REMAKE method. (1) LAYOUT: read his card's text layer in the browser (each line's text, font-family,
  size and centre as per-mille of the card - the card is an <img> '...-watermarked-bg-...jpg' with the text drawn over it) and keep
  his line order, groups, tiers and relative sizes; raise only lines that would fall under our minimums (small lines >= 22-24px,
  names out-ink day/hall L116). (2) FONTS: match each of his fonts (usually 3: a headline face, a book face in two weights, a
  signature script) with tools/fontmatch (rank all our Hebrew fonts, then decide by eye) - never a font that only 'feels' close.
  (3) WORDS: never his exact lines in the finished design - build each block from wording he uses on his OTHER cards, mixed, same
  line count and length, our own sample names (L131.3). Exception on Moshe's word: T22 keeps his words for now ("keep exact
  words for him. We'll do the change later"). (4) PICTURE: our own picture by all our rules; HIS holder idea may inspire (Moshe on
  tbs-055: "look at his stone ... so original ... the two pillars") but never his material+shape+framing together (L80).
  (5) Moshe's own approval of a flower/holder picture for this series counts under L121.2 (T21 roses: "I love it", "It's amazing").

L137 (Dec 10, Moshe on the T22 draft next to his tbs-055: "look how different it is. When after the words לבוא ולקחת חבל, he
  has some space. It looks a little stuffed up ... his is a little taller ... much more read easily", "study well his spacing between
  what and what", "I like the fact that you didn't copy the word for word and you kept the layout, but keep the layout that he has
  with these fonts", "this got to be added as a rule for the future"): in a his-layout remake (L136) keep HIS VERTICAL RHYTHM, not
  only his line order. (1) Measure every line's centre and size from his text layer (tools/fontmatch/read_card.js) and place our
  lines at his centres, scaled linearly from his first to his last line onto our text area (tools/remake/side.py place_his) -
  never squeeze his text into a short box with the builder's even reflow. (2) His rhythm (tbs-055, in our 1080x1440 px): small
  lines 1.45-1.5x their size apart; the couple block tight; a BIG air after the headline (~55px of clear space) and before the
  family signature (~85px); the day block, the hall and the time each separated by ~45px of clear space. (3) His text spans about
  70% of the picture height (15% to 85%): the holder must be tall enough for that - ask for a taller holder before shrinking or
  crowding the text. (4) The family signature is big (~0.6 of the headline) and easy to read; until our calligraphy font exists use
  a clear, tall face, never a thin scribbly handwriting (Moshe did not like MZ Ktav on T22). (5) Keep the wording our own
  (mixed from his other cards, L136.3) - Moshe likes that it is not word for word.

L138 (Dec 10 19:12, Moshe on T22, which still had his tbs-055 words: "keep the layout, keep amount of words and everything, but
  change the wording a little bit because it can be a copy. Look at other designs ... don't copy the אולם פרדס יואל. Use a
  different name of a hall that he uses ... Same thing, זעליג ווייס. Use a different name. The same thing, יואל אקערמאן ...
  בן מו״ה נאמען - put a fake name", "Make it a rule."): when we use HIS layout we must change the words - ALWAYS, from the first
  build (this replaces the "keep his words for now" exception in L136.3). (1) Keep his line count, line order and about the same
  number of words per line. (2) Re-word every block: openings from phrasings he or the community use on OTHER cards (בשבח והודיה
  לשוכן מעונה / הנני מתכבד / להשתתף בשמחתינו ...), never his exact lines. (3) Every person is a NEW made-up name - chassan,
  kallah, both fathers, grandfathers, the signing couple - never his sample names and never ours already used (L131.3); placeholders
  like 'נאמען' become real-looking made-up names. (4) The hall: a DIFFERENT hall name, one he uses on another card (not the one on
  the card we follow), with a different address. (5) Date: our standard sample date (tools/check_text.py).

L139 (Dec 11, Moshe on the B28 kiddush picture: "Nah", "when you give me images, you go and you get me modern images. There's a
  Hasidic crowd that have a different style ... do a bottle of whiskey"): the PICTURE STYLE is chassidish, not modern. Not a
  minimal, clean, catalogue / boutique / Pinterest look (bare walnut wall, sparse modern stand, a few cookies). His crowd's look is
  RICH and TRADITIONAL: heavy dark carved wood, deep velvet (burgundy, bottle green, navy) with gold embroidery or fringe, antique
  silver, cut crystal, warm low light, fullness - things you see on a chassidish Shabbos table and in a rebbe's house. When his
  card uses a drink (whiskey, bronfen), use a drink - a premium unlabelled bottle - in our own set-up. Ask in every picture prompt
  for this chassidish richness, and drop an idea that only works as a modern still life.

L140 (Dec 11, Moshe on the B28 draft: "I don't want the decanter", "You have to put it in one page ... one next to each other. His
  and ours."): (1) every his-layout draft we show Moshe is ONE picture with HIS card and OURS side by side, same height, labelled
  (tools/sidebyside.py; his picture stays local, never committed). (2) When his card shows a drink bottle and Moshe asks for a
  bottle, use a real BOTTLE (glass bottle with a cork or cap, no label), not a crystal decanter.

L141 (Dec 11, Moshe on the B28 draft: "Its too close lets flip whiskey bottle on the other side", "Look at the spacing and size
  and grouping of fonts and also the name is too close in the bottom we cant be so close to his"): (1) a his-layout remake must not
  read as his card: put the main object on the OTHER side from his (a mirror of our own picture is fine when nothing in it has
  writing) and set the text column on the free side. (2) The father's / signer's name at the bottom must NOT use his signature
  font or look: give it a different family (B28: Frank Ruhl Libre Bold instead of his condensed Yiddishkeit-style name) and keep
  clear room above the bottom border. (3) When we have more lines than he does (our date + English), do not squeeze them into his
  centres: build our OWN clear groups, the same small pitch inside a group and one bigger, even gap between groups (more after the
  headline, which has descenders), with sizes in his proportions (blessing lines small, about 24).

L142 (Dec 11, Moshe on B28: "Remove english date so there is more space let his space"): on a his-layout remake, when HIS card has
  no English date, leave ours out too and use the room for his spacing. check_text no longer requires the English bavarfen date
  (the Hebrew date and parsha are still required).

L143 (Dec 11, Moshe on the BM3 bar mitzvah pictures: "Take away the talis because a bar mitzvah boy does not have a talit. Please
  create this as a rule and understanding"; "the tefillin bag is an old tefillin bag. We're talking about Bar Mitzvah boy"):
  (1) BAR MITZVAH: NO TALLIS anywhere in the picture (in our chassidish world a boy wears a tallis only after his wedding). The
  hero is the boy's NEW tefillin. (2) The tefillin bag is the boy's NEW bag: small and crisp, like today's bar mitzvah sets
  (e.g. malchutjudaica.com "classic collection": black or grey velvet with gold or silver embroidery; only an example, other
  makers are fine), never an old, worn or big bag, never with letters. (3) Mix: traditional chassidish setting (mahogany, velvet,
  silver, carving) with the boy's new, modern-looking set (his i-104 is modern: calligraphy and clean shapes).
  (4) A text holder should not be a plain square frame: give it a shape or a detail (deckled edge, carved crest, a softly shaped
  gilt frame), and keep the holder straight and front-on (no tilt, no keystone).
  (5) Moshe (Dec 11): "His [tefillin] is brand new ... Our [tefillin] looks old ... also old covers for the table. Same idea, but new.
  It's like nice, make it clean." EVERYTHING in a bar mitzvah picture is BRAND NEW AND CLEAN: glossy tefillin with crisp square
  edges, smooth glossy straps in a neat coil, crisp new velvet with no wear, creases or dust, bright polished silver. Put
  "EVERYTHING IS BRAND NEW AND CLEAN" in every bar mitzvah prompt.
  (6) Moshe (Dec 11): "you have to use more modern [tefillin] bags ... Look at the link"; "Look at his [tefillin], I-104, brand new";
  "a boy doesn't wear silver trim"; "The bag in the back is old." The boy's tefillin are PLAIN high-gloss jet black (fresh lacquer
  shine, razor-sharp square edges, wide square base, glossy new straps) - NEVER silver covers. The bag is the MODERN shop bag
  (malchutjudaica.com classic collection, seen Dec 11): flat and square with a top zipper, black crushed velvet, a bold gold
  embroidered crown in the centre, a few small clear crystals, thin gold stripes down one side - NOT a drawstring pouch, not a
  soft old velvet bag with a thin vine border. Never a name or letters on it.
  (7) Moshe (Dec 11, on the crown bag on every picture): "a lot of people use the leather. Let's get a mix from a few different
  timeless bags." Do NOT give every design the same bag: vary it - black velvet with a gold crown and stripes; smooth black leather
  with a debossed crown and gold foil line; navy quilted leather with a small gold metal crown; black pebbled leather with a gold
  stitched border and a small gold plate - always new, square, crisp, no letters.
  (8) Moshe (Dec 11): "always match the color, just the concept of that leather or the quilted goes on top." When a bag style
  (smooth leather, quilted leather, pebbled leather, velvet) moves to another picture, recolour it to that picture's palette
  (navy velvet table -> navy quilted leather; burgundy velvet -> burgundy leather; green wall -> bottle-green leather).

L144 (Dec 11, Moshe on B26, the round meat board made by [CLAUDE-PC]: "Take out the date from all of them" and "No, don't put back
  the date ... fix the studio"): a design whose design.json has "no_hebrew_date": true is not required to have the line
  "ב׳ טבת תשפ״ז" (tools/check_text.py). "שבת קודש פרשת מקץ" stays required. Set the field ONLY on a card where Moshe himself said
  to take the date out, and write his words in that design's changes.md.

L145 (Dec 11, Moshe on BM3-BM9: "think about the coloring in reference to the background, in reference to the [tefillin bag], that it
  should be contrast. And look at ... his website, also how he does the fonts based on such an image concept ... all the time we
  need to learn, and I don't have to repeat these"): TEXT COLOUR COMES FROM THE PICTURE. Checked on his bar mitzvah cards (Dec 11):
  every line in ONE deep colour taken from the scene's main colour - steel blue rgb(34,64,93) on the blue curtain (bmi-013), navy
  rgb(24,48,72) on navy (bmi-009), deep maroon-brown rgb(48,24,24) on brown + gold (bmi-011), black on neutral (bmi-012).
  So on a light card: pick the deep colour of the bag / velvet / wall in OUR picture (navy, burgundy, bottle green, charcoal),
  dark enough for strong contrast (check_text >= 4.5), and use it for all the text; a second colour only if he does it on that
  kind of card. Never default to one plain black on every design. See rulebooks/12 Font colours.md.

L146 (Dec 11, Moshe on BM3: "you're mixing modern and traditional because the furniture is traditional, font is modern, the
  [tefillin] bag is also a little between ... it has to click"; "We need to use a mix of fonts ... The top, bar mitzvah, maybe we
  find something different or more like bold ... I'll pick and choose"): the FONTS MUST MATCH THE PICTURE'S STYLE. Traditional
  scene (carved wood, gilt, velvet, silver) -> classic Hebrew fonts (Keter YG, Romm Vilna, Hadassah, MZ Heavy, Horev, sofer/stam)
  with Frank Ruhl / David lines; modern scene (marble, brass, studio, plain walls) -> modern sans (Heebo, Assistant, Karantina,
  IBM Plex, Rubik) or a modern serif (Suez One). The headline may be BOLD even when his is thin. Never show one font set only:
  make several mixes per design (headline + lines + a different script for the name) and let Moshe pick. Check every script
  font has the letters (Ktavbold has NO Hebrew; Lulav CLM has no ״ - write נ"י).

L147 (Dec 11, from the font-creator chat [CLAUDE-2] via Moshe: "WHERE OUR FONTS ARE - CHECK THIS EVERY TIME, WE KEEP ADDING FONTS"):
  (1) Before choosing fonts for any design, read the NEWEST fonts/catalog.json from GitHub (git pull first). (2) Open-licence fonts
  (Google, Culmus, Open Siddur, our MZ fonts) are in the repo under fonts/. (3) "Do not share the file" fonts (Ot Chaim memorial
  fonts, Fontshok, Fontimonim/AlefAlefAlef free, Lia Fonts) are listed with "where": "PC" and live only on Moshe's computer in
  C:\Users\55918\Downloads\Tenoyim designs\Fonts\ - use them in designs, NEVER upload the files anywhere public. (4) Ot Chaim fonts
  are memorial fonts from the handwriting of people who were killed: use with respect, never on joke or silly text. (5) Still
  banned: Gveret Levin and Dana Yad (L42/L65); "Dana" from Fontshok (Dana Ben Oved) is a different font and is allowed. (6) If a
  listed font's file can't be reached, say so; never download fonts yourself.

L148 (Dec 11, Moshe: "there's another website. It's called simchacard.com. I want to study that website as well and be able to start
  using from them different designs"): SimchaCard is our SECOND competitor source. Study: rulebooks/13 SimchaCard study.md. Their
  cards can be remade with the same his-layout method (L136-L142: his layout, our closest fonts, our words and names, our own
  original picture, flipped where it reads too close); read their text layer with tools/fontmatch/read_svg_card.js (their card is
  2550x3300 = 8.5 x 11 in). Their pictures stay local (/home/claude/study/simchacard/), never in the repo. New card type to add:
  the "Zmanim" Shabbos schedule (aufruf and sheva brachos) - their best sellers there.

L149 (Dec 13, Moshe on the first SimchaCard remake, T-0077: "We're doing our own style with his concept." then "No, I can't copy
  his exact style. It's got to be like totally different. So you got to come up with some ideas."): from his card we keep ONLY the
  text layout and line order (L136). The PICTURE must be a TOTALLY DIFFERENT idea - not his set-up with new colours (a flat-lay card
  on an envelope with the broken plate, as he has, is a copy even in velvet and silver). Offer several new picture ideas first, in
  our own rich chassidish style (L139), and let Moshe pick. "He's more simple" (L148) describes him, not what we copy.

L150 (Dec 13, Moshe on the pen card TC1, via [CLAUDE-PC]: "the English date got to be removed on this card, please. Only on this
  card."): a design whose design.json has "no_english_date": true is not required to have the English date (the "Dec" / English
  line that tools/check_text.py asks for). The Hebrew date and parsha stay required. Like L144: set the field ONLY on a card where
  Moshe himself said to take the English date out, and write his words in that design's changes.md.

L151 (Dec 13, Moshe: "Every time I ask you to make a change, don't delete, just make add-ons so we could mix and match between all
  of them."): a requested change is an ADD-ON, never a replacement. Keep every earlier version (pictures, layouts, font mixes,
  colours) and show the new one next to them; on the studio the new look goes in as an extra option or a new numbered version,
  and the old ones stay (see also keep_old_bg and "nothing removed" on B25/B27).
L152 (Dec 15, Moshe on the SB-023 remake): (1) WORDS: a picture has two parts - the BACKGROUND (the room or scene behind) and
  the HOLDER (what the words sit on: panel, card, frame, banner, stone...). (2) The remake plan is said to Moshe BEFORE any work,
  "from which to what": which of his cards gives the background/holder idea, which of HIS font SETUPS (layout, line order,
  sizes, spacing - always one of his, never ours) and which of our fonts (fontmatch), then wait for his OK. (3) Our holders were
  "too square and too traditional": a plain rectangle with a gold edge is not enough. Study his holders (rulebooks/06d) and give
  each option a real shape or way of standing - die-cut silhouette on a stand, hanging banner, arch sign on an easel with a
  flower spray, a layered panel - like his SB-023 dark layer behind the white panel that makes it stand out. Several different
  holder concepts per design, the rooms may stay.
L153 (Dec 15, Moshe: "look at all his cards percentage wise, how tall it goes"; measured on 18 of his sheva brachos cards on a
  10% grid): his HOLDER is usually about 65% of the picture width (x ~17-83%) and about 75% of its height (y ~12-88%), so the
  background shows clearly above and below (SB-021 15-84 x 13-90, SB-023 17-83 x 10-87, SB-009/010 18-80 x 12-88, SB-001
  20-80 x 18-87); only frames that ARE the decoration go near-full (SB-006, SB-011, SB-014, SB-025) and die-cut cards may bleed
  (SB-012/013). Ours were 72% x 88% - too big. And his holder BLENDS with what is behind it (cream on cream, white on white roses,
  a frosted panel in a bright pale hall): ask for a lighter, softer, high-key room and an ivory holder close to the room's tones,
  not a bright white board on a dark room.
L154 (2026-12-17, Moshe on our first 3 Kiddush backgrounds for his k-155: "look at his he has more life to it") A flat lay must
  feel ALIVE, not a catalogue mockup: three layers with depth (background surface -> a layer under the card, e.g. torn handmade
  paper, muslin, a slab -> the card), warm directional light with real soft shadows, a warm colour mood over the whole picture
  (not bright white), airy flowers that spill DIAGONALLY and cross the card's edges at 2 corners, a few loose petals, rich
  textures (silk folds, wood grain, plaster, dappled leaf shadow). One even surface with objects set neatly at the sides = dead.
L155 (2026-12-23, Moshe on VN3: "dont put any more on studio and lets review one design" / "one design only s6 we dont focus 2 at a time from now on")
  Once Moshe has picked, review ONE design only: one picture + one font set. Do not show it on two pictures side by side, do not
  add new options to the studio while reviewing; show the change as a preview in the chat (before / after of that one design)
  and update the studio only when he says.
