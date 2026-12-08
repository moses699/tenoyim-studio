import numpy as np, cv2, sys
from scipy.ndimage import gaussian_filter, binary_dilation, binary_fill_holes, label
FD=int(sys.argv[1]) if len(sys.argv)>1 else 1
g1=cv2.imread('background_g1.jpg'); H,W=g1.shape[:2]; g1f=g1.astype(float)
hsv=cv2.cvtColor(g1,cv2.COLOR_BGR2HSV).astype(float); Hh,S,V=hsv[...,0]/180,hsv[...,1]/255,hsv[...,2]/255
lin=np.median(g1f[1300:1420,100:330].reshape(-1,3),0)
d=np.abs(cv2.GaussianBlur(g1f,(0,0),1.5)-lin).sum(-1)
sm=g1.copy()
for k in range(4): sm=cv2.bilateralFilter(sm,13,22,7)
sm=sm.astype(float)
rng=np.random.default_rng(11); grain=cv2.GaussianBlur(rng.normal(0,1,(H,W,1))*np.array([3.0,3.0,3.2])+rng.normal(0,1.0,(H,W,3)),(0,0),0.6)
box=np.zeros((H,W),bool); box[130:1175,345:995]=True
card=box&(cv2.GaussianBlur(V,(0,0),2)>0.8); card=binary_fill_holes(cv2.morphologyEx(card.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((21,21),np.uint8)).astype(bool))
yy,xx=np.mgrid[0:H,0:W]; r=np.hypot(xx-215,yy-690); plate=(r<152)&(xx<362); ring=(r>128)&(r<152)
tb=np.zeros((H,W),bool); tb[150:1320,20:400]=True
napc=tb&(S>0.11)&(V>0.35)&(V<0.86)&~plate
napc=cv2.morphologyEx(napc.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8)).astype(bool)
lab,n=label(napc); sz=np.bincount(lab.ravel()); k=sz>=5000; k[0]=False; napc=binary_fill_holes(k[lab])
silver=tb&~napc&~plate&((d>50)|(cv2.GaussianBlur(V,(0,0),1.5)>0.86))
lab,n=label(silver); sz=np.bincount(lab.ravel()); k=sz>=800; k[0]=False; silver=k[lab]
silver=cv2.morphologyEx(silver.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)).astype(bool)
spray=np.zeros((H,W),bool); spray[40:350,780:1080]=True; spray[1020:1380,620:1080]=True
och=np.zeros((H,W),bool); och[1168:1240,590:910]=True
flora=spray&(((Hh>0.10)&(Hh<0.5)&(S>0.14)&~(och&(Hh<0.12)))|(V>0.85))
stem=spray&(d>60)&(S>0.10)&(Hh>0.10)&(Hh<0.3)&~(och&(Hh<0.12))
flora=binary_dilation(flora|stem,iterations=FD)
prot=card|plate|silver|flora
pf=gaussian_filter(prot.astype(float),1.5)[...,None]
base=sm+grain
hp=g1f-cv2.GaussianBlur(g1f,(0,0),0.8)
nf=gaussian_filter((napc&~plate).astype(float),1.5)[...,None]
base=base*(1-nf)+(sm+0.35*hp)*nf
out=g1f*pf+base*(1-pf)
o=cv2.cvtColor(np.clip(out,0,255).astype(np.uint8),cv2.COLOR_BGR2HSV).astype(float)
neutral=(~binary_dilation(prot|napc,iterations=1))&(o[...,1]>0.12*255)&(o[...,0]/180<0.12)
nfm=gaussian_filter(neutral.astype(float),1.5)
o[...,1]=o[...,1]*(1-nfm)+np.minimum(o[...,1],0.10*255)*nfm
band=(r>116)&(r<=128)
gl=plate&~ring&~band&(Hh>0.06)&(Hh<0.18)&(S>0.12)&(V>0.70); gf=gaussian_filter(gl.astype(float),1.5)
o[...,1]=o[...,1]*(1-0.8*gf); o[...,2]=np.minimum(255,o[...,2]*(1+0.04*gf))
out=cv2.cvtColor(o.astype(np.uint8),cv2.COLOR_HSV2BGR)
L=cv2.cvtColor(out,cv2.COLOR_BGR2GRAY).astype(float); med=cv2.medianBlur(out,7); Lm=cv2.cvtColor(med,cv2.COLOR_BGR2GRAY).astype(float)
spk=(L-Lm>22); spk[:, 130:]=False; spk[:500,:]=False; spk[760:,:]=False
lab,n=label(spk); sz=np.bincount(lab.ravel()); small=sz<=12; small[0]=False; spk=small[lab]
out[spk]=med[spk]
cv2.imwrite('background.jpg',out,[cv2.IMWRITE_JPEG_QUALITY,95])
cv2.imwrite('/tmp/t20c_br.jpg',out[1020:1400,620:1080]); cv2.imwrite('/tmp/t20c_tr.jpg',out[30:360,760:1080])
