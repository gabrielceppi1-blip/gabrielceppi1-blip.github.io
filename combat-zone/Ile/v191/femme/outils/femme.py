"""The woman of the menus, all her triangles. Body: the uniform, the gloves and the boots of the man's base, at her own proportions; plate carrier, belt, pouches, radio and helmet: the kit m_18; face: m_1; hair: n_11. Same rest pose and same bones as the bodies of the menus. Writes src/femme.npz (space of the bind pose, then the rest of the menus)."""
import sys,os,json,time; S='/tmp/claude-0/s/676820219990/scratchpad/v191/'; O=S+'femme/'; sys.path.insert(0,O+'outils'); sys.path.insert(0,S+'corps/outils')
import numpy as np, scipy.ndimage as nd
from PIL import Image
from gl import G,ecrit,composantes,TOUR,unit
import parts as PA
import bpy
from mathutils.bvhtree import BVHTree
from mathutils import Vector
from scipy.spatial import cKDTree
t0=time.time(); dis=lambda *a:print('%3.0f s'%(time.time()-t0),*a,flush=True)
NOMS=PA.NOMS+['cheveux','cils']
ss=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
def courbe(L): L=np.array(L,float); return lambda y:np.interp(y,L[:,0],L[:,1])
CX=.02  # the middle of the base
ECH=.95 # her height against the man's
# ---------- Her proportions ----------
SX=courbe([(.80,.88),(.89,.84),(.97,.78),(1.05,.74),(1.12,.80),(1.19,.75),(1.25,.75),(1.31,.765),(1.37,.80),(1.43,.84),(1.49,.86),(1.55,.86)])
SZ=courbe([(.80,.86),(.89,.79),(.97,.76),(1.05,.755),(1.12,.82),(1.19,.745),(1.25,.755),(1.31,.79),(1.37,.80),(1.43,.86),(1.49,.88),(1.55,.88)])
ZC=courbe([(.80,.006),(1.05,.0),(1.25,.012),(1.40,.024),(1.55,.050)])
def tronc(P):
    y=P[:,1]; Q=P.copy(); Q[:,0]=CX+(P[:,0]-CX)*SX(y); z=ZC(y); Q[:,2]=z+(P[:,2]-z)*SZ(y)-.004*ss(y,1.2,1.3)
    # a chest under the cloth: two soft shapes that meet, as a plate carrier presses them
    x=Q[:,0]-CX; f=ss(-Q[:,2],.02,.09); b=np.exp(-((y-1.300)/.055)**2)*(np.exp(-((abs(x)-.062)/.052)**2)); Q[:,2]-=.020*b*f; return Q
def corps():
    V,F0,F1,nm,PAR,Hd,part,_=PA.lit(); m={n:i for i,n in enumerate(nm)}; P=V[:,:3]; W=np.zeros((len(V),len(nm)))
    for k in range(4): np.add.at(W,(np.arange(len(V)),V[:,8+k].astype(int)),V[:,12+k])
    W/=np.maximum(1e-9,W.sum(1,keepdims=True)); hd=Hd.copy(); keep=np.isin(part,[0,2,3])
    # each bone: where it goes, how it is made thinner across and along
    n=len(nm); A=np.tile(np.eye(3),(n,1,1)); B=hd.copy(); fam={}
    def os_(i,j,rad,lon): d=unit(hd[j]-hd[i]); return np.outer(d,d)*lon+(np.eye(3)-np.outer(d,d))*rad
    NX={'Shoulder':'Arm','Arm':'ForeArm','ForeArm':'Hand','UpLeg':'Leg','Leg':'Foot'}; mil=np.array([CX,0,0])
    for s,g in(('Left',-1),('Right',1)):
        sh,ar,fo,ha,ul,le,ft,to=(m[s+x] for x in('Shoulder','Arm','ForeArm','Hand','UpLeg','Leg','Foot','ToeBase'))
        B[sh]=hd[sh]*[1,1,1]; B[sh][0]=CX+(hd[sh][0]-CX)*.88
        B[ar]=hd[ar].copy(); B[ar][0]=CX+g*.157; B[ar][1]-=.004
        A[ar]=os_(ar,fo,.80,.955); B[fo]=B[ar]+(hd[fo]-hd[ar])*.955; A[fo]=os_(fo,ha,.80,.955); B[ha]=B[fo]+(hd[ha]-hd[fo])*.955
        A[sh]=np.diag([.80,.90,.80])
        for x in nm:
            if x.startswith(s+'Hand'): i=m[x]; A[i]=np.eye(3)*.865; B[i]=B[ha]+(hd[i]-hd[ha])*.865
        B[ul][0]=CX+g*.103; A[ul]=os_(ul,le,.865,1.); B[le]=hd[le].copy(); B[le][0]=CX+g*.140; A[le]=os_(le,ft,.83,1.); B[ft]=hd[ft].copy(); B[ft][0]=CX+g*.166; A[ft]=np.diag([.86,.90,.90]); A[to]=A[ft]; B[to]=B[ft]+A[ft]@(hd[to]-hd[ft])
    # trunk: by the height; limbs: by their bones
    T=[m[x] for x in('Hips','Spine','Spine1','Neck','Head')]; q=np.where(keep)[0]; Pq=P[q]; Wq=W[q]; tr=Wq[:,T].sum(1); L=[i for i in range(n) if i not in T]; Q=tronc(Pq)*tr[:,None]
    for i in L:
        w=Wq[:,i]; k=w>1e-5
        if k.any(): Q[k]+=w[k,None]*((Pq[k]-hd[i])@A[i].T+B[i])
    Bt=tronc(hd)
    for s in('Left','Right'): B[m[s+'Shoulder']][1]=B[m[s+'Arm']][1]+.0245; B[m[s+'Shoulder']][2]=B[m[s+'Arm']][2]-.002  # her collarbone lies as the one of the menus: the seam of the shoulder stays down
    for i in T: B[i]=Bt[i]*[0,1,0]+[CX,0,0]+[0,0,1]*Bt[i]
    N=V[q,3:6]; f=F0[keep[F0[:,0]]]; mp=-np.ones(len(V),int); mp[q]=np.arange(len(q)); f=mp[f]; return Q,normales(Q,f,N),V[q,6:8],f,Wq,part[q],V[q,17],B,nm,PAR
