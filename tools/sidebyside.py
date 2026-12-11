"""L140 (Moshe Dec 11: "You have to put it in one page ... one next to each other. His and ours."): every draft we show Moshe
is ONE picture: HIS card on the left, OURS on the right, same height, labelled. His picture stays on this computer only
(never commit it).   python3 tools/sidebyside.py his.jpg ours.png out.jpg [height]"""
import sys
from PIL import Image, ImageDraw, ImageFont
his, ours, out = sys.argv[1:4]; H = int(sys.argv[4]) if len(sys.argv) > 4 else 1200
def fit(p):
    im = Image.open(p).convert('RGB'); return im.resize((round(im.width * H / im.height), H), Image.LANCZOS)
a, b = fit(his), fit(ours); gap, top = 30, 60
S = Image.new('RGB', (a.width + b.width + gap * 3, H + top + gap), 'white'); d = ImageDraw.Draw(S)
try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 34)
except Exception: f = ImageFont.load_default()
S.paste(a, (gap, top)); S.paste(b, (gap * 2 + a.width, top))
d.text((gap, 12), 'HIS', fill=(170, 0, 0), font=f); d.text((gap * 2 + a.width, 12), 'OURS', fill=(0, 90, 0), font=f)
S.save(out, quality=90); print(out, S.size)
