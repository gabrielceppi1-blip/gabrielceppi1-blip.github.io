"""After the light is cooked: what lies hidden behind the plaster (black) takes the light of its neighbours, so that no dark edge bleeds round the holes; and the water, which has no place of its own in the picture of the light and reads its first corner, finds that corner clear, or it would mirror nothing."""
import sys
import numpy as np
from PIL import Image
f=sys.argv[1]; a=np.asarray(Image.open(f).convert('RGBA')).astype(np.float32); c=a[...,:3].copy(); m=c.max(2)>14
for _ in range(14):
    s=np.zeros_like(c); n=np.zeros(m.shape,np.float32)
    for dy,dx in ((0,1),(0,-1),(1,0),(-1,0)): r=np.roll(m,(dy,dx),(0,1)); s+=np.roll(c,(dy,dx),(0,1))*r[...,None]; n+=r
    z=~m&(n>0)
    if not z.any(): break
    c[z]=s[z]/n[z][:,None]*.93; m=m|z
a[...,:3]=c; a[:6,:6]=(250,255,250,255); Image.fromarray(np.clip(a+.5,0,255).astype(np.uint8),'RGBA').save(f,'WEBP',quality=90,method=5,alpha_quality=80,exact=True)
