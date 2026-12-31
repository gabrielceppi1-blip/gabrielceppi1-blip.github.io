"""fab_ca.py : tous les objets de la campagne -> pret/ca_kit.json|bin. bash py.sh fab_ca.py. Origine au sol, devant vers -y (vers la route)."""
import sys,os,json,math,random,numpy as np
os.environ['PV']='potager';Q='/tmp/claude-0/s/676820219990/scratchpad/equipes/';sys.path.insert(0,Q+'petits3/donnees')
from bat_pv import *
import bat_pv as PV_
D=Q+'campagne/';CAS=json.load(open(D+'donnees/cases.json'));OR=9;JA=1;BLEU=4;PAILLE=17;BEI=14;MK='ind_ca_';Z={}
def mat(n,col=None):
    k=MK+(col or n);MATL[k]=dict(couleur='ca_%s_col.webp'%(col or n),rugosite_metal='ca_%s_arm.webp'%n,rugosite=.6,metal=0.,verre=False);COTE[k]=1.
    if os.path.exists(D+'pret/ca_%s_nor.webp'%n): MATL[k]['relief']='ca_%s_nor.webp'%n
    return k
AFF={c:MK+'affiches_'+c for c in 'ab'};MATL.update({AFF[c]:dict(couleur='ca_affiches_%s_col.webp'%c,relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.9,metal=0.,verre=False) for c in 'ab'});[COTE.__setitem__(k,1.) for k in AFF.values()]
def mod(m,B): z=Z.setdefault(m,dict(np.load(D+'mod/%s.npz'%m)));return z['n0' if B.pres else 'n2' if B.loin else 'n1'].astype(float)
def met(B,A,k,dz=0.): B.tri(k,A[...,:3].reshape(-1,3)+np.array([0,0,dz]),A[...,3:6].reshape(-1,3),A[...,6:8].reshape(-1,2),0,np.arange(len(A)*3).reshape(-1,3))
def sol_de(m):
    """height of the inside floor of a cabin: the widest flat level below 1,2 m, near the middle"""
    A=Z.setdefault(m,dict(np.load(D+'mod/%s.npz'%m)))['n0'].astype(float)[...,:3];n=np.cross(A[:,1]-A[:,0],A[:,2]-A[:,0]);a=np.linalg.norm(n,axis=1)/2;c=A.mean(1);w=(abs(n[:,2])>1.9*a)&(c[:,2]<1.2)&(c[:,2]>-.2);h=np.round(c[w][:,2]/.05).astype(int);t=np.bincount(h+10,a[w]);return round((t.argmax()-10)*.05,2),{round((i-10)*.05,2):round(float(v),1) for i,v in enumerate(t) if v>1.}
SEUIL=.14;SOLS={}
def cabane(n,col=None):
    """a true cabin: door open, one walks in; sunk so that its floor stands SEUIL above the ground"""
    k=mat(n,col);h=SOLS.setdefault(n,sol_de(n)[0]);dz=min(SEUIL-h,-.03)
    def f(B):
        met(B,mod(n,B),k,dz)
        if B.pres: A=Z[n]['n0' if n=='cabane4' else 'n1'].astype(float)[...,:3].copy();A[...,2]+=dz;B.col.extend(list(A))
    return f
def simple(n,col=None,boite=None,h=None):
    k=mat(n,col)
    def f(B):
        A=mod(n,B);met(B,A,k)
        if B.pres:
            P=A[...,:3].reshape(-1,3);a,b_=P.min(0),P.max(0)
            for q in(boite if boite is not None else [(a[0]+.04,b_[0]-.04,a[1]+.04,b_[1]-.04,max(a[2],0),h or b_[2]-.03)]): B.bloc(SOL,*q)
    return f
def bois(n,k,f): m='ind_im_enduit_ca_'+n;MATL[m]=dict(couleur='ca_%s_col.webp'%n,relief='pv_%s_nor.webp'%n,rugosite_metal='pv_%s_arm.webp'%n,rugosite=.95,metal=0.,verre=False);COTE[m]=k;FIL[m]=f;return m
BH,BV=bois('bh',1.87,'u'),bois('bv',2.,'v');POU=bois('pou',.8,'v');PV_.BH,PV_.BV,PV_.POU=BH,BV,POU        # weathered wood
TOR='ind_ca_tole';MATL[TOR]=dict(MATL['ind_pv_vert'],couleur='ca_tole_col.webp');COTE[TOR]=2.;FIL[TOR]='v'
BUI='ind_grille_ca_buisson';MATL[BUI]=dict(couleur='ca_buisson_col.webp',rugosite=.9,metal=0.,verre=False);COTE[BUI]=1.
def feuil(B,o,u,v,l,h,case,N):
    """one photographed tuft of leaves, both sides, lit as part of a round bush"""
    o,u,v,N=u3(o),u3(u),u3(v),N3(N);P=np.array([o-u*l/2,o+u*l/2,o+u*l/2+v*h,o-u*l/2+v*h]);x0=case*.5;U=np.array([(x0+.004,.985),(x0+.496,.985),(x0+.496,.01),(x0+.004,.01)]);n=np.array([N3(N*.8+N3(p-o+N*.2)*.35+u3((0,0,.55))) for p in P]);B.tri(BUI,P,n,U,0,np.array([(0,1,2),(0,2,3)]));B.tri(BUI,P,n,U,0,np.array([(2,1,0),(3,2,0)]))
def buisson(q):
    rx,ry,h,g=dict(a=(.62,.52,1.15,1),b=(.48,.46,1.45,2),c=(.95,.60,1.0,3),d=(.46,.42,.85,4))[q]
    def f(B):
        r=random.Random(g*7);n=26 if B.pres else 11 if not B.loin else 5
        for i in range(n):
            a=i*2.39996+r.uniform(-.3,.3);e=((i+.5)/n)**.5 if B.pres else .75;x,y=rx*e*math.cos(a),ry*e*math.sin(a);t=a+math.pi/2+r.uniform(-.55,.55);k=h*(1.02-.42*e**2)*r.uniform(.84,1.08)*(1 if B.pres else 1.12);l=k*r.uniform(.95,1.15);p=.10+.42*e;feuil(B,(x*.8,y*.8,-.05),(math.cos(t),math.sin(t),0),N3((math.cos(a)*p,math.sin(a)*p,1)),l,k,i%2,(math.cos(a),math.sin(a),.35))
    return f
