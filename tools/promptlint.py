"""Lint an image prompt BEFORE sending it (L98). python3 tools/promptlint.py "<prompt text>"  (or -f file)
Catches the hard fails and rejected ideas that cost whole pictures (X6 hands, L30, L92 ogee, L94 indoor chuppah ...)."""
import re, sys
t = open(sys.argv[2]).read() if sys.argv[1] == '-f' else ' '.join(sys.argv[1:])
low = t.lower()
neg = lambda w: re.search(r'\bno[^.;:]{0,80}\b' + w, low) or re.search(r'never[^.;:]{0,40}\b' + w, low)
bad = []
for w, why in [('hand', 'X6 hands in the picture'), ('arm', 'X6'), ('finger', 'X6'), ('person', 'X6 people'), ('man ', 'X6 people'),
               ('woman', 'X6 people'), ('face', 'X6 faces'), ('sleeve', 'X6'), ('ogee', 'L92.3 mihrab look'), ('onion', 'L92.3 mihrab look'),
               ('mashrabiya', 'L92.3'), ('gothic', 'L94 church look'), ('lancet', 'L94'), ('jewelry box', 'L30'), ('pearl', 'L30 feminine'),
               ('scissors', 'L30'), ('tallis bag', 'L30'), ('candle', 'repeat (L82)'), ('becher', 'repeat (L82)'), ('candies', 'repeat B1'),
               ('kiddush', 'taken by B11'), ('ballroom', 'L94 indoor chuppah'), ('chandelier', 'check: indoor chuppah? (L94)')]:
    if re.search(r'\b' + re.escape(w.strip()) + r'(s|es)?\b', low) and not neg(re.escape(w.strip())):
        bad.append(f'"{w.strip()}" - {why}')
if 'handkerchief' in low and re.search(r'gold[- ]edged board|on a board', low): bad.append('L30 handkerchief on a gold-edged board')
if re.search(r'\barch', low) and re.search(r'stone ledge|stone plinth|plinth|outdoor|courtyard', low): bad.append('L103 arched card + stone ledge/plinth/outdoors = matzeiva look')
if re.search(r'seforim|sefer|siddur|chumash|gemara|tehillim', low) and re.search(r'(on top of|resting on|rests on|sits on|placed on|standing on|lies on|lying on) (top of )?(the |a )?(stack|seforim|sefer|books|siddur|chumash|gemara|tehillim)', re.sub(r'nothing (else )?on top of (the |them)?\w*', '', low)): bad.append('L113 nothing may rest ON seforim (bizayon seforim) - only another sefer')
if re.search(r'tehillim|siddur|sefer|seforim|chumash|gemara|bentcher|machzor', low) and re.search(r'on the seat|on (a|the) (chair|cushion|bench seat)|seat of the chair', low) and not re.search(r'nothing on the seat|seat is empty', low): bad.append('L108 a sefer on a seat / cushion - never put seforim where people sit')
if re.search(r'veil|sheet|cloth', low) and re.search(r'over the (top of the )?(arch|card)', low): bad.append('L100 cloth over an upright card = ghost/covered mirror')
if 'bar mitzvah' in low and re.search(r'\b(tallis|talis|tallit)\b', low) and not neg(r'(tallis|talis|tallit)'): bad.append('L143 a bar mitzvah boy has no tallis')
for need, why in [('no people', 'every prompt: no people'), ('no hands', 'every prompt: no hands'), ('no text', 'every prompt: no text'),
                  ('thickness', 'L93.1 card thickness'), ('shadow', 'L93.1 contact shadow'), ('saturation', 'L87 say low saturation')]:
    if need not in low: bad.append(f'missing "{need}" - {why}')
print('promptlint', 'clean' if not bad else ''); [print('  -', b) for b in bad]
sys.exit(1 if bad else 0)
