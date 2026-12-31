"""terrain_pp.py : hauteur de la vraie route devant -> route.json ; puis notre terrain sur la map nue -> essai/terrain.npz (pour la visionneuse)"""
import sys,json,math,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/phare/';sys.path.insert(0,D+'donnees');P=D+'../final/avant_lieux/pret3/'
import plan_pp as P0
from scipy import ndimage as nd
import lieu_pp as LB
C=json.load(open(P+'m2_carte.json'));G=json.load(open(P+'m2_jeu.json'));H,S=LB.lis_sol(P+'m2_sol.bin.gz',C);z=lambda A,u,v:nd.map_coordinates(A.astype(float),[LB.R_-np.atleast_1d(P0.W(u,v)[1]),np.atleast_1d(P0.W(u,v)[0])+LB.R_],order=1)
print('demi',str(G['demi'])[:120]);uu=np.arange(-33.,27.,3.);vv=np.arange(-36.,-22.,.25);U_,V_=np.meshgrid(uu,vv,indexing='ij');dr=LB.droutes(G,*map(np.array,P0.W(U_,V_)));k=dr.argmin(1);print('axe de la route v',dict(zip(uu.tolist(),vv[k].tolist())))
h=np.array([float(z(H,u,vv[i]+2.6)[0]) for u,i in zip(uu,k)])-P0.ZL;ZR=[uu.tolist(),[round(float(x)+.02,3) for x in h]];json.dump(ZR,open(D+'donnees/route.json','w'));P0.ZR=ZR
co=LB.contour(G);print('hors contour',[n for n,b in P0.BAT.items() if not all(LB.dedans(co,np.array(x+b['u']),np.array(y+b['v'])) for x,y in b['P'])],'naturel sous le lieu',[[round(float(z(H,u,v)[0]-P0.ZL),1) for u in(-40,-20,0,20,34)] for v in(-20,-5,10,20)])
LB.refait(H,S,G);u,v=np.meshgrid(np.arange(-90,91,2.),np.arange(-60,61,2.),indexing='ij');np.savez_compressed(D+'essai/terrain.npz',u=u,v=v,z=z(H,u,v)-P0.ZL,s=z(S[1],u,v),p=z(S[7],u,v))
