"""Even saturation muting outside the card (L90.1: no boxes, no seams). python3 mute.py in.jpg out.jpg card_mask.png|x0,y0,x1,y1 [factor_default] [region=x0,y0,x1,y1,factor ...]
Every pixel outside the card gets its saturation scaled; regions get their own factor, blended with a wide soft feather."""
import sys, numpy as np
from PIL import Image, ImageFilter
src, dst, card = sys.argv[1], sys.argv[2], sys.argv[3]
fd = float(sys.argv[4]) if len(sys.argv) > 4 else 0.7
im = Image.open(src).convert('RGB'); W, H = im.size
a = np.asarray(im).astype(float) / 255
fac = np.full((H, W), fd)
for r in sys.argv[5:]:
    x0, y0, x1, y1, f = r.split(','); m = np.zeros((H, W)); m[int(y0):int(y1), int(x0):int(x1)] = 1
    m = np.asarray(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(40))) / 255
    fac = fac * (1 - m) + float(f) * m
if card.endswith('.png'): cm = np.asarray(Image.open(card).convert('L')) / 255
else:
    x0, y0, x1, y1 = map(int, card.split(',')); cm = np.zeros((H, W)); cm[y0:y1, x0:x1] = 1
cm = np.asarray(Image.fromarray((cm * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(2))) / 255
fac = fac * (1 - cm) + 1.0 * cm
g = (a * [0.299, 0.587, 0.114]).sum(axis=2, keepdims=True)
out = g + (a - g) * fac[..., None]
Image.fromarray((out * 255).clip(0, 255).astype('uint8')).save(dst, quality=93)
import colorsys
sm = Image.open(dst).resize((108, 144)); px = sorted(colorsys.rgb_to_hsv(*[c / 255 for c in sm.getpixel((x, y))])[1] for x in range(108) for y in range(144))
print('median saturation', round(px[len(px) // 2], 3))