# ------------------------------------------------------------------ outils
def paroi(B,axe,a0,a1,c,s,z0,z1,mo,mi,T=(),ep=.16,to=0,ti=0):
    """wall along x (axe 'x', at y=c) or along y; s: which side is outside; T: openings (a0,a1,z0,z1)"""
    E=sorted({a0,a1,*[t[0] for t in T],*[t[1] for t in T]})
    for u0,u1 in zip(E,E[1:]):
        L=[(z0,z1)]
        for t in T:
            if t[0]<=u0+1e-6 and t[1]>=u1-1e-6: L=[q for p in L for q in((p[0],min(p[1],t[2])),(max(p[0],t[3]),p[1])) if q[1]-q[0]>.01]
        for za,zb in L:
            for m,t_,e0,e1 in((mo,to,0,s*ep/2),(mi,ti,-s*ep/2,0)):
                y0,y1=sorted((c+e0,c+e1));q=(u0,u1,y0,y1) if axe=='x' else(y0,y1,u0,u1);bx(B,SOL,*q,za,zb,m,'xXyYzZ',t_)
            y0,y1=c-ep/2,c+ep/2;B.bloc(SOL,*((u0,u1,y0,y1) if axe=='x' else(y0,y1,u0,u1)),za,zb)
def cadre(B,axe,c,s,t,col,ep=.2,w=.09,seuil=False):
    a0,a1,z0,z1=t
    if B.loin: return
    for q in((a0-w,a0,z0,z1+w),(a1,a1+w,z0,z1+w),(a0,a1,z1,z1+w))+(((a0-w,a1+w,z0-w,z0),) if seuil else ()):
        y=(c-ep/2,c+ep/2);bx(B,SOL,*((q[0],q[1],*y) if axe=='x' else(*y,q[0],q[1])),q[2],q[3],PE,'xXyYzZ',col)
def drap(B,p,q,z,h,t,m=PE,amp=.05,n=5,g=0):
    """cloth hanging from a line p->q, seen from both sides, gently waving"""
    p,q=np.array(p,float),np.array(q,float);d=q-p;L=np.linalg.norm(d);d/=L;o=np.array([-d[1],d[0]]);n=n if B.pres else 2
    pt=lambda i,b_:(*(p+d*L*i/n+o*amp*(math.sin(i*1.9+g)*(.3+b_)+.6*b_*math.sin(g))),z-h*b_)
    for i in range(n):
        for a,b_ in((0,.5),(.5,1)):
            C=[pt(i,b_),pt(i+1,b_),pt(i+1,a),pt(i,a)];quad(B,C,(*o,.02),m,t);quad(B,[tuple(np.array(c)-np.array([*o,0])*.012) for c in C],(*-o,.02),m,t)
def rnd(g): return random.Random(g)
def boites(B,*L): [B.bloc(SOL,*q) for q in L]
# ------------------------------------------------------------------ jardin
def ruche(t):
    def f(B):
        if not B.loin: [bx(B,SOL,x-.03,x+.03,y-.03,y+.03,0,.32,BV,'xXyY') for x in(-.2,.2) for y in(-.18,.18)]
        bx(B,SOL,-.25,.25,-.25,.25,.30,.62,PE,'xXyYz',t);bx(B,SOL,-.24,.24,-.24,.24,.63,.82,PE,'xXyY',t);bx(B,SOL,-.24,.24,-.24,.24,.83,1.0,PE,'xXyY',CREM);bx(B,SOL,-.29,.29,-.29,.29,1.0,1.08,PE,'xXyYzZ',ACI)
        if not B.loin: bx(B,SOL,-.25,.25,-.38,-.25,.30,.33,BV,'xXyYzZ');bx(B,SOL,-.17,.17,-.256,-.25,.335,.36,PE,'y',13);[bx(B,SOL,-.09,.09,s*.27-.02,s*.27+.02,.70,.74,PE,'xXyYzZ',CREM) for s in(-1,1)];bx(B,SOL,-.12,.05,-.1,.1,1.08,1.17,PIB,'xXyYZ')
        B.bloc(SOL,-.28,.28,-.28,.28,0,1.08)
    return f
def epouvantail(B):
    pot(B,0,0,0,2.05,.08,BV,0,False);B.barre((-.85,0,1.52),(.85,0,1.52),Z3,.06,.06,BV,0,True)
    n=10 if B.pres else 6;B.tour((0,0,.82),[(.30,0),(.27,.25),(.24,.5),(.27,.72),(.10,.82)],PE,n,BLEU)
    for s in(-1,1): B.tube([(s*.16,0,1.52),(s*.45,0,1.50),(s*.74,0,1.44)],.095,PE,7 if B.pres else 4,BLEU)
    B.tour((0,0,1.62),[(.06,0),(.15,.08),(.17,.2),(.12,.33),(0,.36)],PE,n,PAILLE);B.tour((0,0,1.90),[(.36,-.03),(.34,.02),(.17,.05),(.15,.2),(.05,.25),(0,.25)],PE,n,BEI);B.loin or B.tour((0,0,1.95),[(.172,0),(.166,.05)],PE,n,ROU)
    if B.loin: return
    q=rnd(3)
    for s in(-1,1):
        for _ in range(7 if B.pres else 3): a=q.uniform(-.7,.7);B.barre((s*.72,0,1.44),(s*(.72+.24*math.cos(a)),q.uniform(-.08,.08),1.44+.24*math.sin(a)),(0,1,0),.012,.02,PE,PAILLE,False)
    for _ in range(12 if B.pres else 5): a=q.uniform(0,6.28);B.barre((.22*math.cos(a),.22*math.sin(a),.86),(.31*math.cos(a),.31*math.sin(a),.62),Z3,.014,.02,PE,PAILLE,False)
    for x in(-.055,.055): bx(B,SOL,x-.018,x+.018,-.175,-.15,1.82,1.856,PE,'xXyzZ',13)
    bx(B,SOL,-.07,.07,-.17,-.14,1.73,1.745,PE,'xXyzZ',ROU);bx(B,SOL,-.02,.10,-.262,-.23,1.18,1.32,PE,'xXyzZ',ROU);B.tube([(-.1,-.13,1.6),(0,-.17,1.57),(.1,-.13,1.6),(0,.16,1.6),(-.1,-.13,1.6)],.045,PE,5,ROU);B.pres and B.bloc(SOL,-.2,.2,-.2,.2,0,1.9)
def linge(B):
    for x in(-2.9,2.9): pot(B,x,0,0,2.25,.11,BV);B.barre((x,-.45,2.12),(x,.45,2.12),Z3,.08,.08,BV,0,True)
    for y in(-.36,.36): B.loin or B.tube([(-2.9,y,2.16),(-1.4,y,2.09),(0,y,2.06),(1.4,y,2.09),(2.9,y,2.16)],.008,PE,3,CREM)
    for y,L in((-.36,((-2.5,-.75,1.45,BLA),(-.5,.15,.85,ROU),(.35,.95,.80,18),(1.15,2.45,1.45,PAILLE))),(.36,((-2.2,-1.5,.75,BLEU),(-1.2,-.7,.7,BLA),(-.3,1.5,1.45,BLA),(1.8,2.35,.8,ROU)))):
        for i,(a,b_,h,t) in enumerate(L):
            drap(B,(a,y),(b_,y),2.08,h,t,g=i*1.7+y)
            B.pres and [bx(B,SOL,x-.012,x+.012,y-.02,y+.02,2.03,2.12,BV,'xXyYZ') for x in(a+.05,b_-.05)]
    B.tour((-1.9,-1.0,0),[(.22,0),(.30,.28),(.32,.30),(.29,.30),(.24,.1),(0,.1)],BV,12 if B.pres else 6);B.loin or drap(B,(-2.12,-1.0),(-1.68,-1.0),.40,.22,BLA,amp=.12,n=3)
