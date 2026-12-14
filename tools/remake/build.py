"""Generic remake builder: python3 buildr.py <config.py>  (config defines D, SHAPE, BLOCK, CX, LINES(reg,bold,hf,hs), PAIR, COLORS, META, FONTFILES)"""
import json, html, sys, math, runpy, os, shutil
from playwright.sync_api import sync_playwright
from PIL import Image
cfg = runpy.run_path(sys.argv[1]); D = cfg['D']; os.makedirs(D + '/f', exist_ok=True)
import os as _os
sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..')); from fontpaths import load as _load_fonts
H = _load_fonts()   # repo-relative font paths, works on any computer
# use the SAME font file the studio uses (repo catalog) whenever it is a file there; google: fonts fall back to the local copy
_R = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..')); _CAT = json.load(open(f'{_R}/fonts/catalog.json'))
for _k, _v in _CAT.items():
    if not _v.startswith('google:'):
        _v = _v[6:] if _v.startswith('fonts/') else _v
        if os.path.exists(f'{_R}/fonts/{_v}'): H[_k] = f'{_R}/fonts/{_v}'
H.update(cfg.get('FONT_FILES', {}))   # fonts kept only on Moshe's computer (L147): name -> local path, never committed
FONTS = {}
for k in {f for p in cfg['PAIR'].values() for f in p} | set(cfg.get('EXTRA_FONTS', [])):
    src = H[k]; dst = k.replace(' ', '') + os.path.splitext(src)[1]
    shutil.copy(src, f'{D}/f/{dst}')   
    FONTS[k] = dst
def page(lines, bg=True):
    css = ''.join(f"@font-face{{font-family:'{k}';src:url('f/{f}')}}" for k, f in FONTS.items())
    h = ''
    for l in lines:
        pos = (f"right:{1080 - l['x']}px;top:{l['y']}px;transform:translateY(-50%);text-align:right;" if l.get('align') == 'right' else f"left:{l['x']}px;top:{l['y']}px;transform:translate(-50%,-50%);text-align:center;")   # flush-right column (his posters, 06c C3)
        st = (f"position:absolute;{pos}font-family:'{l['font']}';"
              f"font-size:{l['size']}px;color:{l['color']};white-space:pre;line-height:{l.get('line_height', 1.2)};direction:{l.get('dir', 'rtl')}"
              + (";font-style:italic" if l.get('italic') else ''))
        h += f"<div data-id='{l['id']}' style=\"{st}\">{html.escape(l['text'])}</div>"
    b = "background:url(background.jpg) 0 0/1080px 1440px" if bg else ''
    return f"<meta charset=utf-8><style>{css}body{{margin:0}}</style><div id=c style='position:relative;width:1080px;height:1440px;{b}'>{h}</div>"
def inside(x, y):
    s = cfg['SHAPE']
    if s[0] == 'rect': return s[1] <= x <= s[3] and s[2] <= y <= s[4]
    _, cx, cy, a, b = s; return ((x - cx) / a) ** 2 + ((y - cy) / b) ** 2 <= 1
