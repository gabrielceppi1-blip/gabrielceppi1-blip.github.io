"""fab_gu.py [noms] : tous les objets des traces de guerre et des cachettes -> ../pret/gu_kit.json|bin. bash py.sh fab_gu.py. Origine au sol."""
import sys,os,json,math,random,copy,numpy as np
os.environ['PV']='potager';Q='/tmp/claude-0/s/676820219990/scratchpad/equipes/';sys.path.insert(0,Q+'petits3/donnees')
from bat_pv import *
D=Q+'guerre/';MK='ind_gu_';Z={};JA,BLEU,OR,GRF,NOI,TAN,OLI,SAU,PAI,GRI,TOL=1,4,9,6,13,14,7,19,17,5,10
def mat(n):
    k=MK+n;MATL[k]=dict(couleur='gu_%s_col.webp'%n,rugosite_metal='gu_%s_arm.webp'%n,rugosite=.6,metal=0.,verre=False);COTE[k]=1.
    if os.path.exists(D+'pret/gu_%s_nor.webp'%n): MATL[k]['relief']='gu_%s_nor.webp'%n
    return k
def tex(n,cote,rug=.7,metal=0.):
    m='ind_im_enduit_gu_'+n;MATL[m]=dict(couleur='gu_%s_col.webp'%n,relief='gu_%s_nor.webp'%n,rugosite_metal='gu_%s_arm.webp'%n,rugosite=rug,metal=metal,verre=False);COTE[m]=cote;return m
CARL,CARI,TOI=tex('carl',2.),tex('cari',2.),tex('toile',2.)
def mod(m,B): z=Z.setdefault(m,dict(np.load(D+'mod/%s.npz'%m)));return z['n0' if B.pres else 'n2' if B.loin else 'n1'].astype(float)
def bouge(A,x=0,y=0,z=0,a=0,s=1.,rx=0,ry=0):
    g,p,q=map(math.radians,(a,rx,ry));c,s_=math.cos(g),math.sin(g);R=np.array([[c,-s_,0],[s_,c,0],[0,0,1]])@np.array([[math.cos(q),0,math.sin(q)],[0,1,0],[-math.sin(q),0,math.cos(q)]])@np.array([[1,0,0],[0,math.cos(p),-math.sin(p)],[0,math.sin(p),math.cos(p)]])
    A=A.copy();A[...,:3]=A[...,:3]*s@R.T+np.array([x,y,z]);A[...,3:6]=A[...,3:6]@R.T;return A
def met(B,A,k,t=0):
    if len(A): B.tri(k,A[...,:3].reshape(-1,3),A[...,3:6].reshape(-1,3),A[...,6:8].reshape(-1,2),t,np.arange(len(A)*3).reshape(-1,3))
def pm(B,n,x=0,y=0,z=0,a=0,s=1.,rx=0,ry=0,col=True):
    """a converted model set inside a bigger object"""
    A=bouge(mod(n,B),x,y,z,a,s,rx,ry);met(B,A,mat(n))
    if col and B.pres: P=A[...,:3].reshape(-1,3);p,q=P.min(0),P.max(0);B.bloc(SOL,p[0]+.03,q[0]-.03,p[1]+.03,q[1]-.03,p[2],q[2]-.02)
def scinde(A,n,d):
    """cuts loose triangles along a plane: (n.p<d, the rest)"""
    q=A[...,:3]@np.array(n,float)-d;i=(q<=1e-6).all(1);o=(q>=-1e-6).all(1)&~i;x=~(i|o);I,O=[A[i]],[A[o]]
    for T,s in zip(A[x],q[x]):
        for g,L in((1,I),(-1,O)):
            P=[]
            for a in range(3):
                b_=(a+1)%3
                if s[a]*g<=0: P.append(T[a])
                if s[a]*s[b_]<0: P.append(T[a]+s[a]/(s[a]-s[b_])*(T[b_]-T[a]))
            L+=[np.stack([P[0],P[k],P[k+1]])[None] for k in range(1,len(P)-1)]
    return np.concatenate(I),np.concatenate(O)
def dedans(A,*pl):
    O=[]
    for n,d in pl: A,o=scinde(A,n,d);O.append(o)
    return A,np.concatenate(O)
def boite_(A,x0=None,x1=None,y0=None,y1=None,z0=None,z1=None):
    pl=[(n,d) for v,n,d in((x0,(-1,0,0),-(x0 or 0)),(x1,(1,0,0),x1),(y0,(0,-1,0),-(y0 or 0)),(y1,(0,1,0),y1),(z0,(0,0,-1),-(z0 or 0)),(z1,(0,0,1),z1)) if v is not None];return dedans(A,*pl)
def mur_uv(A,k=2.):
    """picture laid along the biggest side of each triangle, in metres"""
    A=A.copy();n=np.abs(np.cross(A[:,1,:3]-A[:,0,:3],A[:,2,:3]-A[:,0,:3])).argmax(1)
    for i,(u,v) in enumerate(((1,2),(0,2),(0,1))): w=n==i;A[w,:,6]=A[w][...,u]/k;A[w,:,7]=-A[w][...,v]/k
    return A
def envers(A,e=0.): A=A[:,::-1].copy();A[...,3:6]*=-1;A[...,:3]+=A[...,3:6]*e;return A
def sim(n,boite=None,h=None):
    def f(B): 
        A=mod(n,B);met(B,A,mat(n))
        if B.pres:
            P=A[...,:3].reshape(-1,3);a,b_=P.min(0),P.max(0);[B.bloc(SOL,*q) for q in(boite if boite is not None else [(a[0]+.05,b_[0]-.05,a[1]+.05,b_[1]-.05,0,h or b_[2]-.03)])]
    return f
def mesh(n):
    def f(B): met(B,mod(n,B),mat(n));B.pres and B.col.extend(list(Z[n]['n1'].astype(float)[...,:3]))
    return f
def rnd(g): return random.Random(g)
def corde(B,a,b_,t=CREM,r=.012): B.loin or B.tube([a,b_],r,PE,3,t)
def drap2(B,P,m=None,t=0):
    """cloth: grid of points [i][j], seen from both sides"""
    P=np.array(P,float);m=m or TOI
    for i in range(P.shape[0]-1):
        for j in range(P.shape[1]-1):
            q=[P[i,j],P[i+1,j],P[i+1,j+1],P[i,j+1]];n=np.cross(q[1]-q[0],q[3]-q[0]);n/=np.linalg.norm(n)+1e-9;quad(B,q,tuple(n),m,t);quad(B,[tuple(c-n*.012) for c in q[::-1]],tuple(-n),m,t)
# ------------------------------------------------------------------ l'avion
_AV={}
def creuse(A):
    """takes away what the free model hides inside the fuselage (partitions)"""
    c=(_AV['zb']+_AV['zt'])/2;m=A[...,:3].mean(1);n=np.cross(A[:,1,:3]-A[:,0,:3],A[:,2,:3]-A[:,0,:3]);nx=abs(n[:,0])/(np.linalg.norm(n,axis=1)+1e-12);r=np.hypot(m[:,1],m[:,2]-c);R_=np.hypot(A[...,1],A[...,2]-c).max(1);w=(m[:,0]>XQ-4.2)&(m[:,0]<_AV['nez']-4.2);x=w&(((r<1.3)&(nx>.6))|(R_<(np.where(m[:,0]>XQ,1.12,.75))));print('  cloisons otees',int(x.sum()));return A[~x]
