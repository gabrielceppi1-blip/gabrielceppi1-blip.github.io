"""equip.py h|f : our own gear, shaped on the base and its clothes: each thing is a piece of the wardrobe, garde/<piece>_<s>.npz : P,F(tri),W(52),zone(per point: tint zone 0..7),dur(per point: 0 cloth 1 webbing 2 hard shell 3 rubber 4 metal)"""
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v25/corps/outils')
import mh,numpy as np,time
from scipy.spatial import cKDTree,ConvexHull
from scipy.ndimage import gaussian_filter
from scipy.interpolate import RegularGridInterpolator as RGI
import bpy
from mathutils.bvhtree import BVHTree
from mathutils import Vector
n1=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-12)
class Atelier:
    def __init__(o,s):
        o.s=s;b=np.load(mh.C+f'sortie/base_{s}.npz');o.V,o.W=b['V'],b['W'];o.OS=list(b['os']);o.J=dict(zip(b['os'],b['J']));o.B=o.V[:mh.NB];o.WB=o.W[:mh.NB];o.kc=cKDTree(o.B)
        o.hab={n:np.load(mh.C+f'garde/{n}_{s}.npz') for n in('chemise','pantalon')};o.k=o.B[:,1].max()/1.82;o.out={}
        o.BF=np.array([mh.BF[i] for i in mh.BODY])
    def w(o,P,k=8): d,i=o.kc.query(P,k=k);w=1/(d+.004)**2;w/=w.sum(1,keepdims=True);return (o.WB[i]*w[:,:,None]).sum(1)
    def rigide(o,n,d): W=np.zeros((n,len(o.OS)));[W.__setitem__((slice(None),o.OS.index(b)),v) for b,v in d.items()];return W
class Tour:
    """a round surface about a line (torso, leg, neck, arm): S(angle, along) from the convex outline of the points, so that what is laid on it bridges the hollows"""
    def __init__(o,P,a,b,front,n=96,m=40,h=.016,lisse=(1.2,2.),creux=0.):
        o.a,o.b=np.array(a,float),np.array(b,float);o.l=np.linalg.norm(o.b-o.a);o.d=(o.b-o.a)/o.l;f=np.array(front,float);f=n1(f-o.d*(f@o.d));o.f=f;o.g=np.cross(o.d,f) # angle 0 = front, + = towards the left of the person when the line goes up
        t=(P-o.a)@o.d;q=P-o.a-t[:,None]*o.d;X=np.stack([q@o.f,q@o.g],1);TT=np.linspace(-.02,o.l+.02,m);A=np.linspace(-np.pi,np.pi,n,endpoint=False);R=np.zeros((m,n));last=None
        for i,tt in enumerate(TT):
            k=abs(t-tt)<h
            if k.sum()<8: R[i]=np.nan;continue
            x=X[k]
            try: H=ConvexHull(x)
            except Exception: R[i]=np.nan;continue
            e=H.equations;D=np.stack([np.cos(A),np.sin(A)],1);den=D@e[:,:2].T;r=np.where(den>1e-9,-e[:,2]/np.where(den>1e-9,den,1),9).min(1);R[i]=r
        ok=~np.isnan(R[:,0]);md=np.nanmedian(R,1,keepdims=True);R=np.clip(R,md*.35,md*1.9);R=np.stack([np.interp(TT,TT[ok],R[ok,j]) for j in range(n)],1);R=gaussian_filter(np.pad(R,((0,0),(12,12)),mode='wrap'),(lisse[0],lisse[1]),mode='nearest')[:,12:-12]
        o.R=RGI((TT,np.r_[A,np.pi]),np.c_[R,R[:,:1]],bounds_error=False,fill_value=None)
    def r(o,t,a): a=(np.asarray(a)+np.pi)%(2*np.pi)-np.pi;return o.R(np.stack(np.broadcast_arrays(np.asarray(t,float),a),-1))
    def pt(o,t,a,h=0):
        r=o.r(t,a)+h;return o.a+np.asarray(t)[...,None]*o.d+(r*np.cos(a))[...,None]*o.f+(r*np.sin(a))[...,None]*o.g
    def nor(o,t,a): e=.01;u=o.pt(t,a+e)-o.pt(t,a-e);v=o.pt(t+e,a)-o.pt(t-e,a);return n1(np.cross(u,v))*1.
    def pose(o,L,t0,a0,h0=0,roul=0):
        """L: local points (across to the left, up, out) in metres -> on the surface, at height t0 and angle a0"""
        c,s=np.cos(roul),np.sin(roul);x=L[:,0]*c-L[:,1]*s;y=L[:,0]*s+L[:,1]*c;r0=float(np.ravel(o.r(np.array([t0]),np.array([a0])))[0])+h0;t=t0+y;a=a0+x/r0;S=o.pt(t,a);N=o.nor(t,a);N=N*np.sign((N*(S-(o.a+t[:,None]*o.d))).sum(1,keepdims=True));return S+N*(L[:,2]+h0)[:,None]
def axe(h,r,k,pl): # samples along one side: round ends, flat middle
    q=np.linspace(0,np.pi/2,k+1);e=-(h-r)-r*np.cos(q);m=np.linspace(-(h-r),h-r,pl+1)[1:-1] if h>r else [];return np.unique(np.round(np.r_[e,m,-e],7))
