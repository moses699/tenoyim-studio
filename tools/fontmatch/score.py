import json, sys, numpy as np, cv2
names=json.load(open(f'{sys.argv[2]}/names.json'))
def prep(p, W=900, H=180):
    g=cv2.imread(p,0); m=(g<128).astype(np.uint8)
    ys,xs=np.nonzero(m); 
    if len(xs)<50: return None, None
    m=m[ys.min():ys.max()+1, xs.min():xs.max()+1]
    h,w=m.shape; asp=w/h; dens=m.mean()
    r=cv2.resize(m.astype(np.float32),(W,H),interpolation=cv2.INTER_AREA)
    r=cv2.GaussianBlur(r,(0,0),3)
    return r,(asp,dens)
ref,(ra,rd)=prep(sys.argv[1])
res=[]
for i,n in enumerate(names):
    r,f=prep(f'{sys.argv[2]}/{i:03d}.png')
    if r is None: continue
    a,dn=f
    corr=np.corrcoef(ref.ravel(),r.ravel())[0,1]
    pen=abs(np.log(a/ra))*1.0+abs(np.log(dn/rd))*0.8
    res.append((corr-0.5*pen,corr,a/ra,dn/rd,n,i))
res.sort(reverse=True)
for x in res[:int(sys.argv[3])]: print(f'{x[0]:.3f} corr {x[1]:.3f} width {x[2]:.2f} weight {x[3]:.2f}  {x[4]}  #{x[5]}')
json.dump([x[5] for x in res[:int(sys.argv[3])]],open(f'{sys.argv[2]}/top.json','w'))
