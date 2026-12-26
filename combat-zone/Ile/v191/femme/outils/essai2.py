import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/femme/outils')
from femme import *
P,N,U,F,W,pt,ao,B,nm,PAR=corps(); dis('corps',len(F))
T=S+'bases/m_10/textures/'; T8=S+'bases/m_18/textures/'; T1=S+'bases/m_1/textures/'; c=np.array([CX,0,0])
M=[dict(nom='corps',P=P-c,N=N,U=U,F=F,c=T+'Body.001_baseColor.png',n=T+'Body.001_normal.png',r=T+'Body.001_metallicRoughness.png')]
torse=(pt==0)&(W[:,[i for i,n in enumerate(nm) if 'Arm' in n or 'Hand' in n]].sum(1)<.6); f=F[torse[F].all(1)]; G_,s=gilet(P,f)
def nn(P,F,N): 
    if N is not None: return N
    fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]); k=np.unique(np.round(P*1e5).astype(int),axis=0,return_inverse=True)[1].reshape(-1); M=np.zeros((k.max()+1,3)); [np.add.at(M,k[F[:,j]],fn) for j in range(3)]; return unit(M[k])
for Q,n_,u,f_,mt,k,r in G_: M.append(dict(nom=mt+str(len(M)),P=Q-c,N=nn(Q,f_,n_),U=u,F=f_,c=T8+mt+'_baseColor.png',n=T8+mt+'_normal.png',r=T8+mt+'_metallicRoughness.png'))
H=tete(); mt1={'Head':dict(c=T1+'Head_diffuse.jpeg',n=T1+'Head_normal.jpeg',r=O+'src/tete_r.png'),'Eye':dict(c=T1+'material_diffuse.jpeg',rug=.25),'Eyelashes':dict(c=[.02,.015,.012],rug=.8)}
for n,m in mt1.items(): p,q,u,f_=H[n]; M.append(dict(nom=n,P=p-c,N=q,U=u,F=f_,**m))
Q,q,u,f_,mt=casque(); M.append(dict(nom='casque',P=Q-c,N=q,U=u,F=f_,c=T8+mt+'_baseColor.png',n=T8+mt+'_normal.png',r=T8+mt+'_metallicRoughness.png')); dis('casque',Q.min(0).round(3),Q.max(0).round(3))
p=H['Head'][0]; q=abs(p[:,0]-CX)<.01; dis('tete',p.min(0).round(3),p.max(0).round(3))
ecrit(O+'src/e2.gltf',M); json.dump([m['nom'] for m in M],open(O+'src/e2.txt','w'))
