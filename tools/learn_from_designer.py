"""Learn from the designer (L28). Run in a clone of moses699/tenoyim-studio:
    python3 tools/learn_from_designer.py            -> writes LEARNED FROM DESIGNER.md
For every commit whose message starts with [DESIGNER] or [DESIGNER-AI], compares design.json before/after and lists
every change per line: font, size, colour, position, text. Claude then reads the list and turns repeated patterns into rules."""
import json, subprocess, collections
def git(*a): return subprocess.run(['git', *a], capture_output=True, text=True).stdout
def load(rev, path):
    t = git('show', f'{rev}:{path}')
    try: return json.loads(t)
    except Exception: return None
out, stats = [], collections.Counter()
for line in git('log', '--reverse', '--format=%H|%ad|%s', '--date=short').splitlines():
    h, date, msg = line.split('|', 2)
    if not (msg.startswith('[DESIGNER]') or msg.startswith('[DESIGNER-AI]')): continue
    for path in git('show', '--name-only', '--format=', h).split():
        if not path.endswith('design.json'): continue
        a, b = load(h + '^', path), load(h, path)
        if not b: continue
        A = {L['id']: L for L in (a or {}).get('lines', [])}
        for L in b.get('lines', []):
            o = A.get(L['id'])
            if not o: out.append(f'- {date} {path.split("/")[1]} NEW line {L["id"]}: {L["text"][:30]!r} {L["font"]} {L["size"]}px {L["color"]}'); continue
            for k in ('font', 'size', 'color', 'x', 'y', 'text', 'gradient', 'shadow', 'rotate'):
                if o.get(k) != L.get(k):
                    stats[(L['role'], k)] += 1
                    out.append(f'- {date} {path.split("/")[1]} {L["id"]} ({L["role"]}) {k}: {o.get(k)!r} -> {L.get(k)!r}   [{msg[:60]}]')
rep = ['# Learned from the designer', '', 'Most changed (role, property):'] + [f'- {r} {k}: {n} times' for (r, k), n in stats.most_common(20)] + ['', 'Every change:'] + out
open('LEARNED FROM DESIGNER.md', 'w').write('\n'.join(rep) + '\n'); print('\n'.join(rep[:30]))
