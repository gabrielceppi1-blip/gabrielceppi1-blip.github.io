import sys;sys.path[:0]=['/tmp/claude-0/s/676820219990/scratchpad/equipes/nuit/collisions']
from lire import *
from scipy import ndimage as nd
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';N,R_=2561,1280;exec('def lis_sol'+open(S+'beton/donnees/lieu_bf.py',encoding='utf8').read().split('def lis_sol')[1].split('\ndef ')[0]);import gzip;H,_=lis_sol(PR+'m2_sol.bin.gz',C)
for m,x,y in(('g3_boules',423.41,-60.01),('g3_bac_sable',365.99,-47.98),('pr_barque',-370.673,-500.445)):
    q=min(INST[m],key=lambda q:math.hypot(q[0]-x,q[1]-y));p=tourne(vis(m)[0],q).reshape(-1,3);hs=nd.map_coordinates(H,[R_-p[:,1],p[:,0]+R_],order=1);print(m,q,'modele z',round(p[:,2].min(),2),round(p[:,2].max(),2),'sol',np.quantile(hs,[0,.5,1]).round(2),[(n,[round(v,2) for v in e[:3]]) for n,I in INST.items() for e in I if n!=m and math.hypot(e[0]-x,e[1]-y)<4][:6])
