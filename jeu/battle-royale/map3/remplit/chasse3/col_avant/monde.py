"""monde.py : tous les triangles solides de la map posee, ranges par cases de 2 m ; gene(P,z0,z1) = distance a plat du solide le plus proche dans la tranche z+z0..z+z1, et son objet (rang dans OB). « mou » = moins de 40 cm de haut : n'arrete personne (monde.js formes)."""
from lire import *;from numba import njit
SANS=re_=None
import re;NATU=re.compile(r'^(arbre|sapin)')
def fait(inst=None,sauf=()):
    T,K,OB=[],[],[]
    for n,L in (inst or INST).items():
        if NATU.match(n): 
            s=.22;c=np.array([[-s,-s],[s,-s],[s,s],[-s,s]]);q=[]
            for i in range(4):
                a,b=c[i],c[(i+1)%4];q+=[[[*a,-.3],[*b,-.3],[*b,2.8]],[[*a,-.3],[*b,2.8],[*a,2.8]]]
            t=np.array(q)
        elif n in KIT:
            t=col(n)
            if not len(t): continue
            d=np.ptp(t.reshape(-1,3),0);lo,hi=t[...,2].min(),t[...,2].max()
            if hi<.4 and lo>-.15 and min(d[:2])<1: continue
        else: continue
        for q in L:
            if q[2]<-100: continue
            OB.append((n,q));T.append(tourne(t,q).astype(np.float32));K.append(np.full(len(t),len(OB)-1,np.int32))
    return np.concatenate(T),np.concatenate(K),OB
G=2.;N=1300;O0=-1300.
@njit
def range_(T):
    c=np.zeros(N*N+1,np.int64)
    for ph in range(2):
        if ph==1:
            c=np.cumsum(c);p=c.copy();L=np.zeros(c[-1],np.int32)
        for t in range(len(T)):
            a=int((min(T[t,0,0],T[t,1,0],T[t,2,0])-O0)/G);b=int((max(T[t,0,0],T[t,1,0],T[t,2,0])-O0)/G);d=int((min(T[t,0,1],T[t,1,1],T[t,2,1])-O0)/G);e=int((max(T[t,0,1],T[t,1,1],T[t,2,1])-O0)/G)
            for i in range(max(a,0),min(b,N-1)+1):
                for j in range(max(d,0),min(e,N-1)+1):
                    if ph==0: c[i*N+j+1]+=1
                    else: L[p[i*N+j]]=t;p[i*N+j]+=1
    return c,L
@njit
def dplat(t,x,y,lo,hi):
    """distance a plat du point (x,y) au triangle coupe entre lo et hi"""
    if max(t[0,2],t[1,2],t[2,2])<lo or min(t[0,2],t[1,2],t[2,2])>hi: return 99.
    A=np.zeros((9,3));B=np.zeros((9,3));n=3
    for i in range(3):
        for k in range(3): A[i,k]=t[i,k]
    for s in range(2):
        m=0;h=lo if s==0 else hi
        for i in range(n):
            a=A[i];b=A[(i+1)%n];da=(a[2]-h) if s==0 else (h-a[2]);db=(b[2]-h) if s==0 else (h-b[2])
            if da>=0: B[m]=a;m+=1
            if (da>=0)!=(db>=0): f=da/(da-db);B[m]=a+(b-a)*f;m+=1
        n=m;A,B=B,A
        if n==0: return 99.
    best=1e9;pos=neg=0
    for i in range(n):
        ax,ay=A[i,0]-x,A[i,1]-y;bx,by=A[(i+1)%n,0]-x,A[(i+1)%n,1]-y;ux,uy=bx-ax,by-ay;q=ux*ux+uy*uy;f=0. if q<1e-12 else min(1.,max(0.,-(ax*ux+ay*uy)/q));best=min(best,(ax+ux*f)**2+(ay+uy*f)**2);cr=ax*by-ay*bx
        if cr>1e-9: pos+=1
        elif cr<-1e-9: neg+=1
    if n>2 and (pos==0)!=(neg==0): return 0.
    return math.sqrt(best)
@njit
def gene(P,T,K,c,L,z0,z1,moi=-1):
    o=np.full(len(P),9.);w=np.full(len(P),-1,np.int32)
    for q in range(len(P)):
        x,y,z=P[q];i,j=int((x-O0)/G),int((y-O0)/G)
        for u in range(max(i-1,0),min(i+1,N-1)+1):
            for v in range(max(j-1,0),min(j+1,N-1)+1):
                for r in range(c[u*N+v],c[u*N+v+1]):
                    t=L[r]
                    if K[t]==moi: continue
                    d=dplat(T[t],x,y,z+z0,z+z1)
                    if d<o[q]: o[q]=d;w[q]=K[t]
    return o,w
