"""Wipes brands and letterings from the pictures of the weapons: new files in f/, renamed over the old names (hard links stay as they are elsewhere)."""
import json,os
import numpy as np
from PIL import Image,ImageFilter
D='/tmp/claude-0/s/676820219990/scratchpad/v191/etabli/';S='/tmp/claude-0/s/676820219990/scratchpad'
L={os.path.basename(l[1]):l for l in json.load(open(D+'log/tx.json'))}
def where(n):
    for d in (D+'f/',S+'/ile/sortie/web/',S+'/ile/sortie/'):
        if os.path.exists(d+n): return d+n
B={ # boxes: x0 y0 x1 y1 (0..1); 'o': a disc made flat (cx cy r)
'Armeoptiquex4_col.webp':[(.150,.050,.235,.145)],'Armeoptiquex4_nor.webp':[(.130,.222,.232,.280)],
'Armelampe_col.webp':[(.070,.470,.130,.530),(.350,.010,.400,.135),(.33,.66,.38,.735)],'Armelampeverre_col.webp':[(.070,.470,.130,.530),(.350,.010,.400,.135),(.33,.66,.38,.735)],
'ArmeCR4a_col.webp':[(.495,.565,.530,.650)],'ArmeCR4a_nor.webp':[(.685,.715,.815,.805)],'ArmeCR4c_col.webp':[(.505,.060,.665,.115),(.690,.13,.71,.21),(.312,.735,.428,.925)],
'ArmeVP45_nor.webp':[(.820,.060,.882,.135),(.880,.445,.940,.510)],
'Armematerial.001_nor.webp':[(.520,.846,.755,.884),(.238,.815,.460,.858),('o',.4735,.1905,.031),('o',.4075,.393,.031)],
'ArmeTK50a_nor.webp':[('o',.0665,.917,.0405),('o',.277,.917,.0405),(.32,.40,.375,.63),(.53,.44,.58,.62),(.20,.235,.30,.262)],
'ArmeTK50b_nor.webp':[(.700,.105,.750,.32),(.555,.515,.600,.69)],
'ArmeRX6_nor.webp':[(.010,.290,.250,.340),(.21,.362,.316,.392),(.53,.360,.625,.384)],'ArmeRX6_col.webp':[(.010,.290,.265,.345),(.21,.362,.316,.392),(.53,.360,.625,.384)],
'Armeholo_nor.webp':[(.570,.505,.632,.545),(.892,.865,.978,.975)]}
F=[]
for n,L_ in B.items():
    p=where(n);im=Image.open(p).convert('RGB');s=im.size[0];a=np.asarray(im).astype(np.float32).copy();nor='_nor' in n
    for b in L_:
        if b[0]=='o':
            y,x=np.mgrid[0:s,0:s];r=np.hypot(x-b[1]*s,y-b[2]*s)/s;w=np.clip((b[3]-r)*s/3,0,1)[...,None];a=a*(1-w)+np.array([128,128,255],np.float32)*w;continue
        x0,y0,x1,y1=[int(round(v*s)) for v in b];m=24;X0,Y0,X1,Y1=max(0,x0-m),max(0,y0-m),min(s,x1+m),min(s,y1+m);q=a[Y0:Y1,X0:X1];z=Image.fromarray(np.clip(q,0,255).astype(np.uint8));k=41 if min(x1-x0,y1-y0)>30 else 31
        sm=np.asarray(z.filter(ImageFilter.MedianFilter(k)).filter(ImageFilter.GaussianBlur(2))).astype(np.float32);w=np.abs(q-sm).max(2)>(7 if nor else 9);w=np.asarray(Image.fromarray((w*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32)/255
        g=np.zeros_like(w);g[y0-Y0:y1-Y0,x0-X0:x1-X0]=1;w=np.clip(w*1.3,0,1)*np.asarray(Image.fromarray((g*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5)))/255;w=w[...,None]
        gr=(np.random.default_rng(3).normal(0,1.2,q.shape[:2])[...,None] if not nor else 0);a[Y0:Y1,X0:X1]=q*(1-w)+(sm+gr)*w
    o=os.path.getsize(p);t=D+'f/'+n+'.neuf';Image.fromarray(np.clip(np.round(a),0,255).astype(np.uint8)).save(t,format='WEBP',quality=88 if nor else 84,method=6);z=os.path.getsize(t);os.replace(t,D+'f/'+n);F.append(n);print(n,s,o//1024,'->',z//1024,'Ko',os.path.dirname(p)[-14:])
json.dump(F,open(D+'log/marques.json','w'))
