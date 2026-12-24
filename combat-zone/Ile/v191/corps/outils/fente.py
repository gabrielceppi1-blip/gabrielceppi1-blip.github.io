import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/corps/outils')
from corps4 import *
d,R=lit('raid'); a,f,r=R[0]; P=a['p']/32767*2.5; part=a['n'][:,3]; W=np.zeros((len(P),NO)); [np.add.at(W,(np.arange(len(P)),a['b'][:,k]),a['w'][:,k]/255.) for k in range(4)]
F=f[part[f[:,0]]==0]; k=np.unique(np.round(P,5),axis=0,return_inverse=True)[1].reshape(-1); e=np.sort(np.vstack([k[F][:,[0,1]],k[F][:,[1,2]],k[F][:,[2,0]]]),1); u,c=np.unique(e,axis=0,return_counts=True); bord=u[c==1]; pos=np.zeros((k.max()+1,3)); pos[k]=P
m=pos[bord].mean(1); E=RP[I['L Forearm']]; q=np.linalg.norm(m-E,axis=1)<.13; print('bords au coude gauche',q.sum(),'bords en tout',len(bord)); print(m[q][:12].round(3))
# points at the same place that do not carry the same weights
o=np.argsort(k); pire=0
for g in np.split(o,np.flatnonzero(np.diff(k[o]))+1):
    if len(g)>1 and part[g[0]]==0: x=np.ptp(W[g],axis=0).max(); pire=max(pire,x)
print('ecart de poids au meme endroit %.3f'%pire)
# the elbow bent as when aiming: triangles that turn over or become needles
m_=np.zeros((NO,3,4)); m_[:,:3,:3]=np.eye(3)
A=np.frombuffer(open(CO+'f/anim.bin','rb').read(),'<f2').reshape(-1,23,3,4).astype(float); m_[:23]=A[3]; tors_mat(m_); Q,_=pose(m_,W,P,a['n'][:,:3]/127.)
def aire(X,F): return np.linalg.norm(np.cross(X[F[:,1]]-X[F[:,0]],X[F[:,2]]-X[F[:,0]]),axis=1)/2
c0,c1=aire(P,F),aire(Q,F); cen=P[F].mean(1); near=np.linalg.norm(cen-E,axis=1)<.10; print('triangles du coude',near.sum(),'aire avant/apres min %.2f max %.2f'%((c1/np.maximum(c0,1e-9))[near].min(),(c1/np.maximum(c0,1e-9))[near].max()))
L=lambda X:np.stack([np.linalg.norm(X[F[:,i]]-X[F[:,(i+1)%3]],axis=1) for i in range(3)],1); al=(L(Q).max(1)/np.maximum(1e-9,2*c1/np.maximum(1e-9,L(Q).max(1)))); w=np.argsort(-al*near)[:6]; print('les plus effiles',[(round(float(al[i]),1),cen[i].round(3).tolist(),(L(P)[i]*1000).round(1).tolist()) for i in w])
