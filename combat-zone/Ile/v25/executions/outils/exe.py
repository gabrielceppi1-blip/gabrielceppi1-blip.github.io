"""exe.py: two people moved by hand, key by key. A target of a hand or a foot lies in the world (M), on oneself (S) or on the other (A), and stays true while that body moves: this is what makes the contacts hold and the feet stay."""
from os22 import *
from scipy.interpolate import PchipInterpolator
FPS=30
def piste(K,dim):
    """keys [(t, (values))] -> f(t)"""
    if len(K)==1: v=np.array(K[0][1],float);return lambda t:v
    T=[k[0] for k in K];f=PchipInterpolator(T,np.array([k[1] for k in K],float));return lambda t:f(np.clip(t,T[0],T[-1]))
class C: pass
def cible(kind,b,p,f=None,n=None,**o): c=C();c.kind,c.b,c.p,c.f,c.n,c.o=kind,b,np.array(p,float),f,n,o;return c
M=lambda p,f=None,n=None,**o:cible('M',None,p,f,n,**o)
def So(b,p,f=None,n=None,**o): return cible('S',I[b],p,f,n,**o)
def Au(b,p,f=None,n=None,**o): return cible('A',I[b],p,f,n,**o)
G=lambda **o:cible('G',None,(0,0,0),**o)            # on one's own weapon
def pied(x,z,yaw=0,heel=0,y=0,**o): return cible('P',None,(x,y,z),yaw,heel,**o)  # sole on the ground
GRIP=np.array([0,-.055,.083]);AV=np.array([-.021,.066,-.308]);TOE=H[13]-H[12]
class Acteur:
    def __init__(s,**k): s.k=k;s.c=Corps();s.W=None;s.O=None;s.pel=piste(k['bassin'],3);s.tr=piste(k['tour'],3);s.bu=piste(k['buste'],3);s.te=piste(k['tete'],3)
    def bt(s,t): s.c.tronc(s.pel(t),ypr(*s.tr(t)),s.bu(t),s.te(t))
    def ref(s,c,au): return s.c if c.kind=='S' else au.c
    def seg(s,K,t):
        if t<=K[0][0]: return K[0][1],K[0][1],0.
        for a,b in zip(K,K[1:]):
            if t<b[0]: return a[1],b[1],(t-a[0])/(b[0]-a[0])
        return K[-1][1],K[-1][1],0.
    # ---- hand: (wrist, turn, pole)
    def main1(s,c,x,au):
        m=L[x];off=c.o.get('off',(.093,.030));po=c.o.get('pole')
        if c.kind=='G':
            R,g=s.W
            if x=='R': a=.31;F=R@[0,-np.sin(a),-np.cos(a)];N=R@[-1,0,0];P=g
            else: F=R@nz([.62,-.34,-.70]);N=R@nz([.64,.77,.10]);P=g+R@AV;off=(.093,.013)
        elif c.kind=='M': F,N,P=np.array(c.f,float),np.array(c.n,float),c.p
        else: q=s.ref(c,au);B=q.R[c.b];F,N,P=B@np.array(c.f,float),B@np.array(c.n,float),q.pt(c.b,c.p)
        F=nz(F);N=nz(N-F*(N@F));w=P-F*off[0]-N*off[1];ch=s.c.R[3];p=ch@np.array(po,float) if po is not None else ch@np.array([-m.k*.55,-.80,.20]);return w,paume(m,F,N),p
    def main(s,x,t,au):
        a,b,u=s.seg(s.k['main_'+x],t);A=s.main1(a,x,au)
        if a is b or u==0: w,R,p=A
        else:
            B=s.main1(b,x,au);e=ease(u)*(1-b.o.get('vif',0))+b.o.get('vif',0)*u*u;w=A[0]+(B[0]-A[0])*e;v=b.o.get('arc')
            if v: w=w+s.c.R[3]@np.array(v,float)*np.sin(np.pi*e)
            R=slerp(A[1],B[1],e);p=A[2]+(B[2]-A[2])*e
        s.c.bras(x,w,R,p)
    # ---- foot: (ankle, turn, knee)
    def pied1(s,c,x,au):
        m=L[x];po=c.o.get('genou');Ro=None
        if c.kind=='P':
            y,h=c.f,c.n;h=h or 0;R=ypr(y)@rot([1,0,0],np.radians(-h));t=TOE*[1 if x=='L' else -1,1,1];a=c.p+np.array([0,H[12][1],0])
            if h>0:           # on the ball of the foot: the toes stay flat as far as they can bend, the tip of the boot never goes under
                e=max(0,h-55);Ro=ypr(y)@rot([1,0,0],np.radians(-e));a=a+ypr(y)@t-R@t+np.array([0,.075*np.sin(np.radians(e)),0])
            elif h<0: k=np.array([0,-H[12][1],.055]);a=a+ypr(y)@k-R@k   # on the heel
            if c.o.get('roulis'): R=R@rot([0,0,1],np.radians(c.o['roulis']))
            p=np.array(po,float) if po is not None else ypr(y)@[0,.12,-1]
        else:
            q=s.ref(c,au);a=q.pt(c.b,c.p);R=q.R[c.b]@(ypr(*c.f) if c.f is not None else np.eye(3));p=q.R[c.b]@np.array(po if po is not None else (0,.1,-1),float)
        return a,R,p,(Ro if Ro is not None else R)
    def jambe(s,x,t,au):
        a,b,u=s.seg(s.k['pied_'+x],t);A=s.pied1(a,x,au)
        if a is b or u==0: w,R,p,Ro=A
        else:
            B=s.pied1(b,x,au);e=ease(u);w=A[0]+(B[0]-A[0])*e;d=np.hypot(*(B[0]-A[0])[[0,2]])
            if a.kind=='P' and b.kind=='P' and d>.03: w=w+np.array([0,b.o.get('haut',min(.13,.05+.16*d))*np.sin(np.pi*e),0])
            R=slerp(A[1],B[1],e);p=A[2]+(B[2]-A[2])*e;Ro=slerp(A[3],B[3],e)
        s.c.jambe(x,w,R,p);s.c.R[L[x].O]=Ro
    def arme1(s,c,au):
        """(turn, grip) of a weapon: f forward, n up"""
        if c.kind=='main':
            h=s.c;m=L[c.b];Rh=h.R[m.h];F,N,T_=Rh@m.f0,Rh@m.p0,Rh@m.t0;a=.31;up=np.cos(a)*T_-np.sin(a)*F;fw=np.sin(a)*T_+np.cos(a)*F;P=h.X[m.h]+F*.093+N*.03
        elif c.kind=='M': fw,up,P=nz(c.f),np.array(c.n,float),c.p
        else: q=s.ref(c,au);B=q.R[c.b];fw,up,P=B@nz(c.f),B@np.array(c.n,float),q.pt(c.b,c.p)
        z=-nz(fw);xx=nz(np.cross(up,z));return np.stack([xx,np.cross(z,xx),z],1),P
    def arme(s,nom,t,au):
        K=s.k.get(nom)
        if not K: return None
        a,b,u=s.seg(K,t)
        if a is None: return None
        A=s.arme1(a,au)
        if a is b or u==0 or b is None: return A
        B=s.arme1(b,au);v=b.o.get('vif',0);e=ease(u)*(1-v)+v*u*u;return slerp(A[0],B[0],e),A[1]+(B[1]-A[1])*e
