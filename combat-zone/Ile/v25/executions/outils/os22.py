"""os22.py: the skeleton of the matches (22 joints + weapon + 10 helpers), two-bone limbs, hands and feet put on targets, the real bodies to measure contacts and to draw quick pictures."""
import numpy as np, json
from PIL import Image, ImageDraw
S='/tmp/claude-0/s/676820219990/scratchpad/'
OS=['Pelvis','Spine','Spine1','Spine2','Neck','Head']+[s+' '+n for s in 'LR' for n in('Clavicle','UpperArm','Forearm','Hand','Thigh','Calf','Foot','Toe0')]
I={n:i for i,n in enumerate(OS)};PAR=[-1,0,1,2,3,4,3,6,7,8,0,10,11,12,3,14,15,16,0,18,19,20]
H=np.array([[float(x) for x in p.split(',')] for p in '0,.8952,0;0,1.0154,.0016;0,1.1685,.0086;0,1.3212,.0197;0,1.5208,.0122;0,1.5871,-.0081;-.0728,1.4594,.0236;-.2104,1.4281,.0254;-.4162,1.2299,.0192;-.5877,1.0456,-.0809;-.0884,.8952,0;-.1095,.497,-.0163;-.117,.1016,.0145;-.1511,.0024,-.1192;.0728,1.4594,.0236;.2104,1.4281,.0254;.4162,1.2299,.0192;.5876,1.0456,-.0809;.0884,.8952,0;.1095,.497,-.0163;.117,.1016,.0145;.1511,.0024,-.1192'.split(';')])
def nz(v): v=np.asarray(v,float);return v/max(np.linalg.norm(v),1e-9)
def rot(a,t):
    a=nz(a);c,s=np.cos(t),np.sin(t);K=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]]);return np.eye(3)+s*K+(1-c)*K@K
def ypr(y,p=0,r=0): y,p,r=np.radians([y,p,r]);return rot([0,1,0],y)@rot([1,0,0],p)@rot([0,0,1],r)
def q_de(R):
    m=R;t=np.trace(m)
    if t>0: s=2*np.sqrt(t+1);q=[(m[2,1]-m[1,2])/s,(m[0,2]-m[2,0])/s,(m[1,0]-m[0,1])/s,s/4]
    else:
        i=int(np.argmax(np.diag(m)));j,k=(i+1)%3,(i+2)%3;s=2*np.sqrt(max(1e-12,1+m[i,i]-m[j,j]-m[k,k]));q=[0]*4;q[i]=s/4;q[j]=(m[j,i]+m[i,j])/s;q[k]=(m[k,i]+m[i,k])/s;q[3]=(m[k,j]-m[j,k])/s
    q=np.array(q);return q/np.linalg.norm(q)
def r_de(q): x,y,z,w=q;return np.array([[1-2*(y*y+z*z),2*(x*y-w*z),2*(x*z+w*y)],[2*(x*y+w*z),1-2*(x*x+z*z),2*(y*z-w*x)],[2*(x*z-w*y),2*(y*z+w*x),1-2*(x*x+y*y)]])
def slerp(A,B,t):
    a,b=q_de(A),q_de(B);d=a@b
    if d<0: b=-b;d=-d
    if d>.9995: q=a+(b-a)*t
    else: o=np.arccos(d);q=(np.sin((1-t)*o)*a+np.sin(t*o)*b)/np.sin(o)
    return r_de(q/np.linalg.norm(q))
def vers(a,b):
    a,b=nz(a),nz(b);x=np.cross(a,b);s=np.linalg.norm(x);c=a@b
    if s<1e-8: return np.eye(3) if c>0 else rot(np.cross(a,[1,0,0]) if abs(a[0])<.9 else np.cross(a,[0,1,0]),np.pi)
    return rot(x,np.arctan2(s,c))
ease=lambda t:(lambda t:t*t*(3-2*t))(min(1.,max(0.,t)))
M0=np.array([-.0588,-.06904,-.03033]);M1=np.array([.00144,.00854,-.06472])
class Membre: pass
L={}
for s,k in(('L',1),('R',-1)):
    m=Membre();u=lambda a,b:H[I[s+' '+b]]-H[I[s+' '+a]];up,lo,th,ca=u('UpperArm','Forearm'),u('Forearm','Hand'),u('Thigh','Calf'),u('Calf','Foot');f=nz(M0*[k,1,1]);t=M1*[k,1,1];t=nz(t-f*(t@f));m.k=k;m.f0,m.t0=f,t;m.p0=np.cross(f,t)*k
    m.l1,m.l2,m.u0,m.l0=np.linalg.norm(up),np.linalg.norm(lo),nz(up),nz(lo);m.h0=nz(np.cross(up,lo));m.t1,m.t2,m.td,m.cd=np.linalg.norm(th),np.linalg.norm(ca),nz(th),nz(ca)
    for a,b in(('e','Clavicle'),('a','UpperArm'),('b','Forearm'),('h','Hand'),('T','Thigh'),('C','Calf'),('F','Foot'),('O','Toe0')): setattr(m,a,I[s+' '+b])
    L[s]=m
