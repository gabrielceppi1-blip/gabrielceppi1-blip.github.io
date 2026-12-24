# The skeleton of today (squelette.js, H) and a small way to pose it: hips, chest, look, legs and arms by their ends. Axes: x right, y up, front -z. Angles in radians: lean forward, turn left, tip left are positive.
import numpy as np,math,json
S='/tmp/claude-0/s/676820219990/scratchpad'
OS=['Pelvis','Spine','Spine1','Spine2','Neck','Head']+[f'{s} {n}' for s in 'LR' for n in('Clavicle','UpperArm','Forearm','Hand','Thigh','Calf','Foot','Toe0')];I={n:i for i,n in enumerate(OS)}
PAR=[-1,0,1,2,3,4,3,6,7,8,0,10,11,12,3,14,15,16,0,18,19,20]
H=np.array([[float(x) for x in p.split(',')] for p in '0,.8952,0;0,1.0154,.0016;0,1.1685,.0086;0,1.3212,.0197;0,1.5208,.0122;0,1.5871,-.0081;-.0728,1.4594,.0236;-.2104,1.4281,.0254;-.4162,1.2299,.0192;-.5877,1.0456,-.0809;-.0884,.8952,0;-.1095,.497,-.0163;-.117,.1016,.0145;-.1511,.0024,-.1192;.0728,1.4594,.0236;.2104,1.4281,.0254;.4162,1.2299,.0192;.5876,1.0456,-.0809;.0884,.8952,-0;.1095,.497,-.0163;.117,.1016,.0145;.1511,.0024,-.1192'.split(';')])
V=lambda *a:np.array(a,float)
def n1(v):v=np.array(v,float);return v/np.linalg.norm(v)
def rot(ax,a):
    x,y,z=n1({'X':(1,0,0),'Y':(0,1,0),'Z':(0,0,1)}.get(ax,ax) if isinstance(ax,str) else ax);c,s=math.cos(a),math.sin(a);C=1-c
    return np.array([[c+x*x*C,x*y*C-z*s,x*z*C+y*s],[y*x*C+z*s,c+y*y*C,y*z*C-x*s],[z*x*C-y*s,z*y*C+x*s,c+z*z*C]])
def pyr(pen=0,tourne=0,roule=0):return rot('Y',tourne)@rot('X',-pen)@rot('Z',roule)
def base(d,h):d=n1(d);h=np.array(h,float);h=n1(h-d*(h@d));return np.stack([d,h,np.cross(d,h)],1)
def slerp(A,B,k):
    R=B@A.T;c=max(-1,min(1,(np.trace(R)-1)/2));a=math.acos(c)
    if a<1e-6:return A
    ax=V(R[2,1]-R[1,2],R[0,2]-R[2,0],R[1,0]-R[0,1]);return rot(ax,a*k)@A if np.linalg.norm(ax)>1e-9 else A
ease=lambda t:(lambda t:t*t*(3-2*t))(max(0.,min(1.,t)))
def cle(t,*K):
    "value at t from the keys (time, value), softly"
    if t<=K[0][0]:return np.array(K[0][1],float)
    for (a,u),(b,v) in zip(K,K[1:]):
        if t<=b:k=ease((t-a)/(b-a));return np.array(u,float)*(1-k)+np.array(v,float)*k
    return np.array(K[-1][1],float)
FIN={'L':n1((-.0588,-.06904,-.03033)),'R':n1((.0588,-.06904,-.03033))};POU={'L':V(.00144,.00854,-.06472),'R':V(-.00144,.00854,-.06472)}
def main_(s,f,p):
    "turn of the hand: fingers towards f, palm towards p"
    k=1 if s=='L' else -1
    def B(f,t=None,p=None):
        f=n1(f)
        if p is None:t=n1(t-f*(t@f));p=np.cross(f,t)*k
        else:p=np.array(p,float);p=n1(p-f*(p@f));t=np.cross(p,f)*k
        return np.stack([f,t,p],1)
    return B(f,None,p)@B(FIN[s],POU[s]).T
def prise(s,point,f,p,off=.030):
    "wrist and turn of a hand that holds something at point (its middle), off: from the palm to it"
    f=n1(f);p=np.array(p,float);p=n1(p-f*(p@f));return np.array(point,float)-f*.093-p*off,main_(s,f,p)