def billot(B):
    B.tour((0,0,0),[(.34,0),(.31,.1),(.30,.52)],BV,12 if B.pres else 7);B.tour((0,0,.52),[(.30,0),(0,.005)],BH,12 if B.pres else 7);boites(B,(-.28,.28,-.28,.28,0,.52))
    if B.loin: return
    B.barre((.02,0,.60),(.62,.10,1.02),Z3,.035,.045,BH,0,True);B.barre((-.05,-.012,.50),(.10,.013,.66),(0,1,0),.07,.11,PE,ACI,True)
    q=rnd(8)
    for i in range(9 if B.pres else 4): a=q.uniform(0,6.28);r=q.uniform(.55,1.15);g=q.uniform(0,3.1);c,s=math.cos(g)*.21,math.sin(g)*.21;x,y=r*math.cos(a),r*math.sin(a);B.barre((x-c,y-s,.06),(x+c,y+s,.06),Z3,.10,.12,BH if i%2 else BV,0,True)
def buches(B):
    """split logs stacked between two pairs of stakes, under a small sheet of iron"""
    q=rnd(5);X=1.6
    for x in(-X,X): [pot(B,x,y,0,1.5,.07,BV,0,False) for y in(-.2,.2)]
    if B.loin: bx(B,SOL,-X,X,-.28,.28,.08,1.32,BV,'xXyYZ',0,False,'y')
    else:
        r=.085 if B.pres else .17;nz=int(1.2/(r*1.75))
        for j in range(nz):
            for i in range(int((2*X-.1)/(2*r))):
                x=-X+.1+r+i*2*r+(r if j%2 else 0);z=.16+j*r*1.75
                if x>X-.08: continue
                d=q.uniform(-.03,.03);n=6 if B.pres else 5;a0=q.uniform(0,1);C=[(x+r*.98*math.cos(a0+k*2*math.pi/n),z+r*.98*math.sin(a0+k*2*math.pi/n)) for k in range(n)]
                for s in(-1,1): FA._tri(B,[(u,s*.28+d,w) for u,w in C],BH,0,(0,s,0))
                if B.pres or j==nz-1:
                    for k in range(n): (u0,w0),(u1,w1)=C[k],C[(k+1)%n];((w0+w1)/2>z or i in(0,)) and quad(B,[(u0,-.28+d,w0),(u0,.28+d,w0),(u1,.28+d,w1),(u1,-.28+d,w1)],((u0+u1)/2-x,0,(w0+w1)/2-z),BV)
    for x in(-1,1): B.loin or bx(B,SOL,x-.05,x+.05,-.33,.33,.0,.08,POU,'xXyY')
    TOL='ind_pv_vert';quad(B,[(-X-.15,-.5,1.44),(X+.15,-.5,1.44),(X+.15,.45,1.58),(-X-.15,.45,1.58)],(0,-.1,1),TOL);quad(B,[(-X-.15,-.5,1.43),(X+.15,-.5,1.43),(X+.15,.45,1.57),(-X-.15,.45,1.57)],(0,.1,-1),TOL);boites(B,(-X,X,-.28,.28,0,1.5))
def etabli(B):
    """bicycle workshop: bench, vice, a wheel being repaired, tyres in a pile, tools on the board"""
    [bx(B,SOL,x-.05,x+.05,y-.05,y+.05,0,.84,POU,'xXyY') for x in(-1.0,1.0) for y in(-.28,.28)];bx(B,SOL,-1.15,1.15,-.38,.38,.84,.92,BH,'xXyYzZ',0,False,'x');bx(B,SOL,-1.05,1.05,-.3,.3,.22,.26,BH,'xXyYzZ',0,False,'x');bx(B,SOL,-1.15,1.15,.34,.38,.92,1.85,BH,'xXyYzZ',0,False,'x');boites(B,(-1.15,1.15,-.38,.38,0,.92),(-1.15,1.15,.3,.38,.92,1.85))
    if B.loin: return
    roue(B,(-.55,.28,1.42),(0,1,0),.33);bx(B,SOL,.72,.9,-.42,-.18,.92,1.08,PE,'xXyYzZ',BLEU);B.tube([(.81,-.5,1.0),(.81,-.36,1.0)],.02,PE,5,ACI)
    for i,(x,h) in enumerate(((.05,.34),(.22,.26),(.38,.40),(.55,.22),(.72,.30))): bx(B,SOL,x-.018,x+.018,.31,.338,1.70-h,1.72,PE,'xXyzZ',(ROU,ACI,OR,ACI,BLEU)[i]);bx(B,SOL,x-.05,x+.05,.30,.336,1.66-h,1.73-h,PE,'xXyzZ',ACI)
    B.tour((.15,-.05,.92),[(.07,0),(.07,.16),(0,.16)],PE,8,ROU);bx(B,SOL,-.75,-.35,-.2,.05,.92,1.05,PE,'xXyYZ',VE_);[pneu(B,1.55,.05,.07+.12*i,.32) for i in range(4)];B.bloc(SOL,1.23,1.87,-.27,.37,0,.5)
def pneu(B,x,y,z,r): n=16 if B.pres else 8;B.tube([(x+r*math.cos(a),y+r*math.sin(a),z) for a in np.linspace(0,2*math.pi,n+1)],.055,PE,5 if B.pres else 4,13)
def roue(B,c,ax,r):
    c=u3(c);ax=N3(ax);u=N3(np.cross(ax,(0,0,1)) if abs(ax[2])<.9 else (1,0,0));v=np.cross(ax,u);n=18 if B.pres else 9;P=lambda k,q:tuple(c+(u*math.cos(k)+v*math.sin(k))*q);B.tube([P(a,r) for a in np.linspace(0,2*math.pi,n+1)],.022,PE,5 if B.pres else 3,13);B.pres and [B.tube([tuple(c),P(a,r)],.005,PE,3,ACI) for a in np.linspace(0,2*math.pi,13)[:-1]];B.tube([tuple(c-ax*.05),tuple(c+ax*.05)],.025,PE,6,ACI)
