import numpy as np,sys
from PIL import Image
from scipy.spatial import cKDTree
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/beton29/'
def tri(n,k):
    z=np.load(D+'engins/%s.npz'%n);A=z[k].astype(float).reshape(-1,3,z[k].shape[-1]);im=np.asarray(Image.open(D+'pret/bf_%s_col.webp'%n).convert('RGB')).astype(float);uv=A[...,6:8].mean(1)%1;c=im[(uv[:,1]*(im.shape[0]-1)).astype(int),(uv[:,0]*(im.shape[1]-1)).astype(int)];return A,c,uv
for n in('pelle','grue_mobile'):
    for k in('n0','n1','n2'):
        A,c,uv=tri(n,k);P=A[...,:3];ce=P.mean(1);N=A[...,3:6].mean(1);print(n,k,len(A),'bornes',P.reshape(-1,3).min(0).round(1),P.reshape(-1,3).max(0).round(1))
        t=np.floor(uv*8).astype(int);cl={}
        for i,q in enumerate(map(tuple,t)): cl.setdefault(q,[]).append(i)
        for q,I in sorted(cl.items(),key=lambda e:-len(e[1])):
            I=np.array(I);p=P[I].reshape(-1,3);ext=np.ptp(P[I],axis=1).max(1);pet=I[ext<.45];
            print('  tuile',q,len(I),'coul',c[I].mean(0).round(),'bornes',p.min(0).round(2),p.max(0).round(2),'petits plats lateraux',int((np.abs(N[pet][:,1])>.8).sum()) if len(pet) else 0)
            if k=='n0' and len(pet):
                s=pet[np.abs(N[pet][:,1])>.8]
                if 6<len(s):
                    T=cKDTree(ce[s]);la=np.arange(len(s))
                    for a,b in sorted(T.query_pairs(.16)):
                        la[la==la[b]]=la[a]
                    for l,m in zip(*np.unique(la,return_counts=True)):
                        if m>7: w=s[la==l];p=P[w].reshape(-1,3);print('      amas',m,p.min(0).round(2),p.max(0).round(2))
