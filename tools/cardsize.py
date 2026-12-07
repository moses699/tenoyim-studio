"""Measure the real card in a background picture (P1: 60-80% wide, 70-88% tall). python3 tools/cardsize.py <background.jpg>
The card = the largest bright, low-saturation connected area. Prints [w, h] as fractions + the bbox."""
import sys, numpy as np, cv2
im = cv2.imread(sys.argv[1]); H, W = im.shape[:2]
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(float)
m = ((hsv[..., 2] > 0.72 * 255) & (hsv[..., 1] < 0.22 * 255)).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(m)
i = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
x, y, w, h = st[i, :4]
print(f'card_size [{w / W:.3f}, {h / H:.3f}] bbox x {x}-{x + w} y {y}-{y + h}')
