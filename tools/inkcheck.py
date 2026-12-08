import json, numpy as np, sys
from PIL import Image
bg=np.asarray(Image.open('background.jpg').convert('L')).astype(float)
for i in range(1,7):
    d=json.load(open(f'design_P{i}.json')); bx={x['id']:x for x in d['boxes']}; L={l['id']:l for l in d['lines']}
    r=np.asarray(Image.open(f'r_P{i}.png').convert('L').resize(bg.shape[::-1])).astype(float)
    def ink(k):
        b=bx[k]; sub=np.abs(r[b['t']:b['b'],b['l']:b['r']]-bg[b['t']:b['b'],b['l']:b['r']])>40
        ys=np.nonzero(sub.any(1))[0]; return int(sub.sum()), (ys.max()-ys.min()+1 if len(ys) else 0)
    w=lambda k: bx[k]['r']-bx[k]['l']
    n1,n2,dy,hl=ink('name-1'),ink('name-2'),ink('big-3'),ink('big-4')
    ok=min(n1[0],n2[0])>=max(dy[0],hl[0]) and min(n1[1],n2[1])>=1.15*max(dy[1],hl[1])
    ys=sorted((x['t'],x['b'],x['id']) for x in d['boxes'])
    gaps=[ys[j+1][0]-ys[j][1] for j in range(len(ys)-1)]
    print(i,L['headline']['font'][:12],'hs',d['hs'],'head%',round(w('headline')/float(sys.argv[1] if len(sys.argv)>1 else 613)*100),'| names ink/h',n1,n2,'| day',dy,'hall',hl,'OK' if ok else 'X','| name w',max(w('name-1'),w('name-2')),'smchas',w('script-0'),'| gaps',sorted(set(gaps))[-4:], 'top',ys[0][0],'bot',ys[-1][1])
