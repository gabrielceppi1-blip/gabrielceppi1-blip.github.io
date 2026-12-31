"""choix.py : quels modeles deplies et flous sont faits d'aplats de couleur ? ecart moyen (0 a 255) entre l'image et l'aplat, detail dans le triangle, surface floue vue"""
import sys;sys.argv=['x','/tmp/claude-0/s/676820219990/scratchpad/equipes/final/etat/pret','/x']
from uv import *
from PIL import Image
import json
E='/tmp/claude-0/s/676820219990/scratchpad/equipes/';r=json.load(open(E+'remplit/chasse3/rapport.json'))['images_floues_ou_etirees'];pq=json.load(open(P+'m2_paquets.json'));vu={};O=[]
for x in r:
    n,m=x[2],x[3]
    if x[1]!='floue' or x[10] or (n,m) in vu: continue
    vu[n,m]=1;f=P+pq[n][0]+'.json';j=json.load(open(f));B=np.memmap(f[:-5]+'.bin',np.uint8,'r');C=[];A=[];S=[]
    if j['mats'][m].get('verre'): continue
    try: Im=image(j['mats'][m]['couleur'])
    except Exception: continue
    for co in('near','in','meuble'):
        for k in j['assets'][n]['parts'].get(co,[]):
            if k['m']!=m: continue
            k0=min(k[c] for c in TA if k.get(c) is not None);b=B[k0:max(k['x']+k['i']*4,k0)].tobytes();q={c:(v-k0 if c in TA and v is not None or c=='x' else v) for c,v in k.items()}
            if any(q.get(c) is not None and q[c]+q['n']*8>len(b)+q['n']*8 for c in TA): continue
            I=rangs(b,q);t=place(b,q)[I];a=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)/2;w=np.random.default_rng(1).dirichlet([1,1,1],24);z=np.einsum('sk,tkd->tsd',w,lire(b,q,'u')[I])%1;h,l=Im.shape[:2];c=Im[(z[...,1]*h).astype(int)%h,(z[...,0]*l).astype(int)%l];C.append(c.mean(1));S.append(c.std(1).mean(1));A.append(a)
    if not C: continue
    c,a,s=map(np.concatenate,(C,A,S));G=familles(c,a+1e-9,8);e=np.linalg.norm(c[:,None]-G,axis=2).min(1);O.append((round((e*a).sum()/a.sum()*255/1.7,1),round((s*a).sum()/a.sum()*255,1),len(G),n,m,round(x[0]),x[6]))
for o in sorted(O,key=lambda o:o[0]+o[1]): print(*o) if o[0]+o[1]<9 or o[5]>400 else 0
print(len(O))
