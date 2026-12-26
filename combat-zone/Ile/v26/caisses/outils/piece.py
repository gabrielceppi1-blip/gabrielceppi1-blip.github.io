"""What stands in a house, floor by floor, on a grid of 2 cm: walls, furniture, doors, where one walks. Frame of the model: x, y, z up."""
import json,glob,math,os,re
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'plus26/';BEAU=S+'v15/donnees/beau/';P_=.02
_A=None
def modeles(D=D):
    """name → (asset, path of its .bin)"""
    global _A
    if _A is None:
        _A={}
        for f in sorted(glob.glob(D+'*.json'))+sorted(glob.glob(BEAU+'*.json')):
            if open(f,'rb').read(10)!=b'{"assets":':continue
            for k,a in json.load(open(f,encoding='utf8'))['assets'].items():_A.setdefault(k,(a,f[:-5]+'.bin'))
    return _A
_B={}
def octets(f):
    if f not in _B:
        if len(_B)>40:_B.clear()
        _B[f]=np.memmap(f,np.uint8,'r')
    return _B[f]
def col(k):
    a,f=modeles()[k];c=a.get('col') or {'n':0}
    if not c['n']:return np.zeros((0,3,3))
    return np.frombuffer(octets(f)[c['p']:c['p']+c['n']*36].tobytes(),'<f4').reshape(-1,3,3).astype(float)
def meuble(it):
    """Box of a piece of furniture of a house on the ground: corners, bottom, top. it: [piece,x,y,z,deg,sx,sy,sz]"""
    a=modeles().get(it[0])
    if not a:return None
    b=a[0].get('box') or None
    if not b:
        P=a[0]['parts'].get('near') or a[0]['parts'].get('meuble');b=[min(p['mn'][i] for p in P) for i in range(3)]+[max(p['mn'][i]+p['sz'][i] for p in P) for i in range(3)]
    g=math.radians(it[4]);c,s=math.cos(g),math.sin(g);return [(it[1]+(u*it[5])*c-(v*it[6])*s,it[2]+(u*it[5])*s+(v*it[6])*c) for u,v in((b[0],b[1]),(b[3],b[1]),(b[3],b[4]),(b[0],b[4]))],it[3]+b[2]*it[7],it[3]+b[5]*it[7]
def tranche(T,z):
    """Segments where the triangles cross the height z."""
    d=T[:,:,2]-z;k=((d>0).any(1))&((d<=0).any(1));T,d=T[k],d[k]
    if not len(T):return np.zeros((0,2,2))
    O=[]
    for i,j in((0,1),(1,2),(2,0)):
        a,b=d[:,i],d[:,j];x=(a>0)!=(b>0);t=np.where(x,a/np.where(x,a-b,1),0);O.append((x,T[:,i,:2]+t[:,None]*(T[:,j,:2]-T[:,i,:2])))
    X=np.stack([o[0] for o in O],1);Q=np.stack([o[1] for o in O],1);r=np.zeros((len(T),2,2))
    for n in range(len(T)):
        w=np.nonzero(X[n])[0]
        if len(w)>=2:r[n]=Q[n][w[:2]]
    return r
class Etage:
    """One floor of a model at height z."""
    H=(.12,.25,.4,.55,.7,.9,1.1,1.35,1.6,1.85)
    def __init__(s,k,z,T=None,sauf=None):
        a=modeles()[k][0];T=col(k) if T is None else T;s.k,s.z=k,z;s.T=T[(T[:,:,2].max(1)>z-1.2)&(T[:,:,2].min(1)<z+2.3)];m=s.T.reshape(-1,3) if len(s.T) else np.zeros((1,3));s.x0,s.y0=m[:,0].min()-.6,m[:,1].min()-.6;s.nx,s.ny=int((m[:,0].max()+.6-s.x0)/P_)+2,int((m[:,1].max()+.6-s.y0)/P_)+2
        s.seg={h:tranche(s.T,z+h) for h in s.H};s.O={h:s.trace(s.seg[h]) for h in s.H}
    def px(s,q):return ((q[...,0]-s.x0)/P_,(q[...,1]-s.y0)/P_)
    def trace(s,L):
        im=Image.new('1',(s.nx,s.ny));d=ImageDraw.Draw(im)
        for a,b in L:d.line([((a[0]-s.x0)/P_,(a[1]-s.y0)/P_),((b[0]-s.x0)/P_,(b[1]-s.y0)/P_)],fill=1)
        return np.asarray(im).copy()
    def poly(s,Q):
        im=Image.new('1',(s.nx,s.ny));ImageDraw.Draw(im).polygon([((q[0]-s.x0)/P_,(q[1]-s.y0)/P_) for q in Q],fill=1);return np.asarray(im)
    def sol(s):
        """Height of the ground under the feet, from z+.5 down (nan: none)."""
        T=s.T;n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);l=np.linalg.norm(n,axis=1);k=(np.abs(n[:,2])>.7*np.maximum(l,1e-9))&(T[:,:,2].min(1)<s.z+.5)&(T[:,:,2].max(1)>s.z-1.2);F=np.full((s.ny,s.nx),-99.);
        for t in T[k][np.argsort(T[k][:,:,2].max(1))]:
            x=(t[:,0]-s.x0)/P_;y=(t[:,1]-s.y0)/P_;i0,i1=max(0,int(x.min())),min(s.nx-1,int(x.max())+1);j0,j1=max(0,int(y.min())),min(s.ny-1,int(y.max())+1)
            if i1<i0 or j1<j0:continue
            im=Image.new('1',(i1-i0+1,j1-j0+1));ImageDraw.Draw(im).polygon([(a-i0,b-j0) for a,b in zip(x,y)],fill=1,outline=1);M=np.asarray(im)
            v0,v1=t[1]-t[0],t[2]-t[0];nn=np.cross(v0,v1);Y,X=np.mgrid[j0:j1+1,i0:i1+1];Zp=t[0,2]-(nn[0]*(X*P_+s.x0-t[0,0])+nn[1]*(Y*P_+s.y0-t[0,1]))/nn[2];c=np.s_[j0:j1+1,i0:i1+1];Zp=np.clip(Zp,t[:,2].min(),t[:,2].max());F[c]=np.where(M&(Zp<s.z+.5),np.maximum(F[c],Zp),F[c])
        return F
    def a(s,x,y):return int(round((y-s.y0)/P_)),int(round((x-s.x0)/P_))