def boite(w,h,d,r=.004,k=2,pl=(4,4,1),bombe=0.,trap=0.,coin=0.):
    """a round-edged box: across w, up h, out d (its back at 0). bombe: swells outside; trap: narrower at the top; coin: cut upper corners"""
    H=np.array([w,h,d])/2;r=min(r,H.min()*.98);ax=[axe(H[i],r,k,pl[i]) for i in range(3)];P=[];F=[];
    for i in range(3):
        j,l=(i+1)%3,(i+2)%3
        for sg in(-1,1):
            A,B=np.meshgrid(ax[j],ax[l],indexing='ij');q=np.zeros(A.shape+(3,));q[...,j]=A;q[...,l]=B;q[...,i]=sg*H[i];b=len(P) and sum(len(p) for p in P);na,nb=A.shape;I=np.arange(na*nb).reshape(na,nb)+(b or 0);f=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4);F.append(f if sg>0 else f[:,::-1]);P.append(q.reshape(-1,3))
    P=np.concatenate(P);F=np.concatenate(F);c=np.clip(P,-(H-r),H-r);v=P-c;P=c+n1(v)*r*(np.linalg.norm(v,axis=1,keepdims=True)>1e-9);u,i=np.unique(np.round(P,6),axis=0,return_inverse=True);F=i.reshape(-1)[F];P=u
    x,y=P[:,0]/H[0],P[:,1]/H[1];z=P[:,2]+H[2];z=z+bombe*(1-np.clip(x,-1,1)**2)*(1-np.clip(y,-1,1)**4)*(z/d);X=P[:,0]*(1-trap*(y+1)/2)
    if coin: lim=np.minimum(1,1-coin*np.clip((y-.35)/.65,0,1)**1.3);X=X*lim
    return np.stack([X,P[:,1],z],1),tri(F)
def tri(F): F=np.asarray(F);F=np.vstack([F[:,[0,1,2]],F[:,[0,2,3]]]);return F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])]
def bande(L,Nn,w,e,k=2):
    """a strap along the points L (normals Nn), width w (number or list), thickness e"""
    L,Nn=np.asarray(L,float),n1(np.asarray(Nn,float));m=len(L);t=n1(np.gradient(L,axis=0));b=n1(np.cross(Nn,t));w=np.broadcast_to(w,m);xs=np.r_[-1,-.92,-.5,0,.5,.92,1];top=[(x,1. if abs(x)<.95 else .45) for x in xs];sec=top+[(1,0),(0,0),(-1,0)];P=np.concatenate([[L[i]+b[i]*x*w[i]/2+Nn[i]*e*y for x,y in sec] for i in range(m)]);q=len(sec);F=[[i*q+j,i*q+(j+1)%q,(i+1)*q+(j+1)%q,(i+1)*q+j] for i in range(m-1) for j in range(q)];F+=[[0+0,0+j+1,0+j,0+0] for j in range(1,q-1)];z=(m-1)*q;F=tri(np.array(F));cap=[[z,z+j,z+j+1] for j in range(1,q-1)];return P,np.vstack([F,cap])
def tube(L,r,k=8):
    L=np.asarray(L,float);m=len(L);t=n1(np.gradient(L,axis=0));r=np.broadcast_to(r,m);u=n1(np.cross(t,[.31,.2,.9]));v=np.cross(t,u);a=np.arange(k)*2*np.pi/k;P=np.concatenate([L[i]+r[i]*(np.cos(a)[:,None]*u[i]+np.sin(a)[:,None]*v[i]) for i in range(m)]);F=[[i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j] for i in range(m-1) for j in range(k)];z=(m-1)*k;return P,np.vstack([tri(np.array(F)),[[0,j+1,j] for j in range(1,k-1)],[[z,z+j,z+j+1] for j in range(1,k-1)]])
class Piece:
    def __init__(o): o.P=[];o.F=[];o.W=[];o.Z=[];o.D=[];o.n=0
    def met(o,P,F,W,zone,dur): F=np.asarray(F);o.P.append(P);o.F.append(F+o.n);o.W.append(W);o.Z.append(np.full(len(P),zone));o.D.append(np.full(len(P),dur));o.n+=len(P)
    def fin(o,nom,s,**k):
        P,F,W=np.concatenate(o.P),np.concatenate(o.F),np.concatenate(o.W)
        # outside is outside: each shell turned by its volume
        import scipy.sparse as sp;from scipy.sparse.csgraph import connected_components as cc
        e=np.vstack([F[:,[0,1]],F[:,[1,2]]]);_,l=cc(sp.coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(len(P),)*2),directed=False);lf=l[F[:,0]];c=np.zeros((l.max()+1,3));ct=np.bincount(l);[c.__setitem__((slice(None),i),np.bincount(l,P[:,i])/ct) for i in range(3)];q=P[F]-c[lf][:,None];vol=np.bincount(lf,(q[:,0]*np.cross(q[:,1],q[:,2])).sum(1),len(c));F=np.where((vol[lf]<0)[:,None],F[:,::-1],F) if not k.get('sens') else F
        np.savez_compressed(mh.C+f'garde/{nom}_{s}.npz',P=P,F=F,W=W/W.sum(1,keepdims=True),zone=np.concatenate(o.Z),dur=np.concatenate(o.D));print(nom,s,len(F),'triangles',P.min(0).round(2),P.max(0).round(2),flush=True)
