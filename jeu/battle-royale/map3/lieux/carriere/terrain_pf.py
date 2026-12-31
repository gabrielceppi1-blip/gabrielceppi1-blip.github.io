"""terrain_pf.py : notre terrain sur la map nue -> essai/terrain.npz (pour la visionneuse)"""
import sys,json,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/carriere/';sys.path.insert(0,D+'donnees');P=D+'../final/avant_lieux/pret3/'
import plan_pf as P0
from scipy import ndimage as nd
import lieu_pf as LB
C=json.load(open(P+'m2_carte.json'));G=json.load(open(P+'m2_jeu.json'));H,S=LB.lis_sol(P+'m2_sol.bin.gz',C);z=lambda A,u,v:nd.map_coordinates(A.astype(float),[LB.R_-np.atleast_1d(P0.W(u,v)[1]),np.atleast_1d(P0.W(u,v)[0])+LB.R_],order=1);H0=H.copy()
LB.refait(H,S,G);u,v=np.meshgrid(np.arange(-90,100,1.25),np.arange(-115,56,1.25),indexing='ij');np.savez_compressed(D+'essai/terrain.npz',u=u,v=v,z=z(H,u,v)-P0.ZL,s=z(S[1],u,v),p=z(S[7],u,v))
L_=lambda A,q:round(float(z(A,*q)[0]-P0.ZL),2)
print('cour, avant puis apres',{q:(L_(H0,q),L_(H,q)) for q in((-10,0),(-30,-20),(-43,4),(-2,16),(30,12),(48,12),(-2,30),(-2,38),(-60,0),(-45,-25))});print('colline',{(r,t):(L_(H0,P0.pol(r,t)),L_(H,P0.pol(r,t))) for t in(-130,-70,0,70,120) for r in(25,31,40,50,62)})
i=np.abs(np.diff(H[LB.I0:LB.I1,LB.J0:LB.J1],axis=0));print('change jusqu a',round(float(np.max(np.hypot(LB.U,LB.V)[np.abs(H-H0)[LB.I0:LB.I1,LB.J0:LB.J1]>.05])),1),'m du centre ; hors cercle de jeu',bool((np.hypot(LB._x[np.abs(H-H0)[LB.I0:LB.I1,LB.J0:LB.J1]>.05]-120,LB._y[np.abs(H-H0)[LB.I0:LB.I1,LB.J0:LB.J1]>.05]-50)>1000).any()))
k=(slice(LB.I0,LB.I1),slice(LB.J0,LB.J1));e=H[k]-P0.ZL-LB.PB.pente(LB.U,LB.V)-P0.DK;m=(LB.dPA<.01)&(LB.dED>1.)&(LB.r_<R1_ if (R1_:=P0.R1-.6) else 0)|(LB.dPA<.01)&(LB.dED>1.)&((LB.r_>P0.R3+.4)|(LB.th_>140)|(LB.th_<-151));print('terrain au dessus du gravier',int((e[m]>-.02).sum()),'points, au pire',round(float(e[m].max()),2))
