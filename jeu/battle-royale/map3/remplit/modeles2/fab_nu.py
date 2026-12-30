"""fab_nu.py : tous les objets prets -> pret/num_kit.json|bin (near, moyen, far), dims_nu.json. Devant vers -y, pied a z=0. Lancer : flock calcul.lock blender/env/bin/python fab_nu.py"""
import sys,os,json,math,numpy as np
Q='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=Q+'remplit/modeles2/';sys.path[:0]=[D+'donnees',Q+'rue/donnees',Q+'rue/pylib'];sys.argv=['x'];import batis_ru as BATIS
from lib_vt import SOL
from table_nu import M,VAR,ASS
MATT={}
def mat(n,src=None):
    s=src or n;k='ind_num_'+n;MATT[k]=dict(couleur='num_%s_col.webp'%n,rugosite=.6,metal=0.,verre=False)
    for a,b in(('rugosite_metal','arm'),('relief','nor')):
        if os.path.exists(D+'pret/num_%s_%s.webp'%(s,b)): MATT[k][a]='num_%s_%s.webp'%(s,b)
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
def colgrille(A,pas,amin,zmax,nmax):
    """boites par cases vues du dessus : hauteur vraie de la matiere, vide de plus de 1,8 m = on passe ; cases voisines pareilles reunies"""
    T=A[...,:3];ar=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1)/2;g=np.random.default_rng(3);k=80000;i=g.choice(len(T),k,p=ar/ar.sum());u=g.random((k,2));w=u.sum(1)>1;u[w]=1-u[w];P=T[i,0]+(T[i,1]-T[i,0])*u[:,:1]+(T[i,2]-T[i,0])*u[:,1:];pa=ar.sum()/k;P=P[(P[:,2]>.12)&(P[:,2]<zmax)]
    while 1:
        C={};ix=np.floor((P[:,:2]-P[:,:2].min(0))/pas).astype(int);o=np.lexsort((P[:,2],ix[:,1],ix[:,0]));p,ix_=P[o],ix[o];cut=np.where(np.any(np.diff(ix_,axis=0)!=0,1))[0]+1
        for q,c in zip(np.split(p,cut),np.split(ix_,cut)):
            for n,s in enumerate(np.split(q,np.where(np.diff(q[:,2])>1.8)[0]+1)):
                if len(s)*pa<amin or (n==0 and s[0,2]<1.8 and s[-1,2]<.3): continue
                lo,hi=s[0,2],np.percentile(s[:,2],97);C.setdefault(n if lo>=1.8 else 0,{})[tuple(c[0])]=(0. if lo<1.8 else lo,hi,s[:,0].min(),s[:,0].max(),s[:,1].min(),s[:,1].max())
        L=[]
        for n,D_ in C.items():
            R=dict(D_)
            while R:
                a=min(R);v=R[a];ok=lambda t:t in R and abs(R[t][0]-v[0])<.4 and abs(R[t][1]-v[1])<max(.3,.12*v[1]);w=h=1
                while ok((a[0]+w,a[1])): w+=1
                while all(ok((a[0]+x,a[1]+h)) for x in range(w)): h+=1
                q=np.array([R.pop((a[0]+x,a[1]+y)) for x in range(w) for y in range(h)]);L.append([float(z) for z in(q[:,2].min(),q[:,3].max(),q[:,4].min(),q[:,5].max(),q[:,0].min(),q[:,1].mean())])
        if len(L)<=nmax: return L
        pas*=1.2
F={}
NB={};BO={}
def objet(nom,parts,col=None):
    """parts : [(modele, dx, dy, dz, tour, teinte)]"""
    def f(B):
        O=[met(B,mod(m,B),mat(t or m,m),x,y,z,a) for m,x,y,z,a,t in parts]
        if B.pres:
            c=colauto(np.concatenate(O)) if col is None else colgrille(np.concatenate(O),**col) if isinstance(col,dict) else col;NB[nom]=len(c);BO['nu_'+nom]=[[round(float(z),2) for z in q] for q in c]
            for q in c: B.bloc(SOL,*q)
    F['nu_'+nom]=f
pret=lambda m:os.path.exists(D+'mod/%s.npz'%m) and os.path.exists(D+'pret/num_%s_col.webp'%m)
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
[q.pop('vieux',None) for q in P.assets.values()];P.ecrit(D+'pret/num_kit',{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATT})
j=json.load(open(D+'pret/num_kit.json'));u={p['m'] for x in j['assets'].values() for L in x['parts'].values() for p in L};j['mats'].update({m:MATT[m] for m in u if m in MATT});j['mats']={m:v for m,v in j['mats'].items() if m in u};assert u<=set(j['mats']),u-set(j['mats'])
json.dump(j,open(D+'pret/num_kit.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump({n:[a['taille'][:3],a['taille'][3:],bool(a.get('col') and a['col'].get('n'))] for n,a in j['assets'].items()},open(D+'dims_nu.json','w'),ensure_ascii=False,separators=(',',':'))
im={v for m in j['mats'].values() for v in m.values() if isinstance(v,str) and v.endswith('.webp')};manque=[f for f in im if not os.path.exists(D+'pret/'+f)];assert not manque,manque
for f in os.listdir(D+'pret'):
    if f.endswith('.webp') and f not in im: os.remove(D+'pret/'+f)
json.dump(BO,open(D+'essai/boites.json','w'));print('boites',{n:k for n,k in NB.items() if k>6});print(len(j['assets']),'objets',round(os.path.getsize(D+'pret/num_kit.bin')/1e6,2),'Mo ; images',round(sum(os.path.getsize(D+'pret/'+f) for f in im)/1e6,2),'Mo ; absents',absents)
