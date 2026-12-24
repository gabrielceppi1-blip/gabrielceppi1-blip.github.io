import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/corps/outils')
from gltf4 import *
from parts import *
np.set_printoptions(precision=3,suppress=True); g=G('/tmp/claude-0/s/676820219990/scratchpad/v191/bases/m_243/scene.gltf')
N=g.j['nodes']; who={}
for i,n in enumerate(N):
    if 'mesh' in n: who[n['mesh']]=g.monde(i)
for k,(m,d,f) in enumerate(g.prims()):
    if m not in('characterface1','blue_eye','eye_transparency','Material.003','ubacshirt1'): continue
    W=who[k]; P=d['POSITION']@W[:3,:3].T+W[:3,3]; print(m,len(P),len(f),P.min(0),P.max(0),'uv',d['TEXCOORD_0'].min(0),d['TEXCOORD_0'].max(0))
V,F0,F1,NM,PAR,H,part,_=lit()
for p in(6,8,9,4): q=part==p; print(NOMS[p],V[q,:3].min(0),V[q,:3].max(0))
for s in(-1,1): q=(part==9)&((V[:,0]-.025)*s>0); print('oeil',V[q,:3].mean(0),V[q,:3].min(0),V[q,:3].max(0))
print('os',{n:H[NM.index(n)].round(3).tolist() for n in('Neck','Head')})
