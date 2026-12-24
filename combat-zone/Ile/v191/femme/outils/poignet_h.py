import numpy as np
O='/tmp/claude-0/s/676820219990/scratchpad/v191/femme/'
q=np.load('/tmp/claude-0/s/676820219990/scratchpad/v191/corps/sortie/base_homme.npz'); P,W,pt=q['P'],q['W'],q['part']; F=np.load('/tmp/claude-0/s/676820219990/scratchpad/v191/corps/sortie/'+__import__('sys').argv[1])['F']; F=F[(P[F][:,:,0].max(1)<-.44)&np.isin(pt[F[:,0]],[0,2])]; r=np.random.default_rng(1).random((24,2)); r=np.where(r.sum(1,keepdims=True)>1,1-r,r); pt=np.repeat(pt[F[:,0]],24); P=(P[F[:,0]][:,None]+(P[F[:,1]]-P[F[:,0]])[:,None]*r[None,:,:1]+(P[F[:,2]]-P[F[:,0]])[:,None]*r[None,:,1:]).reshape(-1,3); a=np.array([-.4162,1.2299,.0192]); b=np.array([-.5877,1.0456,-.0809]); u=lambda v:v/np.linalg.norm(v); x=u(b-a); f=np.array([-.0588,-.06904,-.03033]); i=np.array([.00144,.00854,-.06472]); y=-np.cross(f,i); y=u(y-x*(y@x)); z=np.cross(x,y); L=np.linalg.norm(b-a)
s=(P-a)@x/L
for t in(.80,.86,.90,.93,.96,1.0):
    m=(abs(s-t)<.022)&(P[:,0]<-.35)&(np.linalg.norm(P-a-np.outer(s*L,x),axis=1)<.12)
    c=P[m]-(a+x*L*t); Y,Z=c@y,c@z
    for k in(0,2):
        n=pt[m]==k
        if n.sum()>6: print('t %.2f'%t,['tissu','','gant'][k],n.sum(),'y %.4f %.4f z %.4f %.4f'%(Y[n].min(),Y[n].max(),Z[n].min(),Z[n].max()),'-> cy %.4f cz %.4f ry %.4f rz %.4f'%((Y[n].min()+Y[n].max())/2,(Z[n].min()+Z[n].max())/2,np.ptp(Y[n])/2,np.ptp(Z[n])/2))