class C:
    def __init__(c):
        c.R=[np.eye(3) for _ in OS];c.X=H.copy();c.g=(V(0,-50,0),np.eye(3))
    def chaine(c,*L):
        for i in L or range(1,22):c.X[i]=c.X[PAR[i]]+c.R[PAR[i]]@(H[i]-H[PAR[i]])
    def corps(c,hanche,bassin,buste,tete):
        "hanche: place of the hips; bassin, buste, tete: turns (pyr) in the world"
        c.X[0]=np.array(hanche,float);c.R[0]=bassin;c.R[1]=slerp(bassin,buste,.30);c.R[2]=slerp(bassin,buste,.68);c.R[3]=buste
        c.R[4]=slerp(buste,tete,.45);c.R[5]=tete
        for s in 'LR':
            for n in('Clavicle','UpperArm','Forearm','Hand'):c.R[I[f'{s} {n}']]=buste
            for n in('Thigh','Calf','Foot','Toe0'):c.R[I[f'{s} {n}']]=bassin
        c.chaine();return c
    def jambe(c,s,cheville,pied=0.,leve=0.,genou=(0,0,-1),orteil=0.):
        "ankle at cheville (.1016 above the sole), foot turned by pied (left positive), heel raised by leve"
        T,K,F,O=(I[f'{s} {n}'] for n in('Thigh','Calf','Foot','Toe0'));A=c.X[T];w=np.array(cheville,float);l1,l2=np.linalg.norm(H[K]-H[T]),np.linalg.norm(H[F]-H[K]);v=w-A;L=min(np.linalg.norm(v),(l1+l2)*.9985);v=n1(v);x=(l1*l1-l2*l2+L*L)/(2*L);y=math.sqrt(max(0,l1*l1-x*x));g=np.array(genou,float);g=n1(g-v*(g@v));u=n1(v*x+g*y);lo=n1(v*L-u*np.linalg.norm(v*x+g*y));h=n1(np.cross(v,g))
        c.R[T]=base(u,h)@base(H[K]-H[T],(1,0,0)).T;c.R[K]=base(lo,h)@base(H[F]-H[K],(1,0,0)).T;c.R[F]=rot('Y',pied)@rot('X',-leve);c.R[O]=rot('Y',pied)@rot('X',-leve+orteil);c.chaine(K,F,O);return np.linalg.norm(np.array(cheville)-c.X[F])
    def epaule(c,s,avant=0.,haut=0.):
        i=I[f'{s} Clavicle'];k=1 if s=='L' else -1;c.R[i]=c.R[3]@rot('Y',-k*avant)@rot('Z',-k*haut)
        for n in('UpperArm','Forearm','Hand'):c.R[I[f'{s} {n}']]=c.R[i]
        c.chaine(*(I[f'{s} {n}'] for n in('Clavicle','UpperArm','Forearm','Hand')))
    def bras(c,s,poignet,q=None,coude=(0,-1,.3)):
        A_,B_,M_=(I[f'{s} {n}'] for n in('UpperArm','Forearm','Hand'));w=np.array(poignet,float);l1,l2=np.linalg.norm(H[B_]-H[A_]),np.linalg.norm(H[M_]-H[B_])
        # The shoulder gives a little when the arm has to go far.
        d=np.linalg.norm(w-c.X[A_]);e=max(0,min(.5,(d-(l1+l2)*.80)*2.6))
        if e>0:
            i=I[f'{s} Clavicle'];r=n1(c.X[A_]-c.X[i]);t=n1(r+n1(w-c.X[i])*e);ax=np.cross(r,t);a=math.asin(min(1,np.linalg.norm(ax)))
            if a>1e-4:c.R[i]=rot(ax,min(a,.42))@c.R[i];c.chaine(A_)
        A=c.X[A_];v=w-A;D=np.linalg.norm(v);L=min(D,(l1+l2)*.9985);v=v/D;x=(l1*l1-l2*l2+L*L)/(2*L);y=math.sqrt(max(0,l1*l1-x*x));g=np.array(coude,float);g=n1(g-v*(g@v));e_=v*x+g*y;u=n1(e_);lo=n1(v*L-e_);h=np.cross(u,lo);h=n1(h) if np.linalg.norm(h)>1e-3 else n1(np.cross(g,v))
        h0=np.cross(H[B_]-H[A_],H[M_]-H[B_]);c.R[A_]=base(u,h)@base(H[B_]-H[A_],h0).T;c.R[B_]=base(lo,h)@base(H[M_]-H[B_],h0).T;c.R[M_]=c.R[B_] if q is None else q;c.chaine(B_,M_);return D-L
    def arme(c,poignee,vise,haut=(0,1,0)):
        "the weapon: its pistol grip at poignee, its barrel towards vise. Returns the turn."
        z=-n1(vise);x=n1(np.cross(np.array(haut,float),z));q=np.stack([x,np.cross(z,x),z],1);c.g=(np.array(poignee,float)-q@V(0,-.055,.083),q);return q
    def sur(c,p):return c.g[0]+c.g[1]@np.array(p,float)
    def droite(c,coude=(.6,-.9,.15)):
        "right hand on the pistol grip"
        q=c.g[1];w,r=prise('R',c.sur((0,-.043,.077)),q@V(0,-.31,-.951),q@V(-1,0,0),.032);return c.bras('R',w,r,coude)
    def gauche(c,coude=(-.45,-.85,.05)):
        "left hand under the handguard (M4A1 and its like)"
        q=c.g[1];w,r=prise('L',c.sur((-.021,.011,-.225)),q@V(.62,-.34,-.70),q@V(.64,.77,.10),.013);return c.bras('L',w,r,coude)
    def dos(c,os=3):
        "slung across the back, muzzle up to the left"
        b=n1((-.50,.86,0));z=-b;x=V(0,0,1);y=np.cross(z,x);q=np.stack([x,y,z],1);c.g=(c.X[os]+c.R[os]@(V(.02,1.22,.235)-H[os]),c.R[os]@q)
    def mat(c):
        o=np.zeros((23,3,4))
        for b in range(22):o[b,:,:3]=c.R[b];o[b,:,3]=c.X[b]-c.R[b]@H[b]
        o[22,:,:3]=c.g[1];o[22,:,3]=c.g[0];return o
    def miroir(c):
        "the same, left and right exchanged"
        F=np.diag([-1.,1,1]);d=C()
        for i,n in enumerate(OS):
            j=I[n.replace('L ','x ').replace('R ','L ').replace('x ','R ')] if n[1]==' ' else i;d.R[i]=F@c.R[j]@F;d.X[i]=F@c.X[j]
        d.g=(F@c.g[0],F@c.g[1]@F);return d
