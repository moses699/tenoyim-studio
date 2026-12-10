import json, os, sys
from fontTools.ttLib import TTFont
from playwright.sync_api import sync_playwright
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
sys.path.insert(0,f'{R}/tools'); from fontpaths import load; H=load(); C=json.load(open(f'{R}/fonts/catalog.json'))
for k,v in C.items():
    if not v.startswith('google:'):
        v=v[6:] if v.startswith('fonts/') else v
        if os.path.exists(f'{R}/fonts/{v}'): H[k]=f'{R}/fonts/{v}'
names=[]
NEED=sys.argv[6] if len(sys.argv)>6 else 'שמחתנאים'
for k in C:
    p=H.get(k)
    if not p or not os.path.exists(p): continue
    try:
        cm=TTFont(p,fontNumber=0,lazy=True).getBestCmap()
        if all(ord(ch) in cm for ch in NEED): names.append((k,p))
    except Exception as e: pass
print(len(names))
txt=sys.argv[1]; size=int(sys.argv[2]); W=int(sys.argv[3]); Hh=int(sys.argv[4]); out=sys.argv[5]; os.makedirs(out,exist_ok=True)
css=''.join(f"@font-face{{font-family:'f{i}';src:url('file://{p}')}}" for i,(k,p) in enumerate(names))
body=''.join(f"<div id='d{i}' style=\"width:{W}px;height:{Hh}px;display:flex;align-items:center;justify-content:center;font-family:'f{i}';font-size:{size}px;direction:rtl;white-space:pre;background:#fff;color:#000\">{txt}</div>" for i in range(len(names)))
open('/tmp/_fm.html','w').write(f"<meta charset=utf-8><style>{css}body{{margin:0}}</style>{body}")
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page(viewport={'width':W,'height':Hh}); pg.goto('file:///tmp/_fm.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(1500)
    for i,(k,p) in enumerate(names): pg.locator(f'#d{i}').screenshot(path=f'{out}/{i:03d}.png')
    b.close()
json.dump([k for k,p in names],open(f'{out}/names.json','w'),ensure_ascii=False)
