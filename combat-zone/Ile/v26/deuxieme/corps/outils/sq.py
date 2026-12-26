"""sq.py: the common skeleton (53 bones of MPFB 'game_engine' + 16 helpers = 69) and the poses. Linear skinning as in the game."""
import numpy as np
U=np.array([0,1.,0]);A=np.array([0,0,1.])
def n(v): return v/max(np.linalg.norm(v),1e-9)
def rot(a,t):
    a=n(np.asarray(a,float));c,s=np.cos(t),np.sin(t);K=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]]);return np.eye(3)+s*K+(1-c)*K@K
def vers(a,b):
    a,b=n(a),n(b);x=np.cross(a,b);s=np.linalg.norm(x);c=a@b
    return np.eye(3) if s<1e-8 else rot(x,np.arctan2(s,c))
def cadre(d,h): d=n(d);h=n(h-d*(h@d));return np.stack([d,h,np.cross(d,h)],1)
def demi(R,t=.5):
    c=np.clip((np.trace(R)-1)/2,-1,1);a=np.arccos(c)
    if a<1e-6: return np.eye(3)
    w,v=np.linalg.eigh((R+R.T)/2);x=v[:,-1];s=np.array([R[2,1]-R[1,2],R[0,2]-R[2,0],R[1,0]-R[0,1]]);x=x if x@s>=0 else -x;return rot(x,a*t)
def tors(R,d):  # share of the turn round d
    d=n(d);s=np.array([R[2,1]-R[1,2],R[0,2]-R[2,0],R[1,0]-R[0,1]]);q=np.array([1+np.trace(R),*s]);q/=max(np.linalg.norm(q),1e-9);return 2*np.arctan2(q[1:]@d,q[0])
