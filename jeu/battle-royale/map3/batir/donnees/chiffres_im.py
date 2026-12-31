from PIL import Image,ImageDraw,ImageFont
import numpy as np
from scipy import ndimage as nd
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/batir/';A=Image.new('RGBA',(7*220,2*360),(0,0,0,0));d=ImageDraw.Draw(A);q=ImageFont.truetype(D+'polices/BebasNeue-Regular.ttf',430)
for i,c in enumerate('0123456789VKR-'):
    b=q.getbbox(c);x,y=i%7*220+110-(b[0]+b[2])/2,i//7*360+180-((b[1]+b[3])/2 if c!='-' else 270);d.text((x,y),c,font=q,fill=(226,178,60,255));k=16;d.rectangle((i%7*220+110-k/2,i//7*360,i%7*220+110+k/2,i//7*360+360),fill=(0,0,0,0)) if c in'08R' else None
a=np.asarray(A).astype(float).copy();n=nd.gaussian_filter(np.random.default_rng(5).standard_normal(a.shape[:2]),3.);n/=n.std();a[...,3]*=np.clip(1.2-.7*np.maximum(n-.6,0),.0,1);a[...,:3]=np.where(a[...,3:]>0,a[...,:3],[120,100,50]);Image.fromarray(np.clip(a,0,255).astype('u1'),'RGBA').save(D+'pret/im_chiffres_col.webp',quality=88)