def avion_():
    if not _AV:
        z={}
        for k in('n0','n1','n2'):
            A=np.load(D+'mod/avion.npz')[k].astype(float)
            if k=='n0': w=A[abs(A[...,1])>6][...,0];_AV['tour']=0 if w.mean()>0 else 180
            z[k]=bouge(A,a=_AV['tour'])
        A=z['n0'];s=tranche(A,0,-1.5);y=np.interp(0,[0,1],[0,1]);h=[p for a,b_ in s for p in([a+(b_-a)*(-a[0]/(b_[0]-a[0]))] if a[0]*b_[0]<0 else [])];h=np.array(h)[:,1];_AV.update(zb=float(h.min()),zt=float(h.max()),nez=float(A[...,0].max()),z=z,queue=float(A[...,0].min()));[z.__setitem__(k_,creuse(z[k_])) for k_ in z];print('AVION',{k:v for k,v in _AV.items() if k!='z'})
    return _AV
def tranche(A,ax,v):
    """segments where the plane axis=v meets the mesh, in the two other axes"""
    q=A[...,ax]-v;o=[i for i in range(3) if i!=ax];S_=[]
    for T,s in zip(A,q):
        P=[T[a][o]+s[a]/(s[a]-s[(a+1)%3])*(T[(a+1)%3][o]-T[a][o]) for a in range(3) if s[a]*s[(a+1)%3]<0]
        if len(P)==2: S_.append((P[0],P[1]))
    return S_
def rayon(S_,c,th):
    d=np.array([math.cos(th),math.sin(th)]);r=9.
    for a,b_ in S_:
        e=b_-a;m=d[0]*-e[1]+d[1]*e[0]
        if abs(m)<1e-9: continue
        w=a-c;t=(w[0]*-e[1]+w[1]*e[0])/m;u=(d[0]*w[1]-d[1]*w[0])/m
        if t>.5 and -1e-6<=u<=1+1e-6: r=min(r,t)
    return r
def peau(xs,zf,ech=.95):
    """inner skin of the fuselage measured on the real model: rows of points above the floor zf"""
    V=avion_();A=V['z']['n0'];L=[]
    for x in xs:
        s=tranche(A,0,x);c=np.array([0.,(V['zb']+V['zt'])/2]);r=[]
        for th in np.radians(np.linspace(-62,242,17)): k=rayon(s,c,th);r.append(k if k<2.6 else np.nan)
        r=np.array(r);g=np.isnan(r);r[g]=np.interp(np.nonzero(g)[0],np.nonzero(~g)[0],r[~g]) if (~g).any() else 1.4;r=np.minimum(r,np.median(r)*1.25)*ech-.03;L.append([(x,c[0]+q*math.cos(t),max(c[1]+q*math.sin(t),zf)) for q,t in zip(r,np.radians(np.linspace(-62,242,17)))])
    return np.array(L)
def en_tri(G):
    """grid of points -> loose triangles looking inwards"""
    O=[]
    for i in range(len(G)-1):
        for j in range(G.shape[1]-1):
            for t in((G[i,j],G[i,j+1],G[i+1,j+1]),(G[i,j],G[i+1,j+1],G[i+1,j])):
                t=np.array(t);n=np.cross(t[1]-t[0],t[2]-t[0]);l=np.linalg.norm(n)
                if l<1e-6: continue
                n/=l;c=t.mean(0)
                if n[1]*c[1]+n[2]*(c[2]-G[i,:,2].mean())>0: t=t[::-1];n=-n
                O.append(np.c_[t,np.tile(n,(3,1)),np.zeros((3,2))])
    return np.array(O)
XQ=-4.4
def avion_avant(B):
    V=avion_();zb=V['zb'];g=zb+.32;zf=zb+.42;A=V['z']['n0' if B.pres else 'n2' if B.loin else 'n1'];nz=V['nez'];n=N3((1,.16,.22));dec=lambda M:bouge(M,z=-g)
    A=scinde(A,-n,-(n@np.array([XQ,0,(zb+V['zt'])/2])))[0];A=scinde(A,(0,1,0),6.3)[0];PO_=dict(x0=-3.2,x1=-1.75,y0=.2,z0=zf-.02,z1=zf+2.12)
    A=boite_(A,**PO_)[1]
    if not B.loin:      # cockpit glass
        c=(zb+V['zt'])/2;h=(V['zt']-zb)/2
        for x0,x1 in((nz-4.0,nz-3.45),(nz-3.35,nz-2.8),(nz-2.7,nz-1.9)):
            for y0,y1 in((.12,3),(-3,-.12)): v_,A=boite_(A,x0=x0,x1=x1,y0=y0,y1=y1,z0=c+.34*h,z1=c+.80*h);met(B,dec(bouge(v_,z=.0)),PE,NOI)
    met(B,dec(mur_uv(A)),CARL)
    s=tranche(V['z']['n1'],1,6.25);C=np.mean([p for q in s for p in q],0)          # the broken wing: closed end, torn ribs
    for a,b_ in s: FA._tri(B,[(p[0],6.29,p[1]-g) for p in(C,a,b_)],PE,GRF,(0,1,0))
    x1=nz-4.3;xs=np.unique(np.r_[np.arange(XQ+.15,x1,1.3 if not B.loin else 4.),-3.2,-1.75,x1]);G=peau(xs,zf);I=boite_(en_tri(G),**{**PO_,'y0':.6})[1];met(B,dec(mur_uv(I)),CARI);w=lambda x:float(np.interp(x,xs,abs(G[:,[0,-1],1]).min(1)))
    fl=[(x,s_*w(x)) for s_ in(1,-1) for x in(xs if s_>0 else xs[::-1])];FA._tri(B,[(x,y,zf-g) for x,y in fl],BH,0,(0,0,1))
    P=[(x1,p[1],p[2]-g) for p in G[-1]];FA._tri(B,P[::-1],PE,SAU,(-1,0,0));FA._tri(B,[(x1-.02,y,z-g) for y,z in((-.42,zf),(.42,zf),(.42,zf+1.85),(-.42,zf+1.85))],PE,GRF,(-1,0,0))
    if B.pres:
        B.col.extend(list(dec(I)[...,:3]));R_=dec(boite_(V['z']['n2'],y1=6.3)[0]);B.col.extend(list(R_[abs(R_[...,1]).min(1)>1.75][...,:3]))
        for a in range(len(xs)-1): B.col.extend([np.array([(xs[a],-w(xs[a]),zf-g),(xs[a+1],-w(xs[a+1]),zf-g),(xs[a+1],w(xs[a+1]),zf-g)]),np.array([(xs[a],-w(xs[a]),zf-g),(xs[a+1],w(xs[a+1]),zf-g),(xs[a],w(xs[a]),zf-g)])])
        B.bloc(SOL,x1,x1+.2,-1.6,1.6,0,3.);B.bloc(SOL,x1,nz-.4,-1.2,1.2,0,2.6)
    if B.loin: return
    for i,x in enumerate(xs[:-1]):
        if -3.25<x<-1.7: continue
        q=G[i][1:-1] if B.pres else G[i][1:-1:3];B.tube([(p[0],p[1]*.985,p[2]-g-.02) for p in q],.045,PE,4,SAU)
    for x in(-3.2,-1.75): bx(B,SOL,x-.03,x+.03,w(x)+.16,w(x)+.36,zf-g,zf-g+2.16,PE,'xXyYZ',GRF)
    bx(B,SOL,-3.23,-1.72,w(-2.4)+.0,w(-2.4)+.3,zf-g+2.08,zf-g+2.16,PE,'xXyYzZ',GRF)
    for x in np.arange(.2,x1-.8,1.3):           # windows: daylight inside, dark outside
        for s_ in(-1,1):
            y=s_*(w(x)+.12);r=rayon(tranche(V['z']['n1'],0,x),np.array([0.,(zb+V['zt'])/2]),math.radians(8 if s_>0 else 172));z=zf-g+1.32
            if r<2.5: ye=s_*r*.99;quad(B,[(x-.2,ye+s_*.025,z),(x+.2,ye+s_*.025,z),(x+.2,ye+s_*.02,z+.4),(x-.2,ye+s_*.02,z+.4)],(0,s_,0),PE,NOI);yi=s_*(r*.95-.07);quad(B,[(x-.2,yi,z),(x+.2,yi,z),(x+.2,yi,z+.4),(x-.2,yi,z+.4)],(0,-s_,0),PE,18)
    for s_ in(-1,):                             # one canvas bench along the side
        x0,xe=-1.4,x1-3.2;y=s_*(min(w(x0),w(xe))-.30);bx(B,SOL,x0,xe,y-.24,y+.24,zf-g+.42,zf-g+.46,TOI,'xXyYzZ',0);B.pres and B.bloc(SOL,x0,xe,y-.24,y+.24,zf-g,zf-g+.46)
        for x in np.arange(x0+.1,xe,1.2): bx(B,SOL,x-.02,x+.02,y-s_*.2-.02,y-s_*.2+.02,zf-g,zf-g+.42,PE,'xXyY',GRF)
    f=zf-g;pm(B,'caisse_v',x1-1.0,-.62,f,90);pm(B,'caisse_m',x1-1.1,.75,f,8);0
    B.tube([(XQ+.4,.7,V['zt']-g-.55),(XQ+.1,.65,V['zt']-g-.9),(XQ+.25,.75,V['zt']-g-1.15)],.014,PE,4,ROU);B.tube([(XQ+.4,-.7,V['zt']-g-.5),(XQ-.1,-.8,V['zt']-g-.8)],.014,PE,4,JA)
    lampe(B,3.,0,V['zt']-g-.25,1.5,7.)
