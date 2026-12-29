"""portes_libres.py DOSSIER_PRET... : chaque porte de chaque batiment (entrepot_*) laisse-t-elle passer un corps ? Lit les murs invisibles (col) ; dit les portes bouchees."""
import sys,json,glob,os,math,numpy as np
from scipy.spatial import cKDTree
def nuage(t,pas=.13):
    O=[]
    L=np.max([np.linalg.norm(t[:,1]-t[:,0],axis=1),np.linalg.norm(t[:,2]-t[:,0],axis=1),np.linalg.norm(t[:,2]-t[:,1],axis=1)],0);M=np.minimum((L/pas).astype(int)+2,400)
    for m in np.unique(M):
        q=t[M==m];i,j=np.meshgrid(np.arange(m+1),np.arange(m+1));w=(i+j)<=m;i,j=i[w]/m,j[w]/m;O.append((q[:,None,0]+i[None,:,None]*(q[:,None,1]-q[:,None,0])+j[None,:,None]*(q[:,None,2]-q[:,None,0])).reshape(-1,3))
    return np.concatenate(O)
tot=mal=0
for P in sys.argv[1:]:
    for f in sorted(glob.glob(P.rstrip('/')+'/entrepot_*.json')):
        J=json.load(open(f));b=f[:-5]+'.bin'
        for n,A in J['assets'].items():
            B=A.get('battants') or [];c=A.get('col')
            if not B or not c or not os.path.exists(b): continue
            T=np.frombuffer(open(b,'rb').read(),'<f4',c['n']*9,c['p']).reshape(-1,3,3).astype(float)
            ds=[]
            for q in B: ds.append(q)
            if os.environ.get('FORME'): print(n,B[:2]);continue
            K=None
            for q in ds:
                x,y,z,a,w=(q[k] for k in range(5)) if isinstance(q,list) else (q['x'],q['y'],q['z'],math.radians(q.get('a',0)),q.get('w',1))
                near=np.abs(T-np.array([x,y,z+1])).min(1).max(1)<6;t=T[near] if near.any() else T[:1]
                N=cKDTree(nuage(t));tot+=1;pire=0
                nx,ny=-math.sin(a),math.cos(a);s_=q.get('s',1) if isinstance(q,dict) else 1;cx,cy=x+s_*math.cos(a)*w/2,y+s_*math.sin(a)*w/2
                ligne=[N.query([cx+nx*d,cy+ny*d,z+h])[0] for d in np.arange(-.7,.71,.1) for h in(.6,.9,1.2,1.5)]
                if min(ligne)<.2: mal+=1;print('BOUCHEE',os.path.basename(f)[:-5],[round(v,2) for v in(x,y,z,a,w)],'libre',round(min(ligne),2))
print('PORTES',tot,'bouchees',mal)
