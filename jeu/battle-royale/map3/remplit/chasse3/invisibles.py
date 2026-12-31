"""invisibles.py [i/n] [regex] : MURS INVISIBLES dans la map posee : solide debout (0,4 a 1,7 m au-dessus d'un sol) sans RIEN de visible a 35 cm, tous objets voisins compris. -> inv_i.json [[m2,batiment,rang,x,y,z,long]]"""
import sys,json,time;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/nuit/collisions')
from lire import *;import re;from scipy.spatial import cKDTree;from scipy.sparse.csgraph import connected_components;from scipy.sparse import coo_matrix
i,n=map(int,(sys.argv[1] if len(sys.argv)>1 else '0/1').split('/'));rx=re.compile(sys.argv[2] if len(sys.argv)>2 else '.')
NAT=re.compile(r'^(arbre|sapin|buisson|souche|rocher|dt_herbe)')
def dims(m): return KIT[m][1]['assets'][m].get('taille') or [-30,-30,0,30,30,60]
P=[];
for m,L in INST.items():
    if m in KIT and not NAT.match(m):
        T=dims(m);r=math.hypot(max(abs(T[0]),abs(T[3])),max(abs(T[1]),abs(T[4])))
        for k,q in enumerate(L): P.append((q[0],q[1],r*(q[4] if len(q)>4 and q[4] else 1),m,k,q))
XY=np.array([p[:3] for p in P]);V={};C_={}
def semes(m):
    if m not in V: V[m]=seme(vis(m)[0],.12)[0]
    return V[m]
def debout(m):
    if m not in C_:
        t=col(m);nn=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);l=np.linalg.norm(nn,axis=1)+1e-9
        C_[m]=(seme(t[abs(nn[:,2]/l)<.35],.15),seme(t[abs(nn[:,2]/l)>.7],.25)[0])
    return C_[m]
S=[];A=[p for p in P if rx.search(p[3]) and p[2]>2.2 and (dims(p[3])[5]-dims(p[3])[2])>1.6];A.sort(key=lambda p:p[3]);A=A[i::n];t0=time.time()
for x,y,r,m,k,q in A:
    (pt,_,ar),so=debout(m)
    if not len(pt): continue
    p=tourne(pt[:,None],q)[:,0];s=tourne(so[:,None],q)[:,0] if len(so) else np.zeros((0,3))
    # d'abord soi-meme, puis les voisins pour ce qui reste
    d=cKDTree(tourne(semes(m)[:,None],q)[:,0]).query(p,distance_upper_bound=.35)[0]>.34;p=p[d];a=ar[d]*(q[4] if len(q)>4 and q[4] else 1)**2
    if a.sum()<.4: continue
    for w in np.where(np.hypot(XY[:,0]-x,XY[:,1]-y)<XY[:,2]+r)[0]:
        g=P[w]
        if g[3]==m and g[4]==k: continue
        e=np.hypot(p[:,0]-g[0],p[:,1]-g[1])<g[2]+.4
        if e.any():
            z=cKDTree(tourne(semes(g[3])[:,None],g[5])[:,0]).query(p[e],distance_upper_bound=.35)[0]<=.34;w_=np.where(e)[0][z];b=np.ones(len(p),bool);b[w_]=0;p=p[b];a=a[b]
            if not len(p): break
    if a.sum()<.4: continue
    # a hauteur d'homme au-dessus d'un sol du batiment, ou de son pied
    z0=q[2]+(dims(m)[2] if dims(m)[2]>-1 else 0);bon=(p[:,2]>z0+.4)&(p[:,2]<z0+2)
    if len(s):
        T=cKDTree(s[:,:2]);J=T.query_ball_point(p[:,:2],.7);bon|=np.array([any(.4<h<1.7 for h in p[u,2]-s[j,2]) if j else False for u,j in enumerate(J)])
    p=p[bon];a=a[bon]
    if a.sum()<.4: continue
    pr=cKDTree(p).query_pairs(.45,output_type='ndarray');nb,lab=connected_components(coo_matrix((np.ones(len(pr)),(pr[:,0],pr[:,1])),shape=(len(p),)*2),directed=False) if len(pr) else (len(p),np.arange(len(p)))
    for c in range(nb):
        j=lab==c
        if a[j].sum()>=.5: pj=p[j];S.append([round(float(a[j].sum()),1),m,k,*[round(float(v),1) for v in pj.mean(0)],round(float(np.ptp(pj[:,0])+np.ptp(pj[:,1])),1),round(float(np.ptp(pj[:,2])),1)])
json.dump(sorted(S,reverse=True),open(f'/tmp/claude-0/s/676820219990/scratchpad/panne/inv_{i}.json','w'));print(i,len(A),'objets',len(S),'murs',round(time.time()-t0),'s')