def tenu(x='R'): c=C();c.kind='main';c.b=x;c.o={};return c
def m22(w): R,g=w;return R,g-R@GRIP
class Duo:
    """att, vic; T seconds; tue: the moment that decides; ordre: whose arms first; sol: [(t, weight)] for each, 1 = the lowest point of the body lies on the ground"""
    def __init__(s,nom,att,vic,T,tue,ordre='va',corps=('garde_vert','sentinelle'),**k):
        s.nom,s.a,s.v,s.T,s.tue,s.ordre=nom,att,vic,T,tue,ordre;s.k=k;s.p=[Peau(n,2) for n in corps];s.dec={}
        s.n=int(round(T*FPS))+1
        for q,A,P in(('a',att,s.p[0]),('v',vic,s.p[1])): s.dec[q]=np.zeros(s.n)
        for _ in range(2):s.sols()
    def pose(s,i):
        t=i/FPS;a,v=s.a,s.v
        for q,A in(('a',a),('v',v)):
            A.bt(t);d=s.dec[q][i]
            if d: A.c.X[:,1]+=d
        for A,B in((a,v),(v,a)):
            for x in 'LR': A.jambe(x,t,B)
        D={'a':(a,v),'v':(v,a)}
        for q in s.ordre*2:
            A,B=D[q];A.W=A.arme('arme',t,B) if A.k.get('arme') else None
            for x in 'LR': A.main(x,t,B)
        for A,B in((a,v),(v,a)): A.W=A.arme('arme',t,B);A.O=A.arme('outil',t,B)
        return a,v
    def sols(s):
        """the lying body rests on the ground, and nobody goes through it"""
        for q,A,P in(('a',s.a,s.p[0]),('v',s.v,s.p[1])):
            K=s.k.get('sol_'+q);w=piste([(t,(x,)) for t,x in K],1) if K else (lambda t:np.zeros(1));d=s.dec[q].copy()
            for i in range(s.n):
                e=float(w(i/FPS)[0]);s.pose(i);c=A.c;y=np.percentile(P.pose(mats(c.R,c.X))[:,1],.6);d[i]+=-e*y if y>0 else max(-e*y,-y-.012)
            k=np.exp(-.5*(np.arange(-3,4)/1.2)**2);k/=k.sum();s.dec[q]=np.convolve(np.pad(d,3,'edge'),k,'valid')
    def peaux(s,i):
        s.pose(i);O=[]
        for A,P in((s.a,s.p[0]),(s.v,s.p[1])): O.append(P.pose(mats(A.c.R,A.c.X)))
        return O