def avion_queue(B):
    V=avion_();zb=V['zb'];c=(zb+V['zt'])/2;A=V['z']['n0' if B.pres else 'n2' if B.loin else 'n1'];n=N3((1,-.18,.15));A=scinde(A,n,float(n@np.array([XQ-.35,0,c])))[0]
    xs=np.linspace(XQ-.55,XQ-3.6,4);G=peau(xs[::-1],zb+.30);I=en_tri(G);T=lambda M:bouge(bouge(M,x=-(XQ-.35),z=-c),a=0,ry=-6.5)
    A=T(A);z=float(A[...,2].min())+.22;W=lambda M:bouge(M,z=-z);A=W(A);met(B,mur_uv(A),CARL);met(B,W(T(mur_uv(I))),CARI);P=[tuple(q) for q in W(T(np.array([[(*p,0,0,1,0,0) for p in G[0]]])))[0,:,:3]];FA._tri(B,P,PE,GRF,(1,0,0))
    if B.pres: B.col.extend(list(W(T(scinde(V['z']['n2'],n,float(n@np.array([XQ-.35,0,c])))[0]))[...,:3]));B.col.extend(list(W(T(I))[...,:3]))
def avion_aile(B):
    V=avion_();A=scinde(V['z']['n0' if B.pres else 'n2' if B.loin else 'n1'],(0,-1,0),-6.4)[0];P=A[...,:3].reshape(-1,3);m=(P.min(0)+P.max(0))/2;T=lambda M:bouge(bouge(M,x=-m[0],y=-m[1],z=-m[2]),rx=-5,ry=3);A=T(A);z=float(np.percentile(A[...,2],3))+.05;A=bouge(A,z=-z);met(B,mur_uv(A),CARL)
    s=tranche(V['z']['n1'],1,6.45);C=np.mean([p for q in s for p in q],0)
    for a,b_ in s: q=bouge(T(np.array([[(p[0],6.41,p[1],0,-1,0,0,0) for p in(C,a,b_)]])),z=-z)[0,:,:3];FA._tri(B,[tuple(p) for p in q],PE,GRF,(0,-1,0))
    if B.pres: B.col.extend(list(A[...,:3][::1] if len(A)<900 else bouge(T(scinde(V['z']['n2'],(0,-1,0),-6.4)[0]),z=-z)[...,:3]))
# ------------------------------------------------------------------ la file de voitures
VI=json.load(open(D+'donnees/vitres.json')) if os.path.exists(D+'donnees/vitres.json') else {}
def auto(n,portes=(1,),toit=0,coffre=0,ang=60):
    def f(B):
        A=mod(n,B);k=mat(n);P0=A[...,:3].reshape(-1,3)
        if n in VI and not B.loin:
            a,b_=map(np.array,VI[n])
            for s in portes:
                x0,x1=a[0]-.05,b_[0]+.03;ym=min(abs(a[1]),abs(b_[1]))-.07;q=dict(x0=x0,x1=x1,z0=.31,z1=b_[2]+.035);q.update(dict(y0=ym) if s>0 else dict(y1=-ym));d,A=boite_(A,**q)
                if not len(d): continue
                yh=float(abs(d[...,1]).max())-.04;h=np.array([x1,s*yh,0]);g=math.radians(ang)*(-s);c,s_=math.cos(g),math.sin(g);R_=np.array([[c,-s_,0],[s_,c,0],[0,0,1]]);M=envers(d,.05);d,M=(np.concatenate([(m[...,:3]-h)@R_.T+h,m[...,3:6]@R_.T,m[...,6:]],2) for m in(d,M));met(B,d,k);met(B,M,PE,GRF)
                if B.pres: P=d[...,:3].reshape(-1,3);e=h+R_@np.array([-(x1-x0),0,0]);B.col.extend([np.array([h+(0,0,.3),e+(0,0,.3),e+(0,0,1.3)]),np.array([h+(0,0,.3),e+(0,0,1.3),h+(0,0,1.3)])])
        met(B,A,k)
        P=P0;zt=float(P[:,2].max())-(.0 if n in('auto_e',) else .015);L=float(P[:,0].max())
        if B.pres: B.bloc(SOL,-L+.1,L-.1,-.78,.78,.15,.95);B.bloc(SOL,-1.5,.7,-.66,.66,.95,zt)
        if B.loin: return
        if toit:
            for x in(-1.0,.1): bx(B,SOL,x-.02,x+.02,-.62,.62,zt+.01,zt+.05,PE,'xXyYzZ',GRF)
            z=zt+.05
            if toit==1: pm(B,'valise_a',-.8,.18,z,90,1.05,col=False);pm(B,'valise_a',-.18,-.2,z,8,col=False);pm(B,'valise_b',-.2,.32,z,94,col=False);y0,y1=-.5,.55;h=.46
            if toit==2: bx(B,SOL,-1.35,.42,-.60,.60,z,z+.17,PE,'xXyYzZ',CREM);[bx(B,SOL,x-.05,x+.05,-.605,.605,z+.001,z+.174,PE,'xXyYzZ',BLEU) for x in(-1.1,-.65,-.2,.25)];pm(B,'valise_b',-.9,0,z+.17,80,col=False);h=.36
            if toit==3: B.tube([(-1.2,.32,z+.19),(.3,.32,z+.19)],.19,PE,9,ROU,True);B.tube([(-1.1,-.12,z+.15),(.2,-.12,z+.15)],.15,PE,9,TAN,True);pm(B,'valise_a',-.6,-.46,z,4,.8,col=False);h=.40
            for x in(-.95,-.05): B.tube([(x,-.66,zt-.02),(x,-.45,z+h),(x,.45,z+h),(x,.66,zt-.02)],.013,PE,3,PAI)
        if coffre: x=-L+.52;pm(B,'valise_b',x,.28,.72,86,.95,col=False);pm(B,'valise_a',x+.05,-.30,.72,82,col=False)
    return f
