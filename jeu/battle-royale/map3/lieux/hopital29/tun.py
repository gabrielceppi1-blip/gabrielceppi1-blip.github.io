import sys;sys.argv=['x','../essai/pret'];import verifie_sf as V,numpy as np
H,S=V.ouvre_sol();ZL=V.LB.refait(H,S,V.G);V.ZL=ZL;u,v,x,y,h,gz,VO=V.etat([],H,V.G);zz=np.arange(V.NZ)[None,None];VT=VO|(zz<gz[...,None])
for yy in (2.5,1.5,.5,-1,-2.5,-4,-5,-6.5,-9,-15,-22.5,-25,-27,-29,-30.5,-32):
    p=V.PB.tourne([(5.5,yy)],*V.PB.TUN[:3])[0];i,j=int((p[0]-V.U0)/V.E),int((p[1]-V.V0)/V.E);c=VT[i,j];print(yy,'plein:',[round(V.Z0+k*V.E-V.LB.ZB['centrale'],1) for k in range(1,60) if c[k]!=c[k-1]])
