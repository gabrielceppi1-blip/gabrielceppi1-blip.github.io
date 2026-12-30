from audit import *
nn=0;W=collections.defaultdict(list)
for n,l in inst.items():
    if not l: continue
    A=np.array([q[:4] for q in l],float);ok=A[:,2]>-100
    d,k=AR.query(A[:,:2])
    for i in np.flatnonzero(ok&(d<32)):
        q=l[i];z=q[2]-X.sol(*q[:2])
        if (z>.45 or z<-1.2) and not near(n,q): W[n].append((int(k[i]),round(float(d[i]),1),round(z,1)))
for n,v in sorted(W.items(),key=lambda t:-len(t[1])): print(n,len(v),v[:5])