def bagages(B): pm(B,'valise_a',0,0,0,18);pm(B,'valise_a',.75,.25,0,-30);B.loin or pm(B,'valise_b',.05,.06,.31,-14,.9)
def epars(B):
    """a case fallen open, clothes around it"""
    pm(B,'valise_b',0,0,0,25)
    if B.loin: return
    for x,y,a,w,h,t in((.75,.2,20,.5,.35,ROU),(1.1,-.35,-40,.6,.3,BLA),(.45,-.55,70,.45,.4,BLEU),(-.6,.5,10,.5,.3,PAI)):
        c,s=math.cos(math.radians(a)),math.sin(math.radians(a));quad(B,[(x+u*c-v*s,y+u*s+v*c,.018+.02*((u>0)^(v>0))) for u,v in((-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2))],Z3,PE,t)
# ------------------------------------------------------------------ barrages
def frise(B):
    B.barre((-1.6,0,.62),(1.6,0,.62),Z3,.13,.13,BV,0,True)
    for i in range(7 if not B.loin else 4):
        x=-1.45+i*(2.9/(6 if not B.loin else 3))
        for s in(-1,1): B.barre((x,-s*.62,.0),(x,s*.52,1.16),X3,.075,.075,BV,0,True)
    if B.loin: return
    for k,(y,z) in enumerate(((.34,.98),(-.34,.98),(.42,.36),(-.42,.36))):
        n=26 if B.pres else 9;B.tube([(-1.5+3.*i/n,y+.05*math.sin(i*2.1+k),z+.05*math.cos(i*2.1+k)) for i in range(n+1)],.009,PE,3,GRI)
        if B.pres:
            for i in range(0,n,2): x=-1.5+3.*i/n;B.barre((x,y-.05,z-.05),(x+.03,y+.05,z+.05),X3,.008,.008,PE,GRI,False)
    B.pres and B.bloc(SOL,-1.6,1.6,-.42,.42,0,1.1)
def levante(B):
    """lifted road barrier: red and white arm, counterweight"""
    bx(B,SOL,-.17,.17,-.17,.17,0,1.05,PE,'xXyYZ',GRI,True);bx(B,SOL,-.21,.21,-.21,.21,0,.08,'ind_beton_use','xXyYZ');g=math.radians(58);n=8;L=4.8
    for i in range(n): a,b_=.1+L*i/n,.1+L*(i+1)/n;B.barre((a*math.cos(g),-.22,1.+a*math.sin(g)),(b_*math.cos(g),-.22,1.+b_*math.sin(g)),(0,1,0),.10,.07,PE,BLA if i%2 else ROU,i==n-1)
    B.barre((.1*math.cos(g),-.22,1.+.1*math.sin(g)),(-.75*math.cos(g),-.22,1.-.75*math.sin(g)),(0,1,0),.10,.07,PE,GRF,True);bx(B,SOL,-.62,-.26,-.34,-.10,.30,.62,PE,'xXyYzZ',GRF);B.tube([(0,-.28,1.),(0,.05,1.)],.06,PE,8,GRF,True)
def panneau_(B):
    """painted plank on two stakes: a white hand (stop), red frame"""
    for x in(-.75,.75): pot(B,x,0,0,1.75,.09,BV,0,False)
    bx(B,SOL,-.95,.95,-.06,-.02,.85,1.65,BH,'xXyYzZ');bx(B,SOL,-.88,.88,-.075,-.06,.92,1.58,PE,'xXyzZ',ROU);bx(B,SOL,-.80,.80,-.082,-.07,1.0,1.50,PE,'xXyzZ',BLA)
    if B.loin: return
    quad(B,[(-.62,-.087,1.18),(.30,-.087,1.18),(.30,-.087,1.32),(-.62,-.087,1.32)],(0,-1,0),PE,ROU);FA._tri(B,[(.26,-.087,1.06),(.66,-.087,1.25),(.26,-.087,1.44)],PE,ROU,(0,-1,0));B.pres and B.bloc(SOL,-.95,.95,-.08,.05,0,1.65)
def brasero(B):
    B.tour((0,0,0),[(.29,0),(.29,.3),(.305,.31),(.305,.34),(.29,.35),(.29,.6),(.305,.61),(.305,.64),(.29,.65),(.29,.88),(.26,.88),(.26,.6),(0,.58)],PE,14 if B.pres else 7,12);B.bloc(SOL,-.25,.25,-.25,.25,0,.86)
    if B.loin: return
    q=rnd(4)
    for i in range(6): a=q.uniform(0,6.28);B.barre((.18*math.cos(a),.18*math.sin(a),.55),(.24*math.cos(a+2.4),.24*math.sin(a+2.4),1.02),(0,1,0),.05,.05,BV,0,True)
    for i in range(7): a=i*.9;quad(B,[(.295*math.cos(a+d),.295*math.sin(a+d),z) for d,z in((-.1,.42),(.1,.42),(.1,.52),(-.1,.52))],(math.cos(a),math.sin(a),0),PE,NOI)
def table_carte(B):
    bx(B,SOL,-.85,.85,-.5,.5,.74,.78,BH,'xXyYzZ')
    for x in(-.62,.62): [B.barre((x,-s*.42,0),(x,s*.42,.74),X3,.05,.05,BV,0,True) for s in(-1,1)]
    B.pres and B.bloc(SOL,-.85,.85,-.5,.5,0,.78)
    if B.loin: return
    z=.785;R_=lambda x0,x1,y0,y1,t,e=0.:quad(B,[(x0,y0,z+e),(x1,y0,z+e),(x1,y1,z+e),(x0,y1,z+e)],Z3,PE,t);R_(-.62,.45,-.40,.40,CREM);R_(-.55,-.2,-.05,.34,SAU,.002);R_(.02,.38,-.34,-.02,SAU,.002)
    B.tube([(-.6,-.22,z+.003),(-.3,-.12,z+.003),(-.05,.05,z+.003),(.2,.12,z+.003),(.44,.3,z+.003)],.012,PE,3,BLEU);[B.tube([(cx+.07*math.cos(k*.785),cy+.07*math.sin(k*.785),z+.004) for k in range(9)],.006,PE,3,ROU) for cx,cy in((-.35,-.25),(.2,.24),(.12,-.2))]
    B.tour((.66,.25,z),[(.045,0),(.045,.09),(.035,.09),(.035,.02),(0,.02)],PE,9,ROU);B.barre((.5,-.3,z+.01),(.72,-.18,z+.01),Z3,.012,.012,PE,JA,True);pm(B,'jerry',.95,.75,0,20,col=False)
def bache_toit(B):
    """tarpaulin on six poles, open to the front"""
    X,Y=2.3,1.7
    for x in(-X,0,X): pot(B,x,-Y,0,2.45,.07,BV,0,False);pot(B,x,Y,0,1.95,.07,BV,0,False);B.pres and [B.bloc(SOL,x-.04,x+.04,s*Y-.04,s*Y+.04,0,2.) for s in(-1,1)]
    n=9 if B.pres else 5 if not B.loin else 3;drap2(B,[[(-X-.3+(2*X+.6)*i/(n-1),-Y-.35+(2*Y+.7)*j/4,2.5-.5*j/4-.13*math.sin(math.pi*j/4)*(1+.4*math.sin(i*1.7))-.07*abs(math.sin(math.pi*i/(n-1)*2))) for j in range(5)] for i in range(n)])
    drap2(B,[[(-X-.3+(2*X+.6)*i/(n-1),Y+.35+.06*math.sin(i*2.),1.98-.85*j) for j in range(2)] for i in range(n)])
    for x in(-X,X):
        for s in(-1,1): corde(B,(x,s*(Y+.3),2.4 if s<0 else 1.95),(x*1.35,s*(Y+1.5),0))
