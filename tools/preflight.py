"""Preflight before the independent first check (L95). python3 tools/preflight.py <ID> <recent ID> <recent ID> <recent ID>
Prints problems the checker took points for (V8 / C7 / S2) that score.py does not see. Exit 1 if any."""
import json, sys, os, colorsys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID, recent = sys.argv[1], sys.argv[2:]
d = json.load(open(f'{R}/designs/{ID}/design.json')); L = {l['id']: l for l in d['lines']}
fam = lambda f: ' '.join(w for w in f.split() if w not in ('Bold', 'Black', 'Light', 'Medium', 'Regular', 'Heavy', 'SemiBold', 'ExtraBold'))
STYLE = {  # font style classes (L97) - the name face must be a different class from the headline face
    'sefer': ('Frank Ruhl Libre Black', 'Frank Ruhl Libre Bold', 'Keter YG', 'Drugulin CLM', 'Frank Sofer', 'Shlomo', 'Hadassah', 'Vilna Sofer', 'Romm Vilna'),
    'condensed': ('Karantina', 'Horev'),
    'round-sans': ('Yehuda CLM', 'Gladia CLM', 'Ellinia CLM', 'Tnua Libre', 'Varela', 'Rubik', 'Heebo', 'Assistant', 'Miriam Libre', 'Secular One', 'Suez One'),
    'pen': ('Ozrad CLM', 'Lulav CLM', 'Makabi YG', 'Stam', 'Shlomo Stam', 'Shlomo Semi Stam'),
    'light-serif': ('Frank Ruhl Libre Light', 'Frank Ruhl Libre Medium', 'David Libre', 'Bellefair', 'Bona Nova'),
}
style = lambda f: next((k for k, v in STYLE.items() if any(f.startswith(x) for x in v)), '?')
SEFER = ('Frank Ruhl Libre', 'Keter YG', 'Drugulin CLM', 'Frank Sofer', 'Shlomo', 'Yehuda CLM', 'Hadassah', 'Vilna Sofer', 'Romm Vilna')
heavy = lambda f: any(f.startswith(s) for s in SEFER) and any(w in f for w in ('Bold', 'Black', 'Heavy'))
bad = []
H = L['headline']['font']
for r in recent:
    try:
        rh = json.load(open(f'{R}/designs/{r}/design.json'))
        rl = next(l for l in rh['lines'] if l['id'] == 'headline')['font']
        if fam(rl) == fam(H): bad.append(f'T13: headline font {H} is also the lead of {r} ({rl})')
    except Exception as e: bad.append(f'cannot read {r}: {e}')
names = [l for l in d['lines'] if l['id'].startswith(('name', 'script-1', 'script-2'))]
for n in names:
    if fam(n['font']) == fam(H): bad.append(f"L90.3: {n['id']} is in the headline family {n['font']}")
    elif heavy(n['font']) and heavy(H): bad.append(f"L95.2: {n['id']} {n['font']} and headline {H} are both heavy sefer faces - pick a different style")
for n in names:
    if style(n['font']) == style(H) and style(H) != '?': bad.append(f"L97.2: {n['id']} {n['font']} is the same style ({style(H)}) as the headline {H}")
mids = [l for l in d['lines'] if l['role'] == 'big' and l['id'].startswith('big-') and l['id'] != 'big-0']
for n in names[:1]:
    if mids and n['size'] <= max(m['size'] for m in mids): bad.append(f"L97.1: the name {n['id']} {n['size']}px is not bigger than the day/hall lines ({max(m['size'] for m in mids)}px) - it must read 2nd")
for m in mids:
    ink = next((l['color'] for l in d['lines'] if l['role'] == 'small'), m['color'])
    dist = sum(abs(int(m['color'][i:i+2], 16) - int(ink[i:i+2], 16)) for i in (1, 3, 5))
    if m['color'] == L['headline']['color'] and dist > 45: bad.append(f"L96.5: {m['id']} is in the headline colour - stripes; body lines in the ink")
cs = d.get('card_size')
if cs and (cs[0] < 0.58 or cs[1] < 0.7): bad.append(f'V3/P1: the card is {cs[0]:.0%} wide x {cs[1]:.0%} tall in the picture (want >= 60% x 70%)')
if not cs: bad.append('card_size missing - measure the real card in the picture (P1)')
# L24 / L104: every character must be in the line's own font (no fallback glyphs) - checked on the real font file
try:
    from fontTools.ttLib import TTFont
    CAT = json.load(open(f'{R}/fonts/catalog.json'))
    try: HEB = json.load(open('/home/claude/b16/heb_fonts.json'))
    except Exception: HEB = {}
    def fpath(n):
        v = CAT.get(n, '')
        if v and not v.startswith('google:'):
            p = f"{R}/fonts/{v[6:] if v.startswith('fonts/') else v}"
            if os.path.exists(p): return p
        return HEB.get(n)
    cmaps = {}
    for o in [None] + d.get('options', []):
        lines = d['lines'] if o is None else [dict(l, **o['set'].get(l['id'], {})) for l in d['lines']]
        for l in lines:
            f = l['font']
            if f not in cmaps:
                p = fpath(f); cmaps[f] = TTFont(p, fontNumber=0).getBestCmap() if p else None
            cm = cmaps[f]
            if cm is None: continue
            miss = sorted({ch for ch in l['text'] if not ch.isspace() and ord(ch) not in cm})
            if miss: bad.append(f"L104: {(o or {}).get('id', 'base')} {l['id']} font {f} has no glyph for {''.join(miss)} (fallback font shows)")
except ImportError:
    bad.append('fontTools missing - glyph check skipped')
heb = {fam(l['font']) for l in d['lines'] if l.get('dir') != 'ltr'}
if len(heb) == 1: bad.append(f'L95.3: every Hebrew line is {heb}')
small = next((l for l in d['lines'] if l['id'] in ('big-0', 'script-0')), None)
if small and not 0.5 <= small['size'] / L['headline']['size'] <= 0.66: bad.append(f"L95.4: small headline word {small['size']} = {small['size']/L['headline']['size']:.2f} of the headline (want 0.55-0.65)")
for n in names:
    wn, wh = len(n['text']) * n['size'] * 0.55, max(len(t) for t in L['headline']['text'].split('\n')) * L['headline']['size'] * 0.55
    if wn > wh * 1.05: bad.append(f"L95.5: {n['id']} looks wider than the headline (~{wn:.0f} vs ~{wh:.0f}px)")
def hue(c): r, g, b = (int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)); h, s, v = colorsys.rgb_to_hsv(r, g, b); return h * 360, s
bh, bs = hue(L['headline']['color'])
for o in d.get('options', []):
    if o['id'].startswith('C'):
        h, s = hue(o['swatch'])
        if bs > 0.25 and s > 0.25 and (bh < 70 or bh > 330) and 180 < h < 280: bad.append(f"L95.6/C7: colour option {o['label']} {o['swatch']} is cool on a warm design")
print(ID, 'preflight', 'clean' if not bad else ''); [print('  -', b) for b in bad]
sys.exit(1 if bad else 0)
