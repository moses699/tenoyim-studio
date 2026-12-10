"""Preflight before the independent first check (L95). python3 tools/preflight.py <ID> <recent ID> <recent ID> <recent ID>
Prints problems the checker took points for (V8 / C7 / S2) that score.py does not see. Exit 1 if any."""
import json, sys, os, colorsys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID, recent = sys.argv[1], sys.argv[2:]
try:   # L112.1: always compare with the latest designs of the SAME category too (B12 repeated B9's headline)
    _cat = json.load(open(f'{R}/designs/{ID}/design.json')).get('category')
    _same = []
    for _e in json.load(open(f'{R}/designs/index.json'))['designs']:
        _i = _e['id'] if isinstance(_e, dict) else _e
        if _i == ID or _i in recent or _i.startswith('C2-'): continue
        try:
            _d = json.load(open(f'{R}/designs/{_i}/design.json'))
            if _d.get('category') == _cat and os.path.exists(f'{R}/designs/{_i}/score_check.json'): _same.append(_i)
        except Exception: pass
    recent = recent + _same[-3:]
except Exception: pass
d = json.load(open(f'{R}/designs/{ID}/design.json')); L = {l['id']: l for l in d['lines']}
fam = lambda f: ' '.join(w for w in f.split() if w not in ('Bold', 'Black', 'Light', 'Medium', 'Regular', 'Heavy', 'SemiBold', 'ExtraBold'))
STYLE = {  # font style classes (L97) - the name face must be a different class from the headline face
    'sefer': ('Frank Ruhl Libre Black', 'Frank Ruhl Libre Bold', 'Keter YG', 'Drugulin CLM', 'Frank Sofer', 'Shlomo', 'Hadassah', 'Vilna Sofer', 'Romm Vilna'),
    'condensed': ('Karantina', 'Horev'),
    'heavy-sans': ('Gladia CLM', 'Aharoni CLM', 'Secular One', 'Suez One', 'Rubik Black', 'Rubik Bold', 'Heebo ExtraBold', 'Assistant ExtraBold'),
    'round-sans': ('Yehuda CLM', 'Ellinia CLM', 'Tnua Libre', 'Varela', 'Rubik', 'Heebo', 'Assistant', 'Miriam Libre'),
    'pen': ('Ozrad CLM', 'Lulav CLM', 'Makabi YG', 'Stam', 'Shlomo Stam', 'Shlomo Semi Stam'),
    'light-serif': ('Frank Ruhl Libre Light', 'Frank Ruhl Libre Medium', 'David Libre', 'Bellefair', 'Bona Nova'),
}
# MZ fonts (our own, Dec 7): class by the kind in fonts/mz/mz_catalog.json
try:
    _MZK = {'heavy-modern': 'heavy-sans', 'high-contrast-display': 'mz-display', 'calligraphic-sefer': 'mz-sefer', 'light-modern': 'light-sans',
            'condensed': 'condensed', 'narrow-heavy': 'condensed', 'script': 'pen', 'brush': 'pen'}
    for _f in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fonts', 'mz', 'mz_catalog.json'))):
        _c = _MZK.get(_f['kind'], 'mz-' + _f['kind'])
        STYLE[_c] = tuple(STYLE.get(_c, ())) + (_f['name'],)
except Exception as _e:
    print('preflight: MZ catalog not read:', _e)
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
        elif r == recent[0] and style(rl) == style(H) and style(H) != '?': bad.append(f'T13/L105: headline {H} is the same TYPE ({style(H)}) as the previous design {r} ({rl})')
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
if not cs and d.get('kind') != 'poster': bad.append('card_size missing - measure the real card in the picture (P1)')   # a poster (P8) has no card
# L24 / L104: every character must be in the line's own font (no fallback glyphs) - checked on the real font file
try:
    from fontTools.ttLib import TTFont
    CAT = json.load(open(f'{R}/fonts/catalog.json'))
    try: sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from fontpaths import load as _lf; HEB = _lf()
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
            miss = sorted({ch for ch in l['text'] if not ch.isspace() and ord(ch) not in cm and not 0x2066 <= ord(ch) <= 0x2069 and ord(ch) not in (0x200e, 0x200f)})
            if miss: bad.append(f"L104: {(o or {}).get('id', 'base')} {l['id']} font {f} has no glyph for {''.join(miss)} (fallback font shows)")
except ImportError:
    bad.append('fontTools missing - glyph check skipped')
