import sys;sys.argv=['x','../essai/pret'];import verifie_sf as V,numpy as np
H,S=V.ouvre_sol();ZL=V.LB.refait(H,S,V.G);V.ZL=ZL;u,v,x,y,h,gz,VO=V.etat([],H,V.G);zb=V.LB.ZB['garage'];b=V.PB.BAT['garage']
for yy in (5.5,6.,7.,7.8,8.6,9.5): print(yy,[(xx,round(float(h[int((p[0]-V.U0)/V.E),int((p[1]-V.V0)/V.E)])-zb,1),[round(V.Z0+k*V.E-zb,1) for k in range(1,60) if VO[int((p[0]-V.U0)/V.E),int((p[1]-V.V0)/V.E),k]][:9]) for xx in (-4.5,-3.6,-2.2,0,2.2,3.3) for p in [V.PB.tourne([(xx,yy)],b['u'],b['v'],b['a'])[0]]])
