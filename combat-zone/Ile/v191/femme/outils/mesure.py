import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/femme/outils')
from gl import *
S='/tmp/claude-0/s/676820219990/scratchpad/v191/'; d=np.load(S+'femme/src/m10_repos0.npz'); P,N,U,F,W,Q=(d[k] for k in 'PNUFWQ'); l=np.load(S+'femme/src/iles.npz')['l']
from repos10 import I,RP
arm=W[:,[I[f'{s} {n}'] for s in 'LR' for n in('UpperArm','Forearm','Hand')]].sum(1)
for nom,i in(('chemise',1),('pantalon',23)):
    q=(l==i); print(nom,q.sum())
    for y in np.arange(.05,1.6,.06):
        m=q&(abs(P[:,1]-y)<.045)&(arm<.35); 
        if m.sum()>3: print('  y %.2f x %.3f %.3f z %.3f %.3f  n %d'%(y,P[m,0].min(),P[m,0].max(),P[m,2].min(),P[m,2].max(),m.sum()))
for s in 'LR':
    for a,b in(('UpperArm','Forearm'),('Forearm','Hand'),('Thigh','Calf'),('Calf','Foot')):
        A,Bb=RP[I[f'{s} {a}']],RP[I[f'{s} {b}']]; d_=Bb-A; t=(P-A)@d_/(d_@d_); r=np.linalg.norm(P-A-t[:,None]*d_,axis=1)
        print(s,a,[ '%.2f:%.3f/%.3f'%(u,np.percentile(r[m],50),r[m].max()) for u in np.arange(0,1.01,.2) for m in [((l==1)|(l==23))&(abs(t-u)<.13)&(W[:,I[f'{s} {a}']]>.4)] if m.sum()>2])
for i in (0,276,206,6): q=l==i; print(i,P[q].min(0).round(3),P[q].max(0).round(3))
