"""The man, cut in known parts: 0 cloth, 1 plate carrier and pouches, 2 gloves, 3 boots, 4 helmet, 5 goggles, 6 balaclava, 7 headset and straps, 8 skin, 9 eyes."""
import numpy as np
SO='/tmp/claude-0/s/676820219990/scratchpad/v15/heros/sortie/'
NOMS=['tissu','gilet','gants','bottes','casque','jumelles','cagoule','micro','peau','yeux']
def iles(V,F):
    import scipy.sparse as sp,scipy.sparse.csgraph as cg
    k=np.unique(np.round(V[:,:3],4),axis=0,return_inverse=True)[1].reshape(-1); e=k[F]; n=k.max()+1; A=sp.coo_matrix((np.ones(len(e)*2),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,2]])),(n,n)); c,l=cg.connected_components(A,False); return l[k]
def lit():
    d=np.load(SO+'brut_raid.npz'); V=d['V']; F0,F1=d['F0'],d['F1']; NM=[str(x) for x in d['names']]; H=d['head']; part=np.full(len(V),-1)
    L=iles(V,F0)
    for i in np.unique(L[F0[:,0]]):
        q=np.where(L==i)[0]; q=q[V[q,16]<.5]; P=V[q,:3]; lo,hi=P.min(0),P.max(0); B=[NM[int(b)] for b in V[q,8]]; m=max(set(B),key=B.count); u=V[q,6:8].mean(0)
        part[q]=0 if hi[0]-lo[0]>1.1 or (lo[1]<.3 and hi[1]>.9) else 2 if 'Hand' in m else 3 if hi[1]<.45 else 1
    L=iles(V,F1); info=[]
    for i in np.unique(L[F1[:,0]]):
        q=np.where(L==i)[0]; q=q[V[q,16]>.5]; P=V[q,:3]; lo,hi=P.min(0),P.max(0); u=V[q,6:8]; c=u.mean(0); nt=int((L[F1[:,0]]==i).sum())
        if c[0]<.5 and c[1]>.5: p=5
        elif u[:,0].max()<.40 and u[:,1].max()<.51 and nt>800: p=6
        elif c[1]<.5 and .52<c[0]<.74 and hi[0]-lo[0]<.045 and nt>250: p=9
        elif c[1]<.5 and c[0]>.6 and nt>1500: p=8
        elif np.ptp(P[:,0])>.18 and np.ptp(P[:,2])>.2 and nt>900: p=4
        elif c[1]<.5: p=5 if P[:,2].min()<-.14 and P[:,1].mean()>1.7 else 7
        else: p=7
        part[q]=p; info.append((nt,i,p,lo.round(2),hi.round(2),c.round(2)))
    return V,F0,F1,NM,d['par'].tolist(),H,part,info
if __name__=='__main__':
    V,F0,F1,NM,PAR,H,part,info=lit(); print(len(V),len(F0),len(F1),NM); print({NOMS[p]:(int((part==p).sum()),int((part[np.vstack([F0,F1])[:,0]]==p).sum())) for p in range(10)})
    for x in sorted(info,key=lambda x:-x[0])[:44]: print(x[0],x[1],NOMS[x[2]],*x[3:])
    print(V[:,:3].min(0),V[:,:3].max(0)); 
    for p in range(10): q=part==p; print(NOMS[p],V[q,:3].min(0).round(2),V[q,:3].max(0).round(2),V[q,6:8].min(0).round(2),V[q,6:8].max(0).round(2))
