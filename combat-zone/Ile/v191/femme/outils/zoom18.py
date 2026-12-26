import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/femme/outils')
from gl import *
S='/tmp/claude-0/s/676820219990/scratchpad/v191/'; T=S+'bases/m_18/textures/'
g=G(S+'bases/m_18/scene.gltf'); L=g.prims(); M=[]; r=0
for k,(cx,cy,sc) in {18:(0,1.4,.55),2:(1.1,1.3,.5),22:(1.1,.3,.5),5:(-1.0,1.4,.6),4:(-1.5,1.4,.6),6:(-1.0,.5,.45),7:(-1.6,.5,.6),19:(0,.5,.6),16:(-2.1,1.3,.4),3:(-2.1,.4,.6)}.items():
    p=L[k]; P,N=g.monde(p); P=(P-(P.min(0)+P.max(0))/2)*sc+[cx,cy,0]; m=p['mat']; M.append(dict(nom=m+str(k),P=P*TOUR,N=N*TOUR,U=p['U'],F=p['F'],c=T+m+'_baseColor.png',n=T+m+'_normal.png',r=T+m+'_metallicRoughness.png'))
ecrit(S+'femme/src/z18.gltf',M)
g=G(S+'bases/m_1/scene.gltf')
for p in g.prims(): P,N=g.monde(p); print(p['nom'],p['mat'],len(p['F']),P.min(0).round(2),P.max(0).round(2),'det',np.linalg.det(g.M[p['i']][:3,:3]).round(4))
g=G(S+'bases/n_11/scene.gltf')
for p in g.prims(): P,N=g.monde(p); print(p['nom'],p['mat'],len(p['F']),P.min(0).round(2),P.max(0).round(2))
for n in ('m_18/textures/Material.009_baseColor.png','m_18/textures/platecarrier_baseColor.png','m_18/textures/Material.011_baseColor.png','m_18/textures/magpouch2_baseColor.png','m_1/textures/Head_diffuse.jpeg','m_1/textures/Head_normal.jpeg','m_1/textures/Hair_diffuse.png','m_1/textures/material_diffuse.jpeg','m_1/textures/Eyelashes_diffuse.png','m_10/textures/HeadGear.001_baseColor.png','m_1/textures/Head_specularGlossiness.png','n_11/textures/Hairs_baseColor.png'): im=Image.open(S+'bases/'+n); print(n,im.size,im.mode)
