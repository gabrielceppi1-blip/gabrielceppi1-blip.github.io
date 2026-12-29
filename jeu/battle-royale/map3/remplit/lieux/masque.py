"""masque.py : pour chaque lieu, ce qui bouche a hauteur d'homme (vraies collisions), chemins de bots, portes -> masques.npz (0,25 m)"""
import sys,os,json,math,numpy as np,time;t0=time.time();sys.path.insert(0,'..')
from scipy.ndimage import distance_transform_edt as edt
from lieux_places import Z,RES
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';SRC=open(S+'final/flotte.py').read().split("# les triangles presque verticaux")[0]
J=S+'final/etat/pret/m2_jeu.json';B=(json.load(open(J)) if os.path.exists(J) else {}).get('bots') or json.load(open('base/m2_placements.json'))['bots'];P=np.array([q[:3] for q in B['points']]);K=np.array([k[:2] for k in B['liens']]);PM=json.load(open('base/m2_placements.json'))['portes_m'];O={}
for k,(cx,cy,r) in Z.items():
    sys.argv=['f','essai/pret/','%s,%s'%(cx,cy),str(r+15)];g={'__name__':'x'};exec(compile(SRC,'f','exec'),g);T,H=g['T'],np.asarray(g['H'],float);n=int(2*r/RES);M=np.zeros((n,n),'u1')
    def ij(p): return ((p[...,0]-cx+r)/RES).astype(int),((p[...,1]-cy+r)/RES).astype(int)
    def marque(p,b):
        i,j=ij(p);w=(p[...,0]>cx-r)&(p[...,1]>cy-r)&(i<n)&(j<n);M[j[w],i[w]]|=b
    def sol(p): return H[np.clip(np.round(1280-p[:,1]).astype(int),0,2560),np.clip(np.round(p[:,0]+1280).astype(int),0,2560)]
    a=np.abs(T-np.roll(T,1,1)).max((1,2));m=np.clip(np.ceil(a/.2),1,400).astype(int)
    for q in np.unique(m):
        t=T[m==q];u=np.array([(x,y) for x in range(q+1) for y in range(q+1-x)],float)/q
        for c in range(0,len(t),max(1,400000//len(u))):
            v=t[c:c+max(1,400000//len(u))];p=(v[:,None,0]*(1-u[None,:,:1]-u[None,:,1:])+v[:,None,1]*u[None,:,:1]+v[:,None,2]*u[None,:,1:]).reshape(-1,3);h=p[:,2]-sol(p);marque(p[(h>.2)&(h<2.3)],1);marque(p[h>=2.3],2)
    w=np.hypot(P[:,0]-cx,P[:,1]-cy)<r*1.5;L=K[w[K[:,0]]&w[K[:,1]]]
    for x,y in L:
        d=np.hypot(*(P[y]-P[x])[:2]);u=np.linspace(0,1,int(d/.2)+2)[:,None];marque(P[x]*(1-u)+P[y]*u,4)
    D=[]
    for b in g['C']['bat']:
        for dx,dy,*_ in PM.get(b['n'],[]):
            c,s=math.cos(math.radians(b['tour'])),math.sin(math.radians(b['tour']));D.append((b['x']+dx*c-dy*s,b['y']+dx*s+dy*c))
    for x,y in D:
        if abs(x-cx)<r and abs(y-cy)<r: i,j=int((x-cx+r)/RES),int((y-cy+r)/RES);M[j,i]|=8
    O[k]=M;print(k,M.shape,len(T),'tri','bouche %.2f bots %.3f portes %d'%((M&1).mean(),((M&4)>0).mean(),((M&8)>0).sum()),round(time.time()-t0,1),'s',flush=True)
np.savez_compressed('masques.npz',**O)
