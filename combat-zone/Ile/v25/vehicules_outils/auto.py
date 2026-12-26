"""Pieces of vehicles in plain numpy: read, cut, coloured, shaded, packed. x right, y front, z up, metres, wheels at z = 0."""
import json,os,sys,re,ctypes,subprocess,math,numpy as np
V='/tmp/claude-0/s/676820219990/scratchpad/v25/vehicules';sys.path.insert(0,V+'/outils')
from lis import lis
SLOTS=dict(I1=(0,0,2048,2048),I2=(2048,0,2048,2048),L=(0,2048,2048,2048),B=(2048,2048,1024,1024),RB=(3072,2048,1024,1024),TR=(2048,3072,1024,1024),RO=(3072,3072,512,512),DIV=(3584,3072,512,512),LIV=(3072,3584,1024,512),OU=(0,2048,1024,1024))
ATLAS,PEINT,BLANC,CHROME,PLAST,INTER,PHARE,FEU,CLIGN,GYRO,VITRE,DECAL,BOIS,NU,PNEU,CHASS,RECUL=range(17)
_c=ctypes.CDLL(V+'/outils/ombre.so');_f=np.ctypeslib.ndpointer(np.float32,flags='C');_c.ombre.argtypes=[_f,ctypes.c_int,_f,_f,ctypes.c_int,ctypes.c_int,ctypes.c_float,ctypes.c_int,_f];_c.rayons.argtypes=[_f,ctypes.c_int,_f,_f,ctypes.c_int,ctypes.c_float,_f]
F32=lambda a:np.ascontiguousarray(a,np.float32)
def zone(U,s,sub=None):
    x,y,w,h=SLOTS[s];U=np.array(U,float)
    if sub:U=U*np.array([sub[2],sub[3]])+np.array(sub[:2]);x+=U[:,0];y+=U[:,1];return np.stack([x/4096,y/4096],1)
    e=.0006;return np.stack([(x+np.clip(U[:,0],e,1-e)*w)/4096,(y+np.clip(U[:,1],e,1-e)*h)/4096],1)
COUL={n:i for i,n in enumerate(('noir','gomme','acier','zinc','chrome','bois','creme','rouge','orange','bleu','jaune','vert','gris','rouille','toile','fond'))}
def aplat(n,k):x,y,_,_=SLOTS['DIV'];return np.tile(np.array([[(x+COUL[n]*32+16)/4096,(y+496)/4096]]),(k,1))
class P:
    """One piece: points, normals, uv (in the atlas), triangles; id: what it is made of; w: how much it can be dented (0..255); g: which group of the vehicle."""
    def __init__(s,Pt,N,U,F,id,w=60,g='corps',n=''):s.P=np.array(Pt,float).reshape(-1,3);s.N=np.array(N,float).reshape(-1,3);s.U=np.array(U,float).reshape(-1,2);s.F=np.array(F,np.int64).reshape(-1,3);s.id=np.broadcast_to(np.array(id,np.int64),(len(s.P),)).copy();s.w=np.broadcast_to(np.array(w,float),(len(s.P),)).copy();s.g=g;s.n=n
    def copie(s,**k):q=P(s.P,s.N,s.U,s.F,s.id,s.w,s.g,s.n);[setattr(q,a,b) for a,b in k.items()];return q
    def mv(s,M=None,t=(0,0,0),pivot=(0,0,0)):
        if M is not None:M=np.array(M,float);p=np.array(pivot,float);s.P=(s.P-p)@M.T+p;n=s.N@np.linalg.inv(M);s.N=n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9);s.F=s.F[:,::-1] if np.linalg.det(M)<0 else s.F
        s.P=s.P+np.array(t,float);return s
    def garde(s,k):
        "keeps the triangles k"
        F=s.F[k];u,i=np.unique(F,return_inverse=True);s.P,s.N,s.U,s.id,s.w=s.P[u],s.N[u],s.U[u],s.id[u],s.w[u];s.F=i.reshape(-1,3);return s
    def cen(s):return s.P[s.F].mean(1)
    def coupe(s,k,**kw):
        "takes the triangles k away as another piece"
        q=s.copie(**kw).garde(k);s.garde(~k);return q
    @property
    def lo(s):return s.P.min(0)
    @property
    def hi(s):return s.P.max(0)
def rot(ax,a):
    c,s=math.cos(a),math.sin(a);return np.array({'x':[[1,0,0],[0,c,-s],[0,s,c]],'y':[[c,0,s],[0,1,0],[-s,0,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]]}[ax])
