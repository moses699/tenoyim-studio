import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, binary_dilation
im=Image.open('bg2p.jpg').convert('RGB'); hsv=np.asarray(im.convert('HSV')).astype(float); H,S,V=hsv[...,0]/255,hsv[...,1]/255,hsv[...,2]/255
f=np.full(S.shape,0.74); f[1190:]=0.72
green=(H>0.15)&(H<0.45)&(S>0.22); pink=((H<0.06)|(H>0.88))&(S>0.15)
gold=(H>0.08)&(H<0.17)&(S>0.3)
keep=binary_dilation(green|pink|gold,iterations=2)
f=np.where(keep,1.0,f); f=gaussian_filter(f,1.5)
hsv[...,1]=np.clip(S*f*255,0,255)
out=Image.fromarray(hsv.astype(np.uint8),'HSV').convert('RGB'); out.save('background.jpg',quality=95)
a=np.asarray(out.convert('HSV')).astype(float)/255
for n,b in [('wall',(250,20,1000,150)),('wallL',(20,100,250,400)),('wall low',(20,900,120,1150)),('shelf',(400,1260,1000,1400)),('card',(450,300,900,900))]:
  x0,y0,x1,y1=b; print(n,np.median(a[y0:y1,x0:x1,1]).round(3))
out.resize((540,720)).save('/tmp/t19m.jpg')
