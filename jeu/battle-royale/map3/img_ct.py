"""img_ct.py prime.jpg zone.jpg cible.jpg [cx,cy,z ×3] : recadre, étalonne et range les trois images des contrats dans battle-royale/code/contrats_img.js (webp en base64)"""
import sys,io,base64,numpy as np
from PIL import Image,ImageFilter
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/contrats/jeu/battle-royale/code/';K=[('prime',(255,150,50)),('zone',(88,185,238)),('cible',(255,82,62))];o=[];A=sys.argv[1:4];C=[tuple(map(float,q.split(','))) for q in sys.argv[4:7]] or [(.5,.5,1.)]*3
for (k,c),f,(cx,cy,z) in zip(K,A,C):
    im=Image.open(f).convert('RGB');w=im.width/z;h=w*300/560;x=min(max(cx*im.width-w/2,0),im.width-w);y=min(max(cy*im.height-h/2,0),im.height-h);im=im.crop((x,y,x+w,y+h)).resize((560,300),Image.LANCZOS)
    a=np.asarray(im,'f4')/255;l=(a@[.3,.59,.11])[...,None];a=l+(a-l)*.72;a=np.clip((a-.5)*1.14+.52,0,1);t=np.array(c)/255;s=1-(1-a)*(1-t*.30);a=a*.66+s*.34*1.;a=a*(1-.30*(1-l))+a*t*.30*(1-l)*1.6
    yy,xx=np.mgrid[0:300,0:560];v=1-.55*np.clip(np.hypot((xx-280)/330,(yy-140)/215)-.55,0,1)[...,None];a=np.clip(a*v,0,1);im=Image.fromarray((a*255).astype('u1')).filter(ImageFilter.UnsharpMask(1.2,60,2));im.save('/tmp/claude-0/s/676820219990/scratchpad/equipes/contrats/%s.jpg'%k,quality=90);b=io.BytesIO();im.save(b,'WEBP',quality=74,method=6);o.append("%s:'data:image/webp;base64,%s'"%(k,base64.b64encode(b.getvalue()).decode()));print(k,len(b.getvalue()))
open(D+'contrats_img.js','w').write('// The pictures of the contracts: taken in the game itself, graded (outils: map3/img_ct.py).\nexport const IMG={'+',\n'.join(o)+'};\n')
