"""plan_qt.py : ou sont les trois quetes, et les outils communs (repere, sol, formes solides)."""
import json,math,gzip,os,numpy as np
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';N,R_=2561,1280
MAISON='entrepot_cl_bois1';BANQUE='entrepot_cm_banque';FORET=(-292.,646.);ZF=-3.2
PB=[(-6.,-4.5),(1.2,-4.5),(1.2,-6.),(6.,-6.),(6.,-4.5),(6.,4.5),(-6.,4.5)]      # murs de la maison (lotissement/plan_cl.py)
TERR=(-3.45,.27,4.3,7.0);DALLE=(.27,9.1,4.52,7.5);DALLE2=(6.03,9.1,3.0,4.53);TR=(1.0,7.2,4.65,5.95);SALLE=(-4.,4.,-2.7,3.0);PAS=(1.1,2.5,3.0,4.65);XM=2.6
VILLES=(('BRAISE-NOIRE','entrepot_br_bureaux',(8.5,-2.8,7.3)),('DERNIER-RANG','entrepot_er_principal',(-4.2,7.62,4.7)),('VENT-DEBOUT','entrepot_vd_tour',(.6,4.1,17.)))
CLES=(('la cabane du chef',(30.1,481.1,20.)),('le pied de la grue',(-4.5,468.7,19.8)),('l’échafaudage',(-20.5,506.2,20.5)),('les bennes',(39.,504.7,20.3)))
def W(q,x,y,z=0.): a=math.radians(q[3]);c,s=math.cos(a),math.sin(a);return q[0]+x*c-y*s,q[1]+x*s+y*c,q[2]+z
def L(q,X,Y): a=math.radians(q[3]);c,s=math.cos(a),math.sin(a);u,v=np.asarray(X)-q[0],np.asarray(Y)-q[1];return u*c+v*s,-u*s+v*c
def lis_sol(f,C): b=np.frombuffer(gzip.open(f).read(),'u1');n=N*N;d=(b[:n].astype('i8')|b[n:2*n].astype('i8')<<8).reshape(N,N);return ((np.cumsum(d,1)&65535)/65535*(C['haut']-C['bas'])+C['bas']),b[2*n:].reshape(12,N,N).copy()
def ecrit_sol(f,C,H,S): q=np.clip(np.round((H-C['bas'])/(C['haut']-C['bas'])*65535),0,65535).astype('i8');d=np.diff(q,axis=1,prepend=0)&65535;open(f,'wb').write(gzip.compress(np.concatenate([(d&255).astype('u1').ravel(),(d>>8).astype('u1').ravel(),S.ravel()]).tobytes(),7,mtime=0))
def haut(H,X,Y,pire=False):
    """height of the ground; pire: the highest of the two ways to cut a square in triangles"""
    a,b=R_-np.asarray(Y,float),np.asarray(X,float)+R_;i,j=np.floor(a).astype(int),np.floor(b).astype(int);u,v=a-i,b-j;A,B_,C_,D_=H[i,j],H[i,j+1],H[i+1,j],H[i+1,j+1];z=A*(1-u)*(1-v)+B_*(1-u)*v+C_*u*(1-v)+D_*u*v
    if not pire: return z
    t1=np.where(v>u,A+(B_-A)*v+(D_-B_)*u,A+(C_-A)*u+(D_-C_)*v);t2=np.where(u+v<1,A+(B_-A)*v+(C_-A)*u,D_+(C_-D_)*(1-v)+(B_-D_)*(1-u));return np.maximum(z,np.maximum(t1,t2))
def bosse(x,y):
    q=np.random.default_rng(11);nb=q.uniform(0,6.28,(6,2));fr=[(.7,.4),(.35,.8),(1.3,.9),(.9,1.5),(1.9,.6),(.5,1.9)];x,y=np.asarray(x,float),np.asarray(y,float)
    d=np.hypot(np.maximum(0,abs(x)-1.9),np.maximum(0,np.maximum(y-1.7,-1.9-y)));k=np.minimum(1,d/5.);s=k*k*(3-2*k);n=sum(np.sin(a*x+p)*np.sin(c*y+r) for(a,c),(p,r) in zip(fr,nb))/2.4;return 2.95-4.3*s+.16*n*(1-.3*k)