AIDES=[f'{k}_{s}' for s in 'lr' for k in('epaule','bras','coude','tors1','tors2','hanche','cuisse','genou')]
class Corps:
    def __init__(s,J,OS,PAR): s.J=J;s.OS=OS;s.PAR=PAR;s.TOUS=OS+AIDES
    def poids(s,P,W):
        """53 columns -> 69: helpers for elbow, knee, shoulder, hip, twists; then the four strongest"""
        i={b:k for k,b in enumerate(s.OS)};Z=np.zeros((len(P),len(s.TOUS)));Z[:,:len(s.OS)]=W;c={b:k for k,b in enumerate(s.TOUS)}
        def tente(h,B,o,force=1.):
            a=Z[:,[c[x] for x in h]].sum(1);b=Z[:,c[B]];S=a+b;m=S>1e-6;t=np.where(m,b/np.maximum(S,1e-9),0);k=(1-np.abs(2*t-1))*force;na=np.where(m,S*(np.maximum(0,1-2*t)*1.+(1-t-np.maximum(0,1-2*t)-k/2/force*1.)*(1-force)*1),0)
            na=S*(1-t-k/2);nb=S*(t-k/2);r=np.where(a>1e-9,na/np.maximum(a,1e-9),0)
            for x in h: Z[:,c[x]]*=r
            Z[:,c[B]]=nb;Z[:,c[o]]+=S*k
        for x in 'lr':
            J=s.J
            tente([f'upperarm_{x}'],f'lowerarm_{x}',f'coude_{x}');tente([f'thigh_{x}'],f'calf_{x}',f'genou_{x}')
            tente([f'clavicle_{x}','spine_03'],f'upperarm_{x}',f'epaule_{x}');tente(['pelvis','spine_01'],f'thigh_{x}',f'hanche_{x}')
            a,b=J[f'lowerarm_{x}'],J[f'hand_{x}'];t=np.clip((P-a)@(b-a)/((b-a)@(b-a)),0,1);w=Z[:,c[f'lowerarm_{x}']].copy();u=np.clip((t-.15)/.8,0,1)*2
            Z[:,c[f'lowerarm_{x}']]=w*np.clip(1-u,0,1);Z[:,c[f'tors1_{x}']]+=w*np.clip(1-abs(u-1),0,1);Z[:,c[f'tors2_{x}']]+=w*np.clip(u-1,0,1)
            for B,o,q in((f'upperarm_{x}',f'bras_{x}',f'lowerarm_{x}'),(f'thigh_{x}',f'cuisse_{x}',f'calf_{x}')):
                a,b=J[B],J[q];t=np.clip((P-a)@(b-a)/((b-a)@(b-a)),0,1);w=Z[:,c[B]].copy();u=np.clip(1-t/.7,0,1);Z[:,c[B]]=w*(1-u);Z[:,c[o]]+=w*u
        o=np.sort(Z,1)[:,-4][:,None];Z[Z<o]=0;return Z/Z.sum(1,keepdims=True)
    def pose(s,q):
        """q: buste (yaw,pitch,roll deg), bassin, tete, bras_l/r = (dir in the chest, hinge axis wanted, elbow deg, twist hand deg, wrist deg), clav_l/r deg, jambe_l/r=(dir,hinge,knee deg), pied_l/r, main_l/r='poing'|'ouverte'|'repos'"""
        J=s.J;G={};r=np.radians
        def ypr(v): return rot(U,r(v[0]))@rot([1,0,0],r(v[1]))@rot(A,r(v[2]))
        G['pelvis']=ypr(q.get('bassin',(0,0,0)));b=q.get('buste',(0,0,0));d=ypr([x/3 for x in b])
        G['spine_01']=G['pelvis']@d;G['spine_02']=G['spine_01']@d;G['spine_03']=G['spine_02']@d;t=ypr([x/2 for x in q.get('tete',(0,0,0))]);G['neck_01']=G['spine_03']@t;G['head']=G['neck_01']@t
        for x,sg in(('l',1),('r',-1)):
            G[f'clavicle_{x}']=G['spine_03']@rot(A,r(sg*q.get(f'clav_{x}',0)))
            a,e,m=J[f'upperarm_{x}'],J[f'lowerarm_{x}'],J[f'hand_{x}'];d0,f0=n(e-a),n(m-e);h=np.cross(d0,f0);a0=np.degrees(np.arctan2(np.linalg.norm(h),d0@f0));hd=n(np.cross(d0,A));h0=hd if a0<4 else n(h)
            if h0@hd<.3: h0=n(np.cross(d0,A))
            if a0<4 or np.cross(d0,f0)@h0<0: a0=0 if a0<4 else -a0
            D,H,fl,tw,po=q.get(f'bras_{x}',(None,)*5)
            if D is None: L=np.eye(3);fl=a0;tw=po=0
            else:
                D=n(np.array(D,float)*[sg,1,1]);H=np.array(H,float)*[1,sg,sg];L=cadre(D,H)@cadre(d0,h0).T
            G[f'upperarm_{x}']=(G['spine_03']@L) if D is not None else G[f'clavicle_{x}'];F=rot(h0,r(fl-a0));G[f'lowerarm_{x}']=G[f'upperarm_{x}']@F
            ix,pk=J[f'index_01_{x}'],J[f'pinky_01_{x}'];lat=n(ix-pk);dm=n(J[f'middle_01_{x}']-m);pal=n(np.cross(lat,dm))*sg  # palm side
            hf=n(np.cross(dm,pal)); G[f'hand_{x}']=G[f'lowerarm_{x}']@rot(f0,r(sg*tw))@rot(hf,r(po))
            g=q.get(f'main_{x}','repos');an={'poing':(86,106,74),'ouverte':(-6,-4,-4),'repos':(14,18,10)}[g]
            for k,fn in enumerate(('index','middle','ring','pinky')):
                R=G[f'hand_{x}'];ec={'ouverte':(9,2,-5,-13)[k],'poing':(-2,0,2,5)[k],'repos':0}[g]
                for j in(1,2,3):
                    p0=J[f'{fn}_0{j}_{x}'];p1=J.get(f'{fn}_0{j+1}_{x}',J.get(f'{fn}_0{j}_{x}>'));df=n(p1-p0);hx=n(np.cross(df,pal));R=R@(rot(pal,r(ec*(sg)*-1)) if j==1 else np.eye(3))@rot(hx,r(an[j-1]+(6 if g=='poing' and j==1 and k==3 else 0)));G[f'{fn}_0{j}_{x}']=R
            R=G[f'hand_{x}'];p=[J[f'thumb_0{j}_{x}'] for j in(1,2,3)]+[J.get(f'thumb_03_{x}>')];dt=n(p[1]-p[0]);ht=n(np.cross(dt,n(pal*.75-lat*.65)))
            for j,an2 in enumerate({'poing':(38,42,48),'ouverte':(-14,-4,-6),'repos':(4,8,8)}[g]):
                if j==0 and g=='poing': R=R@rot(dm,r(-sg*0))
                R=R@rot(ht,r(an2));G[f'thumb_0{j+1}_{x}']=R
            a,e,m=J[f'thigh_{x}'],J[f'calf_{x}'],J[f'foot_{x}'];d0,f0=n(e-a),n(m-e);h=np.cross(d0,f0);a0=np.degrees(np.arctan2(np.linalg.norm(h),d0@f0));hd=n(np.cross(d0,-A));h0=hd  # one hinge, straight ahead
            a0=a0 if h@hd>0 else -a0
            D,H,fl=q.get(f'jambe_{x}',(None,)*3)
            if D is None: G[f'thigh_{x}']=G['pelvis'];G[f'calf_{x}']=G['pelvis'];G[f'foot_{x}']=G['pelvis']
            else:
                D=n(np.array(D,float)*[sg,1,1]);H=np.array(H,float)*[1,sg,sg];B=q.get('base_jambes',np.eye(3));G[f'thigh_{x}']=B@cadre(D,H)@cadre(d0,h0).T;G[f'calf_{x}']=G[f'thigh_{x}']@rot(h0,r(fl-a0));G[f'foot_{x}']=B@rot(U,r(sg*q.get(f'pied_{x}',(0,0))[0]))@rot([1,0,0],r(q.get(f'pied_{x}',(0,0))[1]))
            G[f'ball_{x}']=G[f'foot_{x}']
        for x in 'lr':
            up,lo,cl=G[f'upperarm_{x}'],G[f'lowerarm_{x}'],G[f'clavicle_{x}'];d0=n(J[f'lowerarm_{x}']-J[f'upperarm_{x}']);f0=n(J[f'hand_{x}']-J[f'lowerarm_{x}'])
            G[f'epaule_{x}']=cl@demi(cl.T@up);G[f'bras_{x}']=up@rot(d0,-tors(cl.T@up,d0)*.5);G[f'coude_{x}']=up@demi(up.T@lo)
            tw=tors(lo.T@G[f'hand_{x}'],f0);G[f'tors1_{x}']=lo@rot(f0,tw/2);G[f'tors2_{x}']=lo@rot(f0,tw)
            th,ca,pe=G[f'thigh_{x}'],G[f'calf_{x}'],G['pelvis'];d0=n(J[f'calf_{x}']-J[f'thigh_{x}']);G[f'hanche_{x}']=pe@demi(pe.T@th);G[f'cuisse_{x}']=th@rot(d0,-tors(pe.T@th,d0)*.5);G[f'genou_{x}']=th@demi(th.T@ca)
        T={}
        for b in s.OS:
            p=s.PAR[b];jp=J[b] if p is None else G[p]@J[b]+T[p];T[b]=jp-G[b]@J[b]
        for x in 'lr':
            for o,B in(('epaule','upperarm'),('bras','upperarm'),('coude','lowerarm'),('tors1','lowerarm'),('tors2','lowerarm'),('hanche','thigh'),('cuisse','thigh'),('genou','calf')):
                j=J[f'{B}_{x}'];T[f'{o}_{x}']=G[f'{B}_{x}']@j+T[f'{B}_{x}']-G[f'{o}_{x}']@j
        return np.stack([G[b] for b in s.TOUS]),np.stack([T[b] for b in s.TOUS])
