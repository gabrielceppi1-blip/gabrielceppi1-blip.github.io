import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/corps/outils')
from corps4 import *
b=sys.argv[1] if len(sys.argv)>1 else 'homme'; d=np.load(CO+f'sortie/base_{b}.npz'); P,part=d['P'],d['part']; A,B_=RP[8],RP[9]; x=unit(B_-A); L=np.linalg.norm(B_-A); f=np.array([-.0588,-.06904,-.03033]); i=np.array([.00144,.00854,-.06472]); y=-np.cross(f,i); y=unit(y-x*(y@x)); z=np.cross(x,y); q=P-A; t=q@x/L; Y=q@y; Z=q@z
print('longueur avant-bras %.3f'%L,'dos',y.round(2),'pouce',z.round(2))
for a in(.60,.66,.72,.78,.84,.88,.92,.96,1.0,1.04):
    for p,n in((0,'manche'),(2,'gant')):
        k=(abs(t-a)<.03)&(part==p)&(P[:,0]<0)&(np.hypot(Y,Z)<.12)
        if k.sum()>6: print('t %.2f %-6s %3d dos %.3f..%.3f pouce %.3f..%.3f milieu %.4f %.4f demi %.4f %.4f'%(a,n,k.sum(),Y[k].min(),Y[k].max(),Z[k].min(),Z[k].max(),(Y[k].min()+Y[k].max())/2,(Z[k].min()+Z[k].max())/2,np.ptp(Y[k])/2,np.ptp(Z[k])/2))
