"""grille.py : un batiment pose -> cube de petites cases (tout ce qui est solide autour, sol compris), puis ses niveaux plats : piece, balcon, toit. Sert a cuire.py et controle.py."""
import json,glob,os,math,sys,numpy as np
from scipy import ndimage as nd
from scipy.spatial import cKDTree
from numba import njit
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';ICI=S+'remplit/vie4/';ES=os.environ.get('ESS',ICI+'essai/');PR=S+'final/etat/pret/'
CEL,DZ,MG=.1,.2,2.6
C=json.load(open(ES+'pret/m2_carte.json'));D=json.load(open(ES+'data/m2_placements.json'));H=np.load(S+'serre/sol_neuf.npz')['H'].astype('f8')
KIT={}
for f in sorted(glob.glob(S+'*/pret/*.json'))+sorted(glob.glob(S+'remplit/*/pret/*.json'))+sorted(glob.glob(PR+'*.json')):
    try: j=json.load(open(f))
    except Exception: continue
    if isinstance(j,dict) and 'assets' in j and os.path.exists(f[:-5]+'.bin'):
        for n in j['assets']: KIT[n]=(f[:-5]+'.bin',j['assets'][n])
DI={}
for f in('plein/dims.json','remplit/modeles/dims_rp.json','remplit/idees/dims_id.json','remplit/modeles2/dims_nu.json'):
    if os.path.exists(S+f): DI.update(json.load(open(S+f)))
_c={}
def col(n):
    if n not in _c:
        c=KIT[n][1].get('col') if n in KIT else None
        if c and c['n']:
            with open(KIT[n][0],'rb') as f: f.seek(c['p']);b=f.read(c['n']*36);_c[n]=np.frombuffer(b,'<f4').reshape(-1,3,3).astype('f8') if len(b)==c['n']*36 else (print('COLLISION TRONQUEE',n,KIT[n][0]) or np.zeros((0,3,3)))
        else: _c[n]=np.zeros((0,3,3))
    return _c[n]
INST=[(n,q,i) for n,l in C['inst'].items() for i,q in enumerate(l) if q[2]>-100]
XY=np.array([q[:2] for _,q,_ in INST]);ec=lambda q:(q[4] or 1) if len(q)>4 else 1
def rayon(n):
    b=DI[n][:2] if n in DI else [KIT[n][1]['taille'][:3],KIT[n][1]['taille'][3:]] if n in KIT and 'taille' in KIT[n][1] else [[9,9,0]]*2
    return float(np.hypot(*np.abs(np.array(b)[:,:2]).max(0)))
_r={n:rayon(n) for n in C['inst']};RA=np.array([_r[n]*ec(q) for n,q,_ in INST]);TX=cKDTree(XY)
GR=RA>12;IG=np.nonzero(GR)[0]
def voisins(x,y,r):
    k=TX.query_ball_point((x,y),r+12);k=set(i for i in k if math.hypot(XY[i,0]-x,XY[i,1]-y)<r+RA[i]);k|=set(IG[np.hypot(XY[IG,0]-x,XY[IG,1]-y)<r+RA[IG]]);return sorted(k)
def loc(P,b):
    """monde -> repere du batiment"""
    g=math.radians(b[3]);c,s=math.cos(g),math.sin(g);x,y=P[...,0]-b[0],P[...,1]-b[1];return np.stack([x*c+y*s,-x*s+y*c,P[...,2]-b[2]],-1)
def monde(u,v,b):
    g=math.radians(b[3]);c,s=math.cos(g),math.sin(g);return b[0]+u*c-v*s,b[1]+u*s+v*c
def tourne(T,q):
    g=math.radians(q[3]);c,s=math.cos(g),math.sin(g);e=(q[4] or 1) if len(q)>4 else 1;return np.stack([(T[...,0]*c-T[...,1]*s)*e+q[0],(T[...,0]*s+T[...,1]*c)*e+q[1],T[...,2]*e+q[2]],-1)
@njit(cache=True)
def remplit(T,A,Z,o,cel,dz,plat):
    """echantillonne chaque triangle tous les 7 cm : A = case solide, Z = hauteur exacte des surfaces plates"""
    nx,ny,nz=A.shape
    for t in range(len(T)):
        a,b,c=T[t,0],T[t,1],T[t,2];u,v=b-a,c-a
        n0=u[1]*v[2]-u[2]*v[1];n1=u[2]*v[0]-u[0]*v[2];n2=u[0]*v[1]-u[1]*v[0];l=(n0*n0+n1*n1+n2*n2)**.5
        if l<1e-9: continue
        f=abs(n2)/l>plat;m=int(max((u*u).sum()**.5,(v*v).sum()**.5,((u-v)**2).sum()**.5)/.07)+1
        for i in range(m+1):
            for j in range(m+1-i):
                x=a[0]+(u[0]*i+v[0]*j)/m;y=a[1]+(u[1]*i+v[1]*j)/m;z=a[2]+(u[2]*i+v[2]*j)/m
                p=int((x-o[0])/cel);q=int((y-o[1])/cel);r=int((z-o[2])/dz)
                if p<0 or q<0 or r<0 or p>=nx or q>=ny or r>=nz or x<o[0] or y<o[1] or z<o[2]: continue
                A[p,q,r]=1
                if f and z>Z[p,q,r]: Z[p,q,r]=z
@njit(cache=True)
def colonnes(A,Z,o2,dz,h):
    """tous les sols : (i,j,z,hauteur libre)"""
    nx,ny,nz=A.shape;R=[(0,0,0.,0.)]
    for i in range(nx):
        for j in range(ny):
            haut=1e9
            for k in range(nz-1,-1,-1):
                z=Z[i,j,k]
                if z>-1e8 and haut-z>=h: R.append((i,j,z,min(haut-z,99.)))
                if A[i,j,k]: haut=o2+k*dz
    return R[1:]