def caisses(B): pm(B,'caisse_v',0,0,0,4);pm(B,'caisse_v',.1,.62,0,-3);pm(B,'caisse_m',.05,.25,.52,8);B.loin or pm(B,'caisse_f',1.35,.2,0,82)
def caisses_med(B):
    pm(B,'caisse_m',0,0,0,3);pm(B,'secours',.02,.02,.44,12,1.1);pm(B,'secours',.95,.12,0,-20,1.25)
    if not B.loin: pm(B,'secours',.93,.16,.53,30,.85,col=False);[B.tube([(x,.62,.10),(x+.5,.62,.10)],.09,PE,8,BLA,True) for x in(-.5,.06)];B.tube([(-.2,.62,.26),(.3,.62,.26)],.09,PE,8,BLA,True)
def outils(B):
    """toolbox, spare wheel lying, jerry cans"""
    bx(B,SOL,-.28,.28,-.14,.14,0,.2,PE,'xXyYzZ',ROU,True);B.loin or B.tube([(-.2,0,.2),(-.2,0,.31),(.2,0,.31),(.2,0,.2)],.014,PE,5,GRF);B.tour((1.1,.35,0),[(.28,0),(.5,0),(.52,.05),(.52,.21),(.5,.26),(.28,.26),(.26,.13)],PE,16 if B.pres else 8,NOI);B.tour((1.1,.35,.1),[(.27,.0),(.27,.05),(0,.05)],PE,10,GRI);B.bloc(SOL,.7,1.5,-.05,.75,0,.26)
    pm(B,'jerry',-.75,.25,0,15);B.loin or pm(B,'jerry',-.68,.52,0,-8,col=False)
def camion_(ouvert):
    """army lorry with its tarpaulin ; ouvert: bonnet raised on a dead engine"""
    def f(B):
        A=mod('camion_a',B);k=mat('camion_a');P=A[...,:3].reshape(-1,3);L=float(P[:,0].max())
        if ouvert and not B.loin:
            h=(.98,0,1.76);d,A=boite_(A,x0=.98,x1=2.12,y0=-.56,y1=.56,z0=1.40)
            if len(d): h=(.98,0,float(d[...,2].max())-.03);T=lambda M:bouge(bouge(M,x=-h[0],z=-h[2]),x=h[0],z=h[2],ry=-58);met(B,T(d),k);met(B,T(envers(d,.04)),PE,GRF)
            bx(B,SOL,1.05,2.05,-.5,.5,.9,1.12,PE,'Z',NOI);bx(B,SOL,1.2,1.95,-.22,.22,1.1,1.44,PE,'xXyYZ',GRF);[B.tour((x,s*.13,1.44),[(.05,0),(.05,.07),(0,.07)],PE,7,GRI) for x in(1.3,1.5,1.7,1.88) for s in(-1,1)];B.tube([(1.25,.30,1.2),(1.4,.38,1.38),(1.75,.36,1.36),(2.0,.2,1.2)],.035,PE,5,12)
        met(B,A,k)
        if B.pres: B.bloc(SOL,-L+.1,L-.15,-1.05,1.05,.45,1.45);B.bloc(SOL,-L+.1,.2,-1.1,1.1,1.45,2.8);B.bloc(SOL,.2,.95,-.95,.95,1.45,2.1)
    return f
def tente_med(B):
    """aid tent: front cut open 1,6 m wide, flaps rolled, two cots inside"""
    A=mod('tentemed',B);k=mat('tentemed')
    if B.loin: met(B,A,k);return
    q=dict(x0=-.8,x1=.8,y1=-1.0,z0=-.1,z1=2.25);A=boite_(A,**q)[1];met(B,A,k);met(B,envers(A,.03),k)
    if B.pres: B.col.extend(list(boite_(Z['tentemed']['n1'].astype(float),**q)[1][...,:3]))
    y=float(A[...,1].min())+.42
    for s in(-1,1): B.tube([(s*.86,y,.05),(s*.84,y-.02,1.1),(s*.82,y,2.2)],.075,TOI,7,0,True);pot(B,s*.74,y+.06,0,2.28,.06,BV,0,False)
    B.barre((-.8,y+.06,2.27),(.8,y+.06,2.27),Z3,.06,.06,BV,0,True)
    for s in(-1,1): x=s*1.25;bx(B,SOL,x-.36,x+.36,-.6,1.4,.40,.46,TOI,'xXyYzZ',0,True);bx(B,SOL,x-.30,x+.30,1.0,1.36,.46,.56,PE,'xXyYZ',BLA);bx(B,SOL,x-.36,x+.36,-.55,.35,.462,.49,PE,'xXyYZ',CREM);[bx(B,SOL,x+u-.02,x+u+.02,v-.02,v+.02,0,.40,PE,'xXyY',GRF) for u in(-.32,.32) for v in(-.55,1.35)]
    lampe(B,0,.3,2.75,1.3,5.)
def table_radio(B):
    bx(B,SOL,-.95,.95,-.42,.42,.70,.74,BH,'xXyYzZ',0,True)
    for x in(-.75,.75): [B.barre((x,-s*.36,0),(x,s*.36,.70),X3,.05,.05,BV,0,True) for s in(-1,1)]
    pm(B,'radio',0,.02,.74,0,1.);B.pres and B.bloc(SOL,-.95,.95,-.42,.42,0,1.3);pm(B,'caisse_f',.1,-.95,0,3)
def ferme_antenne(B):
    met(B,mod('antenne',B),mat('antenne'));B.pres and B.bloc(SOL,-.5,.5,-.5,.5,0,11.);h=float(mod('antenne',B)[...,2].max())*.7
    for a in(30,150,270): c,s=math.cos(math.radians(a)),math.sin(math.radians(a));corde(B,(0,0,h),(5.*c,5.*s,0),GRI,.014);bx(B,SOL,5*c-.15,5*c+.15,5*s-.15,5*s+.15,-.2,.14,'ind_beton_use','xXyYZ')
def monument(B):
    """old rusty tank on a stone plinth, one step, plate, four bollards and their chain"""
    bx(B,SOL,-3.5,3.5,-2.1,2.1,-.3,.18,PIE,'xXyYZ',0,True);bx(B,SOL,-3.0,3.0,-1.6,1.6,.18,.92,PIB,'xXyY',0,True);bx(B,SOL,-3.12,3.12,-1.72,1.72,.92,1.06,PIE,'xXyYzZ',0,True);A=bouge(mod('char',B),z=1.05);met(B,A,mat('char'));B.pres and [B.bloc(SOL,-2.1,1.9,-.85,.85,1.05,2.4),B.bloc(SOL,-.7,.7,-.55,.55,2.4,2.95)]
    if B.loin: return
    bx(B,SOL,-.75,.75,-1.66,-1.6,.32,.80,PE,'xXyzZ',12);bx(B,SOL,-.66,.66,-1.675,-1.65,.38,.74,PE,'xXyzZ',PAI);[quad(B,[(-.5,-1.68,z),(.5-.12*(i%2),-1.68,z),(.5-.12*(i%2),-1.68,z+.035),(-.5,-1.68,z+.035)],(0,-1,0),PE,12) for i,z in enumerate((.45,.54,.63))]
    C=[(-3.9,-2.6),(3.9,-2.6),(3.9,2.6),(-3.9,2.6)]
    for x,y in C: B.tour((x,y,0),[(.17,0),(.14,.1),(.12,.62),(.15,.68),(.10,.80),(0,.84)],PE,9 if B.pres else 6,GRF);B.bloc(SOL,x-.12,x+.12,y-.12,y+.12,0,.8)
    for i in(1,2,3): a,b_=C[i],C[(i+1)%4];B.tube([(a[0]+(b_[0]-a[0])*t,a[1]+(b_[1]-a[1])*t,.66-.95*t*(1-t)) for t in np.linspace(0,1,9 if B.pres else 5)],.022,PE,4,GRF)
