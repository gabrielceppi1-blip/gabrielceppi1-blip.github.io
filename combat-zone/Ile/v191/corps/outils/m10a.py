import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/corps/outils')
from gltf4 import *
g=G('/tmp/claude-0/s/676820219990/scratchpad/v191/bases/m_10/scene.gltf'); N,B,S,ib=g.peau()
np.set_printoptions(precision=3,suppress=True)
for i,n in enumerate(N): print(i,n,'lie',B[i][:3,3].round(3),'scene',S[i][:3,3].round(3),'det %.4f'%np.linalg.det(B[i][:3,:3]))
for m,d,f in g.prims():
    if 'KSVR' in m: continue
    P=d['POSITION']; print(m,len(P),len(f),P.min(0),P.max(0),{N[int(k)]:int(v) for k,v in zip(*np.unique(d['JOINTS_0'][np.arange(len(P)),d['WEIGHTS_0'].argmax(1)],return_counts=True))},'influences',(d['WEIGHTS_0']>.01).sum(1).mean())
# islands of the mesh (points at the same place joined)
import scipy.sparse as sp,scipy.sparse.csgraph as cg
for m,d,f in g.prims():
    if 'KSVR' in m: continue
    P=d['POSITION']; k=np.unique(np.round(P,5),axis=0,return_inverse=True)[1].reshape(-1); n=k.max()+1; e=k[f]; A=sp.coo_matrix((np.ones(len(e)*2),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,2]])),(n,n)); c,l=cg.connected_components(A,False); L=l[k]; lf=L[f[:,0]]; cnt=np.bincount(lf,minlength=c); print(m,c,'iles'); 
    for i in np.argsort(-cnt)[:60]:
        q=L==i; u=d['TEXCOORD_0'][q]; w=np.zeros(65); np.add.at(w,d['JOINTS_0'][q].astype(int).reshape(-1),d['WEIGHTS_0'][q].reshape(-1)); print('   ile %3d %6d tri'%(i,cnt[i]),'x %.2f..%.2f y %.2f..%.2f z %.2f..%.2f'%tuple(np.c_[P[q].min(0),P[q].max(0)].reshape(-1)),'uv %.2f-%.2f %.2f-%.2f'%(u[:,0].min(),u[:,0].max(),u[:,1].min(),u[:,1].max()),[N[j].replace('mixamorig:','')[:14] for j in np.argsort(-w)[:3]])
