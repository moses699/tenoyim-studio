"""Save a picture grabbed from ChatGPT in the browser.

How it is used (rule L52 - never click Download in ChatGPT, it opens a Save box on Moshe's screen):
1. In the ChatGPT tab, run this JavaScript (javascript tool of the browser). It draws the newest generated picture on a canvas
   and returns it as text that starts with IMGDATA:
     (async () => {
       const imgs = [...document.querySelectorAll('img')].filter(i => i.naturalWidth >= 800);
       const im = imgs[imgs.length - 1];                 // the newest big picture in the chat
       const c = document.createElement('canvas'); c.width = im.naturalWidth; c.height = im.naturalHeight;
       c.getContext('2d').drawImage(im, 0, 0);
       return 'IMGDATA:' + c.toDataURL('image/jpeg', 0.92);   // keep it under ~780,000 characters (L50 C2), else lower 0.92
     })()
2. Save the tool's answer (the JSON the tool returned) to a file, then:
     python3 tools/picture/grab.py <tool_result.json or .txt> raw.jpg
   It finds the IMGDATA: text, decodes it and prints the size (ChatGPT gives about 1024x1536 or 1086x1448).

Sending a prompt (L70): open your OWN tab, check the box is EMPTY (L66 - never clear someone else's draft), then
     const el = document.querySelector('#prompt-textarea'); el.focus(); document.execCommand('insertText', false, PROMPT);
check the box holds exactly the prompt (L61), press Return, check 'Creating image' shows. Wait about 110 seconds.
"""
import base64
import json
import re
import sys

f, out = sys.argv[1], sys.argv[2]
raw = open(f, encoding='utf-8').read()
try:
    d = json.loads(raw)
    t = ''.join(x.get('text', '') for x in d) if isinstance(d, list) else json.dumps(d)
except Exception:
    t = raw
m = re.search(r'IMGDATA:data:image/(\w+);base64,([A-Za-z0-9+/=]+)', t)
if not m:
    sys.exit('no IMGDATA: in the file')
b = base64.b64decode(m.group(2))
open(out, 'wb').write(b)
from PIL import Image
im = Image.open(out)
print(out, im.size, len(b))
