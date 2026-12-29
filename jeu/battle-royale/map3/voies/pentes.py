import json,sys,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';sys.path.insert(0,S+'serre');import tisse as TS
z=np.load(S+'serre/sol_neuf.npz');H=z['H'].astype(float);H0=z['H0'].astype(float);print(H.shape,H0.shape)
def bloc(G,x,y,r=14): i,j=int(round(1280-y)),int(round(x+1280));return G[i-r:i+r+1,j-r:j+r+1]
for n,x,y in [('Abri',-292,646)]:
    a,b=map(float,TS.T(x,y));print('ancien');print(np.round(bloc(H0,x,y)[::4,::4]).astype(int));print('neuf',a,b);print(np.round(bloc(H,a,b)[::4,::4]).astype(int))
