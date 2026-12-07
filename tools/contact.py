"""Concept gate helper (L91): python3 tools/contact.py <category> [new_picture.jpg]
Makes /tmp/ours_<category>.jpg - every background of OUR designs in that category (plus the new picture first), with ids,
so a new picture / set-up is compared with ours BEFORE it is used (L89.2)."""
import json, os, sys
from PIL import Image, ImageDraw
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cat = sys.argv[1]; new = sys.argv[2] if len(sys.argv) > 2 else None
idx = json.load(open(f'{R}/designs/index.json'))
items = [('NEW', new)] if new else []
for d in idx['designs']:
    i = d['id'] if isinstance(d, dict) else d
    try: dj = json.load(open(f'{R}/designs/{i}/design.json'))
    except Exception: continue
    if (cat == 'all' or dj.get('category') == cat) and os.path.exists(f'{R}/designs/{i}/background.jpg'):
        items.append((i, f'{R}/designs/{i}/background.jpg'))
W, H, n = (108, 144, 14) if cat == 'all' else (216, 288, 7)
sheet = Image.new('RGB', (W * n, (H + 18) * ((len(items) + n - 1) // n)), 'white'); dr = ImageDraw.Draw(sheet)
for k, (i, p) in enumerate(items):
    x, y = (k % n) * W, (k // n) * (H + 18)
    sheet.paste(Image.open(p).convert('RGB').resize((W, H)), (x, y + 18)); dr.text((x + 4, y + 3), i, fill='black')
out = f'/tmp/ours_{cat}.jpg'; sheet.save(out, quality=85); print(out, len(items), 'pictures')
