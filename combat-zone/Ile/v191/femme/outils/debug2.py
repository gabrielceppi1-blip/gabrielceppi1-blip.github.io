import numpy as np,json,sys
O='/tmp/claude-0/s/676820219990/scratchpad/v191/femme/'; u=lambda v:v/np.linalg.norm(v)
def mes(P,F,pt,a,b,g,nom):
    x=u(b-a); y=u(np.cross(x,[0,0,1.])); z=np.cross(x,y); L=np.linalg.norm(b-a); r=np.random.default_rng(1).random((24,2)); r=np.where(r.sum(1,keepdims=True)>1,1-r,r); f=F[(pt[F[:,0]]==0)&(P[F][:,:,0]*g>0).all(1)&(np.linalg.norm(P[F].mean(1)-b,axis=1)<.12)]
    Q=(P[f[:,0]][:,None]+(P[f[:,1]]-P[f[:,0]])[:,None]*r[None,:,:1]+(P[f[:,2]]-P[f[:,0]])[:,None]*r[None,:,1:]).reshape(-1,3); s=(Q-a)@x/L
    for t in(.70,.86,.95):
        m=abs(s-t)<.03; c=Q[m]-(a+x*L*t); Y,Z=c@y,c@z; print(nom,'t %.2f'%t,m.sum(),'y %.4f %.4f z %.4f %.4f'%(Y.min(),Y.max(),Z.min(),Z.max()),'centre %.4f %.4f'%((Y.min()+Y.max())/2,(Z.min()+Z.max())/2))
s=json.load(open('/tmp/claude-0/s/676820219990/scratchpad/v15/heros/f/heros_soldat.json')); NB=s['os']; I={n:i for i,n in enumerate(NB)}
q=np.load(O+'sortie/homme_femme.npz'); X=q['tete']; mes(q['P'],q['F'],q['part'],X[I['LeftForeArm']],X[I['LeftHand']],-1,'menus')
h=np.load('/tmp/claude-0/s/676820219990/scratchpad/v191/corps/sortie/homme_soldat.npz'); Y=h['tete']; mes(h['P'],h['F'],h['part'],Y[I['LeftForeArm']],Y[I['LeftHand']],-1,'homme')
sys.path.insert(0,O+'outils')