def uni(L):
    "several pieces as one"
    L=[q for q in L if len(q.F)];o=np.cumsum([0]+[len(q.P) for q in L]);return P(np.concatenate([q.P for q in L]),np.concatenate([q.N for q in L]),np.concatenate([q.U for q in L]),np.concatenate([q.F+k for q,k in zip(L,o)]),np.concatenate([q.id for q in L]),np.concatenate([q.w for q in L]),L[0].g)
# ---------- what the files hold ----------
def charge(p,ech=(1,1,1),haut=0.):
    "a car of the family: {name of the piece: P}; glass: g = vitre"
    R={};S=np.array(ech,float)
    for q in lis(V+'/dl/full/'+p):
        m=q['m'];n=q['n'].split('_',1)[1];z=n.find('_'+re.sub(r'[^A-Za-z0-9]','_',m)[:14]);n=n[:z] if z>0 else n;Pt=np.stack([-q['P'][:,1],q['P'][:,0],q['P'][:,2]],1)*S+np.array([0,0,haut]);N=np.stack([-q['N'][:,1],q['N'][:,0],q['N'][:,2]],1)/S;N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9);U=q['U'];b=n.lower();g='corps';w=70
        if 'Numberplates' in m:R.setdefault('_pl',[]).append((Pt.min(0)+Pt.max(0))/2);continue
        if 'Carbadges' in m:continue
        if 'odymat' in m or m.endswith('_body'):id=np.where((U[:,0]>.55)&(U[:,1]<.295),PLAST,PEINT);w=220;U2=aplat('noir',len(U))
        elif 'Interiors_1' in m:id,U2=INTER,zone(U,'I1');w=20
        elif 'Interiors_2' in m:id,U2=INTER,zone(U,'I2');w=20
        elif 'BOTTOM' in m:id,U2=CHASS,zone(U,'B');w=90 if 'umper' in n else 40
        elif 'RB1c' in m:id,U2=PNEU,zone(U,'RB');g='roue';w=0
        elif 'RO1a' in m:id,U2=PNEU,zone(U,'RO');g='roue';w=0
        elif 'Glass' in m or 'Lights' in m:
            U2=zone(U,'L');lens='light' in b and 'glass' in b
            if lens or any(x in b for x in('headlight','brakelight','blinker','reverse','foglight','taillight')):id=PHARE if 'head' in b or 'fog' in b else CLIGN if 'blink' in b else RECUL if 'reverse' in b else FEU;w=30
            else:id,g,w=VITRE,'vitre',0
        else:id,U2=ATLAS,zone(U,'B')
        k=n+('' if n not in R else '');i=2
        while k in R:k=n+str(i);i+=1
        R[k]=P(Pt,N,U2,q['F'],id,w,g,k)
    return R
def trouve(R,*k):return [q for n,q in R.items() if n!='_pl' and any(x.lower() in n.lower() for x in k)]
# ---------- what we build ----------
def _fin(Pt,F,U,id,w,g,ang=.7):
    "flat or soft normals by the angle between faces, from a soup of polygons sharing points"
    Pt=np.array(Pt,float);F=np.array(F);n=np.cross(Pt[F[:,1]]-Pt[F[:,0]],Pt[F[:,2]]-Pt[F[:,0]]);a=np.linalg.norm(n,axis=1,keepdims=True);k=a[:,0]>1e-10;F,n,a=F[k],n[k]/a[k],a[k];U=np.array(U,float)[k];key={}
    for i,f in enumerate(F):
        for v in f:key.setdefault(tuple(np.round(Pt[v],4)),[]).append(i)
    Q=Pt[F].reshape(-1,3);N=np.zeros_like(Q);co=math.cos(ang)
    for i,f in enumerate(F):
        for j,v in enumerate(f):L=np.array(key[tuple(np.round(Pt[v],4))]);L=L[n[L]@n[i]>co];m=(n[L]*a[L]).sum(0);N[i*3+j]=m/np.linalg.norm(m)
    return P(Q,N,U.reshape(-1,2),np.arange(len(Q)).reshape(-1,3),id,w,g)
def uvz(U,z):
    "z: a flat colour, or (slot, x, y, w, h) in points of the slot, U in 0..1"
    U=np.array(U,float).reshape(-1,2);return aplat(z,len(U)) if isinstance(z,str) else zone(np.clip(U,0,1),z[0],z[1:])
