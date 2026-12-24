import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/femme/outils')
from gl import *
S='/tmp/claude-0/s/676820219990/scratchpad/v191/'
g=G(S+'bases/m_10/scene.gltf'); N=g.j['nodes']; sk=g.j['skins'][0]; J=sk['joints']; IBM=g.acc(sk['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1).astype(float)
nm=[N[i]['name'] for i in J]; print(len(J)); 
B=np.linalg.inv(IBM)
for k,i in enumerate(J): 
    print(k,nm[k],'pere',N[g.pa[i]].get('name'),'liaison',B[k][:3,3].round(3),'pose',g.M[i][:3,3].round(3),'ech %.3f'%np.linalg.norm(B[k][:3,0]))
for p in g.prims():
    if p['J'] is not None: print(p['nom'],p['mat'],len(p['P']),p['P'].min(0).round(3),p['P'].max(0).round(3),'noeud',g.M[p['i']][:3].round(3).tolist())
