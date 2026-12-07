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
