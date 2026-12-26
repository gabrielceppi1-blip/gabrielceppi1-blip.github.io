import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/femme/outils')
from gl import *
S='/tmp/claude-0/s/676820219990/scratchpad/v191/'
g=G(S+'bases/m_18/scene.gltf'); L=g.prims(); 
for k,p in enumerate(L):
    P,N=g.monde(p); print(k,p['pere'],p['mat'],len(p['F']),P.min(0).round(2),P.max(0).round(2),'taille',(P.max(0)-P.min(0)).round(2),'uv',p['U'].min(0).round(2),p['U'].max(0).round(2))