@njit(cache=True)
def rayons(W,I,J,N,cel,R):
    """part des N directions qui butent sur du solide a moins de R metres"""
    o=np.zeros(len(I));nx,ny=W.shape;m=int(R/cel)
    for t in range(len(I)):
        for a in range(N):
            c=math.cos(2*math.pi*a/N);s=math.sin(2*math.pi*a/N)
            for r in range(1,m):
                p=int(I[t]+.5+c*r);q=int(J[t]+.5+s*r)
                if p<0 or q<0 or p>=nx or q>=ny: break
                if W[p,q]: o[t]+=1;break
    return o/N
def sol(x,y): return nd.map_coordinates(H,[1280-np.asarray(y),np.asarray(x)+1280],order=1)
def disque(r): m=int(r/CEL+.5);g=np.mgrid[-m:m+1,-m:m+1];return (g**2).sum(0)<=(r/CEL)**2+.1
def dilate(M,r):
    if not M.any(): return M
    return nd.distance_transform_edt(~M)*CEL<=r
class Bat:
    def __init__(s,n,q):
        s.n,s.q=n,q;t=KIT[n][1]['taille'];s.t=t;s.o=np.array([t[0]-MG,t[1]-MG,max(t[2],-7)-.4]);d=np.array([t[3]+MG,t[4]+MG,t[5]+5.])-s.o
        s.dim=(int(d[0]/CEL)+1,int(d[1]/CEL)+1,int(d[2]/DZ)+1);s.A=np.zeros(s.dim,'u1');s.Z=np.full(s.dim,-1e9,'f4')
        cx,cy=monde((t[0]+t[3])/2,(t[1]+t[4])/2,q);r=math.hypot(t[3]-t[0]+2*MG,t[4]-t[1]+2*MG)/2;s.V=voisins(cx,cy,r);s.moi=None
        T=[]
        for k in s.V:
            m,p,_=INST[k]
            if p is q: s.moi=k;continue
            c=col(m)
            if len(c): T.append(loc(tourne(c,p),q))
        s.rampe=None;moi=loc(tourne(col(n),q),q);remplit(moi,s.A,s.Z,s.o,CEL,DZ,.985)
        no=np.cross(moi[:,1]-moi[:,0],moi[:,2]-moi[:,0]);l=np.linalg.norm(no,axis=1);w=l>1e-9;nz=np.abs(no[:,2])/np.maximum(l,1e-9);R=moi[w&(nz>.45)&(nz<.97)]
        s.R=np.zeros((0,3))
        if len(R): a=np.zeros(s.dim,'u1');z=np.full(s.dim,-1e9,'f4');remplit(R,a,z,s.o,CEL,DZ,.4);i=np.argwhere(z>-1e8);s.R=np.c_[i[:,:2],z[tuple(i.T)]];del a,z
        # le terrain, tous les 25 cm
        gx,gy=np.meshgrid(np.arange(s.dim[0])*CEL+s.o[0]+CEL/2,np.arange(s.dim[1])*CEL+s.o[1]+CEL/2,indexing='ij');X,Y=monde(gx,gy,q);s.TE=(sol(X,Y)-q[2]).astype('f4')
        s.BA=s.A.copy() if not T else None
        if T:
            T=np.concatenate(T);lo,hi=T.min(1),T.max(1);w=((hi>s.o)&(lo<s.o+d)).all(1);T=T[w]
            if len(T): remplit(T,s.A,s.Z,s.o,CEL,DZ,.985)
        k=((s.TE-s.o[2])/DZ).astype(int);w=(k>=0)&(k<s.dim[2]);i,j=np.nonzero(w);k=k[w];s.A[i,j,k]=1;s.Z[i,j,k]=np.maximum(s.Z[i,j,k],s.TE[w])
    def niveaux(s,aire=.8,h=1.7):
        R=np.array(colonnes(s.A,s.Z,s.o[2],DZ,h));out=[]
        if not len(R): return out
        i,j=R[:,0].astype(int),R[:,1].astype(int);w=np.abs(R[:,2]-s.TE[i,j])>.03;R,i,j=R[w],i[w],j[w]
        while len(R):
            b=np.round(R[:,2]/.05).astype(int);v,c=np.unique(b,return_counts=True);m=c.argmax()
            if c[m]*CEL*CEL<aire: break
            L=float(np.median(R[b==v[m]][:,2]));w=np.abs(R[:,2]-L)<.07;M=np.zeros(s.dim[:2],bool);F=np.zeros(s.dim[:2],'f4');M[i[w],j[w]]=True;F[i[w],j[w]]=R[w,3];out.append((L,M,F));R,i,j=R[~w],i[~w],j[~w]
        return out
    def obstacle(s,L):
        """plus bas solide au-dessus du sol L, case par case (99 = rien)"""
        k=int((L+.06-s.o[2])/DZ)+1;B=s.A[:,:,k:k+int(6/DZ)];
        if not B.shape[2]: return np.full(s.dim[:2],99.,'f4')
        a=B.argmax(2);return np.where(B.any(2),a*DZ+(s.o[2]+k*DZ-L),99.).astype('f4')
    def mur(s,L,h): return s.A[:,:,min(int((L+h-s.o[2])/DZ),s.dim[2]-1)]>0
    def ij(s,u,v): return (u-s.o[0])/CEL,(v-s.o[1])/CEL
