"""terrain_gt.py : hauteur de la vraie route 122 -> route.json ; puis notre terrain sur la map nue -> essai/terrain.npz (pour la visionneuse)"""
import sys,json,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/geantes/';sys.path.insert(0,D+'donnees');P=D+'../../final/avant_lieux/pret3/'
import plan_gt as P0
from scipy import ndimage as nd
import lieu_gt as LB
C=json.load(open(P+'m2_carte.json'));G=json.load(open(P+'m2_jeu.json'));H,S=LB.lis_sol(P+'m2_sol.bin.gz',C);z=lambda A,u,v:nd.map_coordinates(A.astype(float),[LB.R_-np.atleast_1d(P0.W(u,v)[1]),np.atleast_1d(P0.W(u,v)[0])+LB.R_],order=1)
r=next(q for q in G['routes'] if np.hypot(q[0][0]-362,q[0][1]+103.1)<2);q=sorted([*P0.L(*p[:2]),p[2]-P0.ZL] for p in r[:9]);print('route',[[round(float(k),2) for k in p] for p in q]);uu=[p[0] for p in q]+[-10.];h=[p[2] for p in q]+[q[-1][2]]
json.dump([uu,h],open(D+'donnees/route.json','w'));P0.ZR[:]=[uu,h]
LB.refait(H,S,G);u,v=np.meshgrid(np.arange(-100,111,2.5),np.arange(-90,91,2.5),indexing='ij');np.savez_compressed(D+'essai/terrain.npz',u=u,v=v,z=z(H,u,v)-P0.ZL,s=z(S[1],u,v),p=z(S[7],u,v))
print('terrain',{q:round(float(z(H,*q)[0]-P0.ZL),2) for q in((0,0),(-14,0),(-20,0),(25,23),(25,-23),(25,0),(36,23),(44,23),(25,35),(25,42),(36,-23),(44,-23),(25,-35),(25,-42),(0,18),(0,26),(0,-18),(0,-26),(-18,14),(-18,-14))})