FUSIL=[((-.018,-.035,-.62),(.018,.045,.02)),((-.02,-.10,-.02),(.02,.03,.27)),((-.013,-.20,-.21),(.013,-.02,-.15)),((-.014,-.11,-.02),(.014,0,.03)),((-.008,-.01,-.80),(.008,.012,-.6))]  # rough shapes, the grip at (0,-.03,0)
COUTEAU=[((-.012,-.06,-.014),(.012,.06,.014)),((-.006,.06,-.028),(.006,.07,.028)),((-.003,.07,-.015),(.003,.25,.012))]
PISTOLET=[((-.013,-.06,-.02),(.013,.05,.03)),((-.014,.04,-.16),(.014,.075,.04))]
def dess(D,i,cam,at,fov=34,w=250,h=300):
    P=D.peaux(i);O=[(P[0],D.p[0].F,(150,160,135)),(P[1],D.p[1].F,(190,140,105))]
    for A in(D.a,D.v):
        if A.W:
            for a,b in FUSIL: q,F=boite(A.W[0],A.W[1],a,b);O.append((q,F,(60,60,66)))
        if A.O:
            r=A.O[0]@rot([1,0,0],np.radians(-40)) if D.k.get('outil')=='couteau' else A.O[0]
            for a,b in(COUTEAU if D.k.get('outil')=='couteau' else PISTOLET): q,F=boite(r,A.O[1],a,b);O.append((q,F,(235,235,240)))
    return image(O,cam,at,fov,w,h)
def planche(D,T,f,vues=(((3.4,1.5,.9),(0,.75,.15)),((-2.2,1.7,3.0),(0,.75,.1))),w=230,h=270,fov=36):
    o=Image.new('RGB',(w*len(T),h*len(vues)));d=ImageDraw.Draw(o)
    for j,(c,a) in enumerate(vues):
        for k,t in enumerate(T): o.paste(dess(D,min(D.n-1,int(round(t*FPS))),c,a,fov,w,h),(k*w,j*h));d.text((k*w+5,j*h+4),'%.2f'%t,fill=(255,230,120))
    o.save(f)
def bilan(D,contacts=()):
    """over-reach of the limbs, feet that slide, what goes under the ground"""
    r={}
    pr={}
    for i in range(D.n):
        P=D.peaux(i)
        for q,A,Z in(('a',D.a,P[0]),('v',D.v,P[1])):
            for k,v in A.c.manque.items():
                if v>r.get(q+' '+k,(0,))[0]+.004: r[q+' '+k]=(round(float(v),3),round(i/FPS,2))
            y=float(np.percentile(Z[:,1],.3))
            if y<r.get(q+' sous le sol',(-.012,))[0]: r[q+' sous le sol']=(round(y,3),round(i/FPS,2))
            for x in 'LR':
                m=L[x];p=A.c.X[m.O].copy();k=q+x
                if k in pr and p[1]<.014 and pr[k][1]<.014:
                    v=np.hypot(p[0]-pr[k][0],p[2]-pr[k][2])*FPS
                    if v>r.get(k+' glisse m/s',(.12,))[0]: r[k+' glisse m/s']=(round(float(v),2),round(i/FPS,2))
                pr[k]=p
    return r

from scipy.spatial import cKDTree
def contacts(D,fin=('soldat','garde_vert')):
    """how far each hand is from what it holds; how deep the bodies go into each other"""
    V=Peau(fin[1] if D.nom!='coupe_fil' else 'zombie1',1);r={};deep=(0,0)
    for i in range(D.n):
        t=i/FPS;P=D.peaux(i);T=None
        for A,B,q in((D.a,D.v,'a'),(D.v,D.a,'v')):
            for x in 'LR':
                a,b,u=A.seg(A.k['main_'+x],t)
                if a.kind=='A' and (a is b or b.kind=='A') and (u==0 or a.b==b.b and np.allclose(a.p,b.p)):
                    S_=V.pose(mats(B.c.R,B.c.X));e=cKDTree(S_).query(B.c.pt(a.b,a.p))[0];m=L[x];w=A.c.X[m.h]+A.c.R[m.h]@(m.f0*a.o.get('off',(.093,.03))[0]+m.p0*a.o.get('off',(.093,.03))[1]);g=np.linalg.norm(w-B.c.pt(a.b,a.p));k=f'{q}{x}@{a.b}';o=r.get(k,[9,0,0,0]);r[k]=[min(o[0],round(t,2)),round(t,2),round(max(o[2],float(e)),3),round(max(o[3],float(g)),3)]
        Q,N=D.p[1].pose(mats(D.v.c.R,D.v.c.X),True);d,j=cKDTree(Q).query(P[0]);z=np.einsum('ij,ij->i',Q[j]-P[0],N[j]);ok=(d<.16)&(z>.045);n=int(ok.sum())
        if n>deep[0]: deep=(n,round(t,2),round(float(np.percentile(z[ok],90)),3))
    r['dedans']=deep;return r
