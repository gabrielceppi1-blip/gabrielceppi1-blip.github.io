"""cab.py : cables des pylones (m2_voies) : chaque brin d'un seul tenant contre les solides ; un brin qui traverse -> cables_oter.json [x0,y0,z0,x1,y1,z1] (boite du brin : ses voisins de la meme portee partent avec)."""
from monde import *;import gzip,collections;from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
b={n:L for n,L in INST.items() if not re.match(r'arbre|sapin|buisson|rocher|souche|rp_poteau|vt_fils|mo_fils|entrepot_pr_quai',n)};T,K,OB=fait(b);c,L=range_(T)
V=json.load(open(PR+'m2_voies.json'));B=np.frombuffer(gzip.open(PR+'m2_voies.bin.gz').read(),np.uint8)
def lis_tri(nom):
    Q=[]
    for v in V:
        if v['n'].split()[0]!=nom or not v['nv']: continue
        q=np.frombuffer(B[v['p']:v['p']+v['nv']*6].tobytes(),'<u2').reshape(-1,3)/65535.*np.array(v['sz'])+np.array(v['mn']);P=np.stack([q[:,0],-q[:,2],q[:,1]],-1);i=np.frombuffer(B[v['x']:v['x']+v['ni']*2].tobytes(),'<u2').reshape(-1,3);Q.append(P[i])
    Q=np.concatenate(Q);return Q[np.linalg.norm(np.cross(Q[:,1]-Q[:,0],Q[:,2]-Q[:,0]),axis=1)>1e-7]
def lie(Q,pas):
    _,u=np.unique(np.round(Q.reshape(-1,3)/pas).astype(int),axis=0,return_inverse=True);u=u.reshape(-1,3);g=coo_matrix((np.ones(2*len(u)),(np.r_[u[:,0],u[:,1]],np.r_[u[:,1],u[:,2]])),shape=(u.max()+1,)*2);k,l=connected_components(g,False);return k,l[u[:,0]]
Q=lis_tri('cable');k,l=lie(Q,.04)
Z=lis_tri('pylone').mean(1);Z=Z[np.argsort(Z[:,0])];ix=np.round(Z[:,:2]/7).astype(int);_,c_=np.unique(ix,axis=0,return_inverse=True);C2=np.array([Z[c_==q].mean(0)[:2] for q in range(c_.max()+1) if np.ptp(Z[c_==q][:,2])>6]);PY=[]
for p in C2:
    if all(math.dist(p,q)>14 for q in PY): PY.append(p)
PY=np.array(PY);print('pylones',len(PY))
print('triangles',len(Q),'brins',k);s=np.repeat(np.arange(len(Q)),12);f=np.tile(np.linspace(0,1,12),len(Q));e=np.linalg.norm(Q-np.roll(Q,-1,1),axis=2).argmax(1);r=np.arange(len(Q));P=Q[r,e][s]+(Q[r,(e+1)%3]-Q[r,e])[s]*f[:,None]
d,w=gene(P,T,K,c,L,-.12,.12);m=d<.12;O={}
from scipy.spatial import cKDTree
for x in np.unique(l[s[m]]):
    t=Q[l==x].mean(1);z=m&(l[s]==x);kd=cKDTree(P[l[s]==x][::4,:2]);dp=kd.query(PY)[0];L_=PY[dp<7]
    if len(L_)<2: print('brin sans pylone',t.mean(0).round(),len(L_));continue
    ax=np.linalg.svd(L_-L_.mean(0))[2][0];L_=L_[np.argsort(L_@ax)]
    for p,o in zip(P[z],w[z]):
        j=int(np.clip(np.searchsorted(L_@ax,p[:2]@ax),1,len(L_)-1));O.setdefault((*L_[j-1].round(1).tolist(),*L_[j].round(1).tolist()),set()).add(OB[o][0])
O={k:v for k,v in O.items()};json.dump([list(k) for k in O],open('cables_oter.json','w'))
def dans(T,k):
    a,b=np.array(k[:2]),np.array(k[2:]);u=b-a;n=np.linalg.norm(u);u=u/n;r=T[...,:2]-a;h=r@u;e=np.abs(r[...,0]*u[1]-r[...,1]*u[0]);return ((h>-.5)&(h<n+.5)&(e<7)).all(1)
for k,v in O.items(): print([round(x) for x in k],'%.0f m'%math.dist(k[:2],k[2:]),sorted(v))
print('portees fautives',len(O),'triangles otes',int(np.any([dans(Q,k) for k in O],0).sum()),'sur',len(Q))