def build(v, pg, pre=None):
    hf = cfg['PAIR'][v][0]
    open(f'{D}/_m.html', 'w').write(page([dict(id='m', text=cfg.get('MEASURE','תנאים'), font=hf, size=100, color='#000', x=500, y=100)], bg=False))
    pg.goto(f'file://{D}/_m.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(250)
    w = pg.evaluate("() => {const r=document.createRange(); r.selectNodeContents(document.querySelector('[data-id]')); return r.getBoundingClientRect().width}")
    hs = max(cfg.get('HMIN', 158), min(round(100 * cfg['HW'] / w), cfg['HMAX']))
    lines = pre if pre is not None else cfg['LINES'](cfg['PAIR'][v], hs, cfg['COLORS'])
    for l in lines: l.setdefault('x', cfg['CX']); l.setdefault('align', 'center'); l.setdefault('line_height', 1.2)
    open(f'{D}/p_{v}.html', 'w').write(page(lines))
    pg.goto(f'file://{D}/p_{v}.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(700)
    pg.screenshot(path=f'{D}/r_{v}.png')
    okf = pg.evaluate("() => [...document.querySelectorAll('[data-id]')].map(e => [e.dataset.id, document.fonts.check(getComputedStyle(e).fontSize + ' ' + getComputedStyle(e).fontFamily, e.textContent)])")
    boxes = []
    for l in lines:
        pg.evaluate("id => { document.getElementById('c').style.background='none'; document.querySelectorAll('#c > div').forEach(e => e.style.visibility = e.dataset.id===id ? 'visible':'hidden') }", l['id'])
        pg.screenshot(path=f'{D}/_one.png', omit_background=True)
        bb = Image.open(f'{D}/_one.png').getchannel('A').point(lambda a: 255 if a > 90 else 0).getbbox()
        boxes.append(dict(id=l['id'], l=bb[0], t=bb[1], r=bb[2], b=bb[3]))
    if any('grp' in l for l in lines) and not getattr(build, '_reflowed', False):
        # S5 reflow on the REAL ink boxes: visible gap inside a group = GIN_VIS, the rest shared evenly between groups
        bx = {x['id']: x for x in boxes}; gv = cfg.get('GIN_VIS', 10)
        order = [l for l in lines if l['id'] in bx and 'grp' in l]   # lines without 'grp' (a side block, L126) keep their place
        top = min(bx[l['id']]['t'] for l in order); bot = max(bx[l['id']]['b'] for l in order)
        grps = []
        for l in order:
            if not grps or grps[-1][0]['grp'] != l['grp']: grps.append([l])
            else: grps[-1].append(l)
        def units(g):   # lines that share a 'row' (two columns of a schedule) move together
            u = []
            for l in g:
                if u and l.get('row') is not None and u[-1][0].get('row') == l.get('row'): u[-1].append(l)
                else: u.append([l])
            return u
        def uh(u): return max(bx[l['id']]['b'] for l in u) - min(bx[l['id']]['t'] for l in u)
        ink = sum(uh(u) for g in grps for u in units(g)) + gv * sum(len(units(g)) - 1 for g in grps)
        gap = (bot - top - ink) / max(1, len(grps) - 1)
        cur = top
        for g in grps:
            us = units(g)
            for i, u in enumerate(us):
                t0 = min(bx[l['id']]['t'] for l in u)
                for l in u: l['y'] += round(cur - t0)
                cur += uh(u) + (gv if i < len(us) - 1 else 0)
            cur += gap
        build._reflowed = True; build._gap = round(gap)
        r = build(v, pg, lines); build._reflowed = False
        return r
    probs = [f'{i} font not loaded' for i, ok in okf if not ok]
    for x in boxes:
        if not all(inside(px, py) for px in (x['l'], x['r']) for py in (x['t'], x['b'])): probs.append(f"{x['id']} outside {x}")
        for (a, b, c, e) in cfg['BLOCK']:
            if x['l'] < c and a < x['r'] and x['t'] < e and b < x['b']: probs.append(f"{x['id']} under the object {x}")
    for i, a in enumerate(boxes):
        for c in boxes[i + 1:]:
            if a['l'] < c['r'] + 6 and c['l'] < a['r'] + 6 and a['t'] < c['b'] + 6 and c['t'] < a['b'] + 6: probs.append(f"overlap {a['id']} / {c['id']}")
    sh = cfg['SHAPE']; cw = (sh[3] - sh[1]) if sh[0] == 'rect' else 2 * sh[3]
    cw = cfg.get('CARD_W', cw)
    bx = {x['id']: x for x in boxes}; hw = (bx['headline']['r'] - bx['headline']['l']) / cw if 'headline' in bx else 0
    warn = []
    if hw and not 0.55 <= hw <= 0.78: warn.append(f'headline {hw:.0%} of the card (S2 55-75%)')
    for nid in ('script-1', 'name-1'):
        if nid in bx and 'headline' in bx and (bx[nid]['r'] - bx[nid]['l']) > (bx['headline']['r'] - bx['headline']['l']) * 1.02: warn.append(f'{nid} wider than the headline')
    json.dump(dict(lines=[{k: x for k, x in l.items() if k not in ('grp', 'row')} for l in lines], hs=hs, boxes=boxes, headline_w=round(hw, 3)), open(f'{D}/design_{v}.json', 'w'), ensure_ascii=False, indent=1)
    print(v, hf, hs, 'clean' if not probs else probs, ('| WARN ' + '; '.join(warn)) if warn else '', f'| group gap {getattr(build, "_gap", "-")}')
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1440})
    for v in cfg['PAIR']: build(v, pg)
    b.close()