def para_arbre(B):
    """canopy caught in a tree, its lines, the crate that hangs just above the ground resting on a corner"""
    A=mod('para',B);P=A[...,:3].reshape(-1,3);h=float(P[:,2].max());A=bouge(A,z=-h*.62);A[...,2]*=.62;A=bouge(A,x=.3,y=0,z=5.9,ry=16,rx=-9);A=A[A[...,2].min(1)>1.2] if len(A) else A;met(B,A,mat('para'))
    pm(B,'largage',1.9,-1.4,-.03,24,1.,ry=5)
    for x,y in((1.5,-1.8),(2.3,-1.8),(2.3,-1.0),(1.5,-1.0)): corde(B,(x,y,1.35),(.3+(x-1.9)*2.2,(y+1.4)*2.2,5.2))
def tertre(B):
    """ground prints: dug earth left by a crate that slid"""
    B.tour((0,0,-.05),[(1.0,0),(.75,.16),(.35,.27),(0,.3)],TER,11 if B.pres else 7)
# ------------------------------------------------------------------ tranchee, souterrains (cales sur la grille du terrain : 1 m)
def bords_(B,x0,x1,z0,h=1.45,w=1.0):
    """plank walls on both sides, posts, earth bank and sandbags behind (hides the step of the ground)"""
    for s in(-1,1):
        y=s*w;bx(B,SOL,x0,x1,min(y,y+s*.07),max(y,y+s*.07),z0-.2,.22,BH,'xXyYZ',0,True)
        for x in np.arange(x0+.1,x1,1.6 if not B.loin else 9.): bx(B,SOL,x-.06,x+.06,min(y-s*.12,y),max(y-s*.12,y),z0-.2,.34,BV,'xXyYZ')
        n=int((x1-x0)/1.2)+1 if not B.loin else 3;q=rnd(int(x0*7+s));Y=(y+s*.05,y+s*.55,y+s*1.35,y+s*2.5);G=[[(x0+(x1-x0)*i/(n-1),yy,zz+(q.uniform(-.05,.07) if 0<j<3 else 0)) for j,(yy,zz) in enumerate(zip(Y,(.12,.42,.36,-.12)))] for i in range(n)]
        for i in range(n-1):
            for j in range(3): C=[G[i][j],G[i+1][j],G[i+1][j+1],G[i][j+1]];m=np.cross(np.array(C[1])-C[0],np.array(C[3])-C[0]);m/=np.linalg.norm(m);C,m=(C,m) if m[2]>0 else (C[::-1],-m);quad(B,C,tuple(m),TER);B.pres and B.col.extend([np.array(C)[[0,1,2]],np.array(C)[[0,2,3]]])
def tranchee(B):
    """12 m of trench, floor at -1,76, a covered shelter in the middle"""
    bords_(B,-6,6,-1.8)
    for i in range(12 if B.pres else 4): w=12./(12 if B.pres else 4);bx(B,SOL,-6+i*w+.04,-6+(i+1)*w-.04,-.85,.85,-1.82,-1.76,BH,'xXyYZ')
    for i in range(10 if not B.loin else 1):
        x=-1.4+i*.33;(B.tube([(x,-1.75,.52),(x,1.75,.52)],.16,BV,7 if B.pres else 5,0,True) if not B.loin else bx(B,SOL,-1.5,1.7,-1.75,1.75,.36,.68,BV,'xXyYzZ'))
    B.pres and B.bloc(SOL,-1.5,1.7,-1.7,1.7,.38,.72)
    for i in range(5):
        for j in range(3): (B.pres or i%2==0) and not B.loin and B.tour((-1.1+i*.62,-1.1+j*1.1,.66),[(.36,0),(.42,.1),(.34,.2),(0,.24)],TOI,7)
    if not B.loin: pm(B,'sacs_c',-4.1,-1.75,.30,90);pm(B,'sacs_c',3.7,-1.75,.30,90);pm(B,'caisse_f',4.6,.72,-1.76,2);lampe(B,.1,.3,.30,1.3,5.)
def trou(B,X0,X1,Y0,Y1,H,m,t=0):
    """lid with holes H, flush with the ground, thick 35 cm"""
    xs=sorted({X0,X1,*[q[0] for q in H],*[q[1] for q in H]});ys=sorted({Y0,Y1,*[q[2] for q in H],*[q[3] for q in H]})
    for a,b_ in zip(xs,xs[1:]):
        for c,d in zip(ys,ys[1:]):
            if any(q[0]<=a and b_<=q[1] and q[2]<=c and d<=q[3] for q in H): continue
            bx(B,SOL,a,b_,c,d,-.36,.05,m,'xXyYzZ' if not B.loin else 'Z',t,True)
def souterrain(L,m,sol,dal,quoi):
    """two flights of stairs, a room of L x 4 m between them, floor at -3 m ; x along the stairs"""
    a=L/2;F=-3.;N=14
    def f(B):
        e=.18;trou(B,-a-5.1,a+5.1,-2.1,2.1,[(-a-4,-a,-1+e,1-e),(a,a+4,-1+e,1-e)],dal)
        for s in(-1,1): bx(B,SOL,-a-1.1,a+1.1,min(s*2.1,s*3.1),max(s*2.1,s*3.1),-.36,.05,dal,'xXyYZ',0,True)
        if B.loin: [quad(B,[(s*(a+x),y,.055) for x,y in((0,-.8),(4,-.8),(4,.8),(0,.8))][::s],Z3,PE,NOI) for s in(-1,1)]
        else:
            for s in(-1,1):
                bx(B,SOL,-a,a,min(s*(2-e),s*2),max(s*(2-e),s*2),F-.1,-.36,m,'xXyY',0,True)
                for g in(-1,1): bx(B,SOL,min(s*a,s*(a+4)),max(s*a,s*(a+4)),min(g*(1-e),g),max(g*(1-e),g),F-.1,-.0,m,'xXyY',0,True);bx(B,SOL,min(s*(a-e),s*a),max(s*(a-e),s*a),min(g*(1-e),g*2),max(g*(1-e),g*2),F-.1,-.36,m,'xXyY',0,True)
                x=s*(a+4);bx(B,SOL,min(x,x+s*e),max(x,x+s*e),-1,1,F,-.36,m,'xX')
                for i in range(N-1):
                    z=F+3.05*(i+1)/N;x0,x1=s*(a+4.*i/(N-1)),s*(a+4.*(i+1)/(N-1));bx(B,SOL,min(x0,x1),max(x0,x1),-.82,.82,F-.05,z,sol,'xXZ',0,True)
            quad(B,[(-a,-2,F),(a,-2,F),(a,2,F),(-a,2,F)],Z3,sol if m!=PIB else TAV);quad(B,[(-a,-2,-.365),(-a,2,-.365),(a,2,-.365),(a,-2,-.365)],(0,0,-1),{PIB:BH,BRI:BRI}.get(m,'ind_beton_use'));B.pres and B.bloc(SOL,-a,a,-2,2,F-.2,F)
            quoi(B,a,F);lampe(B,0,0,-.42,1.6,7.);B.pres and [lampe(B,s*(a-.4),0,-.42,1.1,5.) for s in(-1,1)]
    return f