OFF=[H[i] if PAR[i]<0 else H[i]-H[PAR[i]] for i in range(22)]
def paume(m,f,n):
    """The turn of a hand whose fingers point to f and whose palm looks to n."""
    F=nz(f);N=np.asarray(n,float);N=nz(N-F*(N@F));t=np.cross(N,F)*m.k;return np.stack([F,t,N],1)@np.stack([m.f0,m.t0,m.p0],1).T
class Corps:
    def __init__(s): s.R=np.tile(np.eye(3),(22,1,1));s.X=H.copy();s.manque={}
    def ch(s,i): s.X[i]=s.R[PAR[i]]@OFF[i]+s.X[PAR[i]]
    def tout(s):
        for i in range(1,22): s.ch(i)
    def tronc(s,p,Rp,b,t,pr=(.40,.33,.27)):
        """pelvis at p turned Rp; b: bend of the chest (yaw, pitch, roll) shared by three; t: the head"""
        s.X[0]=p;s.R[0]=Rp;R=Rp
        for i,k in zip((1,2,3),pr): R=R@ypr(*(np.array(b)*k));s.R[i]=R
        s.R[4]=R@ypr(*(np.array(t)*.4));s.R[5]=s.R[4]@ypr(*(np.array(t)*.6))
        for i in(6,7,8,9,14,15,16,17): s.R[i]=s.R[3]
        for i in(10,11,12,13,18,19,20,21): s.R[i]=s.R[0]
        s.tout()
    def pt(s,b,p): return s.R[b]@(np.asarray(p,float)-H[b])+s.X[b]
    def bras(s,c,w,Rh,pole):
        m=L[c];r=s.X[m.a]-s.X[m.e];d=w-s.X[m.a];loin=min(.10,max(0,(np.linalg.norm(d)-(m.l1+m.l2)*.70)*.9))
        if loin>0: s.R[m.e]=vers(r,r+nz(d)*loin)@s.R[m.e];s.ch(m.a)
        a=s.X[m.a];v=w-a;l0=np.linalg.norm(v);l=min((m.l1+m.l2)*.9985,max(.14,l0));s.manque['bras '+c]=l0-l;v=nz(v);x=(m.l1**2-m.l2**2+l*l)/(2*l);y=np.sqrt(max(0,m.l1**2-x*x));p=np.asarray(pole,float);p=nz(p-v*(p@v));e=a+v*x+p*y;u=nz(e-a);lo=nz(a+v*l-e);h=np.cross(u,lo);h=nz(h) if np.linalg.norm(h)>1e-5 else nz(np.cross(p,v))
        def ch(d,h): h=nz(h-d*(h@d));return np.stack([d,h,np.cross(d,h)],1)
        s.R[m.a]=ch(u,h)@ch(m.u0,m.h0).T;s.R[m.b]=ch(lo,h)@ch(m.l0,m.h0).T;s.R[m.h]=Rh if Rh is not None else s.R[m.b];s.ch(m.b);s.ch(m.h)
    def jambe(s,c,w,Rf,pole):
        m=L[c];a=s.X[m.T];v=w-a;l0=np.linalg.norm(v);l=min((m.t1+m.t2)*.9992,max(.16,l0));s.manque['jambe '+c]=l0-l;v=nz(v);p=np.asarray(pole,float);p=nz(p-v*(p@v));x=(m.t1**2-m.t2**2+l*l)/(2*l);y=np.sqrt(max(0,m.t1**2-x*x));u=nz(v*x+p*y);lo=nz(v*l-(v*x+p*y))
        # one hinge: the knee bends straight ahead of the thigh
        h=nz(np.cross(p,v))
        def ch(d,h): h=nz(h-d*(h@d));return np.stack([d,h,np.cross(d,h)],1)
        h0=np.array([-1.,0,0]);s.R[m.T]=ch(u,h)@ch(m.td,h0).T;s.R[m.C]=ch(lo,h)@ch(m.cd,h0).T;s.ch(m.C);s.ch(m.F);s.R[m.F]=Rf if Rf is not None else s.R[m.C]@ypr(0,-20,0);s.R[m.O]=s.R[m.F];s.ch(m.O)
