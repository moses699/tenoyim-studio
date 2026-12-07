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
