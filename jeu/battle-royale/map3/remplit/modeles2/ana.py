"""ana.py noms : tranches de hauteur d'un modele converti (pour ecrire ses boites de collision a la main) : iles de matiere vues du dessus"""
import numpy as np,sys
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/modeles2/mod/'
for n in sys.argv[1:]:
    A=np.load(D+n+'.npz')['n0'][...,:3].astype(float);b=A.reshape(-1,3);lo,hi=b.min(0),b.max(0);print('##',n,lo.round(2).tolist(),hi.round(2).tolist())
    # points semes sur les faces, par tranche
    rg=np.random.default_rng(1);ar=np.linalg.norm(np.cross(A[:,1]-A[:,0],A[:,2]-A[:,0]),axis=1);i=rg.choice(len(A),60000,p=ar/ar.sum());u=rg.random((60000,2));w=u.sum(1)>1;u[w]=1-u[w];P=A[i,0]+(A[i,1]-A[i,0])*u[:,:1]+(A[i,2]-A[i,0])*u[:,1:]
    H=hi[2];pas=max((hi-lo)[:2])/24
    for k in range(6):
        z0,z1=H*k/6,H*(k+1)/6;p=P[(P[:,2]>=z0)&(P[:,2]<z1)];g=np.unique(np.floor((p[:,:2]-lo[:2])/pas).astype(int),axis=0);S={tuple(q) for q in g};I=[]
        while S:
            F=[S.pop()];c=[]
            while F:
                q=F.pop();c.append(q)
                for dx in(-1,0,1):
                    for dy in(-1,0,1):
                        t=(q[0]+dx,q[1]+dy)
                        if t in S: S.remove(t);F.append(t)
            c=np.array(c);I.append((len(c),(c.min(0)*pas+lo[:2]).round(1).tolist(),((c.max(0)+1)*pas+lo[:2]).round(1).tolist()))
        I.sort(key=lambda t:-t[0]);print(' z %.1f-%.1f'%(z0,z1),len(p),'pts',len(I),'iles',I[:7])
