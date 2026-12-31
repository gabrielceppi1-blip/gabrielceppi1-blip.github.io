"""dessus.py : aucun triangle enterre (stations, tunnel, halls) ne sort de la terre"""
import trous as T,plan_mt as P,numpy as np
from scipy import ndimage as nd
for n,x,y,z,a in T.M:
    if 'bouche' in n: continue
    t=T.monte(n,'near',x,y,z,a);w=np.random.default_rng(0).dirichlet((1,1,1),12);q=np.concatenate([t.reshape(-1,3),np.einsum('ij,njk->nik',w,t).reshape(-1,3)]);h=nd.map_coordinates(P.H,[1280-q[:,1],q[:,0]+1280],order=1)-q[:,2]
    k=h.argmin()
    if h[k]<.15:
        b=P.bouche(n[8:]);e=P.monde(b['o'],b['cap'],*b['E'][0]);l,tr=P.monde((0,0),-(b['cap']+b['E'][1]),q[k,0]-e[0],q[k,1]-e[1]);print(n,'terre au-dessus',round(h[k],2),'l',round(l,2),'t',round(tr,2),'lo',round(b['lo'],2),'z sous ztop',round(b['ztop']+P.ZR-q[k,2],2),(h<.05).sum())
print('fini')