YFA=-2.15;bord=lambda y:.82+.22*np.maximum(0,YFA-y)
def tri_col(PR,n,_c={}):
    if n not in _c:
        f=None;PQ=_c.setdefault('__pq',json.load(open(PR+'m2_paquets.json')))
        for k in(PQ.get(n) or [n]):
            if os.path.exists(PR+k+'.json'):
                j=json.load(open(PR+k+'.json'))
                if n in j.get('assets',{}): f=k;break
        c=j['assets'][n].get('col') if f else None
        _c[n]=np.frombuffer(open(PR+f+'.bin','rb').read()[c['p']:c['p']+c['n']*36],'<f4').reshape(-1,3,3).astype(float) if c and c['n'] and c['p']+c['n']*36<=os.path.getsize(PR+f+'.bin') else np.zeros((0,3,3))
    return _c[n]
class Monde:
    """solid world round a place, in squares of 10 cm: ground + shapes one bumps into"""
    def __init__(s,PR,C,H,x,y,z0,z1,ray=12.,sauf=(),plus=()):
        from scipy import ndimage as nd
        s.p=.1;s.o=(x-ray,y-ray,z0);n=int(2*ray/s.p);m=int((z1-z0)/s.p);O=np.zeros((n,n,m),bool);g=(np.arange(n)+.5)*s.p;X,Y=np.meshgrid(x-ray+g,y-ray+g,indexing='ij');Z=haut(H,X,Y);k=np.clip(((Z-z0)/s.p).astype(int),0,m-1);O[np.arange(n)[:,None],np.arange(n)[None],k]=(Z>z0)&(Z<z1);s.sol=Z;T=[]
        for nom,I in C['inst'].items():
            if nom in sauf: continue
            for q in I:
                if math.hypot(q[0]-x,q[1]-y)>ray+45: continue
                t=tri_col(PR,nom)
                if len(t): k_=(q[4] or 1) if len(q)>4 else 1;a=math.radians(q[3]);c,d=math.cos(a),math.sin(a);T.append(np.stack([q[0]+(t[...,0]*c-t[...,1]*d)*k_,q[1]+(t[...,0]*d+t[...,1]*c)*k_,q[2]+t[...,2]*k_],-1))
        T=np.concatenate(T+list(plus));lo,hi=T.min(1),T.max(1);T=T[(hi[:,0]>x-ray)&(lo[:,0]<x+ray)&(hi[:,1]>y-ray)&(lo[:,1]<y+ray)&(hi[:,2]>z0)&(lo[:,2]<z1)]
        for t in T:
            e=max(np.linalg.norm(t[1]-t[0]),np.linalg.norm(t[2]-t[0]),np.linalg.norm(t[2]-t[1]));k=max(1,min(900,int(e/.07)+1));u,v=np.meshgrid(np.arange(k+1)/k,np.arange(k+1)/k);w=u+v<=1.0001;u,v=u[w],v[w];P=((t[0]+np.outer(u,t[1]-t[0])+np.outer(v,t[2]-t[0])-s.o)/s.p).astype(int);w=((P>=0)&(P<(n,n,m))).all(1);O[tuple(P[w].T)]=True
        d=np.hypot(*np.mgrid[-2:3,-2:3])<=2.5;s.O=O;s.D=nd.binary_dilation(O,d[:,:,None]);s.n,s.m=n,m;c=np.cumsum(s.D,2,dtype='i4');s.C=np.concatenate([np.zeros((n,n,1),'i4'),c],2)
    def libre(s,i,j,k): return k+17<s.m and s.C[i,j,k+17]-s.C[i,j,k+5]==0
    def ou(s,X,Y,Z): return int((X-s.o[0])/s.p),int((Y-s.o[1])/s.p),int((Z-s.o[2])/s.p)
    def marche(s,X,Y,Z):
        i,j,k=s.ou(X,Y,Z);b=next((q for e in range(0,9) for q in(k-e,k+e) if 0<=q<s.m-1 and s.O[i,j,q] and not s.O[i,j,q+1] and s.libre(i,j,q)),None)
        if b is None: return {}
        V={(i,j,b)};F=[(i,j,b)]
        while F:
            a,c,k=F.pop()
            for u,v in((a+1,c),(a-1,c),(a,c+1),(a,c-1)):
                if not(0<=u<s.n and 0<=v<s.n): continue
                for q in range(min(s.m-2,k+4),max(-1,k-9),-1):
                    if s.O[u,v,q] and not s.O[u,v,q+1]:
                        if s.libre(u,v,q) and (u,v,q) not in V: V.add((u,v,q));F.append((u,v,q))
                        break
        s.V=V;return V
    def atteint(s,X,Y,Z,r=.35,h=.35): return any(abs(a*s.p+s.o[0]-X)<r and abs(c*s.p+s.o[1]-Y)<r and abs(k*s.p+s.o[2]-Z)<h for a,c,k in s.V)
