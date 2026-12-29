import json,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/final/etat/';C=json.load(open(S+'pret/m2_carte.json'));H=np.load('../serre/sol_neuf.npz')['H'];x,y=196,207
print('sol autour',np.round(H[1280-y-8:1280-y+9:4,x+1280-8:x+1280+9:4],1).tolist())
L=[(round(float(np.hypot(q[0]-x,q[1]-y)),1),n) for n,l in C['inst'].items() for q in l if np.hypot(q[0]-x,q[1]-y)<9];print(sorted(L)[:12])