def boite(a,b,id=PEINT,z='noir',w=120,g='corps',bis=.012):
    "a box with small bevelled edges"
    a,b=np.minimum(a,b).astype(float),np.maximum(a,b).astype(float);e=min(bis,*(b-a)/2.2);Pt,F,U=[],[],[]
    def quad(c):
        i=len(Pt);Pt.extend(c);F.extend([(i,i+1,i+2),(i,i+2,i+3)]);u=[(0,1),(1,1),(1,0),(0,0)];U.extend([(u[0],u[1],u[2]),(u[0],u[2],u[3])])
    for ax in range(3):
        u,v=(ax+1)%3,(ax+2)%3
        for s in(0,1):
            c=[]
            for i,j in((0,0),(1,0),(1,1),(0,1)):p=np.zeros(3);p[ax]=(a,b)[s][ax];p[u]=(a,b)[i][u]+(e,-e)[i];p[v]=(a,b)[j][v]+(e,-e)[j];c.append(p)
            quad(c if s else c[::-1])
    for ax in range(3):
        u,v=(ax+1)%3,(ax+2)%3
        for i in(0,1):
            for j in(0,1):
                c=[]
                for s,t in((0,0),(1,0),(1,1),(0,1)):p=np.zeros(3);p[ax]=(a,b)[s][ax]+(e,-e)[s];p[u]=(a,b)[i][u]+(0 if t else (e,-e)[i]);p[v]=(a,b)[j][v]+((e,-e)[j] if t else 0);c.append(p)
                m=np.cross(c[1]-c[0],c[2]-c[0]);o=np.zeros(3);o[u]=2*i-1;o[v]=2*j-1;quad(c if m@o>0 else c[::-1])
    q=_fin(Pt,F,U,id,w,g,.5);q.U=uvz(q.U,z);return q
def tour(prof,n=20,id=ATLAS,z='acier',M=None,t=(0,0,0),w=60,g='corps',ang=.75,ferme=False):
    "a turned shape round z: (radius, height)…"
    Pt=[(r*math.cos(i*math.tau/n),r*math.sin(i*math.tau/n),h) for r,h in prof for i in range(n)];F,U=[],[];m=len(prof)-1
    for j in range(m):
        for i in range(n):
            a,b=j*n+i,j*n+(i+1)%n;c,d=b+n,a+n;u0,u1,v0,v1=i/n,(i+1)/n,1-j/m,1-(j+1)/m;F+=[(a,b,c),(a,c,d)];U+=[((u0,v0),(u1,v0),(u1,v1)),((u0,v0),(u1,v1),(u0,v1))]
    q=_fin(Pt,F,U,id,w,g,ang);q.U=uvz(q.U,z);return q.mv(M,t)
def tuyau(pts,r=.02,id=ATLAS,z='noir',n=8,w=60,g='corps'):
    L=[]
    for a,b in zip(pts,pts[1:]):
        a,b=np.array(a,float),np.array(b,float);d=b-a;l=np.linalg.norm(d);d/=l;u=np.cross(d,(0,0,1) if abs(d[2])<.9 else (1,0,0));u/=np.linalg.norm(u);v=np.cross(d,u);M=np.stack([u,v,d],1);M=M if np.linalg.det(M)>0 else np.stack([v,u,d],1);L.append(tour([(0,-r*.35),(r,-r*.35),(r,l+r*.35),(0,l+r*.35)],n,id,z,M,a,w,g))
    return uni(L)
def quad(c,id,z,w=60,g='corps',deux=False,nu=1):
    "a flat picture: corners bottom left, bottom right, top right, top left, seen from its front"
    c=[np.array(x,float) for x in c];Pt,F,U=[],[],[]
    for i in range(nu+1):
        t=i/nu;Pt+=[c[0]*(1-t)+c[1]*t,c[3]*(1-t)+c[2]*t]
    for i in range(nu):a=i*2;t0,t1=i/nu,(i+1)/nu;F+=[(a,a+2,a+3),(a,a+3,a+1)];U+=[((t0,1),(t1,1),(t1,0)),((t0,1),(t1,0),(t0,0))]
    q=_fin(Pt,F,U,id,w,g);q.U=uvz(q.U,z)
    if deux:r=q.copie();r.F=r.F[:,::-1];r.N=-r.N;q=uni([q,r]);q.g=g
    return q
def soupe(L):return F32(np.concatenate([q.P[q.F] for q in L]).reshape(-1,9))
def rayons(L,O,D,tm=9.):
    T=soupe(L);O,D=F32(O),F32(D);r=np.zeros(len(O),np.float32);_c.rayons(T,len(T),O,D,len(O),tm,r);return r
