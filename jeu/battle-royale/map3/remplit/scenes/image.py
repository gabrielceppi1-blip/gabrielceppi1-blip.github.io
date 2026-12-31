"""image.py [pret data sortie x y rayon] : vue du ciel : sol ombre, voies, objets poses, cours et acces. Sans argument : toute la map des autres equipes."""
import sys,os,json,math,numpy as np
ICI=os.path.dirname(os.path.abspath(__file__))+'/';sys.path.insert(0,ICI+'..')
from outil import *
from PIL import Image,ImageDraw,ImageFont
F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
def dessine(X,x0,y0,x1,y1,k,noms=(),cours=(),acces=()):
    """k pixels par metre"""
    W,Hh=int((x1-x0)*k),int((y1-y0)*k);u=x0+(np.arange(W)+.5)/k;v=y1-(np.arange(Hh)+.5)/k;j=np.clip(np.round(u+R_).astype(int),0,N-1);i=np.clip(np.round(R_-v).astype(int),0,N-1);g=np.ix_(i,j)
    gy,gx=np.gradient(X.H);p=np.hypot(gx,gy)[g];o=np.clip(1+(gx-gy)[g]*1.6,.45,1.5)[...,None];c=np.where(p[...,None]<.05,[150,190,110],np.where(p[...,None]<.1,[185,190,120],np.where(p[...,None]<.16,[205,170,110],[190,130,100])))*o;eau=((X.E>X.H+.02)|(X.H<.5))[g];c[eau]=[90,140,190];im=Image.fromarray(np.clip(c,0,255).astype('u1'));d=ImageDraw.Draw(im);T=lambda x,y:((x-x0)*k,(y1-y)*k)
    for q in cours: d.polygon([T(*p) for p in q['pts']],fill={'asphalte':(95,95,100),'gravier':(175,165,145),'terre':(150,120,85)}[q['sol']])
    for w in X.W: d.line([T(a,-b) for a,b in w['P']],fill=(60,50,50) if w['rail'] else (90,90,95),width=max(1,int(w['l']*k)),joint='curve')
    for a in acces: d.line([T(*p) for p in a['pts']],fill=(110,110,118),width=max(1,int(a['l']*k)),joint='curve')
    def boite(n,x,y,t,e,f):
        if n not in X.DI: return
        a,b=X.DI[n][:2];s,r=math.sin(math.radians(t)),math.cos(math.radians(t));d.polygon([T(x+(m*r-q*s)*e,y+(m*s+q*r)*e) for m,q in((a[0],a[1]),(b[0],a[1]),(b[0],b[1]),(a[0],b[1]))],fill=f)
    for n,l in X.C['inst'].items():
        ar=n.startswith(('arbre','sapin'))
        for q in l:
            if q[2]>-100 and x0<q[0]<x1 and y0<q[1]<y1:
                if ar: r=2.2*k;a,b=T(q[0],q[1]);d.ellipse((a-r,b-r,a+r,b+r),fill=(50,110,50))
                else: boite(n,q[0],q[1],q[3] if isinstance(q[3],(int,float)) else 0,q[4] if len(q)>4 and q[4] else 1,(200,60,40) if n.startswith(noms or ('\0',)) else (110,70,130))
    for q in X.C['bat']: boite(q['n'],q['x'],q['y'],q.get('tour',0),1,(70,40,90))
    return im,d,T
if __name__=='__main__':
    X=Map(ICI+'essai/autres/pret',ICI+'essai/autres/data');k=1.15;x0,y0,x1,y1=JX-JR,JY-JR,JX+JR,JY+JR;im,d,T=dessine(X,x0,y0,x1,y1,k)
    for a in range(-600,1000,100): d.line([T(a,y0),T(a,y1)],fill=(255,255,255) if a%200==0 else (225,225,225),width=1);d.line([T(x0,a),T(x1,a)],fill=(225,225,225),width=1);d.text((T(a,0)[0]+2,2),str(a),fill=(0,0,0),font=F(15));d.text((2,T(0,a)[1]+1),str(a),fill=(0,0,0),font=F(15))
    d.ellipse([*T(x0,y1),*T(x1,y0)],outline=(255,0,0),width=2)
    L={}
    for w in X.W:
        if w['l']>=5.5 and not w['rail'] and not w['nom'].startswith(('entree','rue','acces')): p=w['P'][len(w['P'])//2];d.text(T(p[0],-p[1]),w['nom'],fill=(0,0,160),font=F(13))
    for b in X.C['bat']: L.setdefault(b.get('lieu'),[]).append((b['x'],b['y']))
    for n,p in L.items(): a,b=np.mean(p,0);d.text(T(a-30,b),str(n)[:14],fill=(160,0,0),font=F(13))
    for s in json.load(open(ICI+'sites.json')): a,b=T(s['x'],s['y']);d.ellipse((a-6,b-6,a+6,b+6),fill=(255,230,0),outline=(0,0,0))
    im.save(ICI+'essai/map.png');print(im.size)
