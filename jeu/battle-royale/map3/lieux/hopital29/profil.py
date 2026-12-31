import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/vertige/pylib')
import json,numpy as np,lieu_sf as LB,plan_sf as PB
from scipy import ndimage as nd
P='../../final/pret3/';C=json.load(open(P+'m2_carte.json'));G=json.load(open(P+'m2_jeu.json'));H,S_=LB.lis_sol(P+'m2_sol.bin.gz',C);ZL=LB.refait(H,S_,G);b=PB.BAT['urgences']
def h(n,x,y): u,v=PB.tourne([(x,y)],*[PB.BAT[n][k] for k in 'uva'])[0];X,Y=PB.W(u,v);return float(nd.map_coordinates(H,[[LB.R_-Y],[X+LB.R_]],order=1)[0])-ZL-LB.ZB[n]
print('sol urgences',round(LB.ZB['urgences']+ZL,2))
for x in(-5,0,5): print('x',x,[round(h('urgences',x,-y),2) for y in(8,9.5,11,12.5,14,15.5,17,18.5,20,21.5,23,25,27,30,33)])
