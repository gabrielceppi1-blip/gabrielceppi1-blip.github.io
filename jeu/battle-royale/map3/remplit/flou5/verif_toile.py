"""verif_toile.py <pret>… : depuis les gradins et la piste du chapiteau, combien de regards voient le ciel a travers la toile (portes exclues) ; et quels points du mur depassent du toit"""
import sys;A=sys.argv[1:];sys.argv=['x',A[0],'/x'];sys.path[:0]=['../dessin4']
from uv import *
from numba import njit,prange
@njit(parallel=True,cache=False)
def tire(T,N,O,V):
    r=np.zeros(len(V),np.uint8)
    for i in prange(len(V)):
        o,d=O[i],V[i]
        for t in range(len(T)):
            if N[t,0]*d[0]+N[t,1]*d[1]+N[t,2]*d[2]>=0: continue
            a=T[t,0];e=T[t,1]-a;f=T[t,2]-a;p=np.cross(d,f);q=(e*p).sum()
            if abs(q)<1e-12: continue
            s=o-a;u=(s*p).sum()/q
            if u<-1e-6 or u>1+1e-6: continue
            w=np.cross(s,e);v=(d*w).sum()/q
            if v<-1e-6 or u+v>1+1e-6 or (f*w).sum()/q<1e-4: continue
            r[i]=1;break
    return r
for R_ in A:
    R_+='/';f=R_+'entrepot_gf_cirque';j=json.load(open(f+'.json'))['assets']['entrepot_gf_cirque']['parts'];B=open(f+'.bin','rb').read();T=[];NN=[]
    for k in j['near']:
        t=place(B,k)[rangs(B,k)];T.append(t);v=lire(B,k,'r')[:,:3][rangs(B,k)].mean(1);n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);NN.append(n)
    T,N=np.concatenate(T),np.concatenate(NN);g=np.random.default_rng(3);O=[]
    for a in range(0,360,12):
        for s,z in((.45,1.6),(.7,.84+1.6),(.86,1.68+1.2),(.86,1.68+1.65)): O.append((17*s*np.cos(np.radians(a)),13*s*np.sin(np.radians(a)),z))
    n=1500;V=g.normal(size=(len(O)*n,3));V/=np.linalg.norm(V,axis=1)[:,None];V[:,2]=np.where(V[:,2]<-.35,-V[:,2],V[:,2]);O=np.repeat(np.array(O),n,0);r=tire(T,N,O,V)==0
    # ou sort le regard : hauteur au passage du mur (ellipse 17 x 13)
    X,Y=O[:,0]/16.9,O[:,1]/12.9;dx,dy=V[:,0]/16.9,V[:,1]/12.9;a=dx*dx+dy*dy;b=X*dx+Y*dy;c=X*X+Y*Y-1;t=(-b+np.sqrt(np.maximum(b*b-a*c,0)))/a;h=O[:,2]+V[:,2]*t;por=h<3.1;print(R_,'regards',len(V),'par les portes ou le bas',int((r&por).sum()),'; a travers la toile',int((r&~por).sum()),'; dont entre 3,1 et 3,6 m',int((r&~por&(h<3.6)).sum()));w=O+V*t[:,None];az=np.degrees(np.arctan2(w[:,1]/12.9,w[:,0]/16.9)).round(-1);print('   par direction (bas) :',dict(zip(*[x.tolist() for x in np.unique(az[r&por],return_counts=True)])));q=r&~por;print('   toile :',np.round(np.c_[az[q],h[q],V[q]],2)[:19].tolist())
