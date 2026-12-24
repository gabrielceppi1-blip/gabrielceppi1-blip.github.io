import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/femme/outils')
from femme import *
import colorsys
Q,N,U,F,mt=casque(); k,l=composantes(F,len(Q),Q); lf=l[F[:,0]]; cnt=np.bincount(lf,minlength=k); o=np.argsort(-cnt); print('iles',k); col=np.zeros((len(Q),3))
for j,i in enumerate(o):
    q=l==i; col[q]=colorsys.hsv_to_rgb((j*.381966)%1,.75,.9)
    if j<45: print(j,i,cnt[i],'x %.3f %.3f y %.3f %.3f z %.3f %.3f'%tuple(np.c_[Q[q].min(0),Q[q].max(0)].reshape(-1)),'uv %.2f %.2f %.2f %.2f'%tuple(np.c_[U[q].min(0),U[q].max(0)].reshape(-1)),'teinte %d'%(((j*.381966)%1)*360))
ecrit(O+'src/c18.gltf',[dict(nom='c',P=Q-[CX,0,0],N=N,U=U,F=F,col=col,rug=.7)]); im=Image.open(S+'bases/m_18/textures/Material.009_baseColor.png').convert('RGB').resize((700,700)); im.save(O+'vues/c18_tx.jpg')
