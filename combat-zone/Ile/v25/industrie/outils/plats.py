"""flat and sloping faces of the collisions of an old piece: python3 plats.py kind [min area] [max lines]"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v25/industrie/outils')
import plan_avant as p,numpy as np
def plats(k,mi=.6,maxi=60,nz=.3):
    T=p.tri(k);N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);l=np.linalg.norm(N,axis=1);n=N/np.maximum(l[:,None],1e-9);G={}
    for t,q,a in zip(T,n,l):
        if a<mi or abs(q[2])<nz: continue
        G.setdefault((round(float(q[0]*np.sign(q[2])),1),round(float(q[1]*np.sign(q[2])),1),round(float((q@t[0])*np.sign(q[2])),1)),[]).append(t)
    o=[]
    for key,L in G.items():
        L=np.concatenate(L);lo,hi=L.min(0),L.max(0);o.append((float(lo[2]),"%.2f..%.2f [%.1f %.1f %.1f %.1f]"%(lo[2],hi[2],lo[0],lo[1],hi[0],hi[1])))
    print(k,len(T),np.round(T.reshape(-1,3).min(0),1),np.round(T.reshape(-1,3).max(0),1),len(o),'; '.join(s for z,s in sorted(o)[:maxi]))
if __name__=="__main__": plats(sys.argv[1],*[float(v) if i==0 else int(v) for i,v in enumerate(sys.argv[2:])])