heb = {fam(l['font']) for l in d['lines'] if l.get('dir') != 'ltr'}
if len(heb) == 1: bad.append(f'L95.3: every Hebrew line is {heb}')
small = next((l for l in d['lines'] if l['id'] in ('big-0', 'script-0')), None)
if small and not (0.5 <= small['size'] / L['headline']['size'] <= 0.66 or 0.95 <= small['size'] / L['headline']['size'] <= 1.05): bad.append(f"L95.4: small headline word {small['size']} = {small['size']/L['headline']['size']:.2f} of the headline (want 0.55-0.65, or equal size per 06c C1)")
for n in names:
    wn, wh = len(n['text']) * n['size'] * 0.55, max(len(t) for t in L['headline']['text'].split('\n')) * L['headline']['size'] * 0.55
    if wn > wh * 1.05: bad.append(f"L95.5: {n['id']} looks wider than the headline (~{wn:.0f} vs ~{wh:.0f}px)")
def hue(c): r, g, b = (int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)); h, s, v = colorsys.rgb_to_hsv(r, g, b); return h * 360, s
bh, bs = hue(L['headline']['color'])
for o in d.get('options', []):
    if o['id'].startswith('C'):
        h, s = hue(o['swatch'])
        if bs > 0.25 and s > 0.25 and (bh < 70 or bh > 330) and 180 < h < 280: bad.append(f"L95.6/C7: colour option {o['label']} {o['swatch']} is cool on a warm design")
# L106.2: every colour option keeps one hue - no option leaves a mix of far-apart colours (stripes)
def cdist(a, b): return sum(abs(int(a[i:i+2], 16) - int(b[i:i+2], 16)) for i in (1, 3, 5))
for o in d.get('options', []):
    if o['id'].startswith('C'):
        cols = {l['id']: o['set'].get(l['id'], {}).get('color', l['color']) for l in d['lines'] if l.get('dir') != 'ltr'}
        hc = cols.get('headline'); far = [k for k, c in cols.items() if c and hc and cdist(c, hc) > 60]
        near = [k for k, c in cols.items() if c and hc and cdist(c, hc) <= 60]
        if far and len(near) > 1 and any(k.startswith(('name', 'script-0')) for k in near) and any(k.startswith(('big-', 'small-')) for k in far):
            bad.append(f"L106.2: colour option {o['label']} changes headline + names but leaves {', '.join(far[:3])} in another colour - stripes")
# L110.3: in every colour option both headline words have the same colour (no two-tone headline)
for o in d.get('options', []):
    if o['id'].startswith('C'):
        cc = {k: o['set'].get(k, {}).get('color', L[k]['color']) for k in ('headline', 'script-0', 'big-0') if k in L}
        if len(set(cc.values())) > 1: bad.append(f"L110.3: colour option {o['label']} makes the headline two-tone {cc}")
# L112.2: the chassan/couple name must read SECOND: at least 0.34 of the headline size and bolder than the body bold lines
for n in [l for l in d['lines'] if l['id'].startswith('name')]:
    if n['size'] < 0.34 * L['headline']['size']: bad.append(f"L112.2: {n['id']} {n['size']}px is {n['size']/L['headline']['size']:.2f} of the headline - must be >= 0.34 so the name reads second")
# L112.3: at most 4 bold lines under the headline (bold everywhere flattens the hierarchy)
nb = sum(1 for l in d['lines'] if l['id'] not in ('headline', 'big-0', 'script-0') and not l['id'].startswith('ev') and any(w in l['font'] for w in ('Bold', 'Black')))  # schedule places (ev*) are bold in his ss cards
if nb > 5: bad.append(f'L112.3: {nb} bold lines under the headline - keep it to 5 or fewer (name, day, hall, family)')
# L106.3: option spread - at most two heavy-sefer headline options, and one non-heavy (thin / light) option
fo = [o['set'].get('headline', {}).get('font') for o in d.get('options', []) if o['id'].startswith('F')]
fo = [f for f in fo if f] + [H]
hs = [f for f in fo if style(f) == 'sefer' and any(w in f for w in ('Bold', 'Black', 'Heavy'))]
if len(hs) > 2: bad.append(f"L106.3: {len(hs)} heavy-sefer headline options ({', '.join(hs)}) - at most 2")
if fo and not any(('Light' in f or 'Regular' in f) for f in fo): bad.append('L106.3: no real thin headline option (Light / Regular)')
if fo and not any(style(f) == 'pen' for f in fo): bad.append('L110.4: no brush / pen headline option (Lulav, Ozrad, Makabi)')
if sum(style(f) == 'heavy-sans' for f in fo) > 2: bad.append('L110.4: more than two heavy-sans headline options')
# L106.4: the small headline word must be wider than every name line (measured boxes when the build saved them)
bx = {b['id']: b['r'] - b['l'] for b in d.get('boxes', [])} if d.get('boxes') else {}
sw = bx.get('script-0') or bx.get('big-0')
if sw:
    for n in names:
        if n['id'].startswith('name') and bx.get(n['id'], 0) > sw: bad.append(f"L106.4: {n['id']} ({bx[n['id']]}px) is wider than the small headline word ({sw}px)")
print(ID, 'preflight', 'clean' if not bad else ''); [print('  -', b) for b in bad]
sys.exit(1 if bad else 0)
