"""marques2.py : dernieres ecritures des engins. Pelle : petits morceaux noirs au-dessus des chenilles -> jaune ; grue mobile : lettres rouges de la fleche -> jaune ; rouleau et pelle a roues : ecritures peintes dans l'image, effacees. Se relance sans rien doubler (copies dans mat/av2_*)."""
import os,shutil,numpy as np
from PIL import Image,ImageFilter
from scipy.spatial import cKDTree
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/beton29/'
def couleur(n,A,im): uv=A[...,6:8].mean(1)%1;return im[(uv[:,1]*(im.shape[0]-1)).astype(int),(uv[:,0]*(im.shape[1]-1)).astype(int)]
for n in('pelle','grue_mobile'):
    f=D+'engins/%s.npz'%n;s=D+'mat/av2_%s.npz'%n
    if not os.path.exists(s): shutil.copyfile(f,s)
    z=dict(np.load(s));im=np.asarray(Image.open(D+'pret/bf_%s_col.webp'%n).convert('RGB')).astype(float)
    for k in('n0','n1','n2'):
        A=z[k].copy();sh=A.shape;A=A.reshape(-1,3,sh[-1]);c=couleur(n,A,im);P=A[...,:3].astype(float);e=np.linalg.norm(np.ptp(P,axis=1),axis=1);m=P.mean(1);N=np.abs(A[...,3:6].mean(1).astype(float));jaune=(c[:,0]>170)&(c[:,1]>120)&(c[:,2]<110)
        if n=='pelle': L=(c.max(1)<75)&(m[:,2]>.95)&(e<.7)
        else: L=(c[:,0]-c[:,1]>70)&(m[:,2]>1.6)&(e<1.2)
        L&=N[:,1]>.0
        if L.any():
            T=cKDTree(m[jaune]);_,i=T.query(m[L]);A[L,:,6:8]=A[jaune][i][...,6:8].mean(1)[:,None]
        z[k]=A.reshape(sh);print(n,k,'triangles repeints',int(L.sum()),'z',m[L][:,2].min().round(1) if L.any() else '',m[L][:,2].max().round(1) if L.any() else '')
    np.savez_compressed(f,**z)
def efface(n,R,echelle=1.):
    o=D+'mat/av2_%s.webp'%n;p=D+'pret/bf_%s_col.webp'%n
    if not os.path.exists(o): shutil.copyfile(p,o)
    im=Image.open(o).convert('RGB');a=np.asarray(im).astype(float).copy()
    for x0,y0,x1,y1 in R:      # chaque ligne : fondu entre le bord gauche et le bord droit, avec le grain d'a cote
        h=y1-y0;w=x1-x0;g=np.median(a[y0:y1,max(0,x0-6):x0],1);d=np.median(a[y0:y1,x1:x1+6],1);t=np.linspace(0,1,w)[None,:,None];a[y0:y1,x0:x1]=g[:,None]*(1-t)+d[:,None]*t+np.random.default_rng(1).normal(0,3,(h,w,1))
    Image.fromarray(np.clip(a,0,255).astype('u1')).save(p,quality=84,method=5);return im
import sys
R={'rouleau':[(100,160,242,198),(868,42,902,78),(462,540,504,572)],'pelle_roues':[(160,0,204,42),(420,694,508,758)]}
o=Image.new('RGB',(1500,620))
x=0
for n,r in R.items():
    av=efface(n,r);ap=Image.open(D+'pret/bf_%s_col.webp'%n).convert('RGB')
    for q in r:
        b=(max(0,q[0]-60),max(0,q[1]-60),q[2]+60,q[3]+60)
        for k,i in enumerate((av,ap)): o.paste(i.crop(b).resize((290,300)),(x,k*310))
        x+=300
o.save(D+'marq.jpg',quality=88)
