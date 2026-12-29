"""signes_im.py : 16 enseignes peintes, nettes (1024 x 160 points chacune) + 8 vieilles reclames peintes sur la brique -> pret/im_signes_col.webp (2048 x 2048, fond vide). Polices libres (OFL)."""
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from scipy import ndimage as nd
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/batir/';F=lambda n,s:ImageFont.truetype(D+'polices/'+n+'.ttf',s);K=2
OR,CR,RO,BL=(222,178,92),(240,228,200),(196,62,44),(236,238,236)
E=[('ÉPICERIE LOMBARD','AbrilFatface-Regular',CR),('Café du Coin','Pacifico-Regular',OR),('LIBRAIRIE DES QUAIS','YesevaOne-Regular',OR),('QUINCAILLERIE VIDAL','BebasNeue-Regular',CR),('BARBIER','Rye-Regular',CR),('PHARMACIE NORELL','BebasNeue-Regular',BL),('DISQUES & VINYLES','Limelight-Regular',OR),('BOULANGERIE MARCEAU','AbrilFatface-Regular',CR),('PIZZERIA BELLA','AlfaSlabOne-Regular',CR),('Fleurs & Jardin','Pacifico-Regular',CR),('HÔTEL MIRADOR','Limelight-Regular',CR),('KOLMARN MÉCANIQUE','BebasNeue-Regular',OR),('CINÉMA LUMEN','Limelight-Regular',OR),('TAILLEUR ROCHE','YesevaOne-Regular',CR),('OSTREVAL VOYAGES','AlfaSlabOne-Regular',BL),('CORDONNERIE','Rye-Regular',OR)]
A=Image.new('RGBA',(2048*K,2048*K),(0,0,0,0));d=ImageDraw.Draw(A)
for i,(t,f,c) in enumerate(E):
    x,y=i%2*1024*K,i//2*256*K;s=132*K
    while True:
        q=F(f,s);b=q.getbbox(t)
        if b[2]-b[0]<960*K and b[3]-b[1]<118*K: break
        s-=2
    px,py=x+512*K-(b[0]+b[2])/2,y+80*K-(b[1]+b[3])/2;d.text((px+3*K,py+4*K),t,font=q,fill=(12,10,8,200));d.text((px,py),t,font=q,fill=(*c,255))
# old advertisements painted on the brick: worn, low in colour (cells of 1024 x 90 left under each sign are not used; the second half of the height is for them)
a=np.asarray(A.resize((2048,2048),Image.LANCZOS)).astype(float);n=nd.gaussian_filter(np.random.default_rng(1).standard_normal((2048,2048)),2.2);n/=n.std();a[...,3]*=np.clip(1.25-.28*np.maximum(n-.9,0)*2.4,.35,1);a[...,:3]=np.where(a[...,3:]>0,a[...,:3],np.array([90,80,66]));Image.fromarray(np.clip(a,0,255).astype('u1'),'RGBA').save(D+'pret/im_signes_col.webp',quality=90,method=5);import os;print(os.path.getsize(D+'pret/im_signes_col.webp')//1024,'Ko')
