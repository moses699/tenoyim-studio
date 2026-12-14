"""Quality gate for one studio design (rules L5, L8, L9, L42, L73, L75; rulebook v1.0 C07).
Usage: python3 check_text.py designs/ID/design.json designs/ID/background.jpg
Exit code 0 = ALL OK, 1 = something failed (the pre-commit hook then BLOCKS the commit)."""
import sys, json, os, re
from PIL import Image
import numpy as np
d = json.load(open(sys.argv[1])); bg = np.asarray(Image.open(sys.argv[2]).convert('RGB')).astype(float)
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), '..', '..'))
CAT = json.load(open(os.path.join(REPO, 'fonts', 'catalog.json')))
EN = d.get('language') == 'en'
# L5 / C07: small 22, names 34, day + hall 42, English 27, 2-line headline 158 (one line of 2+ words: 110, L73)
MIN = {'small': 22, 'name': 34, 'big': 32, 'english': 27, 'headline': 158}
DAY_HALL = re.compile(r'^(ביום|באולם|בביהמ|בבית|במעון|בהיכל|באולמי|שבת קודש|ליל |אור ליום|מוצאי)')
BANNED = ('Gveret Levin', 'Dana Yad', 'Nachlaot', 'Nesher Katon', 'Refoyl')
WEIGHTS = r'\s+(Regular|Bold|Black|Medium|Light|Thin|Heavy|SemiBold|ExtraBold|ExtraLight|Italic)$'
def lum(c):
    c = [x / 255 for x in c]; c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
hx = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
ok = True
def fail(*a):
    global ok; print(*a); ok = False
fams = set()
for L in d['lines']:
    f = L['font']
    if f not in CAT: fail('FONT NOT IN CATALOG', L['id'], f)
    if any(b in f for b in BANNED): fail('BANNED FONT', L['id'], f)
    fams.add(re.sub(WEIGHTS, '', re.sub(WEIGHTS, '', f)))
    mn = MIN.get(L['role'], 0)
    if L['role'] == 'headline' and '\n' not in L['text'] and ' ' in L['text'].strip(): mn = 110
    if L['role'] == 'big' and not EN and DAY_HALL.match(L['text'].strip()): mn = 42
    if L['size'] < mn - 0.5: fail('TOO SMALL', L['id'], L['size'], '< ' + str(mn))
    if L['role'] == 'english' and (L.get('italic') or not any(x in f for x in ('David', 'Frank Ruhl'))): fail('ENGLISH FONT', L['id'], f)
    if abs(float(L.get('rotate', 0) or 0)) > 0.01: fail('TILTED', L['id'])
    if L['color'].startswith('#') and not L.get('gradient'):
        y, x = int(L['y']), int(L['x']); p = bg[max(0, y - 12):y + 12, max(0, x - 150):x + 150].reshape(-1, 3).mean(0)
        a, b = lum(hx(L['color'])), lum(p); r = (max(a, b) + .05) / (min(a, b) + .05)
        if r < 4.5: fail('LOW CONTRAST', L['id'], round(r, 1))
if len(fams) > 3: fail('TOO MANY FONT FAMILIES', sorted(fams))
texts = ' '.join(L['text'] for L in d['lines'])
DATES = {'tenoyim': ('כ״ג כסלו תשפ״ז', 'ביום ה׳ פרשת וישב', 'Dec'), 'wedding': ('ה׳ טבת תשפ״ז',),
         'bavarfen': ('ב׳ טבת תשפ״ז', 'שבת קודש פרשת מקץ')}   # English date optional (L142, Moshe on B28)
for must in (() if EN else DATES.get(d.get('category', 'tenoyim'), ())):
    if d.get('no_hebrew_date') and must == 'ב׳ טבת תשפ״ז': continue   # L144: only where Moshe himself said to take the date out
    if d.get('no_english_date') and must.isascii(): continue   # L150: only where Moshe himself said to take the English date out
    if must not in texts: fail('MISSING/WRONG DATE TEXT', must)
print('ALL OK' if ok else 'FIX THE ABOVE')
sys.exit(0 if ok else 1)
