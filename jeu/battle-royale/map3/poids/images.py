"""Allège les images, contenu par contenu (clé = empreinte de l'ancien fichier). Ne touche jamais aux couleurs :
 - toute image avec transparence : sa couche A est rangée mieux, au pixel près (le morceau VP8 des couleurs est recopié octet pour octet) ;
 - *_arm : la couche A (hauteur) arrondie à 5 près au plus (écart 2 au maximum) si ça gagne vraiment ;
 - *_n, *_nor, *_arm sans transparence : réencodées seulement si l'écart moyen de chaque couche reste sous 1,4 et 99 % des points sous 6.
Écrit neufs/<ancienne empreinte> et table.json."""
import io,struct,sys,os,numpy as np
from multiprocessing import Pool
from base import *
from PIL import Image
def bouts(b):
    i=12;L=[]
    while i+8<=len(b): t=b[i:i+4];l=struct.unpack('<I',b[i+4:i+8])[0];L.append((t,b[i+8:i+8+l]));i+=8+l+(l&1)
    return L
def colle(L):
    x=b''.join(t+struct.pack('<I',len(d))+d+(b'\0' if len(d)&1 else b'') for t,d in L);return b'RIFF'+struct.pack('<I',len(x)+4)+b'WEBP'+x
def filtre(a,f):
    a=a.astype(np.int16);p=np.zeros_like(a)
    if f==1: p[:,1:]=a[:,:-1];p[1:,0]=a[:-1,0]
    if f==2: p[1:]=a[:-1];p[0,1:]=a[0,:-1]
    if f==3: p[1:,1:]=np.clip(a[1:,:-1]+a[:-1,1:]-a[:-1,:-1],0,255);p[0,1:]=a[0,:-1];p[1:,0]=a[:-1,0]
    return ((a-p)&255).astype(np.uint8)
def alph(a):
    m=None
    for f in range(4):
        g=np.zeros(a.shape+(3,),np.uint8);g[...,1]=filtre(a,f);o=io.BytesIO();Image.fromarray(g).save(o,'WEBP',lossless=True,quality=75,method=4);v=next(d for t,d in bouts(o.getvalue()) if t==b'VP8L');c=bytes([1|f<<2])+v[5:]
        if m is None or len(c)<len(m): m=c
    return m
rgba=lambda b: np.array(Image.open(io.BytesIO(b)).convert('RGBA'))
def un(x):
    n,h=x
    try:
        b=brut(h);L=bouts(b);d=dict(L)
        if b'VP8L' in d or b'VP8 ' not in d: return
        arm=n.endswith('_arm.webp');best=None
        if b'ALPH' in d:
            A=rgba(b);a=A[...,3];met=lambda c: colle([(t,c if t==b'ALPH' else v) for t,v in L])
            r=met(alph(a))
            if len(r)<len(b)*.985 and (rgba(r)==A).all(): best=(r,'A pareille',0,0)
            if arm:
                lo,hi=int(a.min()),int(a.max());q=np.clip((a.astype(int)+2)//5*5,lo,hi).astype(np.uint8);r2=met(alph(q));ref=len(best[0]) if best else len(b);R2=rgba(r2);e=np.abs(R2[...,3].astype(int)-a)
                if len(r2)<ref*.9 and (R2[...,:3]==A[...,:3]).all() and e.mean()<1.5 and e.max()<=2 and (a<250).any()==(R2[...,3]<250).any(): best=(r2,'A à 2 près',round(float(e.mean()),2),int(e.max()))
        elif n.endswith(('_n.webp','_nor.webp','_arm.webp')):
            im=Image.open(io.BytesIO(b)).convert('RGB');A=np.array(im).astype(int)
            for q in(93,89,85,80,74):
                o=io.BytesIO();im.save(o,'WEBP',quality=q,method=6);r=o.getvalue();e=np.abs(np.array(Image.open(io.BytesIO(r)).convert('RGB')).astype(int)-A);m=max(e[...,k].mean() for k in range(3));p=np.percentile(e,99)
                if m>1.4 or p>6: break
                if len(r)<len(b)*.92 and (not best or len(r)<len(best[0])): best=(r,'relief q%d'%q,round(float(m),2),int(p))
        if best: open(D+'neufs/'+h,'wb').write(best[0]);return h,[n,best[1],len(b),len(best[0]),best[2],best[3]]
    except Exception as e: return h,[n,'ERREUR '+repr(e)[:90],0,0,0,0]
if __name__=='__main__':
    T=json.load(open(D+'table.json')) if os.path.exists(D+'table.json') else {}
    vu=set(json.load(open(D+'vus.json'))) if os.path.exists(D+'vus.json') else set()
    L=[(e[0],h) for e in J['f'] if e[0].endswith('.webp') for h in([e[3]]+([e[8]] if len(e)>8 else [])) if h not in vu];L.sort(key=lambda x:OU.get(x[1],('',0))[:2])
    with Pool(4) as p:
        for k,(x,r) in enumerate(zip(L,p.imap(un,L,8))):
            vu.add(x[1])
            if r and not r[1][1].startswith('ERR'): T[r[0]]=r[1]
            elif r: print(r)
            if k%200==199: json.dump(T,open(D+'table.json','w'));json.dump(sorted(vu),open(D+'vus.json','w'));print(k+1,'/',len(L),round(sum(v[2]-v[3] for v in T.values())/1e6,1),'Mo',flush=True)
    json.dump(T,open(D+'table.json','w'));json.dump(sorted(vu),open(D+'vus.json','w'));print('FINI',len(L),round(sum(v[2]-v[3] for v in T.values())/1e6,1),'Mo')
