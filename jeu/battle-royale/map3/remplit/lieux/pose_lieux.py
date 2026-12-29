"""pose_lieux.py : def pose(X) pose les scenes de lieux_places.py. masques.npz (masque.py) = vraies collisions, chemins de bots, portes."""
import os,sys,math,json,numpy as np
D=os.path.dirname(os.path.abspath(__file__))+'/';sys.path.insert(0,D)
from lieux_places import P,Z,RES
from scipy.signal import fftconvolve;from scipy.ndimage import map_coordinates as mc
MUR,HAUT,BOT,PORTE,NOUS,PRIS=1,2,4,8,16,32
def points(X,n,x,y,t,m):
    a,b=X.DI[n][:2];u,v=np.meshgrid(np.linspace(a[0]-m,b[0]+m,int((b[0]-a[0]+2*m)/.2)+2),np.linspace(a[1]-m,b[1]+m,int((b[1]-a[1]+2*m)/.2)+2));c,s=math.cos(math.radians(t)),math.sin(math.radians(t));return np.c_[x+(u*c-v*s).ravel(),y+(u*s+v*c).ravel()]
def cases(p,L):
    cx,cy,r=L;return np.clip(((p[:,0]-cx+r)/RES).astype(int),0,int(2*r/RES)-1),np.clip(((p[:,1]-cy+r)/RES).astype(int),0,int(2*r/RES)-1)
def fond(X,L,M):
    """ajoute au masque la nature, les petits objets sans collision, l'eau, les voies et les objets des autres equipes ; rend (masque, eau)"""
    cx,cy,r=L;n=len(M);yy,xx=np.mgrid[0:n,0:n];x=cx-r+(xx+.5)*RES;y=cy-r+(yy+.5)*RES
    I,J=np.round(1280-y).astype(int),np.round(x+1280).astype(int);h=mc(X.H,[1280-y,x+1280],order=1);eau=(X.E[I,J]>h+.02)|(h<.5);q=X.TV.query(np.c_[x[::2,::2].ravel(),y[::2,::2].ravel()]);M[np.kron((q[0]-X.V[q[1],2]<.8).reshape(n//2,n//2),np.ones((2,2)))>0]|=PRIS
    for i,o in enumerate(X.O+[None]+X.neufs):
        if o is None: continue
        if i<len(X.O): R=1.1 if o[3].startswith(('arbre','sapin')) else min(o[2],2.) if o[3].startswith(('buisson','rocher','souche','lc_')) else .4
        else: R=o[2]*.85
        if abs(o[0]-cx)<r+R and abs(o[1]-cy)<r+R:
            i0,i1,j0,j1=[int(np.clip((v)/RES,0,n)) for v in(o[0]-R-cx+r,o[0]+R-cx+r+.5,o[1]-R-cy+r,o[1]+R-cy+r+.5)];M[j0:j1,i0:i1][np.hypot(x[j0:j1,i0:i1]-o[0],y[j0:j1,i0:i1]-o[1])<R]|=PRIS
    M[:2]=M[-2:]=PRIS;M[:,:2]=M[:,-2:]=PRIS;return M,eau,h
def scene(X,M,eau,h_,L,s):   # rien au plus pres : on tourne a tous les angles et on va 12 m plus loin
    return cherche(X,M,eau,h_,L,s) or cherche(X,M,eau,h_,L,(*s[:4],dict(s[4],libre=1,r=s[4].get('r',10)+12)),True)
def cherche(X,M,eau,h_,L,s,fin=False):
    """la place libre la plus proche du voeu : empreinte de toute la scene glissee sur le masque (corrélation), puis controle de la pente"""
    x,y,cap,O,k=s;r=k.get('r',10);cx,cy,R=L;n=len(M);w=int((r+9)/RES);ci,cj=int((x-cx+R)/RES),int((y-cy+R)/RES);a0,b0=max(0,ci-w),max(0,cj-w);F=M[b0:cj+w,a0:ci+w];E=eau[b0:cj+w,a0:ci+w];C=[]
    B=[((F&(MUR|HAUT|PORTE|NOUS|PRIS))>0)|(~E if k.get('eau') else E),(F&BOT)>0];yy,xx=np.mgrid[0:F.shape[0],0:F.shape[1]];dist=np.hypot(xx+a0-ci,yy+b0-cj)*RES
    for d in (range(0,180,15) if k.get('libre') else (0,12,-12,25,-25)):
        c,t=math.cos(math.radians(cap+d)),math.sin(math.radians(cap+d));lib=dist<=r
        for bad,tri in((B[0],lambda n:1),(B[1],lambda n:X.DI[n][1][2]>.42 and not k.get('eau'))):
            p=[points(X,n_,u*c-v*t,u*t+v*c,cap+d+g,.3) for n_,u,v,g in O if tri(n_)]
            if not p: continue
            p=np.unique(np.floor(np.concatenate(p)/RES).astype(int),axis=0);z=np.abs(p).max();K=np.zeros((2*z+1,2*z+1),'f4');K[z-p[:,1],z-p[:,0]]=1;G=np.pad(bad.astype('f4'),z,constant_values=1);lib&=np.round(fftconvolve(G,K,'valid'))<.5
        j,i=np.nonzero(lib);C+=[(dist[v,u]+abs(d)*.03,int(u),int(v),d) for v,u in zip(j,i)]
    C.sort();vu=set()
    for _,i,j,d in C:
        if (i//3,j//3,d) in vu: continue
        vu.add((i//3,j//3,d));px,py=cx-R+(i+a0+.5)*RES,cy-R+(j+b0+.5)*RES;c,t=math.cos(math.radians(cap+d)),math.sin(math.radians(cap+d));Q=[]
        for n_,u,v,g in O:
            q=(n_,float(px+u*c-v*t),float(py+u*t+v*c),float(cap+d+g));ii,jj=cases(points(X,*q,0),L);h=h_[jj,ii];a,b=float(h.min()),float(h.max());T=max(X.DI[n_][1][e]-X.DI[n_][0][e] for e in(0,1))
            if k.get('eau'): Q.append(q+(float(X.E[int(round(1280-py)),int(round(px+1280))])-.22,));continue
            if b-a>k.get('pente',min(.6,.12+.13*T)): break
            Q.append(q+(a+(b-a)*.15,))
        else:
            for n_,X_,Y_,g,z in Q: X.met(n_,X_,Y_,g,0,1,True,float(z));i,j=cases(points(X,n_,X_,Y_,g,0),L);M[j,i]|=NOUS
            return Q
    if fin: X.refus.append((O[0][0],round(x),round(y),'pente' if C else 'place'));return []
def pose(X,bilan=None):
    MM=np.load(D+'masques.npz')
    for l,S in P.items():
        M,eau,h=fond(X,Z[l],MM[l].copy());N=[(i,q) for i,s in enumerate(S) for q in scene(X,M,eau,h,Z[l],s)]
        if bilan is not None: bilan[l]=dict(M=M,N=N)
