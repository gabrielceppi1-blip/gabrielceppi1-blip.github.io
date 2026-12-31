"""terrain_sf.py : le sol de l'hopital pour les rendus hors du jeu -> terrain_sf.npz (hauteurs au pas de 0,5 m, matiere de chaque carre)"""
import json,sys,numpy as np
from scipy import ndimage as nd
import lieu_sf as LB,plan_sf as PB
P='../essai/pret/';C=json.load(open(P+'m2_carte.json'));G=json.load(open(P+'m2_jeu.json'));H,S=LB.lis_sol(P+'m2_sol.bin.gz',C);ZL=LB.refait(H,S,G)
u,v=np.meshgrid(np.arange(-108,108.1,.5),np.arange(-92,92.1,.5));x,y=PB.W(u,v);h=nd.map_coordinates(H,[LB.R_-y,x+LB.R_],order=1)-ZL
uc,vc=(u[:-1,:-1]+.25),(v[:-1,:-1]+.25);pt=LB.sh.points(*PB.W(uc,vc));k=np.zeros(uc.shape,'u1');h2=h.copy();rt=PB.routes(G);dr=np.minimum.reduce([PB.dseg(uc,vc,a,b) for Q in rt for a,b in zip(Q,Q[1:])]);k[dr<3.4]=1
for n,i in(('trot',2),('place',3),('rue',1)): LB.sh.prepare(LB.FO[n]);k[LB.sh.contains(LB.FO[n],pt)]=i
h[:-1,:-1]+=np.isin(k,(2,3))*.015;np.savez_compressed('terrain_sf.npz',u=u.astype('f4'),v=v.astype('f4'),h=h.astype('f4'),k=k);json.dump([[n,a,b,float(nd.map_coordinates(H,[[LB.R_-PB.W(a,b)[1]],[PB.W(a,b)[0]+LB.R_]],order=1)[0])-ZL,t,s] for n,a,b,t,s in [(q[0],q[1],q[2],q[3],1.) for q in LB.ARB]+[tuple(q) for q in LB.BUI]],open('verts.json','w'));print('terrain',h.min(),h.max(),np.bincount(k.ravel()))
