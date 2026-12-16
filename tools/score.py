"""MACHINE half of the scorecard (RUBRIC.md, 40 of 100 points). python3 tools/score.py <ID> [<ID> ...]
Renders the base design + every option with the repo fonts and checks: quality gate, 7 options, centred, inside the card,
not under the prop, no overlaps, fills the card. Writes designs/<ID>/score_machine.json. The VISUAL half (60 points) is
scored by Claude looking at the picture (LOOP.md)."""
import sys, json, os, copy, html, subprocess, pathlib
from playwright.sync_api import sync_playwright
from PIL import Image, ImageChops, ImageFilter
R = str(pathlib.Path(__file__).resolve().parents[1]); CAT = json.load(open(f'{R}/fonts/catalog.json'))
# google: fonts load from the web in the studio; here use a local copy of the same font when this machine has one
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from fontpaths import load as _load_fonts
LOCAL = _load_fonts()   # repo-relative font paths (fonts/google/...), works on any computer
def font_url(f):
    v = CAT.get(f, '')
    if v.startswith('google:'): return 'file://' + LOCAL[f] if f in LOCAL else None
    v = v[6:] if v.startswith('fonts/') else v
    return f'file://{R}/fonts/{v}' if v else None
def variants(d):
    out = [('base', d)]
    for o in d.get('options', []):
        c = copy.deepcopy(d)
        for L in c['lines']: L.update(o['set'].get(L['id'], {})); L.update(o['set'].get('*', {}))
        out.append((o['id'], c))
    return out
BEND = """<script>
function arcRadius(w, sag) { let lo = 1e-4, hi = Math.PI;
  for (let i = 0; i < 40; i++) { const t = (lo + hi) / 2; if ((w / t) * (1 - Math.cos(t / 2)) < Math.abs(sag)) lo = t; else hi = t; }
  return w / ((lo + hi) / 2); }
const bendAll = () => document.querySelectorAll('[data-arc]').forEach(p => {
  if (!p.dataset.split) { const t = p.textContent; p.textContent = ''; [...t].forEach(ch => { const s = document.createElement('span');
    s.textContent = ch; s.style.cssText = 'display:inline-block;white-space:pre'; p.appendChild(s); }); p.dataset.split = 1; }
  const spans = [...p.children], at = spans.map(s => [s.offsetLeft, s.offsetWidth]);
  const min = Math.min(...at.map(a => a[0])), max = Math.max(...at.map(a => a[0] + a[1])); if (!(max > min)) return;
  const sag = +p.dataset.arc, R = arcRadius(max - min, sag), mid = (min + max) / 2, sg = Math.sign(sag);
  spans.forEach((s, i) => { const dx = at[i][0] + at[i][1] / 2 - mid, a = dx / R;
    s.style.transform = `translate(${R * Math.sin(a) - dx}px,${sg * R * (1 - Math.cos(a))}px) rotate(${sg * a}rad)`; }); });
bendAll(); document.fonts.ready.then(bendAll); document.fonts.addEventListener('loadingdone', bendAll);
</script>"""
def page(d, only=None):
    fonts = {L['font'] for L in d['lines']}
    css = ''.join(f"@font-face{{font-family:'{f}';src:url('{font_url(f)}')}}" for f in fonts if font_url(f))
    h = ''
    for L in d['lines']:
        vis = 'visible' if only in (None, L['id']) else 'hidden'
        pos = (f"right:{1080 - L['x']}px;top:{L['y']}px;transform:translateY(-50%);text-align:right;" if L.get('align') == 'right' else f"left:{L['x']}px;top:{L['y']}px;transform:translate(-50%,-50%);text-align:center;")   # flush-right column (his posters, 06c C3)
        st = (f"position:absolute;{pos}font-family:'{L['font']}';"
              f"font-size:{L['size']}px;color:{L['color']};white-space:pre;line-height:{L.get('line_height', 1.2)};direction:{L.get('dir', 'rtl')};"
              f"letter-spacing:{L.get('letter_spacing', 0)}px;visibility:{vis}")
        arc = f" data-arc='{float(L['arc'])}'" if L.get('arc') and '\n' not in L['text'] else ''   # a curved line, as index.html bendLine
        h += f"<div data-id='{L['id']}'{arc} style=\"{st}\">{html.escape(L['text'])}</div>"
    bg = f'background:url("file://{R}/{d["background"]}") 0 0/1080px 1440px' if only is None else ''
    return f"<meta charset=utf-8><style>{css}body{{margin:0}}</style><div id=c style='position:relative;width:1080px;height:1440px;{bg}'>{h}</div>{BEND}"
