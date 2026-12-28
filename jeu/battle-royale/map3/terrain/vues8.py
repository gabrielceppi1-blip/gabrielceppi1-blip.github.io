"""vues8.py : 8 points de vue (places calculees) pour vues.sh"""
from plan3 import *;import numpy as np
T=ICI+'../travail/';RZ=np.load(T+'rail_z.npy');V=json.load(open(T+'voies.json'));H=np.load(T+'H0.npy');h=lambda x,y:float(H[int(R-y),int(x+R)])
def pres_(x,y): return float(RZ[np.hypot(RZ[:,0]-x,RZ[:,1]-y).argmin(),2])
via=RZ[:,3]>.5;ac=V[0]['acier'];pc=NOM['LE PONT CASSÉ'];ca=NOM['LA CASSE'];ve=NOM['VERTIGE'];po=NOM['PORT-ROUILLE'];br=NOM['BRAISE-NOIRE'];mi=NOM['LA MINE'];cr=NOM['LE CARREFOUR']
L=[]
def v(n,h_,w,a,b,dz,z=None): L.append('%s|%s|%s|%.0f,%.0f|%.0f,%.0f,%.1f%s'%(n,h_,w,*a,*b,dz,'' if z is None else '|%.1f'%z))
v('vol','9.6','matin',(-560,-620),(80,120),20,210)
q=ve.monde(-128,150);v('viaduc','9.6','matin',q,ve.monde(-30,78),9)
r=np.array(RIVIERE)[:,:2];k=np.hypot(r[:,0]-ac[0],r[:,1]-ac[1]).argmin();v('gorge','10','matin',r[k+9],ac,8)
v('casse','17','dore',pc.monde(-34,-20),pc.monde(20,16),4)
v('epaves','9.6','matin',ca.monde(-27,-20),ca.monde(2,4),1.5)
u=np.array(po.monde(-30,-(po.b+34)));v('quai','16.5','dore',u,po.monde(70,-(po.b+3)),2,1.2)
v('lieu','9.6','matin',br.monde(-70,-20),br.monde(30,20),1.5)
a=next(r_ for r_ in V if r_['nom']=='crete_1')['pts'];m=len(a)//3;v('route','10','matin',a[m][:2],a[m+14][:2],2)
print(';'.join(L))