def decal(L,o,d,haut,l,h,z,nu=12,nv=2,id=DECAL,eps=.006,w=220,miroir=False):
    "a picture laid on the skin of L: its middle o, seen along d, size l x h"
    d=np.array(d,float)/np.linalg.norm(d);r=np.cross(d,haut);r/=np.linalg.norm(r);u=np.cross(r,d);o=np.array(o,float);O=[];G=[(i/nu,j/nv) for i in range(nu+1) for j in range(nv+1)]
    for s,t in G:O.append(o-d*2.5+r*(s-.5)*l+u*(t-.5)*h)
    q=rayons(L,O,np.tile(d,(len(O),1)),9.);Pt=np.array(O)+d*(q[:,None]-eps);ok=q<8.9;F,U=[],[];I=lambda i,j:i*(nv+1)+j
    for i in range(nu):
        for j in range(nv):
            a,b,c,e=I(i,j),I(i+1,j),I(i+1,j+1),I(i,j+1)
            if not ok[[a,b,c,e]].all() or np.ptp(q[[a,b,c,e]])>.10:continue
            uv=lambda k:((1-G[k][0]) if miroir else G[k][0],1-G[k][1]);F+=[(a,b,c),(a,c,e)];U+=[(uv(a),uv(b),uv(c)),(uv(a),uv(c),uv(e))]
    if not F:print('DECAL perdu',o,z);return None
    p=_fin(Pt,F,U,id,w,'corps',1.2);p.U=uvz(p.U,z);return p
