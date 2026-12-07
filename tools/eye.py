"""render a studio design (base) full + phone size side by side: python3 eye.py ID out.jpg"""
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
ID, out = sys.argv[1], sys.argv[2]
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1400, 'height': 1100})
    pg.goto('http://localhost:8765/'); pg.evaluate("localStorage.setItem('setupSeen','1')")
    pg.goto(f'http://localhost:8765/#{ID}'); pg.wait_for_selector('#stageWrap .stage'); pg.wait_for_timeout(2500)
    pg.locator('#stageWrap .stage').first.screenshot(path='/tmp/_eye.png'); b.close()
im = Image.open('/tmp/_eye.png').convert('RGB'); full = im.resize((720, 960)); ph = im.resize((390, 520))
S = Image.new('RGB', (720 + 400, 960), 'white'); S.paste(full, (0, 0)); S.paste(ph, (725, 0)); S.save(out, quality=88)