def cageots(B):
    q=rnd(12)
    for x,y,z,a in((0,0,0,0),(0,.02,.30,4),(.02,0,.60,-5),(.72,-.05,0,12)):
        r=sols(x,y,z,a)
        for s in(-1,1):
            for h in((.03,.12),(.15,.24)): bx(B,r,-.3,.3,s*.2-.01,s*.2+.01,*h,BH,'xXyYzZ',0,False,'x');bx(B,r,s*.3-.01,s*.3+.01,-.2,.2,*h,BH,'xXyYzZ',0,False,'y')
        bx(B,r,-.29,.29,-.19,.19,.02,.04,BH,'Zz')
        if not B.loin: [bx(B,r,sx*.28-.02,sx*.28+.02,sy*.18-.02,sy*.18+.02,0,.27,BV,'xXyYZ') for sx in(-1,1) for sy in(-1,1)]
        if z>.5 or x>.5:
            g=math.radians(a)
            for i in range(-3 if B.pres else -1,4 if B.pres else 2):
                for j in range(-2 if B.pres else -1,3 if B.pres else 2): k=1 if B.pres else 2.1;u,v=i*.08*k+q.uniform(-.01,.01),j*.075*k;boule(B,x+u*math.cos(g)-v*math.sin(g),y+u*math.sin(g)+v*math.cos(g),z+.20+q.uniform(0,.03),.045*(1 if B.pres else 1.7),POM[q.random()<.35])
    boites(B,(-.3,.3,-.2,.2,0,.87),(.42,1.02,-.25,.15,0,.27))
def boule(B,x,y,z,r,t): B.tour((x,y,z-r),[(0,0),(.75*r,.3*r),(r,r),(.72*r,1.7*r),(0,1.9*r)],PE,7 if B.pres else 5,t)
POM=(ROU,JA)
def echelle(B):
    """leans towards +y, foot at the origin"""
    f=lambda s:(0,.95*s,3.1*s)
    for x in(-.22,.22): B.barre((x,0,0),(x,.95,3.1),(1,0,0),.05,.07,BH,0,True)
    B.loin or [B.barre((-.22,*f(s)[1:]),(.22,*f(s)[1:]),Z3,.035,.035,BV,0,False) for s in np.linspace(.08,.95,10)]