PLQ=lambda i:('DIV',i%2*256+3,i//2*64+3,250,58)
MARQ=lambda i:('DIV',i*128,256,128,128)
def LIV(k):return dict(ecu_p=('LIV',512,384,128,128),ecu_s=('LIV',640,384,128,128),ecu_a=('LIV',768,384,128,128),police=('LIV',0,0,512,64),pompiers=('LIV',0,64,512,64),ambulance=('LIV',0,128,512,64),ville=('LIV',0,192,512,64),laiterie=('LIV',0,256,512,64),autocars=('LIV',0,320,512,64),marchand=('LIV',0,384,512,64),menuiserie=('LIV',0,448,512,64),damier=('LIV',512,0,512,64),raies=('LIV',512,64,512,64),ecnalubma=('LIV',512,128,512,64),monter=('LIV',512,192,256,64),n18=('LIV',768,192,128,64),n07=('LIV',896,192,128,64),rb=('LIV',512,256,512,64),col=('LIV',512,320,512,64),gazole=('LIV',512,384,256,64),eau=('LIV',768,384,256,64))[k]
def plaque(y,z,i,avant,x=0,l=.52,h=.115,pen=0.):
    s=1 if avant else -1;c=[(-l/2,0,-h/2),(l/2,0,-h/2),(l/2,0,h/2),(-l/2,0,h/2)];q=quad([(a*-s,b,c_) for a,b,c_ in c],DECAL,PLQ(i),40);return q.mv(rot('x',pen),(x,y,z))
# ---------- light in the corners, levels of detail, file ----------
def ombre(L,porte=1.1,ray=28,sol=True,avec=()):
    "shade of each point (0..1), all pieces of the vehicle around it"
    T=soupe(list(L)+list(avec));R=[]
    for q in L:
        a=np.zeros((len(q.P),3));f=q.cen()
        for k in range(3):np.add.at(a,q.F[:,k],f)
        c=np.bincount(q.F.ravel(),minlength=len(q.P))[:,None];d=a/np.maximum(c,1)-q.P;l=np.maximum(np.linalg.norm(d,axis=1,keepdims=True),1e-9);Q=F32(q.P+d*np.minimum(.12,.02/l));o=np.zeros(len(Q),np.float32);n=F32(q.N);_c.ombre(T,len(T),Q,n,len(Q),ray,porte,int(sol),o);R.append(1-np.clip(o,0,1))
    return R
def leger(q,ao,cible,err=.05,garde_id=(PEINT,VITRE,PHARE,FEU)):
    "fewer triangles, by meshoptimizer: the points stay, so pictures and shade stay too"
    I=q.F.astype(np.uint32);d=V+'/log/_s%d'%os.getpid();k_=(q.id!=PEINT)&(q.id!=VITRE)&(q.id!=PLAST);A=np.concatenate([q.N*.18,q.U*k_[:,None]*3,(q.id[:,None]%17)*.5,ao[:,None]*.12],1).astype(np.float32)
    # points sewn by place first: the seams follow
    I.tofile(d+'.i');F32(q.P).tofile(d+'.p');A.tofile(d+'.a');r=subprocess.run(['node',V+'/outils/leger.cjs',d,str(A.shape[1]),str(min(int(cible),len(I))*3),str(err)],capture_output=True,text=True)
    if r.returncode:print(r.stderr[-400:])
    F=np.fromfile(d+'.o',np.uint32).reshape(-1,3).astype(np.int64);[os.remove(d+e) for e in('.i','.p','.a','.o')];k=q.copie();k.F=F;u,i=np.unique(F,return_inverse=True);k.P,k.N,k.U,k.id,k.w=k.P[u],k.N[u],k.U[u],k.id[u],k.w[u];k.F=i.reshape(-1,3);return k,ao[u]
class Paquet:
    def __init__(s,nom):s.nom,s.b,s.A,s.mats=nom,bytearray(),{},{}
    def met(s,a):
        while len(s.b)%4:s.b.append(0)
        k=len(s.b);s.b+=a.tobytes();return k
    def part(s,m,q,ao,extra=None):
        q=q.copie();C=np.stack([np.clip(ao*255,0,255),q.id,np.clip(q.w,0,255),np.zeros(len(q.P)) if extra is None else np.broadcast_to(extra,(len(q.P),))],1).round().astype(np.uint8)
        X=np.concatenate([q.P.round(4),q.N.round(2),q.U.round(5),C],1);_,f,i=np.unique(X,axis=0,return_index=True,return_inverse=True);F=i.ravel()[q.F];F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])];Pt=q.P[f].astype(np.float32);mn,mx=Pt.min(0),Pt.max(0);sz=np.maximum(mx-mn,1e-5)
        ps=np.zeros((len(f),4),np.uint16);ps[:,:3]=np.round((Pt-mn)/sz*65535);nn=np.zeros((len(f),4),np.int8);nn[:,:3]=np.round(np.clip(q.N[f],-1,1)*127);ix=F.astype(np.uint32 if len(f)>65535 else np.uint16).ravel()
        return dict(m=m,n=len(f),i=len(ix),w=int(ix.dtype==np.uint32),p=s.met(ps),r=s.met(nn),u=s.met(q.U[f].astype(np.float32)),x=s.met(ix),c=s.met(C[f]),mn=[round(float(v),5) for v in mn],sz=[round(float(v),5) for v in sz])
    def objet(s,nom,parts,col=None,**k):
        c=np.zeros((0,9),np.float32) if col is None else F32(col).reshape(-1,9);s.A[nom]=dict(parts=parts,col=dict(n=len(c),p=s.met(c)),lamps=[],**k)
    def ecrit(s,d):
        os.makedirs(d,exist_ok=True);json.dump(dict(assets=s.A,mats=s.mats),open(f'{d}/{s.nom}.json','w'),separators=(',',':'));open(f'{d}/{s.nom}.bin','wb').write(s.b)
def sous(L,m=.22,alt=.045,devant=99):
    "the soft shade between a car and the ground, a sheet of the material of the panes (id 18)"
    Q=np.concatenate([q.P for q in L]);Q=Q[(Q[:,2]<1.1)&(Q[:,1]<devant)];a,b=np.percentile(Q[:,:2],1,0)-m,np.percentile(Q[:,:2],99,0)+m;c=[(a[0],a[1],alt),(b[0],a[1],alt),(b[0],b[1],alt),(a[0],b[1],alt)];return P(c,[(0,0,1)]*4,[(0,0),(1,0),(1,1),(0,1)],[(0,1,2),(0,2,3)],18,0,'vitre')
def boites(L):
    "collision: closed boxes ((x0,y0,z0),(x1,y1,z1)) or frustums given by 8 points"
    R=[]
    for a in L:
        v=[(x,y,z) for z in(a[0][2],a[1][2]) for x,y in((a[0][0],a[0][1]),(a[1][0],a[0][1]),(a[1][0],a[1][1]),(a[0][0],a[1][1]))] if len(a)==2 else a
        for f in((0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)):q=[v[i] for i in f];R+=[[*q[0],*q[1],*q[2]],[*q[0],*q[2],*q[3]]]
    return np.array(R,np.float32)
