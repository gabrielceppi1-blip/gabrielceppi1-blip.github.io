"""fond.py : le fond du plan vu du dessus (relief, eau, villes, maisons, routes)."""
import json,math,numpy as np,sys
from PIL import Image,ImageDraw,ImageFont
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';sys.path.insert(0,S+'remplit')
XA,YA,XB,YB=-680,-775,1010,915
def police(t): return ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf',t)
def fond(k=1.0,grille=0):
    import outil;X=outil.Map(S+'final/etat/pret',S+'final/etat/data');PL=X.PL;C=X.C
    q=lambda x,y,*_:((x-XA)*k,(YB-y)*k)
    H=X.H[1280-YB:1280-YA,XA+1280:XB+1280];gy,gx=np.gradient(H);o=np.clip(1+(gx-gy)*.55,.62,1.3)[...,None]
    t=np.clip(H/62,0,1)[...,None];I=(np.array([126,160,98])*(1-t)+np.array([196,186,150])*t)*o
    E=X.E[1280-YB:1280-YA,XA+1280:XB+1280];I[(E>H+.02)|(H<.5)]=(96,152,186);I=Image.fromarray(I.clip(0,255).astype('u1')).resize((int((XB-XA)*k),int((YB-YA)*k)),1)
    d=ImageDraw.Draw(I,'RGBA')
    for z in PL['quartiers']+PL['petits']: d.polygon([q(*p) for p in z['contour']],fill=(255,240,205,70),outline=(255,255,255,130))
    for w in X.W:
        if w.get('rail'): continue
        p=[q(a,-b) for a,b in w['P']];d.line(p,fill=(120,116,110,255),width=max(2,int((w['l']+2.5)*k)),joint='curve');d.line(p,fill=(226,222,212,255),width=max(1,int(w['l']*k)),joint='curve')
    coins=lambda n,x,y,t,e=1:[(x+(p*math.cos(math.radians(t))-r*math.sin(math.radians(t)))*e,y+(p*math.sin(math.radians(t))+r*math.cos(math.radians(t)))*e) for (a,b,_),(u,v,_2) in [X.DI[n][:2]] for p,r in((a,b),(u,b),(u,v),(a,v))]
    O=json.load(open(S+'train/objets.json'))
    for L,c in((O['gros'],(120,96,84,255)),(O['bat'],(92,66,58,255))):
        for b in L: d.polygon([q(*p) for p in coins(*b)],fill=c)
    if grille:
        for v in range(-600,1000,100): d.line([q(v,YA),q(v,YB)],fill=(0,0,0,60));d.line([q(XA,v),q(XB,v)],fill=(0,0,0,60));d.text(q(v,YB-4),str(v),fill=(0,0,0),font=police(13));d.text((2,q(0,v)[1]),str(v),fill=(0,0,0),font=police(13))
    return I,d,q,PL
if __name__=='__main__':
    I,d,q,PL=fond(.8,1);d.line([q(*p) for p in PL['rail']['voie']],fill=(20,20,20,255),width=4)
    for g in PL['rail']['gares']: x,y=q(g['x'],g['y']);d.ellipse((x-7,y-7,x+7,y+7),fill=(230,40,40,255))
    for n,x,y in PL['noms']: a,b=q(x,y);d.text((a,b),n,fill=(150,0,0),font=police(13),anchor='mm',stroke_width=2,stroke_fill=(255,255,255))
    I.save('fond.jpg',quality=80)
