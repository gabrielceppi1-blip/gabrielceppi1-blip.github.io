"""fond.py : plan de travail (lieux, portes, riviere, groupes, relief) -> fond.png ; portes.json"""
from bases import *
from PIL import Image,ImageDraw,ImageFont
H=np.load('base.npz')['H'];PO=[]
for w in W0:
    if not w['nom'].startswith(('entree','centre','ecole','tole','ilot')): continue
    p=np.array(w['P'])*[1,-1];q=np.stack(TS.T(*p.T),1);d=at(DL,*q.T)<.5
    for i in np.flatnonzero(np.diff(d.astype(int))):
        a,b=(i,i+1) if d[i] else (i+1,i);s=b-a;n1=n2=0;j=b
        while 0<=j<len(q) and not d[j]: n1+=1;j+=s
        j=a
        while 0<=j<len(q) and d[j]: n2+=1;j-=s
        if n2<3 or n1<4: continue
        t=q[a]-q[max(0,min(len(q)-1,a-7*s))];t=t/(np.hypot(*t)+1e-9);lieu=min(range(len(CT)),key=lambda z:np.hypot(*(CT[z]-q[a]).T).min())
        PO.append(dict(x=float(q[a][0]),y=float(q[a][1]),dx=float(t[0]),dy=float(t[1]),h=float(w['h'][a]),l=w['l'],genre=w['genre'],voie=w['nom'],lieu=noms[lieu],n1=n1))
O=[]
for p in sorted(PO,key=lambda p:-p['n1']):
    if all(math.hypot(p['x']-o['x'],p['y']-o['y'])>13 for o in O): O.append(p)
PO=[p for p in O if math.hypot(p['x']-JX,p['y']-JY)<JR+30]
for i,p in enumerate(PO): p['i']=i
json.dump(PO,open('portes.json','w'))

gy,gx=np.gradient(H);sh=np.clip(1+(-gx+gy)*.8,.5,1.4);im=np.where(H[...,None]<0,np.array([70,130,170]),np.array([120,140,95]))*sh[...,None];im[LIEU]=im[LIEU]*.5+np.array([210,150,110])*.5
b=(530,360,2320,2160);I=Image.fromarray(im.clip(0,255).astype('u1')).crop(b);I=I.resize((I.width,I.height));d=ImageDraw.Draw(I);q=lambda x,y:(x+R_-b[0],R_-y-b[1]);f=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf',20);f2=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf',17)
for v in range(-700,1050,100): d.line((q(v,900),q(v,-900)),fill=(255,255,255,),width=1);d.text(q(v,888),str(v),fill=(0,0,0),font=f2)
for v in range(-700,900,100): d.line((q(-750,v),q(1040,v)),fill=(255,255,255),width=1);d.text(q(-748,v),str(v),fill=(0,0,0),font=f2)
d.line([q(*a[:2]) for a in C['riviere']],fill=(60,120,220),width=22)
for g in Q['groupes']:
    g=np.array(g);m=np.stack(TS.T(*g.T),1).mean(0);x,y=q(*m);d.ellipse((x-9,y-9,x+9,y+9),fill=(255,230,0))
for n,(x,y) in PL.items(): d.text(q(x,y),n,fill=(60,0,60),font=f2,anchor='mm')
for p in PO:
    x,y=q(p['x'],p['y']);d.line((x,y,x+p['dx']*22,y-p['dy']*22),fill=(220,0,0),width=4);d.text((x+p['dx']*30,y-p['dy']*30),str(p['i']),fill=(220,0,0),font=f,anchor='mm',stroke_width=3,stroke_fill=(255,255,255))
I.save('fond.png');print(I.size,len(PO));print([(p['i'],p['lieu'],p['voie'],round(p['x']),round(p['y'])) for p in PO])