MASKS = {}   # the letters of each curved line (line "arc") from the last boxes() call
def boxes(pg, d, tmp):
    res = {}; MASKS.clear()
    for L in d['lines']:
        open(tmp, 'w').write(page(d, L['id'])); pg.goto('file://' + tmp); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(150)
        pg.screenshot(path=tmp + '.png', omit_background=True)
        a = Image.open(tmp + '.png').getchannel('A').point(lambda a: 255 if a > 90 else 0); bb = a.getbbox()
        if bb: res[L['id']] = bb
        if bb and L.get('arc'): MASKS[L['id']] = a
    return res
def touches(i, A, j=None, C=None, pad=0):
    """does line i (box A) touch box C (another line j, or a prop box) within pad px? A curved line is checked letter by
    letter: the empty corners of its box (inside the bow, past its ends) may hold other lines or props (Yaakov Dec 16, BO4)"""
    if not (A[0] < C[2] + pad and C[0] < A[2] + pad and A[1] < C[3] + pad and C[1] < A[3] + pad): return False
    mi, mj = MASKS.get(i), MASKS.get(j)
    if mi is None and mj is None: return True
    if mi is not None and mj is not None:
        return ImageChops.multiply(mi.filter(ImageFilter.MaxFilter(2 * pad + 1)) if pad else mi, mj).getbbox() is not None
    m, R = (mi, C) if mi is not None else (mj, A)
    box = (max(0, R[0] - pad), max(0, R[1] - pad), min(m.width, R[2] + pad), min(m.height, R[3] + pad))
    return box[0] < box[2] and box[1] < box[3] and m.crop(box).getbbox() is not None
