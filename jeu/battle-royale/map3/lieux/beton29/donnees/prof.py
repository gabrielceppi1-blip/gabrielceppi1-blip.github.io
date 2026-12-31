import sys;sys.argv=['x',sys.argv[1]]
from verifie_bf import *
H,S=ouvre_sol();H0=H.copy();ZL=LB.refait(H,S,G);f=lambda H,u,v:nd.map_coordinates(H,[LB.R_-PB.W(u,v)[1],PB.W(u,v)[0]+LB.R_],order=1)-ZL
for v in(60,50,40,30,20,10,0,-10,-20,-40,-60):
    u=np.arange(-116,-76,2.);print('v',v,'avant',f(H0,u,np.full(len(u),float(v))).round(0).astype(int).tolist(),'apres',f(H,u,np.full(len(u),float(v))).round(0).astype(int).tolist())
print('u de -116 a -78');
for u in(50,70,90,108):
    v=np.arange(-28,70,5.);print('u',u,'apres',f(H,np.full(len(v),float(u)),v).round(1).tolist())
v=np.arange(-90,-60,2.);print('sud u=-20',f(H,np.full(len(v),-20.),v).round(1).tolist());u=np.arange(28,58,2.);print('v=-40',f(H,u,np.full(len(u),-40.)).round(1).tolist())