def tranche(q,n,d):
    "cuts a piece by the plane n.p = d: (what is beyond, what is before)"
    n=np.array(n,float);h=q.P@n-d;h[abs(h)<1e-5]=0;H=h[q.F];av,ap=(H>=0).all(1),(H<=0).all(1);mix=~(av|ap);A,B=q.copie(),q.copie();FA,FB=[q.F[av]],[q.F[ap&~av]]
    if mix.any():
        N=[];base=len(q.P);C={k:[] for k in('P','N','U','id','w')}
        def pt(i,j):
            t=h[i]/(h[i]-h[j]);C['P'].append(q.P[i]+(q.P[j]-q.P[i])*t);m=q.N[i]+(q.N[j]-q.N[i])*t;C['N'].append(m/max(1e-9,np.linalg.norm(m)));C['U'].append(q.U[i]+(q.U[j]-q.U[i])*t);C['id'].append(q.id[i]);C['w'].append(q.w[i]);return base+len(C['P'])-1
        a_,b_=[],[]
        for f in q.F[mix]:
            f=list(f);k=[h[i]>0 for i in f]
            for r in range(3):
                g=f[r:]+f[:r];s=[h[i] for i in g]
                if s[0]!=0 and (s[1]<=0<s[0] and s[2]<=0 or s[1]>=0>s[0] and s[2]>=0):
                    p1=pt(g[0],g[1]) if s[1]!=0 else g[1];p2=pt(g[0],g[2]) if s[2]!=0 else g[2];(a_ if s[0]>0 else b_).append((g[0],p1,p2));o=b_ if s[0]>0 else a_
                    if p1!=g[1]:o.append((p1,g[1],g[2]))
                    if p2!=g[2]:o.append((p1,g[2],p2))
                    break
        for X in(A,B):
            X.P=np.concatenate([X.P,np.array(C['P']).reshape(-1,3)]);X.N=np.concatenate([X.N,np.array(C['N']).reshape(-1,3)]);X.U=np.concatenate([X.U,np.array(C['U']).reshape(-1,2)]);X.id=np.concatenate([X.id,np.array(C['id'],np.int64)]);X.w=np.concatenate([X.w,np.array(C['w'],float)])
        FA.append(np.array(a_,np.int64).reshape(-1,3));FB.append(np.array(b_,np.int64).reshape(-1,3))
    for X,F in((A,FA),(B,FB)):X.F=np.concatenate(F);X.garde(np.ones(len(X.F),bool)) if len(X.F) else setattr(X,'F',np.zeros((0,3),np.int64))
    return A,B
def ilots(q):
    "number of the loose part each triangle belongs to"
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
    _,i=np.unique(np.round(q.P,3),axis=0,return_inverse=True);F=i.ravel()[q.F];n=F.max()+1;a=np.concatenate([F[:,0],F[:,1]]);b=np.concatenate([F[:,1],F[:,2]]);_,l=connected_components(coo_matrix((np.ones(len(a)),(a,b)),(n,n)),False);return l[F[:,0]]
def dehors(q,avec=(),n=60,seuil=.0):
    "the triangles one can see from outside"
    T=soupe([q,*avec]);c=q.cen();m=np.cross(q.P[q.F[:,1]]-q.P[q.F[:,0]],q.P[q.F[:,2]]-q.P[q.F[:,0]]);m/=np.maximum(np.linalg.norm(m,axis=1,keepdims=True),1e-12);v=np.zeros(len(c))
    for k in range(n):
        z=-.25+1.25*(k+.5)/n;a=k*2.39996;r=math.sqrt(max(0,1-z*z));d=np.array([r*math.cos(a),r*math.sin(a),z]);f=np.where((m@d>.05))[0]
        if len(f):t=np.zeros(len(f),np.float32);_c.rayons(T,len(T),F32(c[f]+m[f]*.004+d*.002),F32(np.tile(d,(len(f),1))),len(f),30.,t);v[f]+=t>=29.9
    return v/n>seuil
def lointain(L,cible,err=.3,mini=.0):
    "the light copy of a whole vehicle: what is seen from outside, panes shut, sewn, then made lighter"
    q=uni(L);k=dehors(q);q.garde(k);l=ilots(q)
    if mini:
        t=[np.sort(np.ptp(q.P[q.F[l==i]].reshape(-1,3),axis=0))[1] for i in range(l.max()+1)];q.garde(np.array(t)[l]>mini)
    return leger(q,1-ombre_occ(q,L),cible,err)
def ombre_occ(q,L):return 1-ombre([q],1.1,16,True,L)[0]
