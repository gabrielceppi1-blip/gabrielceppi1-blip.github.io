"""vides.py : les grands vides de la map (loin des lieux, des voies et de l'eau) -> vides.png et la liste des plus grands ronds libres"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/voies')
from bases import *
from PIL import Image,ImageDraw,ImageFont
H=np.load(S+'serre/sol_neuf.npz')['H'];E=np.load(S+'voies/base.npz')['eau'];s=4;M=(LIEU|(E>H+.05)|(H<.6))[::s,::s].copy();W=json.load(open(S+'final/etat/pret/m2_reseau.json'))['W']
for w in W:
    for x,y in w['P'][::3]: M[int(round((R_+y)/s)),int(round((x+R_)/s))]=1
yy,xx=np.mgrid[0:M.shape[0],0:M.shape[1]];X=xx*s-R_;Y=R_-yy*s;M|=np.hypot(X-JX,Y-JY)>JR-6;D=edt(~M)*s;o=[];B=M.copy();I=Image.fromarray((np.stack([90+H[::s,::s].clip(0,120)]*3,-1)*np.array([.8,1,.65])).clip(0,255).astype('u1'));I=I.resize((M.shape[1]*3,M.shape[0]*3));d=ImageDraw.Draw(I);q=lambda x,y:((x+R_)/s*3,(R_-y)/s*3)
for w in W: d.line([q(a,-b) for a,b in w['P']],fill=(30,30,30) if w['rail'] else (240,240,230),width=3)
for i in range(26):
    k=np.unravel_index(D.argmax(),D.shape);r=float(D[k]);x,y=int(X[k]),int(Y[k]);h=H[R_-y-int(r*.7):R_-y+int(r*.7),x+R_-int(r*.7):x+R_+int(r*.7)];o.append((i,x,y,round(r),round(float(H[R_-y,x+R_])),round(float(h.min())),round(float(h.max()))));D=np.minimum(D,np.maximum(0,np.hypot(X-x,Y-y)-r));a,b=q(x,y);d.ellipse((a-r/s*3,b-r/s*3,a+r/s*3,b+r/s*3),outline=(255,60,40),width=3);d.text((a-8,b-8),str(i),fill=(255,255,0),font=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf',22))
for n,(x,y) in PL.items(): d.text(q(x,y),n,fill=(255,255,255),font=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf',15),anchor='mm')
c=q(JX,JY);z=JR/s*3;I.crop((int(c[0]-z),int(c[1]-z),int(c[0]+z),int(c[1]+z))).save(S+'remplit/routes/vides2.png');print('num x y rayon sol min max');[print(*a) for a in o]
np.savez_compressed(S+'remplit/routes/lieu.npz',L=LIEU);json.dump([a[:4] for a in o],open(S+'remplit/routes/vides.json','w'))
