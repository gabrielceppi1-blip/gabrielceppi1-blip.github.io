"""base_train.py : ce que le trace doit eviter, sur une grille de 2 m (i=x, j=y, depart -1280). -> base_train.npz (lecture seule de la map posee final/etat)"""
import sys,json,math,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';sys.path.insert(0,S+'remplit')
import outil
from PIL import Image,ImageDraw
from scipy.ndimage import distance_transform_edt as edt
X=outil.Map(S+'final/etat/pret',S+'final/etat/data');PL=X.PL;C=X.C;K=1281;c=lambda x,y:((x+1280)/2,(y+1280)/2)
def poly(L,fill=1):
    I=Image.new('L',(K,K));d=ImageDraw.Draw(I)
    for p in L: d.polygon([c(*q[:2]) for q in p],fill=fill)
    return np.array(I).T>0
def coins(n,x,y,t,e=1,g=0):
    (a,b,_),(u,v,_2)=X.DI[n][:2];t=math.radians(t);cs,sn=math.cos(t)*e,math.sin(t)*e;return[(x+p*cs-q*sn,y+p*sn+q*cs) for p,q in((a-g,b-g),(u+g,b-g),(u+g,v+g),(a-g,v+g))]
VEG=('arbre','sapin','buisson','herbe','rocher','fleur','rail','feu_passage');gros=[];petit=[]
for n,l in C['inst'].items():
    if n not in X.DI or n.startswith(VEG) or n.startswith('mt_'): continue
    r=X.rayon(n);h=X.DI[n][1][2]-X.DI[n][0][2]
    for q in l:
        if q[2]<-100 or q[2]<X.sol(q[0],q[1])-3: continue
        (gros if r>4.5 and h>1.2 else petit).append((n,q[0],q[1],q[3] if len(q)>3 else 0,q[4] if len(q)>4 and q[4] else 1))
print('bat',C['bat'][0]);bat=[(b['n'],b['x'],b['y'],b['tour']) for b in C['bat'] if b['n'] in X.DI];print('sans dims',len(C['bat'])-len(bat))
B=poly([coins(*b) for b in bat]);G=poly([coins(*g) for g in gros]);
V=poly([q['contour'] for q in PL['quartiers']]);VP=poly([q['contour'] for q in PL['petits']]);L=poly([l['contour'] for l in C['lacs']])
gx=np.arange(K)*2-1280.;GX,GY=np.meshgrid(gx,gx,indexing='ij');H=X.H[1280-GY.astype(int),GX.astype(int)+1280]
E=X.E[1280-GY.astype(int),GX.astype(int)+1280];eau=(E>H+.02)|(H<.5)
ro=[w for w in X.W if w.get('genre',w.get('g'))!='rail' and not w.get('rail')];print('voies',len(X.W),'routes',len(ro),{k:(str(v)[:40]) for k,v in X.W[0].items()})
R=np.concatenate([np.c_[np.array(w['P'])*[1,-1],np.full(len(w['P']),w['l']/2)] for w in ro])
from scipy.spatial import cKDTree
dR=cKDTree(R[:,:2]).query(np.stack([GX.ravel(),GY.ravel()],1))[0].reshape(K,K)
d=lambda M:(edt(~M)*2-edt(M)*2).astype('f4')
v=np.array(PL['rail']['voie']);print('rail z - sol',np.percentile([z-X.sol(x,y) for x,y,z in v[::10]],[0,10,50,90,100]).round(2))
np.savez_compressed('base_train.npz',H=H.astype('f4'),dB=d(B),dG=d(G),dV=d(V),dVP=d(VP),dL=d(L),eau=eau,dR=dR.astype('f4'),V=v)
json.dump(dict(gros=gros,petit=petit,bat=bat),open('objets.json','w'))
from collections import Counter
for g in PL['rail']['gares']: print(g['nom'],Counter(o[0] for o in gros+petit+[b[:4]+(1,) for b in bat] if math.hypot(o[1]-g['x'],o[2]-g['y'])<32).most_common(16))