def normales(P,F,N0):
    """The normals again after the change of shape: the old smooth ones turned as the surface turned."""
    fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]); k=np.unique(np.round(np.hstack([P*2e4,N0*8])).astype(int),axis=0,return_inverse=True)[1].reshape(-1); M=np.zeros((k.max()+1,3)); [np.add.at(M,k[F[:,j]],fn) for j in range(3)]; M=unit(M[k]); s=np.sign((M*N0).sum(1)); return unit(M*np.where(s==0,1,s)[:,None])
# ---------- The kit ----------
_k=None
def kit(k):
    global _k
    if _k is None: g=G(S+'bases/m_18/scene.gltf'); _k=(g,g.prims())
    g,L=_k; p=L[k]; P,N=g.monde(p); return P*TOUR,N*TOUR,p['U'],p['F'],p['mat']
def pose(k,c,s,r=(0,0,0),au=None):
    """A piece of the kit: its middle at c, size s (number or three), turned by r degrees (x, y, z). au: which point of its box is put at c (0..1)."""
    P,N,U,F,mt=kit(k); lo,hi=P.min(0),P.max(0); a=np.array(au if au is not None else (.5,.5,.5)); P=(P-(lo+(hi-lo)*a))*np.array(s); N=unit(N/np.array(s)); R=np.eye(3)
    for ax,t in zip(np.eye(3),np.radians(r)): K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); R=(np.eye(3)+np.sin(t)*K+(1-np.cos(t))*K@K)@R
    return P@R.T+np.array(c),N@R.T,U,F,mt
def lisse(P,F):
    fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]); k=np.unique(np.round(P*1e5).astype(int),axis=0,return_inverse=True)[1].reshape(-1); M=np.zeros((k.max()+1,3)); [np.add.at(M,k[F[:,j]],fn) for j in range(3)]; return unit(M[k])
def tourne(N,P0,P1,F):
    """The normals of the author (his relief is baked on them), turned as the surface turned between P0 and P1."""
    a,b=lisse(P0,F),lisse(P1,F); v=np.cross(a,b); c=(a*b).sum(1); x=np.cross(v,N); return unit(N+x+np.cross(v,x)/np.maximum(.05,1+c)[:,None])
# ---------- What she wears over the uniform ----------
class Surface:
    def __init__(s,P,F): s.P=P; s.F=F; s.t=BVHTree.FromPolygons(P.tolist(),F.tolist())
    def loin(s,Q):
        """Signed distance to the cloth (outside > 0) and the direction out."""
        d=np.zeros(len(Q)); n=np.zeros((len(Q),3))
        for i,q in enumerate(Q): c,nn,_,e=s.t.find_nearest(Vector(q)); v=q-np.array(c); nn=np.array(nn); d[i]=e*(1 if v@nn>=0 else -1); n[i]=nn
        return d,n
def colle(P,s,e=.004,k=24,tour=2,rayon=.02,serre=0):
    """Pushes a piece out of the cloth, softly: what stands beside a point that is pushed is pushed too."""
    P=P.copy()
    if k>=60:  # thick things made of layers: the whole thickness goes with the point that is pushed most
        for _ in range(tour):
            d,n=s.loin(P); m=np.maximum(0,e-d); dd,i=cKDTree(P).query(P,k=k); w=np.exp(-(dd/rayon)**2); f=(m[i]*w).max(1); q=unit((n[i]*w[...,None]).sum(1)); P+=q*f[:,None]
        for _ in range(serre):  # and pulled in where it floats: by what separates its nearest layer from the cloth
            d,n=s.loin(P); T_=cKDTree(P); dd,i=T_.query(P,k=min(len(P),420),distance_upper_bound=.045); D=np.append(d,9.)[np.minimum(i,len(P))]; m=np.maximum(0,D.min(1)-e); i=np.minimum(i,len(P)-1); w=np.exp(-(np.where(np.isfinite(dd),dd,9)/.025)**2); m=(m[i]*w).sum(1)/w.sum(1); q=unit((n[i]*w[...,None]).sum(1)); P-=q*(m*.85)[:,None]
        return P
    for _ in range(tour):
        d,n=s.loin(P); m=np.maximum(0,e-d)[:,None]*n; t=cKDTree(P); dd,i=t.query(P,k=k); w=np.exp(-(dd/rayon)**2); f=(m[i]*w[...,None]).sum(1)/w.sum(1)[:,None]; g=np.linalg.norm(m,axis=1)>np.linalg.norm(f,axis=1); f[g]=m[g]; P+=f
    return P
