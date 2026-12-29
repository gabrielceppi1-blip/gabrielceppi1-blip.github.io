"""terrain_ba.py : hauteur de la vraie route le long de la rue du marche -> route.json ; puis notre terrain sur la map nue -> essai/terrain.npz (pour la visionneuse)"""
import sys,json,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/marche/';sys.path.insert(0,D+'donnees');P=D+'../final/avant_lieux/pret3/'
import plan_ba as P0
from scipy import ndimage as nd
import lieu_ba as LB
C=json.load(open(P+'m2_carte.json'));G=json.load(open(P+'m2_jeu.json'));H,S=LB.lis_sol(P+'m2_sol.bin.gz',C);z=lambda A,u,v:nd.map_coordinates(A.astype(float),[LB.R_-np.atleast_1d(P0.W(u,v)[1]),np.atleast_1d(P0.W(u,v)[0])+LB.R_],order=1)
uu=np.arange(-26.,15.,4.);vv=-38.8+0*uu;h=z(H,uu,vv)-P0.ZL;h=nd.gaussian_filter1d(h,1.,mode='nearest');print('route : distance',LB.droutes(G,*map(np.array,P0.W(uu,vv))).round(1).tolist(),'z',h.round(2).tolist())
json.dump([uu.tolist(),h.round(3).tolist()],open(D+'donnees/route.json','w'));P0.ZR[:]=[uu.tolist(),h.round(3).tolist()]
LB.refait(H,S,G);u,v=np.meshgrid(np.arange(-100,111,2.5),np.arange(-90,91,2.5),indexing='ij');np.savez_compressed(D+'essai/terrain.npz',u=u,v=v,z=z(H,u,v)-P0.ZL,s=z(S[1],u,v),p=z(S[7],u,v))
print('sous la place',{q:round(float(z(H,*q)[0]-P0.ZL),2) for q in((-19,-6),(-10,10),(25,-6),(45,0),(-22,-6),(-28,-6),(-36,-6),(-4,26),(-4,34),(50,-6),(58,-6))},'rue',[(round(float(z(H,-4.,q)[0]-P0.ZL),2),round(float(P0.pente(-4.,q)),2)) for q in(-34,-36,-38,-39,-41)])
