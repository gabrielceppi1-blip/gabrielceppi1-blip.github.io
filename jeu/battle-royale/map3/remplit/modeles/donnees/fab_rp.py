"""fab_rp.py : tous les objets prets -> pret/rpm_kit.json|bin (near, moyen, far), dims_rp.json. Devant vers -y, pied a z=0. Lancer : flock calcul.lock blender/env/bin/python fab_rp.py"""
import sys,os,json,math,numpy as np
Q='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=Q+'remplit/modeles/';sys.path[:0]=[D+'donnees',Q+'rue/donnees',Q+'rue/pylib'];sys.argv=['x'];import batis_ru as BATIS
from lib_vt import SOL
from table_rp import M,VAR,ASS
MATT={}
def mat(n,src=None):
    s=src or n;k='ind_rpm_'+n;MATT[k]=dict(couleur='rpm_%s_col.webp'%n,rugosite=.6,metal=0.,verre=False)
    for a,b in(('rugosite_metal','arm'),('relief','nor')):
        if os.path.exists(D+'pret/rpm_%s_%s.webp'%(s,b)): MATT[k][a]='rpm_%s_%s.webp'%(s,b)
    return k
Z={}
def mod(m,B): z=Z.setdefault(m,dict(np.load(D+'mod/%s.npz'%m)));return z['n0' if B.pres else 'n1' if B.moyen else 'n2'].astype(float).copy()
def met(B,A,k,dx=0,dy=0,dz=0,tour=0):
    if tour: g=math.radians(tour);R=np.array([[math.cos(g),math.sin(g),0],[-math.sin(g),math.cos(g),0],[0,0,1]]);A[...,:3]=A[...,:3]@R;A[...,3:6]=A[...,3:6]@R
    A[...,:3]+=np.array([dx,dy,dz]);B.tri(k,A[...,:3].reshape(-1,3),A[...,3:6].reshape(-1,3),A[...,6:8].reshape(-1,2),0,np.arange(len(A)*3).reshape(-1,3));return A
def colauto(A,pas=.9,kmax=6):
    """boites de collision : tranches le long du grand axe, hauteur et largeur vraies de chaque tranche"""
    T=A[...,:3];a,b=T.reshape(-1,3).min(0),T.reshape(-1,3).max(0);d=b-a;e=0 if d[0]>=d[1] else 1;o=1-e;k=int(min(kmax,max(1,round(d[e]/pas))));L=[];mn,mx=T.min(1),T.max(1)
    for i in range(k):
        u,v=a[e]+d[e]*i/k,a[e]+d[e]*(i+1)/k;w=(mx[:,e]>u+.02)&(mn[:,e]<v-.02)
        if not w.any(): continue
        # largeur a mi-hauteur utile : les pieces fines qui depassent (antennes, cables) sont coupees au 97e centile, pondere par l'aire
        t=T[w];ar=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)+1e-9;c=t.mean(1)
        def q(x,p): s=np.argsort(x);f=np.cumsum(ar[s])/ar.sum();return x[s][min(len(s)-1,np.searchsorted(f,p))]
        lo,hi,z=q(t[...,o].min(1),.02),q(t[...,o].max(1),.98),q(t[...,2].max(1),.97)
        if z<.12: continue
        B=[0]*6;B[2*e],B[2*e+1],B[2*o],B[2*o+1],B[4],B[5]=u,v,lo,hi,0.,z
        if L and abs(L[-1][5]-z)<.12 and abs(L[-1][2*o]-lo)<.1 and abs(L[-1][2*o+1]-hi)<.1: L[-1][2*e+1]=v
        else: L.append(B)
    return [[float(x) for x in b] for b in L]
F={}
def objet(nom,parts,col=None):
    """parts : [(modele, dx, dy, dz, tour, teinte)]"""
    def f(B):
        O=[met(B,mod(m,B),mat(t or m,m),x,y,z,a) for m,x,y,z,a,t in parts]
        if B.pres:
            c=col if col is not None else colauto(np.concatenate(O))
            for q in c: B.bloc(SOL,*q)
    F['rp_'+nom]=f
pret=lambda m:os.path.exists(D+'mod/%s.npz'%m) and os.path.exists(D+'pret/rpm_%s_col.webp'%m)
absents=[]
for n,c in M.items():
    if c.get('seul',1): (objet(n,[(n,0,0,0,0,None)],c.get('col')) if pret(n) else absents.append(n))
for v,(s,_,_) in VAR.items():
    if pret(s): objet(v,[(s,0,0,0,0,v)],M[s].get('col'))
for n,(p,col) in ASS.items():
    if all(pret(q[0]) for q in p): objet(n,[tuple(q)+(None,)*(6-len(q)) for q in p],col)
    else: absents.append(n)
P=BATIS.Paquet();import kit31,batir as b,kit_bf
for n,f in F.items(): BATIS.fab(P,n,f,int(os.environ.get('RAYONS','8')))
[q.pop('vieux',None) for q in P.assets.values()];P.ecrit(D+'pret/rpm_kit',{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATT})
j=json.load(open(D+'pret/rpm_kit.json'));u={p['m'] for x in j['assets'].values() for L in x['parts'].values() for p in L};j['mats'].update({m:MATT[m] for m in u if m in MATT});j['mats']={m:v for m,v in j['mats'].items() if m in u};assert u<=set(j['mats']),u-set(j['mats'])
json.dump(j,open(D+'pret/rpm_kit.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump({n:[a['taille'][:3],a['taille'][3:],bool(a.get('col') and a['col'].get('n'))] for n,a in j['assets'].items()},open(D+'dims_rp.json','w'),ensure_ascii=False,separators=(',',':'))
im={v for m in j['mats'].values() for v in m.values() if isinstance(v,str) and v.endswith('.webp')};manque=[f for f in im if not os.path.exists(D+'pret/'+f)];assert not manque,manque
for f in os.listdir(D+'pret'):
    if f.endswith('.webp') and f not in im: os.remove(D+'pret/'+f)
print(len(j['assets']),'objets',round(os.path.getsize(D+'pret/rpm_kit.bin')/1e6,2),'Mo ; images',round(sum(os.path.getsize(D+'pret/'+f) for f in im)/1e6,2),'Mo ; absents',absents)