def peau(P,Z,M): return np.einsum('vb,bij,vj->vi',Z,M[0],P,optimize=True)+Z@M[1]

dj=lambda x=.02,k=4:((x,-1,.02),(1,0,.10),k)
B1=((.24,-.96,-.01),(-1,0,.25),16,0,0)
E3=np.eye(3)
POSES={
 'debout':dict(clav_l=-5,clav_r=-5,bras_l=B1,bras_r=B1,jambe_l=dj(),jambe_r=dj(),pied_l=(10,0),pied_r=(10,0)),
 'plie':dict(tete=(0,0,0),bras_l=((.30,-.94,.16),(-1,-.1,.10),130,0,0),main_l='poing',bras_r=((.98,-.16,.12),(0,-.25,-1),130,0,0),clav_r=6,main_r='poing',jambe_l=dj(),jambe_r=dj(),pied_l=(10,0),pied_r=(10,0)),
 'accroupi':dict(bassin=(0,18,0),buste=(0,18,0),tete=(0,-26,0),bras_l=((.12,-.55,.82),(-1,0,0),58,0,0),bras_r=((.12,-.55,.82),(-1,0,0),58,0,0),jambe_l=((.30,-.10,.95),(1,.1,-.28),124),jambe_r=((.30,-.10,.95),(1,.1,-.28),124),pied_l=(17,0),pied_r=(17,0)),
 'genou':dict(buste=(-42,6,0),tete=(18,0,0),bras_l=((.12,-.62,.76),(-1,0,0),95,0,0),main_l='poing',bras_r=((.16,-.86,-.50),(-1,0,0),80,0,0),main_r='poing',jambe_l=((.05,.12,.99),(1,0,0),100),jambe_r=dj(.03,8),pied_l=(0,8),pied_r=(8,0)),
 'leves':dict(tete=(0,-6,0),clav_l=20,clav_r=20,bras_l=((.30,.95,.02),(0,.3,1),14,0,0),bras_r=((.30,.95,.02),(0,.3,1),14,0,0),main_l='ouverte',main_r='ouverte',jambe_l=dj(.05),jambe_r=dj(.05),pied_l=(10,0),pied_r=(10,0)),
 'mains':dict(bras_l=((.25,-.75,.62),(-1,0,0),70,0,0),bras_r=((.25,-.75,.62),(-1,0,0),70,0,0),main_l='ouverte',main_r='poing',jambe_l=dj(),jambe_r=dj(),pied_l=(10,0),pied_r=(10,0)),
}
