import lit_gltf as G,numpy as np,sys
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components as cc
def iles(T,d=3):
    q=np.round(T[...,:3].reshape(-1,3),d);_,i=np.unique(q,axis=0,return_inverse=True);i=i.reshape(-1,3);n=i.max()+1;k=cc(coo_matrix((np.ones(len(i)*2),(np.r_[i[:,0],i[:,1]],np.r_[i[:,1],i[:,2]])),shape=(n,n)))[1];return k[i[:,0]]
if __name__=='__main__':
    j,O=G.lit('essai/sk/vieux')
    for m in ('Doors','train','door','Seat','Seat.001','PassengerFloor','material_0','Bogey'):
        T=np.concatenate([t for _,q,t in O if q==m]);k=iles(T);u=T[...,6:8].reshape(-1,2);print('##',m,len(T),'uv',u.min(0).round(2),u.max(0).round(2),'iles',k.max()+1)
        L=[]
        for i in range(k.max()+1):
            t=T[k==i];q=t[...,:3].reshape(-1,3);L.append((len(t),*q.min(0).round(2),*q.max(0).round(2)))
        L.sort(key=lambda t:-t[0]);[print(*l) for l in L[:16 if m in('Doors','train') else 5]]
