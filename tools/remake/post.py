"""post a remade/new design into the studio with options. python3 post.py <spec.json>"""
import json, shutil, os, sys
import pathlib; R = str(pathlib.Path(__file__).resolve().parents[2])
sp = json.load(open(sys.argv[1])); ID = sp['id']; src = sp['src']
def diff(a_lines, b_lines):
    st = {}
    for a, b in zip(a_lines, b_lines):
        dd = {k: b.get(k) for k in ('font', 'size', 'color', 'line_height', 'y', 'x') if a.get(k) != b.get(k)}
        if dd: st[a['id']] = dd
    return st
os.makedirs(f'{R}/designs/{ID}', exist_ok=True)
old = f'{R}/designs/{ID}/background.jpg'
import filecmp
if os.path.exists(old) and sp.get('keep_old_bg') and not filecmp.cmp(old, f'{src}/background.jpg', shallow=False):  # re-post: no duplicate copy
    n = 1
    while os.path.exists(f'{R}/designs/{ID}/background_v{n}.jpg'): n += 1
    shutil.copy(old, f'{R}/designs/{ID}/background_v{n}.jpg')
shutil.copy(f'{src}/background.jpg', old)
NP = len(sp['labels']); P = [json.load(open(f'{src}/design_P{i}.json'))['lines'] for i in range(1, NP + 1)]
base = P[0]
opts = []
for i in range(NP):
    opts.append({'id': f'F{i+1}', 'label': sp['labels'][i], 'note': sp['notes'][i], 'swatch': next(L['color'] for L in P[i] if L['id'] == 'headline'), 'set': diff(base, P[i])})
for j, c in enumerate(sp['colours']):
    st = {k: {'color': c['head']} for k in ('headline', 'script-1') if any(l['id'] == k for l in base)}
    for k in c.get('acc_ids', []): st[k] = {'color': c['acc']}
    for k in ('script-0', 'big-0'):  # L110.3: the small headline word always takes the headline colour (no two-tone headline)
        if k in st or k in c.get('acc_ids', []): st[k] = {'color': c['head']}
    opts.append({'id': f'C{j+1}', 'label': c['label'], 'note': c['note'], 'swatch': c['head'], 'set': st})
d = {}
if os.path.exists(f'{R}/designs/{ID}/design.json'): d = json.load(open(f'{R}/designs/{ID}/design.json'))
d.update({'id': ID, 'title': sp['title'], 'status': 'new', 'category': sp.get('category', 'tenoyim'), 'size': [1080, 1440], 'background': f'designs/{ID}/background.jpg',
          'competitor_link': sp['comp'], 'idea': sp['idea'], 'ornaments': [], 'lines': base, 'options': opts})
d.pop('competitor_image', None)
if sp.get('card_size'): d['card_size'] = sp['card_size']
if sp.get('kind'): d['kind'] = sp['kind']
if os.path.exists(f'{src}/cfg.py'):
    import runpy; c = runpy.run_path(f'{src}/cfg.py')
    d['layout'] = {'shape': list(c['SHAPE']), 'block': [list(b) for b in c.get('BLOCK', [])], 'cx': c['CX']}
for o in d['options']:
    if o['id'].startswith('C'):
        h = o['set']['headline']['color']
        for L in base:
            if L['id'] != 'headline' and L['color'] == next(x['color'] for x in base if x['id'] == 'headline'): o['set'].setdefault(L['id'], {'color': h})
json.dump(d, open(f'{R}/designs/{ID}/design.json', 'w'), ensure_ascii=False, indent=2)
cl = f'{R}/designs/{ID}/changes.md'
if not os.path.exists(cl): open(cl, 'w').write(f"# {ID} change log\n\n| n | date | line id | what changed | reason |\n|---|---|---|---|---|\n")
open(cl, 'a').write(sp['change_row'] + '\n')
idx = json.load(open(f'{R}/designs/index.json'))
if not any(x['id'] == ID for x in idx['designs']): idx['designs'].append({'id': ID, 'title': sp['title'], 'category': sp.get('category', 'tenoyim')})
else:
    for x in idx['designs']:
        if x['id'] == ID: x['title'] = sp['title']
json.dump(idx, open(f'{R}/designs/index.json', 'w'), ensure_ascii=False, indent=2)
print('posted', ID, len(opts), 'options')
