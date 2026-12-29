"""terrain_mr.py : hauteur de la vraie route au bout du chemin -> route.json ; puis notre terrain sur la map nue -> essai/terrain.npz (pour la visionneuse)"""
import sys,json,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/plage/';sys.path.insert(0,D+'donnees');P=D+'../final/avant_lieux/pret3/'
import plan_mr as P0,importlib
from scipy import ndimage as nd
import lieu_mr as LB
C=json.load(open(P+'m2_carte.json'));G=json.load(open(P+'m2_jeu.json'));H,S=LB.lis_sol(P+'m2_sol.bin.gz',C);z=lambda A,u,v:nd.map_coordinates(A.astype(float),[LB.R_-np.atleast_1d(P0.W(u,v)[1]),np.atleast_1d(P0.W(u,v)[0])+LB.R_],order=1)
vv=np.arange(10.,38.,2.);h=z(H,61.+0*vv,vv)-P0.ZL;dr=LB.droutes(G,*map(np.array,P0.W(61.+0*vv,vv)));print('naturel le long du chemin',dict(zip(vv.tolist(),h.round(2).tolist())),'distance route',dr.round(1).tolist())
i=int(np.argmin(dr));ZR=round(float(np.interp(31.2,vv,h)),2);json.dump(ZR,open(D+'donnees/route.json','w'));P0.ZR=ZR;print('route : v',vv[i],'z au bout',ZR)
LB.refait(H,S,G);u,v=np.meshgrid(np.arange(-130,131,2.5),np.arange(-130,61,2.5),indexing='ij');np.savez_compressed(D+'essai/terrain.npz',u=u,v=v,z=z(H,u,v)-P0.ZL,s=z(S[1],u,v),p=z(S[7],u,v))
print('sable jetee',{q:round(float(z(H,0.,float(q))[0]-P0.ZL),2) for q in(0,-20,-40,-60,-70,-82,-90,-100)},'derriere cabines',[round(float(z(H,-34.,q)[0]-P0.ZL),2) for q in(16,19,23,28)])
