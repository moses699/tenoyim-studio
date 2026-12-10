import json, sys, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
d=sys.argv[1]; his=sys.argv[2]; ids=json.load(open(sys.argv[3])) if sys.argv[3].endswith('.json') else [int(x) for x in sys.argv[3].split(',')]
names=json.load(open(f'{d}/names.json')); out=sys.argv[4]
def crop(p):
    im=Image.open(p).convert('L'); a=np.asarray(im)<128; ys,xs=np.nonzero(a)
    return im.crop((xs.min()-6,ys.min()-6,xs.max()+6,ys.max()+6))
tiles=[('HIS',crop(his))]+[(names[i],crop(f'{d}/{i:03d}.png')) for i in ids]
cols=3; tw,th=520,120; rows=-(-len(tiles)//cols)
S=Image.new('RGB',(cols*tw,rows*(th+24)),'white'); dr=ImageDraw.Draw(S); f=ImageFont.load_default()
for k,(n,t) in enumerate(tiles):
    t.thumbnail((tw-10,th)); x=(k%cols)*tw; y=(k//cols)*(th+24)
    S.paste(t.convert('RGB'),(x+5,y+22)); dr.text((x+5,y+4),n,fill=(200,0,0) if n=='HIS' else (0,0,0),font=f)
S.save(out)
