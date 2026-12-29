import json,sys,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';sys.path.insert(0,S+'serre');import tisse as TS
z=np.load(S+'serre/sol_neuf.npz') ;print(z.files);H=z['H'].astype(float);N=2561
def h(x,y): return H[int(round(1280-y)),int(round(x+1280))]
def h2(x,y): return H[int(round(y+1280)),int(round(x+1280))]
print('haute tension/gare',[ (round(h(x,y),1),round(h2(x,y),1)) for x,y in [(165,70),(-470,-300)]])
for n,x,y in [('Bateau',-528,-160),('Cabane',685,-273),('Campement',-298,-284),('Montgolf',634,164),('Abri',-292,646),('Avion',-645,-104),('Bunker',-395,340),('Station',929,-383),('Depann',-244,787)]:
    a,b=map(float,TS.T(x,y));q=[h(a+i,b+j) for i in range(-12,13,4) for j in range(-12,13,4)];print(n,round(a),round(b),'h',round(h(a,b),1),'min/max 12m',round(min(q),1),round(max(q),1))
