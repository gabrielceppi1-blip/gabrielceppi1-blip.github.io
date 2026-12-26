import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/femme/outils')
from gl import *
S='/tmp/claude-0/s/676820219990/scratchpad/v191/'; T=S+'bases/n_11/textures/'
g=G(S+'bases/n_11/scene.gltf')
for n in g.j['meshes']: n['primitives']=[p for p in n['primitives'] if p.get('mode',4)==4]
R=[]
for p in g.prims():
    P,N=g.monde(p); 
    if N is None: continue
    R.append((P,N,p['U'],p['F'],p['mat'],p['nom'])); print(p['nom'],p['mat'],len(p['F']),P.min(0).round(2),P.max(0).round(2),'uv',p['U'].min(0).round(2),p['U'].max(0).round(2))
im=Image.open(T+'Hairs_baseColor.png'); a=np.asarray(im); print(im.size,im.mode,a.reshape(-1,a.shape[-1]).mean(0))
np.savez(S+'femme/src/n11.npz',**{f'{k}_{c}':v for k,r in enumerate(R) for c,v in zip('PNUF',r)},mat=[r[4] for r in R])
z=.02; ecrit(S+'femme/src/n11.gltf',[dict(nom='h%d'%k,P=r[0]*TOUR*z,N=r[1]*TOUR,U=r[2],F=r[3],c=T+'Hairs_baseColor.png' if r[4]=='Hairs' else [.3,.05,.17],alpha='MASK' if r[4]=='Hairs' else None,seuil=.35,rug=.55) for k,r in enumerate(R)])