def score(ID, pg):
    d = json.load(open(f'{R}/designs/{ID}/design.json')); tmp = f'/tmp/_score_{ID}.html'
    pts, lost = {}, []
    # M1 quality gate on every variant (10)
    bad = []
    os.makedirs('/tmp/_sc', exist_ok=True)
    if not os.path.exists('/tmp/_sc/fonts'): os.symlink(f'{R}/fonts', '/tmp/_sc/fonts')
    for name, v in variants(d):
        os.makedirs(f'/tmp/_sc/designs/{ID}', exist_ok=True); json.dump(v, open(f'/tmp/_sc/designs/{ID}/design.json', 'w'), ensure_ascii=False)
        r = subprocess.run(['python3', f'{R}/tools/check_text.py', f'/tmp/_sc/designs/{ID}/design.json', f'{R}/designs/{ID}/background.jpg'], capture_output=True, text=True)
        if r.returncode: bad.append(name + ': ' + ((' | '.join(l for l in r.stdout.splitlines() if l and not l.startswith('ok'))) or (r.stderr.strip().splitlines() or [''])[-1])[:200])
    pts['M1 gate'] = 8 if not bad else (4 if len(bad) <= 2 else 0); lost += bad
    # M2 options (4)
    n = len(d.get('options', [])); pts['M2 options'] = 3 if n >= 6 else (1 if n >= 3 else 0)
    if n < 6: lost.append(f'only {n} options (L81 wants 6-7)')
    # M3 centred (4)
    xs = {round(L['x']) for L in d['lines'] if not L.get('col')}; pts['M3 centred'] = 3 if max(xs) - min(xs) <= 3 else 0
    if pts['M3 centred'] == 0: lost.append(f'lines not on one centre x: {sorted(xs)} (L43)')
    lay = d.get('layout')
    ins = ovl = fill = 0; worst_fill = None
    for name, v in variants(d):
        b = boxes(pg, v, tmp)
        if lay:
            s = lay['shape']
            for i, (l, t, r, bt) in b.items():
                if s[0] == 'rect' and not (s[1] <= l and r <= s[3] and s[2] <= t and bt <= s[4]): ins += 1; lost.append(f'{name}: {i} outside the card')
                for (a, bb, c, e) in lay['block']:
                    if touches(i, (l, t, r, bt), None, (a, bb, c, e)): ins += 1; lost.append(f'{name}: {i} under the prop')
        items = sorted(b.items(), key=lambda kv: kv[1][1])
        for k, (i, A) in enumerate(items):
            for j, C in items[k + 1:]:
                if touches(i, A, j, C, 6): ovl += 1; lost.append(f'{name}: overlap {i} / {j}')
        if lay and lay['shape'][0] == 'rect' and items:
            H = lay['shape'][4] - lay['shape'][2]; span = (items[-1][1][3] - items[0][1][1]) / H
            gaps = [items[k + 1][1][1] - items[k][1][3] for k in range(len(items) - 1)]; g = max(gaps) / H if gaps else 0
            f = span >= 0.78 and g <= 0.13
            if not f: fill += 1; worst_fill = f'{name}: text uses {span:.0%} of the card height, biggest gap {g:.0%} (L68 fill the card)'
    pts['M4 inside + clear of prop'] = (8 if ins == 0 else 0) if lay else 0
    if not lay: lost.append('no layout in design.json (card + prop boxes) - cannot check inside/under')
    pts['M5 no overlaps'] = 6 if ovl == 0 else 0
    pts['M6 fills the card'] = (4 if fill == 0 else 2 if fill <= 2 else 0) if lay else 0
    if worst_fill: lost.append(worst_fill)
    # M7 colour discipline (C1/C2): text in one hue + at most one accent, accent on at most 4 lines
    import colorsys
    def hue_l(h):
        r, g, b = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]; hh, ll, ss = colorsys.rgb_to_hls(r, g, b); return hh * 360, ll, ss
    fam = []
    for L in d['lines']:
        hh, ll, ss = hue_l(L['color'])
        key = 'neutral' if ss < 0.18 or ll < 0.12 or ll > 0.9 else round(hh / 30) % 12
        fam.append(key)
    from collections import Counter
    cnt = Counter(fam); main = cnt.most_common(1)[0][0]; others = [k for k in cnt if k != main]
    acc_lines = sum(v for k, v in cnt.items() if k != main)
    ok7 = len(others) <= 1 and acc_lines <= 4
    pts['M7 colour discipline'] = 4 if ok7 else (2 if len(others) <= 1 else 0)
    if not ok7: lost.append(f'text colours: {dict(cnt)} - want one hue + at most one accent on <= 4 lines (C1/C2)')
    # M8 size tiers (S1): mid lines about 0.30 of the headline
    H = max(L['size'] for L in d['lines'] if L['role'] == 'headline') if any(L['role'] == 'headline' for L in d['lines']) else 0
    mids = sorted(L['size'] for L in d['lines'] if L['role'] == 'big' and L['id'] not in ('name-1',))
    r8 = (mids[len(mids) // 2] / H) if (H and mids) else 0
    pts['M8 size tiers'] = 4 if 0.26 <= r8 <= 0.40 else (2 if 0.22 <= r8 < 0.26 else 0)
    if pts['M8 size tiers'] < 4: lost.append(f'mid lines are {r8:.2f} of the headline (want 0.26-0.40, S1)')
    tot = sum(pts.values())
    out = dict(id=ID, machine=tot, of=40, points=pts, lost=lost[:40])
    json.dump(out, open(f'{R}/designs/{ID}/score_machine.json', 'w'), ensure_ascii=False, indent=1)
    print(f'{ID}: machine {tot}/40', pts); [print('  -', x) for x in lost[:15]]
    return out
def render(ID, pg, out_dir='/tmp'):
    """the design as the studio shows it (base lines, repo fonts): full 1080x1440 + phone 390x520, and every option"""
    d = json.load(open(f'{R}/designs/{ID}/design.json')); tmp = f'/tmp/_render_{ID}.html'; outs = []
    for name, v in variants(d):
        open(tmp, 'w').write(page(v)); pg.goto('file://' + tmp); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(1500)
        f = f'{out_dir}/check_{ID}_{name}.png'; pg.screenshot(path=f); outs.append(f)
    im = Image.open(outs[0]).convert('RGB'); im.resize((390, 520)).save(f'{out_dir}/check_{ID}_phone.png')
    print('rendered', outs[0], f'{out_dir}/check_{ID}_phone.png', len(outs) - 1, 'options')
if __name__ == '__main__':
    args = sys.argv[1:]; do_render = '--render' in args; args = [a for a in args if a != '--render']
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1440})
        for ID in args:
            score(ID, pg)
            if do_render: render(ID, pg)
        b.close()
