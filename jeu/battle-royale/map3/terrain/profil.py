import numpy as np;from relief3 import *
H=np.load(T+'HN.npy');Z=dict(np.load(T+'nat.npz'));RA=np.array(RAIL);s=np.r_[0,np.cumsum(np.hypot(*np.diff(RA[:,:2],axis=0).T))]
g=lit(H,RA[:,0],RA[:,1]);e=lit(Z['e'],RA[:,0],RA[:,1]);nv=lit(Z['nivr'],RA[:,0],RA[:,1]);MU=lit(Z['MOU'],RA[:,0],RA[:,1]);q=lit(Z['Q'].astype('f4'),RA[:,0],RA[:,1])
X=[]
for r in ROUTES:
    p=np.array(r['pts']);t=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];u=np.arange(0,t[-1],2);p=np.c_[np.interp(u,t,p[:,0]),np.interp(u,t,p[:,1])];d=np.hypot(p[:,None,0]-RA[None,:,0],p[:,None,1]-RA[None,:,1]);k=d.min(1)
    for i in range(1,len(p)-1):
        if k[i]<4 and k[i]<=k[i-1] and k[i]<k[i+1]: X.append((int(s[d[i].argmin()]),r['nom'],round(float(lit(H,*p[i])),1)))
print('croisements',sorted(X))
print('s:terre/rail actuel (lieu, eau)');print(' '.join('%d:%.0f/%.0f%s%s'%(s[i],g[max(0,i-5):i+6].mean(),RA[i,2],('('+LIEUX[int(q[i])].nom[:5]+')') if MU[i]<4 else '','~%.0f'%nv[i] if e[i]<4 else '') for i in range(0,len(RA),10)))
