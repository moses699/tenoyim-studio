# SimchaCard (simchacard.com) - study, Dec 11 2026 ([CLAUDE-MAIN], Moshe: "I want to study that website as well and be able to start using from them different designs")

A SECOND competitor next to ihopetoseeyou. Same kind of product: digital chassidish invitations you fill in online, $29.99 a card
(some $34.99), posters, GIFs and videos, plus "Event Pages" and a designer marketplace (mp.simchacard.com). Hebrew, Yiddish and
English cards. Never copy their pictures or words; the his-layout method (L136-L142) applies to them exactly as to ihopetoseeyou.

## Categories and how many designs (their own page data, Dec 11)
| category | designs | sub-categories | most popular (their "popularity" score) |
|---|---|---|---|
| It's a Boy | 164 | Pidyon Haben, Vachnacht, Zucher/Vachnacht/Bris, Bris, Shulem Zucher, Twins, Shabbos Vachnacht, Shlishi l'milah | ZVB0002, Vachnacht Bris #311 |
| Kiddush | 81 | Twins, Black & White, Chanukah | K-0048, K-CG003 |
| Tenoyim | 73 | Chusen's Side, Kallah Invite, Kallah's Side, Chusen Invite, L'Chaim / Vort, Both Sides | Tenoyim #63, L'Chaim #81, C Tenoiem #1 |
| Bar Mitzvah | 70 | Thank You Card, Invite, Kiddush, Bar Mitzvah + Kiddush, Twins, Bas Mitzvah | Bar Mitzvah #61 (by far: 3250), BM-0031, BM-0002 |
| Wedding | 57 | Chusen, Upload Image, Invite | Wedding #17 |
| Bavarfan | 30 | Chusen alone, Shabbos schedule, Father | Zmanim #103 (a Shabbos schedule), Bavarfen #109 |
| Sheva Bruches | 26 | Shabbos, Sheva Bruches, Zmanim | Zmanim #229, #230 (schedules) |
| Upsherin | 25 | Upload image | Upsherin #18 |
Plus seasonal (Purim, Rosh Hashana, Sukkos, Tu B'Shvat, Pesach, Shavuos, Chanukah), Melave Malka, Chosson Bereishis, Seudas
Hoda'a, Shul, Siyum, Hachnosas Sefer Torah, Chanukas Habayis, Poems & Greetings, Happy Birthday, Tanchumim, Gifs, Kids.
Sizes: almost all "print" 2550x3300 (8.5 x 11 in), a few phone / square / horizontal.

## What sells (top sheets: /home/claude/study/simchacard/top_1.jpg, top_2.jpg - LOCAL ONLY)
- More TYPOGRAPHIC than ihopetoseeyou: many best sellers are a white or cream paper card on a flat or soft background with
  strong lettering, or a dark poster (black/navy with gold). Fewer big 3D scenes.
- Scene cards when used: one hero object (wine glasses, schnapps and a glass, a beer and nuts for a shalom zachar, baby shoes,
  tefillin, candlesticks).
- NEW CARD TYPE we don't have: the "Zmanim" Shabbos schedule for the aufruf (bavarfen) and sheva brachos - their most popular cards
  in those two categories. A schedule card: title, then rows of time + event.
- Bar mitzvah best seller (#61): a big two-line gold headline "שמחת / הבר מצוה" on a light card with tefillin, the text set in
  staggered lines (not one centre), black body, gold headline and family name.

## How they do the text (read with tools/fontmatch/read_svg_card.js)
- Their card page draws the text as an SVG layer over the picture, so every line's font, size, colour and place can be read.
- Colours: ink black for the body + ONE accent from the picture on the headline, the key lines (day, hall) and the family:
  T-0188 (red wine scene): headline #3c1a29 deep wine, day + hall #591c35 burgundy, body black. Bar Mitzvah #61: headline and
  family gold #a77f11, body black. (Same idea as rulebook 12 and L145: colours from the picture.)
- Fonts seen: BA_Ziporen_Plus (heavy display headline), BA_HAYETZIRA (body), Fb_Miznefet (headline), Fb-Lidder (script names),
  Mekomi_AAA (body), CAMPTON (English). Use tools/fontmatch to find OUR closest fonts; never use theirs.
