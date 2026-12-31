import sys;sys.path[:0]=['..','.'];from outil import *;from terrasses4 import *;import collections
X=Map('essai/pret','essai/data');X.H=np.load('essai/H.npy').astype(float)
for n in X.C['inst']:
    if n.startswith('g4_'): X.O=[o for o in X.O if o[3]!=n]
P=json.load(open('essai/mis.json'))['P'];me={(round(p[1],2),round(p[2],2)) for p in P};X.O=[o for o in X.O if (round(o[0],2),round(o[1],2)) not in me];X.TO=cKDTree(np.array([o[:2] for o in X.O]))
A=np.array(json.load(open(S+'train/ancienne.json')))[550:1751];t=np.gradient(A[:,:2],axis=0);R=collections.Counter();best=[]
for m in range(16,1184,3):
    for c in(1,-1):
        x,y=A[m,:2];h=math.atan2(t[m,1],t[m,0])+(math.pi if c<0 else 0);C_,S_=math.cos(h),math.sin(h);w=(x-t[m,1]*6.*c,y+t[m,0]*6.*c);f=lambda u,v:(w[0]+u*C_-v*S_,w[1]+u*S_+v*C_);ce=f(-3.,2.1);so=[X.sol(*f(u,v)) for u in(-9,-3,3) for v in(0,4.5)];pla=np.ptp(so)<1.3;hau=abs(np.mean(so)-A[m,2])<1.6;li=X.libre(*ce,6.6,.2,2.);R[(bool(pla),bool(hau),bool(li))]+=1
        if pla and hau: best.append((min((math.hypot(o[0]-ce[0],o[1]-ce[1])-min(o[2],12),o[3]) for o in X.O),m,c,round(float(np.ptp(so)),1),round(X.route(*ce)[0],1)))
print('(plat, hauteur, libre)',R);best.sort(key=lambda b:-b[0][0]);[print(b) for b in best[:14]]
