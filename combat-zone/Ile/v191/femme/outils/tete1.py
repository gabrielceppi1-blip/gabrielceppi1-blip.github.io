"""The head of m_1, as a gltf that the bench can read (diffuse as colour, 1-gloss as roughness): to look at it, and to measure."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/femme/outils')
from gl import *
S='/tmp/claude-0/s/676820219990/scratchpad/v191/'; T=S+'bases/m_1/textures/'; O=S+'femme/src/'
g=G(S+'bases/m_1/scene.gltf'); M=[]; R={}
im=Image.open(T+'Head_specularGlossiness.png'); print(im.size,im.mode)
a=np.asarray(im.convert('RGBA')); gl=a[...,3]; print('gloss',gl.mean(),np.percentile(gl,[1,50,99]),'spec',a[...,:3].reshape(-1,3).mean(0))
r=np.clip(255-gl.astype(float)*.465,0,255); z=np.zeros(a.shape[:2]+(3,),'u1'); z[...,0]=255; z[...,1]=r; Image.fromarray(z).save(O+'tete_r.png')
for p in g.prims():
    P,N=g.monde(p); n=p['nom'].split('_')[0]; R[n]=(P,N,p['U'],p['F'])
E=R['Eye'][0]; l=E[:,0]>0; print('oeil droite ecran',(E[l].min(0)+E[l].max(0))/2,'gauche',(E[~l].min(0)+E[~l].max(0))/2,'rayon',(E[l].max(0)-E[l].min(0))/2)
H=R['Head'][0]; print('tete',H.min(0),H.max(0)); 
for y in range(285,465,10): q=abs(H[:,1]-y)<5; print(y,'x',H[q,0].min().round(1),H[q,0].max().round(1),'z',H[q,2].min().round(1),H[q,2].max().round(1),q.sum())
np.savez(O+'m1.npz',**{k+'_'+c:v for k,t in R.items() for c,v in zip('PNUF',t)})
mt={'Head':dict(c=T+'Head_diffuse.jpeg',n=T+'Head_normal.jpeg',r=O+'tete_r.png'),'Eye':dict(c=T+'material_diffuse.jpeg',rug=.25),'Hair':dict(c=T+'Hair_diffuse.png',alpha='MASK',seuil=.35,rug=.5),'Eyelashes':dict(c=[.02,.015,.012],rug=.8),'Mouth':dict(c=[.35,.12,.10],rug=.5)}
for n,m in mt.items(): P,N,U,F=R[n]; M.append(dict(nom=n,P=P*TOUR/100,N=N*TOUR,U=U,F=F,**m))
ecrit(O+'t1.gltf',M); ecrit(O+'t1s.gltf',[m for m in M if m['nom']!='Hair'])