def barque(B):
    """a true rowing boat upside down on two trestles, half repainted"""
    if 'bq' not in Z:
        j=json.load(open(Q+'transport/pret/tv_kit.json'));b=open(Q+'transport/pret/tv_kit.bin','rb').read();Z['bq']={}
        for l in('near','moyen','far'):
            o=[]
            for p in j['assets']['pr_barque']['parts'][l]: g=lambda t,k,m:np.frombuffer(b,t,p['n']*m,p[k]).reshape(-1,m).astype(float);P=np.concatenate([g('<u2','p',4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']),g('i1','r',4)[:,:3]/127.,g('<f4','u',2)],1);o.append((p['m'],P[np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int)].reshape(-1,3,8)));MATL[p['m']]=j['mats'][p['m']];COTE[p['m']]=1.
            Z['bq'][l]=o
    H=max(a[...,2].max() for _,a in Z['bq']['near'])+.42;L=Z['bq']['near' if B.pres else 'far' if B.loin else 'moyen']
    for m,A in L: A=A.copy();A[...,2]=H-A[...,2];A[...,1]*=-1;A[...,4:6]*=-1;met(B,A,m)
    P=np.concatenate([a[...,:3].reshape(-1,3) for _,a in L]);x1=P[:,0].max()*.55
    for x in(-x1,x1):
        B.barre((x,-.75,.48),(x,.75,.48),Z3,.10,.12,POU,0,True)
        for s in(-1,1): B.loin or [B.barre((x+t*.22,s*.62,0),(x,s*.58,.46),(0,1,0),.06,.08,POU,0,False) for t in(-1,1)]
    boites(B,(P[:,0].min()*.86,P[:,0].max()*.86,-.62,.62,.45,H-P[:,2].min()-.12),(-x1-.1,-x1+.1,-.7,.7,0,.5),(x1-.1,x1+.1,-.7,.7,0,.5));B.tour((-.6,-1.25,0),[(.14,0),(.16,.26),(.14,.26),(.13,.2),(0,.2)],PE,10 if B.pres else 5,BLEU)
def gamelle(B): B.tour((0,0,0),[(.17,0),(.13,.09),(.11,.09),(.10,.04),(0,.04)],PE,12 if B.pres else 6,ROU)
def _lit(genre,g):
    def f(B): PV_.carre(B,0,0,genre,g)
    return f
def piquets(B):
    """a dozen bean poles tied at the top"""
    for i in range(4):
        x=-1.5+i;[B.barre((x+a*.35,b_*.35,0),(x-a*.03,-b_*.03,2.05),(0,0,1) if 0 else (1,0,0),.03,.03,BV,0,False) for a in(-1,1) for b_ in(-1,1)];HA(B,x)
def HA(B,x): [feuil(B,(x+.10*math.cos(a),.10*math.sin(a),z),(math.cos(a+1.57),math.sin(a+1.57),0),(-.12*math.cos(a),-.12*math.sin(a),1),l,.95,k%2,(math.cos(a),math.sin(a),.3)) for k,(a,z,l) in enumerate([(j*2.1+x,(0,.45,.95)[i],(.72,.60,.42)[i]) for i in range(3) for j in range(3 if B.pres else 2)])]
# ------------------------------------------------------------------ bord de route
PS=PIB
def calvaire(B):
    for h,z0,z1 in((1.45,-.3,.22),(1.05,.22,.44),(.68,.44,.66)): bx(B,SOL,-h,h,-h,h,z0,z1,PIB,'xXyYZ',0,True)
    bx(B,SOL,-.36,.36,-.36,.36,.66,1.55,PIB,'xXyYZ',0,True);bx(B,SOL,-.44,.44,-.44,.44,1.55,1.68,PIB,'xXyYzZ',0,True)
    B.tour((0,0,1.68),[(.19,0),(.17,.15),(.145,.3),(.12,2.1),(.17,2.16),(.17,2.24),(.12,2.28)],PIB,8);B.bloc(SOL,-.14,.14,-.14,.14,1.68,4.9)
    bx(B,SOL,-.10,.10,-.08,.08,3.92,5.0,PIB,'xXyYzZ');bx(B,SOL,-.45,.45,-.08,.08,4.38,4.58,PIB,'xXyYzZ');B.loin or [bx(B,SOL,x-.03,x+.03,-.10,.10,4.34,4.62,PIB,'xXyYzZ') for x in(-.45,.45)]
    if B.loin: return
    for x,y,t in((-.5,-.86,ROU),(.45,-.88,PAILLE)):
        B.tour((x,y,.44),[(.09,0),(.13,.2),(.11,.2),(0,.18)],PE,9 if B.pres else 6,OR);q=rnd(int(x*100))
        for i in range(9 if B.pres else 4): a=i*2.4;r=.03+.012*i;B.tube([(x,y,.62),(x+r*math.cos(a),y+r*math.sin(a),.80+q.uniform(-.03,.06))],.006,PE,3,VE_);boule(B,x+r*math.cos(a),y+r*math.sin(a),.84+q.uniform(-.03,.06),.035,(t,BLA)[i%3==0])
def ronde(B,prof,n,trou,m,dehors=1,jit=.045):
    """a wall of revolution with a doorway: sectors 0 left open under trou"""
    q=rnd(21);J=[[q.uniform(-jit,jit)*(1 if B.pres else 0) for _ in range(n)] for _ in prof];a=lambda k:-math.pi/2+(k-.5)*2*math.pi/n
    P=lambda i,k:(lambda r:(r*math.cos(a(k)),r*math.sin(a(k)),prof[i][1]))(prof[i][0]+J[i][k%n]*(prof[i][0]>.5)*(k%n not in(0,1)))
    for i in range(len(prof)-1):
        for k in range(n):
            if k==0 and prof[i+1][1]<=trou+.01: continue
            C=[P(i,k),P(i,k+1),P(i+1,k+1),P(i+1,k)];mid=np.mean(C,0);N_=np.cross(u3(C[1])-u3(C[0]),u3(C[3])-u3(C[0]));N_=N_/(np.linalg.norm(N_)+1e-9)*dehors;L=2*math.pi*max(prof[0][0],1)/n/2.;s0=sum(math.dist(prof[j],prof[j+1]) for j in range(i))/2.;s1=s0+math.dist(prof[i],prof[i+1])/2.
            B.tri(m,np.array(C if dehors>0 else C[::-1]),N3(N_),np.array([(k*L,-s0),((k+1)*L,-s0),((k+1)*L,-s1),(k*L,-s1)][::1 if dehors>0 else -1]),0,np.array([(0,1,2),(0,2,3)]))
            if B.pres: B.col.extend([np.array([C[0],C[1],C[2]],float),np.array([C[0],C[2],C[3]],float)])
def borie(B):
    n=16;ro=[(3.0,-.3),(2.95,1.15),(2.78,2.3),(2.3,3.0),(1.5,3.55),(.55,3.9)];ri=[(2.4,-.3),(2.38,1.15),(2.24,2.3),(1.75,2.85),(1.0,3.2),(.0,3.35)];ronde(B,ro,n,2.3,PIB);B.loin or ronde(B,ri,n,2.3,PIB,-1,0.)
    B.tour((0,0,3.9),[(.62,-.06),(.62,.08),(.3,.16),(.26,.42),(0,.48)],PIB,8);w=.62
    for s in(-1,1): bx(B,SOL,s*w-.18 if s<0 else w-.02,-w+.02 if s<0 else w+.18,-3.08,-2.05,-.3,2.2,PIB,'xXyYZ',0,True)
    bx(B,SOL,-.98,.98,-3.14,-2.0,2.2,2.5,PIB,'xXyYzZ',0,True);bx(B,SOL,-2.2,2.2,-2.2,2.2,-.3,.03,PIB,'Z')
    if not B.loin: bx(B,SOL,-.9,.9,1.75,2.15,0,.45,PIB,'xXyYZ',0,True);B.pres and lampe(B,0,0,2.75,1.6,6.)
def muret(L,h,g):
    def f(B):
        q=rnd(g);bx(B,SOL,-L/2,L/2,-.24,.24,-.35,h,PIB,'xXyYZ');B.bloc(SOL,-L/2,L/2,-.24,.24,-.35,h+.1);x=-L/2
        while x<L/2-.12 and not B.loin:
            l=min(q.uniform(.24,.5)*(1 if B.pres else 1.7),L/2-x);d=q.uniform(-.03,.03);bx(B,SOL,x+.01,x+l-.01,-.27+d,.27+d,h,h+q.uniform(.08,.19),PIB,'xXyYZ');x+=l
    return f
def abreuvoir(B):
    for q in((-1.1,1.1,-.42,-.30),(-1.1,1.1,.30,.42),(-1.1,-.98,-.3,.3),(.98,1.1,-.3,.3)): bx(B,SOL,*q,-.2,.62,PIE,'xXyYZ')
    bx(B,SOL,-.98,.98,-.3,.3,.4,.5,PE,'Z',10);B.bloc(SOL,-1.1,1.1,-.42,.42,0,.62)
    if not B.loin: bx(B,SOL,.75,.95,.42,.62,-.2,1.25,PIE,'xXyYZ');B.tube([(.85,.42,1.0),(.85,.2,1.0),(.85,.14,.93)],.025,PE,6,ACI)
def barriere(B):
    """field gate on two thick posts, standing half open towards the field"""
    for x in(-2.05,2.05): pot(B,x,0,-.3,1.65,.24,POU);B.loin or B.tour((x,0,1.65),[(.17,0),(0,.12)],POU,4)
    g=math.radians(38);c,s=math.cos(g),math.sin(g);P=lambda u,z:(-1.88+u*c,u*s,z)
    for z in(.28,.55,.82,1.09,1.36): B.barre(P(0,z),P(3.6,z),Z3,.045,.11,BV,0,True)
    for u in(.05,3.55): B.barre(P(u,.2),P(u,1.46),(c,s,0),.05,.10,BV,0,True)
    B.barre(P(.1,.25),P(3.5,1.40),Z3,.05,.09,BV,0,False);B.pres and B.col.extend([np.array([P(0,.1),P(3.6,.1),P(3.6,1.4)],float),np.array([P(0,.1),P(3.6,1.4),P(0,1.4)],float)])
def laitiers(B):
    for x,y,k in((0,0,1.),(.42,.08,1.),(.2,.42,.85)): B.tour((x,y,0),[(.17*k,0),(.18*k,.04),(.18*k,.42*k),(.10*k,.56*k),(.10*k,.66*k),(.14*k,.68*k),(.13*k,.74*k),(0,.75*k)],PE,12 if B.pres else 6,ACI);B.loin or [B.tube([(x+s*.17*k,y,.40*k),(x+s*.23*k,y,.47*k),(x+s*.17*k,y,.54*k) if 0 else (x+s*.13*k,y,.53*k)],.012,PE,4,ACI) for s in(-1,1)]
    boites(B,(-.15,.6,-.15,.55,0,.7))
def arret(B):
    """country bus stop post: a yellow disc with a little bus, and the timetable"""
    B.tube([(0,0,-.2),(0,0,2.75)],.035,PE,8 if B.pres else 5,CREM);B.tour((0,0,-.1),[(.2,0),(.2,.16),(.08,.22),(.04,.22)],BE,8);r_=.34
    for s in(-1,1):
        C=[(r_*math.cos(a),-s*.028 if 1 else 0,2.62+r_*math.sin(a)) for a in np.linspace(0,2*math.pi,21 if B.pres else 11)[:-1]];FA._tri(B,C,PE,JA,(0,-s,0))
        if B.loin: continue
        f=lambda x0,x1,z0,z1,t,e:quad(B,[(x0,-s*e,z0),(x1,-s*e,z0),(x1,-s*e,z1),(x0,-s*e,z1)],(0,-s,0),PE,t);f(-.22,.22,2.52,2.74,13,.034);[f(x-.05,x+.05,2.62,2.71,CREM,.038) for x in(-.14,0,.14)];f(-.18,-.10,2.47,2.52,13,.034);f(.10,.18,2.47,2.52,13,.034)
    B.loin or (bx(B,SOL,-.17,.17,-.06,-.035,1.25,1.75,PE,'xXyYzZ',CREM),[quad(B,[(-.13,-.064,z),(.13-(.05 if i%2 else 0),-.064,z),(.13-(.05 if i%2 else 0),-.064,z+.018),(-.13,-.064,z+.018)],(0,-1,0),PE,13) for i,z in enumerate(np.arange(1.31,1.66,.05))]);B.bloc(SOL,-.08,.08,-.08,.08,0,2.9)
def lettres(B):
    pot(B,0,0,0,1.05,.10,BV);bx(B,SOL,-.17,.17,-.27,.20,1.05,1.27,PE,'xXyYz',ROU);n=8 if B.pres else 4;P=[(.17*math.cos(a),1.27+.13*math.sin(a)) for a in np.linspace(0,math.pi,n+1)]
    for (x0,z0),(x1,z1) in zip(P,P[1:]): quad(B,[(x0,-.27,z0),(x0,.20,z0),(x1,.20,z1),(x1,-.27,z1)],(x0+x1,0,z0+z1-2.5),PE,ROU)
    for y,s in((-.27,-1),(.20,1)): FA._tri(B,[(x,y,z) for x,z in P],PE,ROU,(0,s,0))
    B.loin or bx(B,SOL,.17,.19,.0,.05,1.2,1.5,PE,'xXyYZ',JA)
LP=json.load(open(D+'donnees/pont.json'))['LP'] if os.path.exists(D+'donnees/pont.json') else 12.
def pont(B):
    """timber footbridge, 10 m, slightly arched; one walks on it"""
    f=lambda x:.55*(1-(2*x/LP)**2);n=20 if B.pres else 8;X=np.linspace(-LP/2,LP/2,n+1)
    for y in(-.85,.85): [B.barre((a,y,f(a)-.16),(b_,y,f(b_)-.16),Z3,.2,.3,POU,0,False) for a,b_ in zip(X[::2],X[2::2])]
    m=48 if B.pres else 12;Y=np.linspace(-LP/2,LP/2,m+1)
    for a,b_ in zip(Y,Y[1:]): g=.012 if B.pres else 0.;quad(B,[(a+g,-1.1,f(a)),(b_-g,-1.1,f(b_)),(b_-g,1.1,f(b_)),(a+g,1.1,f(a))],Z3,BV);B.loin or [quad(B,[(a+g,s*1.1,f(a)-.06),(b_-g,s*1.1,f(b_)-.06),(b_-g,s*1.1,f(b_)),(a+g,s*1.1,f(a))],(0,s,0),BV) for s in(-1,1)]
    if B.pres:
        for a,b_ in zip(X,X[1:]): B.col.extend([np.array([(a,-1.1,f(a)),(b_,-1.1,f(b_)),(b_,1.1,f(b_))],float),np.array([(a,-1.1,f(a)),(b_,1.1,f(b_)),(a,1.1,f(a))],float)])
        for s in(-1,1): B.col.extend([np.array([(-LP/2,s*1.0,f(-LP/2)),(LP/2,s*1.0,f(LP/2)),(LP/2,s*1.0,1.0)],float),np.array([(-LP/2,s*1.0,f(-LP/2)),(LP/2,s*1.0,1.0),(-LP/2,s*1.0,1.0)],float),np.array([(-LP/2,s*1.0,1.),(LP/2,s*1.,1.),(0,s*1.,1.55)],float)])
    for y in(-1.0,1.0):
        P=np.linspace(-LP/2+.1,LP/2-.1,6);[pot(B,x,y,f(x)-.25,f(x)+1.05,.10,POU,0,False) for x in P]
        for h in(.55,1.0): B.loin and h<.9 or [B.barre((a,y,f(a)+h),(b_,y,f(b_)+h),Z3,.07,.09,POU,0,False) for a,b_ in zip(P,P[1:])]
    for x in(-LP/2+.25,LP/2-.25): bx(B,SOL,x-.45,x+.45,-1.25,1.25,-1.0,-.05,PIB,'xXyYZ')
# ------------------------------------------------------------------ petite station
def kiosque(B):
    """small filling station hut, 4,8 x 3,2 m: brick foot, cream boards, red roof with a deep porch on two posts"""
    X,Y,h=2.4,1.6,2.75;Tf=[(.75,1.95,0.,2.32),(-1.95,.25,1.0,2.2)];To=[(-.75,.75,1.1,2.1)];MI=CRM
    for zz,m,t in(((-.35,.75),BRI,0),((.75,h),PE,CREM)):
        cut=lambda T:[(a,b_,max(c,zz[0]) if c>0 else zz[0],min(d,zz[1])) for a,b_,c,d in T if c<zz[1] and d>zz[0]]
        paroi(B,'x',-X,X,-Y,-1,*zz,m,MI,cut(Tf),to=t);paroi(B,'x',-X,X,Y,1,*zz,m,MI,(),to=t);paroi(B,'y',-Y+.08,Y-.08,-X+.08,-1,*zz,m,MI,cut(To),to=t);paroi(B,'y',-Y+.08,Y-.08,X-.08,1,*zz,m,MI,(),to=t)
    bx(B,SOL,-X+.08,X-.08,-Y+.08,Y-.08,-.1,.05,'ind_dalle','Z',0,True);cadre(B,'x',-Y,-1,Tf[0],ROU);cadre(B,'x',-Y,-1,Tf[1],ROU,seuil=True);cadre(B,'y',-X+.08,-1,To[0],ROU,seuil=True)
    if not B.loin:
        [bx(B,SOL,-X+z_,X-z_,-Y-.10,-Y-.08,zz,zz+.10,PE,'xXyzZ',ROU) for z_,zz in((0,.75),(0,2.45))] if 0 else None
        for x in np.arange(-X+.2,X,.2): B.pres and not(.6<x<2.05) and not(-2.1<x<.4) and bx(B,SOL,x-.012,x+.012,-Y-.095,-Y-.08,.80,2.7,PE,'xXy',BEI)
        for s in(-1,1): [bx(B,SOL,s*X-.07,s*X+.07,y-.07,y+.07,.0,h,PE,'xXyY',ROU) for y in(-Y,Y)]
        bx(B,SOL,-2.1,.4,-Y-.30,-Y+.12,.94,1.0,BH,'xXyYzZ',0,True,'x');drap(B,(-2.05,-Y-.02),(.35,-Y-.02),2.42,.02,ROU)
    # roof: ridge along x, deep slope over the front, on two posts
    zr,yb,yf=3.75,Y+.55,-Y-2.0;ye=.1;za=zr-(yb-ye)*.42;zf=zr-(ye-yf)*.42;XR=X+.5
    for (a,c),(b_,d),sg in(((yf,zf),(ye,zr),-1),((ye,zr),(yb,za),1)):
        n_=N3((0,sg*.42,1.));Q_=[(-XR,a,c),(XR,a,c),(XR,b_,d),(-XR,b_,d)];quad(B,Q_,n_,TOR,0,'y',True);quad(B,[(x,y,z-.09) for x,y,z in Q_],-n_,BH)
    for y,z in((yf,zf),(yb,za)): bx(B,SOL,-XR,XR,y-.03,y+.03,z-.17,z+.03,PE,'xXyYzZ',CREM)
    for s in(-1,1): [B.barre((s*XR,a,c-.07),(s*XR,b_,d-.07),Z3,.05,.2,PE,CREM,True) for (a,c),(b_,d) in(((yf,zf),(ye,zr)),((ye,zr),(yb,za)))];FA._tri(B,[(s*X,-Y,h-.02),(s*X,Y,h-.02),(s*X,Y,za+(yb-Y)*.42-.08),(s*X,ye,zr-.08),(s*X,-Y,zr-(ye+Y)*.42-.08)],PE,CREM,(s,0,0));FA._tri(B,[(s*(X-.1),-Y,h-.02),(s*(X-.1),Y,h-.02),(s*(X-.1),Y,za+(yb-Y)*.42-.08),(s*(X-.1),ye,zr-.08),(s*(X-.1),-Y,zr-(ye+Y)*.42-.08)],PE,CREM,(-s,0,0));bx(B,SOL,s*(X+.1)-.07,s*(X+.1)+.07,yf+.15,yf+.29,0,zf+.02,PE,'xXyY',ROU,True)
    B.barre((-X-.2,yf+.22,zf-.02),(X+.2,yf+.22,zf-.02),Z3,.12,.16,PE,ROU,True)
    zt=zr-(ye+Y)*.42-.08;bx(B,SOL,-X,X,-Y-.08,-Y+.08,h-.02,zt,PE,'yY',CREM);bx(B,SOL,-X,X,Y-.08,Y+.08,h-.02,za+(yb-Y)*.42-.06,PE,'yY',CREM);B.tour((1.6,.7,3.2),[(.09,0),(.09,1.15),(.15,1.2),(.02,1.38)],PE,8,ACI)
    if B.loin: return
    bx(B,SOL,-X+.12,X-.12,1.08,1.5,1.0,1.04,BH,'xXyYzZ');bx(B,SOL,-X+.12,X-.12,1.08,1.5,1.5,1.54,BH,'xXyYzZ');bx(B,SOL,-X+.12,X-.12,1.12,1.5,.05,.55,BH,'xXyYZ',0,True);q=rnd(9)
    if B.pres:
        for z in(.55,1.04,1.54):
            x=-X+.3
            while x<X-.3:
                t=q.choice((ROU,BLEU,JA,CREM,VE_,OR));q.random()<.5 and bx(B,SOL,x-.08,x+.08,1.2,1.36,z,z+.26,PE,'xXyYZ',t) or B.tour((x,1.3,z),[(.06,0),(.06,.2),(.02,.27),(0,.27)],PE,8,t);x+=q.uniform(.2,.34)
        lampe(B,0,-.2,2.62,1.8,6.);B.tour((-.4,-Y-1.0,2.62),[(.03,.25),(.04,.12),(.22,0),(0,.03)],PE,10,ROU);lampe_halle(B,-.4,-Y-1.0,2.6)
def sol_station(B):
    """one single sheet of asphalt from the road to the hut (18 x 11 m), edges going down into the ground"""
    c=[(-9,-8.2),(9,-8.2),(9,1.5),(7.6,3.2),(-7.6,3.2),(-9,1.5)];FA._tri(B,[(x,y,0.) for x,y in c],BIT,0,Z3)
    for a,b_ in zip(c,c[1:]+c[:1]): l=math.dist(a,b_);quad(B,[(*a,-.38),(*b_,-.38),(*b_,0),(*a,0)],((b_[1]-a[1])/l,-(b_[0]-a[0])/l,0),BE)
    if B.pres: B.col.extend([np.array([(-9,-8.2,0),(9,-8.2,0),(9,3.2,0)],float),np.array([(-9,-8.2,0),(9,3.2,0),(-9,3.2,0)],float)])
    if B.loin: return
    for x0,x1,y0,y1 in((-8.4,-8.3,-6.9,-2.6),(-5.2,-5.1,-6.9,-2.6)): quad(B,[(x0,y0,.012),(x1,y0,.012),(x1,y1,.012),(x0,y1,.012)],Z3,PE,CREM)
def huiles(B):
    """oil cans on a small rack, and a red bucket"""
    [bx(B,SOL,x-.02,x+.02,y-.02,y+.02,0,1.1,PE,'xXyYZ',ROU) for x in(-.45,.45) for y in(-.16,.16)];[bx(B,SOL,-.45,.45,-.16,.16,z,z+.03,PE,'xXyYzZ',ROU) for z in(.2,.62,1.05)];B.loin or [B.tour((x,0,z),[(.065,0),(.065,.2),(.02,.26),(0,.26)],PE,8 if B.pres else 5,t) for z in(.23,.65,1.08) for x,t in((-.34,JA),(-.17,BLEU),(0,JA),(.17,VE_),(.34,JA))];B.tour((.72,-.05,0),[(.11,0),(.15,.28),(.14,.28),(.11,.05),(0,.05)],PE,10 if B.pres else 5,ROU);boites(B,(-.47,.47,-.18,.18,0,1.3))
# ------------------------------------------------------------------ affiches
FP=json.load(open(D+'donnees/face.json')) if os.path.exists(D+'donnees/face.json') else dict(y=-.315,z0=3.58,z1=6.85,x0=-2.66,x1=2.66,s=-1)
def aff(B,n,x0,x1,z0,z1,y,s=-1,couche=False):
    """one true poster on a plane y = const, looking towards s"""
    a,u0,u1,v0,v1=CAS['cases'][str(n)];e=.004;u0,u1,v0,v1=u0+e*(u1-u0),u1-e*(u1-u0),v0+e*(v1-v0),v1-e*(v1-v0);U=[(u0,v1),(u1,v1),(u1,v0),(u0,v0)] if not couche else [(u1,v1),(u1,v0),(u0,v0),(u0,v1)]
    P=[(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)] if s<0 else [(x1,y,z0),(x0,y,z0),(x0,y,z1),(x1,y,z1)];B.face(SOL,P,AFF[a],0,uv=np.array(U,float))
def duo(i):
    def f(B):
        quad(B,[(FP['x0'],-.30,FP['z0']),(FP['x1'],-.30,FP['z0']),(FP['x1'],-.30,FP['z1']),(FP['x0'],-.30,FP['z1'])],(0,-1,0),'ind_im_enduit')
        h=FP['z1']-FP['z0']-.12;w=h/1.5;xm=(FP['x0']+FP['x1'])/2;g=min(.10,((FP['x1']-FP['x0'])-2*w)/3) if (FP['x1']-FP['x0'])>2*w else .04;w=min(w,(FP['x1']-FP['x0']-.16)/2);[aff(B,n,*q,FP['z0']+.06,FP['z1']-.06,FP['y']) for n,q in zip(CAS['duos'][i],((xm-g/2-w,xm-g/2),(xm+g/2,xm+g/2+w)))]
    return f
def mur_aff(n):
    def f(B):
        if n==15: aff(B,n,-1.6,1.6,0,2.05,-.02,couche=True)
        else: aff(B,n,-1.1,1.1,0,3.3,-.02)
    return f
def bonhomme(B): B.tour((0,0,0),[(.12,0),(.17,.9),(.22,1.0),(.23,1.4),(.09,1.5),(.11,1.62),(.11,1.75),(0,1.8)],PE,10,ROU)
KIT={'ca_cabanon_bois':cabane('cabanon4'),'ca_cabanon_bleu':cabane('cabanon1'),'ca_cabane_planches':cabane('cabane3'),'ca_cabane_rondins':cabane('cabane4'),
 'ca_niche':simple('niche'),'ca_cloture_a':simple('cloture_a'),'ca_cloture_b':simple('cloture_b'),'ca_brouette':simple('brouette'),'ca_arrosoir':simple('arrosoir',boite=[]),'ca_vendre':simple('vendre'),'ca_gasoline':simple('gasoline'),'ca_pompes':simple('pompes'),'ca_tablepique':simple('tablepique'),
 'ca_abribus':simple('abribus',boite=[(-1.9,1.9,.75,.98,0,2.6),(-1.9,-1.7,-.9,.9,0,2.6),(1.7,1.9,-.9,.9,0,2.6),(-1.95,1.95,-1.0,1.0,2.5,2.72)]),'ca_panneau':simple('panneau',boite=[(-.35,.35,-.5,.5,0,3.),(-2.7,2.7,-.6,.5,2.7,7.2)]),
 'ca_ruche_a':ruche(BLA),'ca_ruche_b':ruche(JA),'ca_ruche_c':ruche(18),'ca_epouvantail':epouvantail,'ca_linge':linge,'ca_billot':billot,'ca_buches':buches,'ca_etabli':etabli,'ca_cageots':cageots,'ca_echelle':echelle,'ca_barque':barque,'ca_gamelle':gamelle,'ca_choux':_lit('chou',3),'ca_salades':_lit('salade',4),'ca_tournesols':_lit('soleil',5),'ca_haricots':piquets,
 'ca_calvaire':calvaire,'ca_borie':borie,'ca_muret_3':muret(3.,.85,2),'ca_muret_2':muret(2.,.7,7),'ca_abreuvoir':abreuvoir,'ca_barriere':barriere,'ca_laitiers':laitiers,'ca_arret':arret,'ca_lettres':lettres,'ca_pont':pont,'ca_kiosque':kiosque,'ca_sol_station':sol_station,'ca_huiles':huiles,
 'ca_banc':banc,'ca_tonneau':tonneau,**{'ca_buisson_'+q:buisson(q) for q in 'abcd'},**{'ca_affiche_duo_%d'%i:duo(i) for i in range(8)},**{'ca_affiche_mur_%d'%i:mur_aff(n) for i,n in enumerate(CAS['ville'])}}
if __name__=='__main__':
    import traceback
    print('PLANCHERS',{n:sol_de(n) for n in('cabanon4','cabanon1','cabane3','cabane4')})
    A=mod('panneau',type('b',(),dict(pres=True,loin=False)));P=A[...,:3];n=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]);a=np.linalg.norm(n,axis=1)/2;i=np.argsort(-a)[:8];print('PANNEAU',[(round(float(a[k]),1),(n[k]/a[k]/2).round(2).tolist(),P[k].min(0).round(2).tolist(),P[k].max(0).round(2).tolist()) for k in i])
    MT={**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL};NO_=sys.argv[1:];P_=Paquet();W_=Paquet()
    for k,q in {**KIT}.items():
        if NO_ and not any(x in k for x in NO_): continue
        try: fab(P_,k,rentre(q),8)
        except Exception: print('RATE',k,traceback.format_exc()[-700:],flush=True)
    import copy
    for n_,b_,m_ in(('ca_cabanon_vert','ca_cabanon_bois','cabanon4_vert'),('ca_cabanon_rouge','ca_cabanon_bois','cabanon4_rouge'),('ca_cabanon_ocre','ca_cabanon_bleu','cabanon1_ocre')):
        if b_ not in P_.assets: continue
        a=copy.deepcopy(P_.assets[b_]);k_=mat(m_.split('_')[0],m_);[p.__setitem__('m',k_) for L in a['parts'].values() for p in L];P_.assets[n_]=a
    MT.update(MATL);[q.pop('vieux',None) for q in P_.assets.values()];P_.ecrit(D+'pret/ca_kit',MT);fab(W_,'ca_bonhomme',bonhomme,8);[q.pop('vieux',None) for q in W_.assets.values()];W_.ecrit(D+'essai/ca_essai',MT)
    j=json.load(open(D+'pret/ca_kit.json'));j['mats'].update({m:MATL[m] for a in j['assets'].values() for L in a['parts'].values() for m in {p['m'] for p in L} if m in MATL});json.dump(j,open(D+'pret/ca_kit.json','w'),ensure_ascii=False,separators=(',',':'));print('sans matiere',{p['m'] for a in j['assets'].values() for L in a['parts'].values() for p in L}-set(j['mats']));T={k:[sum(p['i'] for p in a['parts'][c])//3 for c in('near','moyen','far') if c in a['parts']]+[a['col']['n']] for k,a in j['assets'].items()};print(T);print('kit %.2f Mo'%(os.path.getsize(D+'pret/ca_kit.bin')/1e6),'total %.2f Mo'%(sum(os.path.getsize(D+'pret/'+f) for f in os.listdir(D+'pret'))/1e6),list(next(iter(j['assets'].values()))['parts']))
    json.dump({k:[[round(float(v),2) for v in np.min([p['mn'] for p in a['parts']['near']],0)],[round(float(v),2) for v in np.max([np.add(p['mn'],p['sz']) for p in a['parts']['near']],0)]] for k,a in j['assets'].items()},open(D+'donnees/boites.json','w'))
