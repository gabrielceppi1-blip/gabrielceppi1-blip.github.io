import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v25/corps/outils')
import pickle,numpy as np
C='/tmp/claude-0/s/676820219990/scratchpad/v25/corps/'
for s in sys.argv[1:]:
    A=[pickle.load(open(C+f'sortie/act_{s}.pkl','rb'))]+[pickle.load(open(C+f'sortie/d_{k}{s}.pkl','rb')) for k in '12345'];g=1.05;J=[]
    J.append(dict(out=C+f'rendus/ligne_{s}.png',w=1920,h=680,sujets=[(a,(i-2.5)*g,0,0) for i,a in enumerate(A)],de=(0,-20,1.6),vise=(0,0,1.0),ortho=6*g,samples=20))
    J.append(dict(out=C+f'rendus/lignedos_{s}.png',w=1920,h=680,sujets=[(a,(i-2.5)*g,0,2.45) for i,a in enumerate(A)],de=(0,-20,1.6),vise=(0,0,1.0),ortho=6*g,samples=16))
    pickle.dump(J,open(C+f'sortie/l_{s}.pkl','wb'))