def tonneaux(B,L): [B.tour((x,y,z),[(.27,0),(.33,.22),(.36,.45),(.33,.7),(.28,.9),(.25,.9),(.25,.84),(0,.84)],BV,12 if B.pres else 7) or B.bloc(SOL,x-.3,x+.3,y-.3,y+.3,z,z+.9) for x,y,z in L]
def etagere(B,x0,x1,y,s,F,t=None):
    [bx(B,SOL,x-.03,x+.03,min(y,y-s*.38),max(y,y-s*.38),F,F+1.9,BV,'xXyYZ') for x in(x0,(x0+x1)/2,x1)];[bx(B,SOL,x0,x1,min(y,y-s*.38),max(y,y-s*.38),F+z,F+z+.035,BH,'xXyYzZ') for z in(.15,.75,1.35)];B.pres and B.bloc(SOL,x0,x1,min(y,y-s*.38),max(y,y-s*.38),F,F+1.9);q=rnd(int(x0*9))
    if B.pres: [B.tour((x,y-s*.19,F+z),[(.05,0),(.05,.17),(.018,.23),(.018,.30),(0,.30)] if (i+j)%3 else [(.09,0),(.10,.12),(.08,.2),(0,.2)],PE,6,(2,12,SAU,ROU,CREM)[q.randrange(5)]) for j,z in enumerate((.19,.79,1.39)) for i,x in enumerate(np.arange(x0+.15,x1-.1,.27))]
def q_cave(B,a,F):
    tonneaux(B,[(-1.9,-1.4,F),(-1.1,-1.42,F),(-1.5,-1.4,F+.9)]);etagere(B,.2,2.4,-1.8,-1,F);[B.barre((x,-1.82,-.46),(x,1.82,-.46),Z3,.16,.18,BV,0,False) for x in np.arange(-a+.5,a,1.)];pm(B,'valise_a',-2.3,1.4,F,10);pm(B,'caisse_f',1.9,1.45,F,4)
def q_bunker(B,a,F):
    for z in(.35,1.35): bx(B,SOL,-2.6,-.7,-1.8,-1.05,F+z,F+z+.1,TOI,'xXyYzZ');bx(B,SOL,-2.6,-2.2,-1.75,-1.1,F+z+.1,F+z+.2,PE,'xXyYZ',CREM)
    [bx(B,SOL,x-.03,x+.03,y-.03,y+.03,F,F+1.9,PE,'xXyYZ',GRF) for x in(-2.62,-.68) for y in(-1.8,-1.05)];B.pres and B.bloc(SOL,-2.6,-.7,-1.8,-1.05,F,F+1.45);pm(B,'radio',1.5,-1.35,F,180);pm(B,'caisse_v',-1.9,1.5,F,0);pm(B,'caisse_m',2.3,1.45,F,-6);B.tube([(-a,1.75,-.6),(a,1.75,-.6)],.05,PE,6,GRI)
def q_passage(B,a,F):
    B.tube([(-a,-1.72,-.62),(a,-1.72,-.62)],.09,PE,8,GRI);B.tube([(-a,-1.74,-.90),(a,-1.74,-.90)],.05,PE,6,12);[bx(B,SOL,x-.03,x+.03,-1.82,-1.6,-1.05,-.45,PE,'xXyYzZ',GRF) for x in np.arange(-a+.8,a,1.8)];tonneaux(B,[(-a+1.2,1.4,F)]);pm(B,'caisse_m',-a+2.3,1.4,F,4);pm(B,'jerry',a-1.6,1.5,F,30);[B.barre((x,-1.82,-.44),(x,1.82,-.44),Z3,.2,.14,'ind_beton_use',0,False) for x in np.arange(-a+1.,a,2.)]
def appentis(B):
    """wood shed over the stairs (4 x 2 m): posts, planks on three sides, sloping roof ; open at -x"""
    for x in(-2.15,0,2.15): [bx(B,SOL,x-.06,x+.06,s*1.15-.06,s*1.15+.06,-.1,2.5+.3*(s>0),BV,'xXyY',0,True) for s in(-1,1)]
    for s in(-1,1): bx(B,SOL,-2.15,2.15,s*1.2-.03,s*1.2+.03,.05,2.45+.3*(s>0),BH,'xXyYZ',0,True)
    bx(B,SOL,2.17,2.23,-1.2,1.2,.05,2.5,BH,'xXyYZ',0,True);C=[(-2.6,-1.6,2.45),(2.5,-1.6,2.45),(2.5,1.6,2.92),(-2.6,1.6,2.92)];n=N3((0,-.47,3.2));quad(B,C,tuple(n),TAV);quad(B,[(x,y,z-.07) for x,y,z in C[::-1]],tuple(-n),BH);B.pres and B.col.extend([np.array(C)[[0,1,2]],np.array(C)[[0,2,3]]])
    if B.loin: return
    for y0,z0 in((-1.6,2.41),(1.6,2.88)): bx(B,SOL,-2.6,2.5,y0-.03,y0+.03,z0-.09,z0+.05,BV,'xXyYzZ')
def trappe(B):
    """two hatch doors laid open on each side of the stairs (hole 4 x 1,64)"""
    for s in(-1,1):
        bx(B,SOL,-2.,2.,min(s*.86,s*1.62),max(s*.86,s*1.62),.06,.12,BH,'xXyYzZ');[bx(B,SOL,x-.06,x+.06,min(s*.88,s*1.60),max(s*.88,s*1.60),.12,.15,PE,'xXyYZ',GRF) for x in(-1.4,0,1.4)]
        if not B.loin: B.tube([(.6,s*1.45,.15),(.6,s*1.45,.22),(.85,s*1.45,.22),(.85,s*1.45,.15)],.014,PE,4,GRF)
def portail_b(B):
    """concrete porch over the stairs, heavy steel door half open ; open at -x"""
    for s in(-1,1): bx(B,SOL,-2.1,2.3,min(s*.86,s*1.3),max(s*.86,s*1.3),0,2.55,BTN,'xXyYZ',0,True)
    bx(B,SOL,-2.35,2.5,-1.5,1.5,2.5,2.92,BTN,'xXyYzZ',0,True);bx(B,SOL,2.0,2.3,-.9,.9,0,2.5,BTN,'xXyY',0,True)
    if not B.loin: B.barre((-2.15,.92,1.2),(-2.75,1.55,1.2),Z3,.08,2.2,PE,OLI,True);B.pres and B.bloc(SOL,-2.8,-2.15,.95,1.55,0,2.3);bx(B,SOL,-2.36,-2.34,-.5,.5,2.6,2.82,PE,'x',JA);lampe(B,-2.5,0,2.35,1.2,5.)
def edicule(B):
    """small brick cellar entrance with a tiled roof ; open at -x"""
    for s in(-1,1): bx(B,SOL,-2.1,2.3,min(s*.86,s*1.12),max(s*.86,s*1.12),0,2.45,BRI,'xXyYZ',0,True);bx(B,SOL,-2.16,2.36,min(s*.86,s*1.18),max(s*.86,s*1.18),0,.35,PIE,'xXyYZ')
    bx(B,SOL,2.04,2.3,-.9,.9,0,2.45,BRI,'xXyY',0,True)
    for s in(-1,1): C=[(-2.4,s*1.45,2.35),(2.6,s*1.45,2.35),(2.6,0,3.1),(-2.4,0,3.1)];n=N3((0,s*.75,1.45));quad(B,C if s<0 else C[::-1],tuple(n),FA.ARD);quad(B,[(x,y,z-.06) for x,y,z in(C[::-1] if s<0 else C)],tuple(-n),BH);B.pres and B.col.extend([np.array(C)[[0,1,2]],np.array(C)[[0,2,3]]])
    for x,s in((-2.1,-1),(2.3,1)): FA._tri(B,[(x,-1.12,2.45),(x,1.12,2.45),(x,0,3.04)],BRI,0,(s,0,0))
    if not B.loin: lampe(B,-2.3,0,2.3,1.2,5.)
