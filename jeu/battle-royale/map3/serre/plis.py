import numpy as np,json
from scipy.ndimage import label
import tisse as TS
N=2561;U=np.load('champ_fin.npy') 
import os
def f(U,t):
    a=(1+np.diff(U[...,0],axis=0)[:,:-1])*(1+np.diff(U[...,1],axis=1)[:-1])-np.diff(U[...,0],axis=1)[:-1]*np.diff(U[...,1],axis=0)[:,:-1]
    for s in(0,.05):
        l,n=label(a<=s);nb=np.bincount(l.ravel());o=[]
        for i in nb[1:].argsort()[::-1][:14]+1: k=np.argwhere(l==i).mean(0).astype(int);q=k-1280+U[k[0],k[1]];o.append((int(nb[i]),tuple(q.round().astype(int).tolist())))
        print(t,'aire <=',s,int((a<=s).sum()),o)
f(U,'fin')
W=json.load(open('etat_31/pret/m2_reseau.json'))['W'];w=W[0];p=np.array(w['P'])*[1,-1];q=p+TS.lit(U,p[:,0],p[:,1]);d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];s=np.arange(0,d[-1]);q=np.stack([np.interp(s,d,q[:,c]) for c in(0,1)],1);k=8;a=q[2*k:]-q[k:-k];c=q[k:-k]-q[:-2*k];r=k/np.maximum(np.abs(np.arctan2(a[:,0]*c[:,1]-a[:,1]*c[:,0],(a*c).sum(1))),1e-6);S=[]
for i in r.argsort():
    if r[i]>32: break
    z=q[i+k]
    if all(np.hypot(*(z-b))>40 for b in S): S.append(z);print('  virage du train',z.round(),r[i].round(1))
