"""Make one option the MAIN look of a design (rule L115): python3 tools/promote.py ID OPTION_ID "reason" [WHO]
- design.lines become the lines with that option applied (the front page and the first view show it);
- the old main is kept as option 'P0' ("Previous main"), so nothing is lost;
- every other option keeps looking exactly as before (values it relied on from the old main are written into it);
- the promoted option is removed (it is now the main), and a changes.md row is added with before -> after."""
import json, sys, copy, datetime, pathlib
R = pathlib.Path(__file__).resolve().parents[1]
ID, OPT, why = sys.argv[1], sys.argv[2], sys.argv[3]
WHO = sys.argv[4] if len(sys.argv) > 4 else 'CLAUDE-MAIN'
p = R / 'designs' / ID / 'design.json'; d = json.load(open(p))
o = next(x for x in d['options'] if x['id'] == OPT)
old = {l['id']: l for l in copy.deepcopy(d['lines'])}
new_lines = copy.deepcopy(d['lines'])
for l in new_lines:
    if l['id'] in o['set']: l.update(o['set'][l['id']])
# what changed: line id -> {prop: (old, new)}
ch = {}
for l in new_lines:
    for k, v in o['set'].get(l['id'], {}).items():
        if old[l['id']].get(k) != v: ch.setdefault(l['id'], {})[k] = (old[l['id']].get(k), v)
opts = []
for x in d['options']:
    if x['id'] == OPT: continue
    x = copy.deepcopy(x)
    if x['id'].startswith('C'):            # colour options only recolour whatever the main is
        opts.append(x); continue
    for lid, props in ch.items():
        for k, (ov, nv) in props.items():
            if k not in x['set'].get(lid, {}):   # an empty option was the old main: it keeps showing the old main
                x['set'].setdefault(lid, {})[k] = ov
    opts.append(x)
hl = old.get('headline', {})
prev = {'id': 'P0', 'label': f"Previous main ({hl.get('font', '?')})", 'note': 'The main look before it was changed',
        'swatch': hl.get('color', '#333'), 'set': {lid: {k: ov for k, (ov, nv) in props.items()} for lid, props in ch.items()}}
had_old = any(not x['set'] for x in d['options'] if x['id'] != OPT)
d['lines'] = new_lines; d['options'] = opts + ([] if had_old else [prev])
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)
desc = '; '.join(f"{lid} {k} {ov} -> {nv}" for lid, props in ch.items() for k, (ov, nv) in props.items())
row = f"| - | {datetime.date.today()} | main | option {OPT} ({o['label']}) is now the MAIN look: {desc}; old main kept as an option | {why}. By: [{WHO}] |"
cp = R / 'designs' / ID / 'changes.md'; t = open(cp).read()
open(cp, 'a').write(('' if t.endswith('\n') else '\n') + row + '\n')
print(ID, 'main <-', OPT, o['label'], '|', desc)
