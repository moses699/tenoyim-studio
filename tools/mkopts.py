"""Add font + colour OPTIONS to an existing studio design (rule L81). python3 mkopts.py <ID> <font1> <font2> ..."""
import json, sys, os, copy, subprocess, html
from playwright.sync_api import sync_playwright
import pathlib; R = str(pathlib.Path(__file__).resolve().parents[1])
cat = json.load(open(f'{R}/fonts/catalog.json'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from fontpaths import load as _load_fonts
loc = json.load(open(os.environ['HEB_FONTS'])) if os.environ.get('HEB_FONTS') else _load_fonts()   # repo-relative paths
def path(f):
    s = cat.get(f, '')
    if s and not s.startswith('google:'):
        p = f'{R}/fonts/' + s.replace('fonts/', '', 1) if not s.startswith('more/') else f'{R}/fonts/{s}'
        if os.path.exists(p): return p
    return loc.get(f)
ID, cands = sys.argv[1], sys.argv[2:]
d = json.load(open(f'{R}/designs/{ID}/design.json'))
H = [L for L in d['lines'] if L['role'] == 'headline' or L['id'].startswith('headline')]
hf = H[0]['font']
W8 = {'Bold','Light','Medium','Regular','Black','Heavy','SemiBold','ExtraBold','ExtraLight','Book','Title','Heading'}
fam = lambda f: ' '.join(w for w in f.split() if w not in W8)
group = [L for L in d['lines'] if fam(L['font']) == fam(hf)]
def css(fonts): return ''.join(f"@font-face{{font-family:'{f}';src:url('file://{path(f)}')}}" for f in fonts if path(f))
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    def width(font, text):
        open('/tmp/_w.html', 'w').write(f"<meta charset=utf-8><style>{css([font])}</style><div id=t style=\"font-family:'{font}';font-size:100px;white-space:pre;display:inline-block;line-height:1\">{html.escape(text)}</div>")
        pg.goto('file:///tmp/_w.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(200)
        if not pg.evaluate(f"document.fonts.check('100px \"{font}\"')"): print('FONT NOT LOADED', font)
        return max(pg.evaluate("t => {const r=document.createRange(); r.selectNodeContents(document.getElementById('t')); return r.getBoundingClientRect().width}", None), 1)
    opts = [{'id': 'F1', 'label': hf + ' (now)', 'note': 'The font it has now.', 'swatch': H[0]['color'], 'set': {}}]
    for i, f in enumerate(cands):
        if not path(f): print('no file', f); continue
        st = {}; skip = False
        for L in group:
            r = min(width(L['font'], L['text']) / width(f, L['text']), 1.12)
            size = round(L['size'] * r, 1)
            if L in H and size < (158 if '\n' in L['text'] else 110): skip = True   # would have to get too small to fit
            st[L['id']] = {'font': f, 'size': size}
        if skip: print('too wide, skipped', f); continue
        opts.append({'id': f'F{len(opts)+1}', 'label': f, 'note': '', 'swatch': H[0]['color'], 'set': st})
    b.close()
acc = next((L['color'] for L in d['lines'] if L['id'] == 'big-3'), None)
ink = next((L['color'] for L in d['lines'] if L['id'].startswith('small')), None)
for j, (lab, col) in enumerate([('headline in the accent colour', acc), ('headline in the text colour', ink)]):
    if col and col.lower() != H[0]['color'].lower():
        opts.append({'id': f'C{j+1}', 'label': f'{hf} - {lab}', 'note': 'Same font, other colour.', 'swatch': col, 'set': {L['id']: {'color': col, 'gradient': '', 'filter': ''} for L in group}})
# gate every option
good = []
for o in opts:
    c = copy.deepcopy(d); c.pop('options', None)
    for L in c['lines']: L.update(o['set'].get(L['id'], {}))
    os.makedirs(f'/tmp/chk/designs/{ID}', exist_ok=True); json.dump(c, open(f'/tmp/chk/designs/{ID}/design.json', 'w'), ensure_ascii=False)
    r = subprocess.run(['python3', f'{R}/tools/check_text.py', f'/tmp/chk/designs/{ID}/design.json', f'{R}/designs/{ID}/background.jpg'], capture_output=True, text=True)
    ok = 'ALL OK' in r.stdout
    print(ID, o['id'], o['label'], 'OK' if ok else r.stdout.strip().splitlines()[-3:])
    if ok: good.append(o)
for i, o in enumerate(good): o['id'] = o['id'][0] + str(i + 1)
d['options'] = good
json.dump(d, open(f'{R}/designs/{ID}/design.json', 'w'), ensure_ascii=False, indent=2)
