"""vise.py x y z tx ty tz : ce que voit un rayon (nom, distance, point). Objets seulement."""
import sys
from lire import *
o=np.array(list(map(float,sys.argv[1:4])));t=np.array(list(map(float,sys.argv[4:7])));d=(t-o)/np.linalg.norm(t-o);R=[]
for n,L in INST.items():
    if n not in KIT: continue
    T=KIT[n][1]['assets'][n].get('taille') or [-30,-30,0,30,30,60];r=math.hypot(max(abs(T[0]),abs(T[3])),max(abs(T[1]),abs(T[4])))
    for q in L:
        e=q[4] if len(q)>4 else 1;c=np.array([q[0],q[1],q[2]])-o;k=max(0,(c[:2]@d[:2])/max(1e-9,d[:2]@d[:2]));k=min(k,120)
        if np.hypot(*(c[:2]-d[:2]*k))>r*e+.1: continue
        A,_=vis(n);A=np.asarray(A).reshape(-1,3,3)*e;a=math.radians(q[3]);C,Z=math.cos(a),math.sin(a);W=A.copy();W[...,0]=A[...,0]*C-A[...,1]*Z+q[0];W[...,1]=A[...,0]*Z+A[...,1]*C+q[1];W[...,2]=A[...,2]+q[2]
        u=W[:,1]-W[:,0];v=W[:,2]-W[:,0];h=np.cross(d,v);D=(u*h).sum(1);ok=abs(D)>1e-9;f=np.where(ok,1/np.where(ok,D,1),0);s=o-W[:,0];U=f*(s*h).sum(1);Q=np.cross(s,u);V=f*(Q@d);K=f*(v*Q).sum(1);m=ok&(U>=0)&(V>=0)&(U+V<=1)&(K>.05)
        if m.any(): R.append((round(float(K[m].min()),2),n,[round(x,1) for x in q[:4]]))
for r in sorted(R)[:6]: print(r)