def gilet(corps_P,corps_F):
    """Plate carrier, belt, pouches: [(P,N,U,F,mat,k,rigid)]"""
    s=Surface(corps_P,corps_F); R=[]
    P,N,U,F,mt=kit(2); lo,hi=P.min(0),P.max(0); X=P-[(lo[0]+hi[0])/2,0,0]; x,y,z=X.T; ax=abs(x); lx=np.where(ax>.62,.62+(ax-.62)*.55,ax); hx=.200-.040*ss(y,1.35,2.05); px=np.sign(x)*lx*hx
    py=1.093+(y-.133)*.200; pz=.010+z*.206
    # the front plate follows the chest: forward where it is, a little in at the waist
    av=ss(-z,.2,.5); pz=pz-.019*ss(z,.2,.5); pz=pz-av*(.010*np.exp(-((py-1.305)/.07)**2)-.010*ss(1.20-py,0,.11)); Q=np.stack([px+CX,py,pz],1); Q=colle(Q,s,.0035,k=70,rayon=.03); dis('porte-plaques',Q.min(0).round(3),Q.max(0).round(3)); R.append((Q,tourne(N,P*[1,1,1.03],Q,F),U,F,mt,2,0)); face=Surface(Q,F)
    # belt
    P,N,U,F,mt=kit(22); lo,hi=P.min(0),P.max(0); c=(lo+hi)/2; Q=(P-c)*[.170,.150,.162]+[CX,.985,.012]; Q=colle(Q,s,.0030,k=90,rayon=.03,serre=3); R.append((Q,tourne(N,P*[1,.9,1],Q,F),U,F,mt,22,0)); dis('ceinture',Q.min(0).round(3),Q.max(0).round(3)); cein=Surface(Q,F)
    def pose_sur(k,c,ech,r,surf,vers,e=.001):
        """Lays a piece on a surface: vers = the direction in which it is pressed."""
        P,N,U,F,mt=pose(k,c,ech,r); v=np.array(vers,float); d=9
        for p in P[::3]:
            h=surf.t.ray_cast(Vector(p-v*.3),Vector(v),1)
            if h[0] is not None: d=min(d,(np.array(h[0])-p)@v)
        if d<9: P=P+v*(d-e)
        R.append((P,N,U,F,mt,k,1)); return P
    for x in(-.0815,0,.0815): pose_sur(5,(CX+x,1.188,-.25),(.163,.150,.160),(0,-x*70,0),face,(0,0,1),.006)
    pose_sur(6,(CX-.098,1.262,.35),(.118,.128,.125),(0,180,0),face,(0,0,-1),.004)      # radio, at her back on the left: nothing under the arms
    pose_sur(7,(CX+.082,.966,.35),(.140,.128,.150),(0,180,0),cein,(0,0,-1),.004)     # pouches behind, on the belt: nothing under the hands
    pose_sur(4,(CX-.078,.962,.35),(.150,.118,.150),(0,180,0),cein,(0,0,-1),.004)
    pose_sur(16,(CX,1.250,.35),(.150,.150,.150),(0,180,0),face,(0,0,-1),.004)         # water, on the back
    return R,s
# ---------- The head ----------
EH=.00189; OE=np.array([0,400.47,149.77]); OG=np.array([CX,1.690,-.075])  # one unit of m_1; the middle of her eyes there, and here
def tete():
    d=np.load(O+'src/m1.npz'); R={}
    for n in('Head','Eye','EyeScleraReflect','MeniscusEyeSpec','Eyelashes','Mouth','Hair'):
        P,N,U,F=(d[f'{n}_{c}'] for c in 'PNUF'); R[n]=((P-OE)*TOUR*EH+OG,N*TOUR,U,F)
    return R
def casque(c=(0,1.708,-.004),e=(.192,.192,.192),r=(0,0,0)):
    P,N,U,F,mt=kit(18); lo,hi=P.min(0),P.max(0); a=(lo+hi)/2; Q=(P-a)*np.array(e); 
    if r[0]: t=np.radians(r[0]); K=np.array([[1,0,0],[0,np.cos(t),-np.sin(t)],[0,np.sin(t),np.cos(t)]]); Q=Q@K.T; N=N@K.T
    return Q+np.array(c)+[CX,0,0],N,U,F,mt