# ---------- The helpers, as in corps.js ----------
def tors(q,d): t=2*np.arctan2(q[:3]@d,q[3]);return t-2*np.pi if t>np.pi else t+2*np.pi if t<-np.pi else t
VERS=[8,8,16,16,7,15,8,16,11,19];TOURS=[(8,8,9,.5),(8,8,9,1),(16,16,17,.5),(16,16,17,1),(7,6,7,-.5),(15,14,15,-.5)];PLIS=[(7,8),(15,16),(10,11),(18,19)]
def mats(R,X,W=None):
    """33 matrices (turn, offset): where a point at rest goes. W: (turn, place) of the weapon"""
    G=[*R];T=[X[i]-R[i]@H[i] for i in range(22)];G.append(W[0] if W else np.eye(3));T.append(W[1] if W else np.array([0,-50.,0]))
    for b,p,q,k in TOURS: d=nz(H[b+1]-H[b]);t=tors(q_de(R[p].T@R[q]),d);r=R[b]@rot(d,t*k);G.append(r);T.append(X[b]-r@H[b])
    for a,b in PLIS: r=slerp(R[a],R[b],.5);G.append(r);T.append(X[b]-r@H[b])
    return np.array(G),np.array(T)
# ---------- The real bodies ----------
_G={}
for _j,_b in((S+'plus21/perso.json',S+'plus21/perso.bin'),(S+'plus21/perso_femme.json',S+'plus21/perso_femme.bin'),(S+'v25/executions/corps_fixe/perso_corps25.json',S+'v25/executions/corps_fixe/perso_corps25.bin')):
    try:
        _d=json.load(open(_j));_m=np.fromfile(_b,np.uint8)
        for _n,_g in(_d['gens'].items() if 'gens' in _d else [('femme',_d)]): _G[_n]=(_g['lod'],_m)
    except Exception as e: print('corps absent',_j,e)
class Peau:
    def __init__(s,n,lod=2):
        _l,_B=_G[n];r=_l[lod];k,Z=r['nv'],r.get('S',20);q=np.array(_B[r['v']:r['v']+k*Z]).reshape(k,Z);s.P=q[:,:6].copy().view(np.int16).reshape(k,3)/32767*2.5;s.N=q[:,8:11].copy().view(np.int8)/127.;z=4 if Z==24 else 2;o=q[:,16:16+z].astype(int);w=q[:,16+z:16+2*z]/255.;s.W=np.zeros((k,33))
        for j in range(z): np.add.at(s.W,(np.arange(k),o[:,j]),w[:,j])
        s.F=np.array(_B[r['i']:r['i']+r['ni']*(4 if r.get('big') else 2)]).view(np.uint32 if r.get('big') else np.uint16).reshape(-1,3).astype(int);s.part=q[:,11]
    def pose(s,M,nor=False):
        P=np.einsum('vb,bij,vj->vi',s.W,M[0],s.P,optimize=True)+s.W@M[1]
        return (P,np.einsum('vb,bij,vj->vi',s.W,M[0],s.N,optimize=True)) if nor else P
def image(L_,cam,at,fov=30,w=300,h=340,fond=(150,156,160)):
    """L_: [(points, triangles, colour)]; painter, one light"""
    cam,at=np.array(cam,float),np.array(at,float);f=nz(at-cam);r=nz(np.cross(f,[0,1,0]));u=np.cross(r,f);g=h/2/np.tan(np.radians(fov)/2);im=Image.new('RGB',(w,h),fond);d=ImageDraw.Draw(im);sun=nz([-.5,.8,-.35]);T=[]
    def pr(P): q=P-cam;z=q@f;return np.stack([w/2+g*(q@r)/z,h/2-g*(q@u)/z],1),z
    for x in np.arange(-3,3.01,.5):
        for a,b in(((x,0,-3),(x,0,3)),((-3,0,x),(3,0,x))):
            p,z=pr(np.array([a,b],float))
            if (z>.1).all(): d.line([tuple(p[0]),tuple(p[1])],fill=(128,134,136))
    for P,F,c in L_:
        p,z=pr(P);A=P[F];n=np.cross(A[:,1]-A[:,0],A[:,2]-A[:,0]);n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9);v=A.mean(1)-cam;ok=(np.einsum('ij,ij->i',n,v)<0)&(z[F].min(1)>.05);l=.42+.58*np.clip(n@sun,0,1)
        for i in np.nonzero(ok)[0]: T.append((-z[F[i]].mean(),[tuple(p[j]) for j in F[i]],tuple(int(min(255,x*l[i])) for x in c)))
    T.sort(key=lambda t:t[0])
    for _,q,c in T: d.polygon(q,fill=c)
    return im
def boite(R,o,a,b):
    c=np.array([[x,y,z] for x in(a[0],b[0]) for y in(a[1],b[1]) for z in(a[2],b[2])],float);F=np.array([[0,1,3],[0,3,2],[4,6,7],[4,7,5],[0,4,5],[0,5,1],[2,3,7],[2,7,6],[0,2,6],[0,6,4],[1,5,7],[1,7,3]]);return c@R.T+o,F
