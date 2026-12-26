import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/femme/outils')
from femme import *
P,N,U,F,W,pt,ao,B,nm,PAR=corps(); dis('corps',len(F),P.min(0).round(3),P.max(0).round(3))
T=S+'bases/m_10/textures/'; T8=S+'bases/m_18/textures/'; c=np.array([CX,0,0])
M=[dict(nom='corps',P=P-c,N=N,U=U,F=F,c=T+'Body.001_baseColor.png',n=T+'Body.001_normal.png',r=T+'Body.001_metallicRoughness.png')]
for k in (2,22): 
    Pk,Nk,Uk,Fk,mt=kit(k); print(k,mt,Pk.min(0).round(3),Pk.max(0).round(3))
    for y in np.linspace(Pk[:,1].min(),Pk[:,1].max(),11): 
        q=abs(Pk[:,1]-y)<.1; cx=(Pk[:,0].min()+Pk[:,0].max())/2; m=q&(abs(Pk[:,0]-cx)<.25); print('   y %.2f x %.2f %.2f z %.2f %.2f'%(y,Pk[q,0].min()-cx,Pk[q,0].max()-cx,Pk[q,2].min(),Pk[q,2].max()),'milieu: devant',np.sort(Pk[m&(Pk[:,2]<-.0),2])[[0,-1]].round(2) if (m&(Pk[:,2]<0)).sum()>1 else None,'dos',np.sort(Pk[m&(Pk[:,2]>0),2])[[0,-1]].round(2) if (m&(Pk[:,2]>0)).sum()>1 else None)
for a in sys.argv[1:]: exec(a)
ecrit(O+'src/e1.gltf',M)
