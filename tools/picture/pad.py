import numpy as np,sys
from PIL import Image
from scipy.ndimage import gaussian_filter1d, gaussian_filter
a=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float)
L,R,T=int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
H,W,_=a.shape
rng=np.random.default_rng(1)
def side(cols):
    m=cols.mean(1)                      # per row colour
    m=gaussian_filter1d(m,4,axis=0)
    return m
ln=side(a[:,0:8]); rn=side(a[:,-8:])
def noise(h,w): return gaussian_filter(rng.normal(0,1,(h,w,3)),1.0)*2.2
Lb=np.repeat(ln[:,None,:],L,1)+noise(H,L)
Rb=np.repeat(rn[:,None,:],R,1)+noise(H,R)
b=np.concatenate([Lb,a,Rb],1)
top=gaussian_filter1d(b[0:10].mean(0),25,axis=0)
Tb=np.repeat(top[None],T,0)+noise(T,b.shape[1])
c=np.clip(np.concatenate([Tb,b],0),0,255).astype(np.uint8)
Image.fromarray(c).resize((1080,1440),Image.LANCZOS).save(sys.argv[2],quality=95)