def montee_grue(B):
    """steel stairs up to a platform beside the cabin of the crane (frame of the crane: cabin floor at 5,95)"""
    zc=5.95;x0,x1=2.0,3.2;y0,y1=-4.7,3.3;n=27;[bx(B,SOL,*q,zc-.12,zc,PE,'xXyYzZ',GRF,True) for q in((.98,x1,-7.0,y0),)]
    for i in range(n-1): z=zc*(i+1)/n;y=y1-(y1-y0)*i/(n-1);w=(y1-y0)/(n-1);(not B.loin or i%6==0) and bx(B,SOL,x0,x1,y-w-.02,y,z-.05,z,PE,'xXyYzZ',GRI);B.pres and B.bloc(SOL,x0,x1,y-w,y,z-.2,z)
    for x in(x0,x1):
        B.barre((x,y1,.05),(x,y0,zc-.1),X3,.07,.24,PE,GRF,True);B.barre((x,y1,1.0),(x,y0,zc+.95),X3,.05,.05,PE,JA,True);B.loin or [B.barre((x,y1-(y1-y0)*t,zc*t),(x,y1-(y1-y0)*t,zc*t+1.),X3,.04,.04,PE,JA) for t in np.linspace(.04,1,7)]
    for x,y in((x1-.1,-6.9),(x1-.1,-4.8),(1.1,-6.9),(1.3,-4.9)): bx(B,SOL,x-.08,x+.08,y-.08,y+.08,0,zc-.1,PE,'xXyY',GRF,True)
    for z in(.5,1.0): bx(B,SOL,x1-.05,x1,-7.0,y0,zc+z-.02,zc+z+.02,PE,'xXyYzZ',JA);bx(B,SOL,.98,x1,-7.0,-6.95,zc+z-.02,zc+z+.02,PE,'xXyYzZ',JA)
    B.pres and [B.bloc(SOL,x1-.04,x1,-7.,y0,zc,zc+1.),B.bloc(SOL,.98,x1,-7.,-6.96,zc,zc+1.)]
def chiffon(B):
    """clue: a red cloth tied to a stake"""
    pot(B,0,0,0,1.5,.06,BV,0,False);n=5;drap2(B,[[(.05+.6*i/(n-1),.05*math.sin(i*1.6),1.42-.32*j/2-.10*i/(n-1)) for j in range(3)] for i in range(n)],PE,ROU)
def fleche(B):
    """clue: white arrow painted on the ground"""
    quad(B,[(-.6,-.09,.02),(.2,-.09,.02),(.2,.09,.02),(-.6,.09,.02)],Z3,PE,BLA);FA._tri(B,[(.15,-.28,.02),(.62,0,.02),(.15,.28,.02)],PE,BLA,(0,0,1))
def farine(B):
    """clue: trail of flour"""
    q=rnd(6);[FA._tri(B,[(x+r*math.cos(k*1.05)*q.uniform(.7,1.2),q.uniform(-.05,.05)+r*math.sin(k*1.05),.02) for k in range(6)],PE,CREM,(0,0,1)) for x in np.arange(-1.6,1.7,.42) for r in(q.uniform(.08,.17),)]
def bonhomme(B): B.tour((0,0,0),[(.12,0),(.17,.9),(.22,1.0),(.23,1.4),(.09,1.5),(.11,1.62),(.11,1.75),(0,1.8)],PE,10,ROU)
KIT=dict(avion=avion_avant,avion_queue=avion_queue,avion_aile=avion_aile,auto_a=auto('auto_a',(1,-1),1),auto_b=auto('auto_b',(1,),2,1),auto_c=auto('auto_c',(1,-1),0,1),auto_d=auto('auto_d',(-1,),3),auto_e=auto('auto_e',(1,),2),bagages=bagages,epars=epars,
 tentemed=tente_med,guerite=mesh('guerite'),sacs_l=mesh('sacs_l'),sacs_c=mesh('sacs_c'),caisse_m=sim('caisse_m'),caisse_v=sim('caisse_v'),caisse_f=sim('caisse_f'),baches=sim('baches'),radio=table_radio,antenne=ferme_antenne,helico=sim('helico',[(-2.2,3.4,-1.,1.,.4,2.9),(-6.2,-2.2,-.3,.3,1.3,2.6)]),groupe=sim('groupe'),
 frise=frise,levante=levante,panneau=panneau_,brasero=brasero,table_carte=table_carte,bache_toit=bache_toit,caisses=caisses,caisses_med=caisses_med,outils=outils,camion=camion_(True),camion_b=camion_(False),monument=monument,para_arbre=para_arbre,tertre=tertre,tranchee=tranchee,
 cave=souterrain(6,PIB,PIE,PIB,q_cave),bunker=souterrain(6,BTN,BTN,'ind_beton_use',q_bunker),passage=souterrain(12,BRI,BTN,PIB,q_passage),appentis=appentis,trappe=trappe,portail=portail_b,edicule=edicule,montee_grue=montee_grue,chiffon=chiffon,fleche=fleche,farine=farine)
if __name__=='__main__':
    import traceback
    NO_=sys.argv[1:];P_=Paquet();W_=Paquet()
    for k,q in KIT.items():
        if NO_ and not any(x==k for x in NO_): continue
        try: fab(P_,'gu_'+k,rentre(q),8)
        except Exception: print('RATE',k,traceback.format_exc()[-600:],flush=True)
    MT={**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL};nom='pret/gu_kit' if not NO_ else 'essai/gu_part';[q.pop('vieux',None) for q in P_.assets.values()];P_.ecrit(D+nom,MT);fab(W_,'gu_bonhomme',bonhomme,8);[q.pop('vieux',None) for q in W_.assets.values()];W_.ecrit(D+'essai/gu_essai',MT)
    j=json.load(open(D+nom+'.json'));j['mats'].update({m:MATL[m] for a in j['assets'].values() for L in a['parts'].values() for m in {p['m'] for p in L} if m in MATL});json.dump(j,open(D+nom+'.json','w'),ensure_ascii=False,separators=(',',':'));print('sans matiere',{p['m'] for a in j['assets'].values() for L in a['parts'].values() for p in L if p['m'] not in j['mats']})
    T={k:[sum(p['i'] for p in a['parts'].get(n,[]))//3 for n in('near','mid','far')] for k,a in j['assets'].items()};print('tri',' '.join('%s %s'%(k[3:],'/'.join(map(str,v))) for k,v in T.items()));print('total pres',sum(v[0] for v in T.values()),'parts',{n for a in j['assets'].values() for n in a['parts']},'kit %.2f Mo'%(os.path.getsize(D+nom+'.bin')/1e6))
    BO={k:[[round(float(v),2) for v in np.min([p['mn'] for p in a['parts']['near']],0)],[round(float(v),2) for v in np.max([np.add(p['mn'],p['sz']) for p in a['parts']['near']],0)]] for k,a in j['assets'].items()};NO_ or json.dump(BO,open(D+'donnees/boites.json','w'));print(BO if len(BO)<4 else {k[3:]:BO[k] for k in('gu_tentemed','gu_guerite','gu_helico','gu_camion','gu_antenne','gu_radio','gu_avion','gu_avion_queue','gu_avion_aile','gu_para_arbre','gu_sacs_l','gu_sacs_c') if k in BO})
