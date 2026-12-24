import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/femme/outils')
from gl import *
import colorsys
S='/tmp/claude-0/s/676820219990/scratchpad/v191/'; d=np.load(S+'femme/src/m10_repos0.npz'); P,N,U,F,W,Q=(d[k] for k in 'PNUFWQ')
k,l=composantes(F,len(P),P); lf=l[F[:,0]]; B=['Pelvis','Spine','Spine1','Spine2','Neck','Head']+[f'{s} {n}' for s in 'LR' for n in('Clavicle','UpperArm','Forearm','Hand','Thigh','Calf','Foot','Toe0')]
cnt=np.bincount(lf,minlength=k); o=np.argsort(-cnt); col=np.zeros((len(P),3)); r=np.random.default_rng(1)
for j,i in enumerate(o[:110]):
    q=l==i; c=colorsys.hsv_to_rgb((j*.381966)%1,.75,.9); col[q]=c; 
    if cnt[i]>40: print(i,'mat',Q[lf==i][0],cnt[i],'x %.2f %.2f y %.2f %.2f z %.2f %.2f'%tuple(np.c_[P[q].min(0),P[q].max(0)].reshape(-1)),'uv %.2f %.2f %.2f %.2f'%tuple(np.c_[U[q].min(0),U[q].max(0)].reshape(-1)),B[W[q].sum(0).argmax()],'hsv %.0f'%(((j*.381966)%1)*360))
np.savez(S+'femme/src/iles.npz',l=l)
T=S+'bases/m_10/textures/'
M=[dict(nom='corps',P=P,N=N,U=U,F=F[Q==0],c=T+'Body.001_baseColor.png',n=T+'Body.001_normal.png',r=T+'Body.001_metallicRoughness.png'),dict(nom='tete',P=P,N=N,U=U,F=F[Q==1],c=T+'HeadGear.001_baseColor.png',n=T+'HeadGear.001_normal.png',r=T+'HeadGear.001_metallicRoughness.png',metal=1)]
ecrit(S+'femme/src/v0.gltf',M); ecrit(S+'femme/src/v0i.gltf',[dict(nom='iles',P=P,N=N,U=U,F=F[Q<2],col=col,rug=.8)])
