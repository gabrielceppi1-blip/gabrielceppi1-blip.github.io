"""kit_cf.py : le mobilier du stade. x en long, z haut, pose sur z=0.  py.sh kit_cf.py [vite] -> pret/cf_kit.json/.bin"""
from lib_cf import *
import kit_vt,plan_cf as PC
from bat_cf import tondeuse,rouleaux
roue=kit_vt.roue
def pelouse(B):
    """the pitch and its track: mown bands, chalk lines; laid 4 to 5 cm above the levelled ground"""
    q=lambda P:(min(p[0] for p in P),max(p[0] for p in P),min(p[1] for p in P),max(p[1] for p in P));X0,X1,Y0,Y1=q(PC.PISTE);a,c,d,e=q(PC.PELOUSE);n=6 if B.pres else 2;z=.05
    for x0,x1,y0,y1 in((X0,X1,Y0,d),(X0,X1,e,Y1),(X0,a,d,e),(c,X1,d,e)): i_=max(1,round((x1-x0)/8));j_=max(1,round((y1-y0)/8));[quad(B,[(x0+(x1-x0)*i/i_,y0+(y1-y0)*j/j_,z),(x0+(x1-x0)*(i+1)/i_,y0+(y1-y0)*j/j_,z),(x0+(x1-x0)*(i+1)/i_,y0+(y1-y0)*(j+1)/j_,z),(x0+(x1-x0)*i/i_,y0+(y1-y0)*(j+1)/j_,z)],(0,0,1),PIS) for i in range(i_) for j in range(j_)]
    m=12;[quad(B,[(a+(c-a)*i/m,d+(e-d)*j/n,z),(a+(c-a)*(i+1)/m,d+(e-d)*j/n,z),(a+(c-a)*(i+1)/m,d+(e-d)*(j+1)/n,z),(a+(c-a)*i/m,d+(e-d)*(j+1)/n,z)],(0,0,1),GZ,(BL_,VTENDRE)[i%2]) for i in range(m) for j in range(n)]
    h=z+.014;A,C,E,F=a+1.2,c-1.2,d+1.2,e-1.2;o=(A+C)/2;w=.14;ligne_(B,[(A,E),(C,E),(C,F),(A,F),(A,E)],h,w);ligne_(B,[(o,E),(o,F)],h,w);ligne_(B,arc_(o,0,7.,0,360,32),h,w)
    for x,s in((A,1),(C,-1)): ligne_(B,[(x,-14.),(x+s*12.,-14.),(x+s*12.,14.),(x,14.)],h,w);ligne_(B,[(x,-6.5),(x+s*4.6,-6.5),(x+s*4.6,6.5),(x,6.5)],h,w);ligne_(B,arc_(x+s*9.,0,6.,-60 if s>0 else 120,60 if s>0 else 240,12),h,w)
    for k in range(4): r=1.25*k+.4;ligne_(B,[(X0+r,Y0+r),(X1-r,Y0+r),(X1-r,Y1-r),(X0+r,Y1-r),(X0+r,Y0+r)],h,.06)
    for x0,x1,y0,y1 in((X0,X1,Y0,Y1),): B.bloc(SOL,x0,x1,y0,y1,-.5,z);[B.boite(repere(p,q)[0],0,math.dist(p,q),-.6,z,-.02,.0,BB,"Z") for p,q in zip(rect(X0,X1,Y0,Y1),rect(X0,X1,Y0,Y1)[1:]+[(X0,Y0)])]
def car(B,t=BLEU,t2=JAUNE):
    s=dict(ligne='pub0' if t==BLEU else 'pub1',bus='blason');o=kit_vt.en;kit_vt.en=lambda B_,r,k,x,y,w,h=None,dz=.012:ec(B_,r,s.get(k,'blason'),x,y,w*(1.7 if k=='ligne' else .5),None,dz)
    try: kit_vt.bus(B,t,'ligne')
    finally: kit_vt.en=o
    for q in(-1,1): r=R((0,q*1.3,0),(-q,0,0),(0,0,1));B.face(r,[(-5.7,.5,.012),(-3.6,.5,.012),(-2.,1.28,.012),(-4.6,1.28,.012)],PE,t2);ec(B,r,'blason',4.6*q,.78,.62,dz=.034)
def semi(B,t=BLEU,k='gala',tv=False):
    """a lorry: cab, box trailer on six real wheels, doors at the back"""
    w=1.25;bx(B,SOL,-7.3,3.6,-w,w,1.15,3.9,PE,"xXyYzZ",BL_,True);bx(B,SOL,-7.34,3.64,-w-.02,w+.02,1.15,1.42,PE,"xXyY",t);bx(B,SOL,-7.0,6.6,-.5,.5,.75,1.12,PE,"xXyYz",SOMBRE);B.bloc(SOL,-7.3,3.6,-w,w,.0,1.2,"yY")
    B.profil((4.25,-w,0),(4.25,w,0),(0,0,1),[(-2.35,.5),(0,.5),(0,3.3),(-.6,3.45),(-1.9,3.25),(-2.2,2.0),(-2.35,1.7)],PE,t,True) if 0 else bx(B,SOL,4.2,6.75,-w+.03,w-.03,.55,3.25,PE,"xXyYzZ",t,True);bx(B,SOL,4.4,6.3,-w+.2,w-.2,3.25,3.6,PE,"xXyYZ",t);r=R((6.76,0,0),(0,1,0),(0,0,1));B.face(r,[(-1.12,1.75,.01),(1.12,1.75,.01),(1.06,2.95,.01),(-1.06,2.95,.01)],VE);B.boite(r,-1.1,1.1,.95,1.45,0,.02,PE,"Z",SOMBRE);B.boite(r,-1.24,1.24,.45,.8,0,.12,PE,"xXyYzZ",GRIS);[B.boite(r,u-.2,u+.2,.55,.74,.12,.15,PE,"xXyYZ",BL_) for u in(-.9,.9)]
    for s in(-1,1):
        f=R((0,s*w,0),(-s,0,0),(0,0,1));B.face(f,[(-s*x,y,.0) for x,y in(((5.2,1.8),(6.6,1.8),(6.5,2.9),(5.2,2.9)) if s<0 else ((6.6,1.8),(5.2,1.8),(5.2,2.9),(6.5,2.9)))],VE);[roue(B,x,s*(w-.18),.50,.32) for x in(-6.2,-4.9,-3.6,3.0,5.6)];[B.boite(f,-s*x-.6,-s*x+.6,.95,1.05,-.25,.03,PE,"xXyYzZ",NOIR) for x in(5.6,)];ec(B,f,'pub%d'%(4 if tv else 5),1.9*s,2.7,8.6,1.08,.012) if s>0 else (ec(B,f,k,-3.2*s*-1,2.66,1.3,dz=.012),ec(B,f,'stade',1.4*s*-1-.2,2.7,6.6,dz=.012))
    r=R((-7.31,0,0),(0,-1,0),(0,0,1));[(B.boite(r,s*.61-.58,s*.61+.58,1.25,3.8,0,.03,PE,"xXyYZ",BL_),B.pres and B.tube([r.p(s*.22,1.3,.06),r.p(s*.22,3.7,.06)],.02,PE,5,GRIS)) for s in(-1,1)];B.boite(r,-1.2,1.2,.55,.75,0,.1,PE,"xXyYzZ",ROUGE)
    if tv: B.tube([(-5.,0,3.9),(-5.,0,4.5)],.09,PE,8,GRIS);B.tour((-5.,0,4.45),[(.05,0),(.6,.12),(1.05,.42),(1.0,.44),(.55,.17),(0,.08)],PE,16,BL_);B.tube([(-5,0,4.5),(-4.7,0,5.3)],.03,PE,5,GRIS);bx(B,SOL,.6,2.4,-.6,.6,3.9,4.3,PE,"xXyYZ",GRIS)
def mobile(B,t=BLEU,t2=JAUNE):
    """a mobile stand: six rows on scaffold, cloth behind and at the ends"""
    L=7.2;n=6
    for i in range(n):
        y=-1.9+i*.62;z=.45*(i+1);bx(B,SOL,-L/2,L/2,y,y+.64,z-.06,z,LM,"xXyYzZ");B.bloc(SOL,-L/2,L/2,y,y+.64,z-.45,z,"xXyZ")
        if B.pres: [(bx(B,SOL,x-.2,x+.2,y+.22,y+.56,z+.34,z+.39,PE,"xXyYzZ",(t,t2)[(j//3+i//2)%2]),bx(B,SOL,x-.2,x+.2,y+.53,y+.57,z+.36,z+.72,PE,"yYZ",(t,t2)[(j//3+i//2)%2])) for j,x in enumerate(np.linspace(-L/2+.4,L/2-.4,14)) if j not in(6,7)]
        else: bx(B,SOL,-L/2+.2,L/2-.2,y+.3,y+.56,z+.05,z+.6,PE,"yYZ",(t,t2)[i//2%2])
    for s in(-1,1): quad(B,[(s*L/2,-1.9,0),(s*L/2,1.84,0),(s*L/2,1.84,2.7),(s*L/2,-1.9,.4)],(s,0,0),'ind_toile',t);quad(B,[(s*L/2,1.84,2.7),(s*L/2,1.84,3.8),(s*L/2,-1.9,1.5),(s*L/2,-1.9,1.42)],(s,0,0),PE,GRIS) if 0 else garde(B,[(s*L/2,-1.8,.45),(s*L/2,1.84,2.7)],1.05,GRIS,plinthe=False)
    bx(B,SOL,-L/2,L/2,1.84,1.90,0,3.75,'ind_toile',"xXyYZ",t,True);r=R((0,1.91,0),(-1,0,0),(0,0,1));ec(B,r,'pub0',0,2.9,6.2,.78,.01);ec(B,r,'fresque',0,1.45,6.6,1.6,.01);[B.tube([(x,1.95,0),(x,1.95,3.8)],.04,PE,5,GRIS) for x in np.linspace(-L/2,L/2,4)]
def pile_rouleaux(B): [rouleaux(B,x,y,0,a,n) for x,y,a,n in((-1.5,0,0,3),(.35,.1,6,4),(2.1,-.05,-4,2))];[B.tube([(-1.5+.48*i,-.65,.16+.24+1.26),(-1.5+.48*i,.65,.16+.24+1.26)],.24,GZ,10,0,True) for i in(0,)];B.bloc(SOL,-2.2,1.4,-.6,.6,0,1.95)
def tente(B,t=BLEU):
    """a white pagoda tent, two sides closed"""
    a=2.6;[bx(B,SOL,s*a-.05,s*a+.05,q*a-.05,q*a+.05,0,2.4,PE,"xXyY",BL_,True) for s in(-1,1) for q in(-1,1)];Q=rect(-a,a,-a,a)
    for i,(p,q) in enumerate(zip(Q,Q[1:]+Q[:1])):
        r,L=repere(p,q);B.boite(r,-.1,L+.1,2.2,2.55,-.02,.08,'ind_toile',"xXyYZz",(t,BL_)[i%2]);A=[(p,2.55)];k=4 if B.pres else 1
        for j in range(k): f=lambda u:(1-u)**1.5;u0,u1=j/k,(j+1)/k;g=lambda c,u:(c[0]*f(u)*1.04,c[1]*f(u)*1.04,2.5+1.9*u);P=[g(p,u0),g(q,u0),g(q,u1),g(p,u1)];n_=V3(r.z[0],r.z[1],.9);quad(B,net([tuple(e) for e in P]),n_,'ind_toile',BL_ if (i+j)%2 else BL_,bute=False);quad(B,net([(e[0]*.99,e[1]*.99,e[2]-.03) for e in P]),-n_,'ind_toile',BL_)
        if i in(1,2): bx(B,R((0,0,0),(1,0,0),(0,1,0)),min(p[0],q[0])-.02,max(p[0],q[0])+.02,min(p[1],q[1])-.02,max(p[1],q[1])+.02,0,2.3,'ind_toile',"xXyYZ",t,True);ec(B,r.a(0,0,.03),'blason',L/2,1.4,1.3,dz=.01);ec(B,R(tuple(r.p(L,0,-.04)),tuple(-np.array(r.x)),(0,0,1)),'gala' if i==1 else 'derby',L/2,1.35,1.,dz=.02)
    B.bute([V3(-a,-a,2.5),V3(a,-a,2.5),V3(0,0,4.2)]);B.bute([V3(a,-a,2.5),V3(a,a,2.5),V3(0,0,4.2)]);B.bute([V3(a,a,2.5),V3(-a,a,2.5),V3(0,0,4.2)]);B.bute([V3(-a,a,2.5),V3(-a,-a,2.5),V3(0,0,4.2)]);tab(B,-.6,-.4,0,12,ORANGE);frigo(B,.8,2.1,0,0,t)
def guichets(B):
    """five ticket windows under one awning"""
    L=8.4;bx(B,SOL,-L/2,L/2,-1.1,1.1,-.3,.12,BB,"xXyYZ",0,True)
    r=mur6(B,(-L/2,-1.),(L/2,-1.),.1,2.9,.14,EN['ciel'],EN['blanc'],trous=[(.5+i*1.6,1.7+i*1.6,1.1,2.2) for i in range(5)]);[mur6(B,p,q,.1,2.9,.14,EN['ciel'],EN['blanc'],trous=t) for p,q,t in(((L/2,-1.),(L/2,1.),[]),((L/2,1.),(-L/2,1.),[(3.6,4.8,.1,2.3)]),((-L/2,1.),(-L/2,-1.),[]))];dalle_poly(B,rect(-L/2-.3,L/2+.3,-1.3,1.3),3.05,.18,(),TO_,BL and EN['blanc'],3.)
    for i in range(5): x=1.1+i*1.6;B.boite(r,x-.7,x+.7,1.02,1.1,-.2,.3,W_,"xXyYzZ");B.face(r.a(0,0,-.07),[(x-.6,1.1),(x+.6,1.1),(x+.6,2.2),(x-.6,2.2)],VE);B.loin or ec(B,r,'ABCDEF'[i],x,.62,.55,dz=.02);B.pres and i<4 and [B.tube([(-L/2+x+.8,-1.4,.12),(-L/2+x+.8,-1.4,1.)],.03,PE,6,GRIS),B.tube([(-L/2+x+.8,-2.4,.0),(-L/2+x+.8,-2.4,1.)],.03,PE,6,GRIS),B.tube([(-L/2+x+.8,-1.4,1.),(-L/2+x+.8,-2.4,1.)],.03,PE,6,GRIS)]
    enseigne(B,r,'guichets',L/2,2.62,2.4);store(B,r,.1,L-.1,2.75,BLEU,1.1);B.bloc(SOL,-L/2,L/2,-1,1,.1,2.9) if 0 else None;k=R((L/2,1.02,0),(-1,0,0),(0,0,1));[ec(B,k,s,x,1.5,1.1,dz=.01) for s,x in(('derby',1.6),('gala',6.6))]
def mur_long(B,L,h,m,faces,t=BLEU,g=0,pied=True):
    """a wall of render on a stone foot, coping, piers; faces: what is painted on each side"""
    for s in(-1,1): r=R((-L/2 if s<0 else L/2,s*.14,0),(-s,0,0),(0,0,1));B.nappe(r,0,L,-.5,h,m[s>0],0,pas=1.5);B.boite(r,0,L,-.5,.4,0,.04,BB,"YZ");sale2(B,r,L,0,h,g+s);faces(r,s)
    bx(B,SOL,-L/2-.04,L/2+.04,-.24,.24,h,h+.1,BB,"xXyYzZ");[bx(B,SOL,x-.2,x+.2,-.24,.24,-.5,h+.3,EN['blanc'],"xXyY",0,True) or bx(B,SOL,x-.25,x+.25,-.29,.29,h+.3,h+.38,PE,"xXyYzZ",t) for x in(-L/2,L/2)];B.bloc(SOL,-L/2,L/2,-.14,.14,-.5,h+.1)
def fresque(B): mur_long(B,12.8,3.3,(EN['soleil'],EN['ciel']),lambda r,s:ec(B,r,'fresque',6.4,1.85,11.8,2.76,.012))
def fresque2(B): mur_long(B,9.6,3.0,(EN['blanc'],EN['abricot']),lambda r,s:(ec(B,r,'stade',4.8,2.3,8.2,.9,.012),ec(B,r,'pub%d'%(2+(s>0)),4.8,1.2,6.4,.8,.012)),ORANGE,3)
def mur_cour(B,g=0): mur_long(B,(8.,6.)[g],2.75,((EN['blanc'],EN['ciel']),(EN['abricot'],EN['blanc']))[g],lambda r,s:([ec(B,r,('blason','derby','gala','tactique')[(g+i*2+(s>0))%4],1.6+i*2.4,1.5,(1.3,1.1,1.1,2.)[(g+i*2+(s>0))%4],dz=.012) for i in range((3,2)[g])]),(BLEU,VERT)[g],g+5)
def palis(B,L=8.,t=VERT,g=0):
    "a fence of upright boards, coloured cap, a low hedge at its foot"
    n=round(L/.24) if B.pres else 4;[bx(B,SOL,-L/2+L*i/n,-L/2+L*(i+1)/n-(.015 if B.pres else 0),-.03,.03,-.3,2.5+(.09*(i%2) if B.pres else 0),W_,"xXyYZ") for i in range(n)];[bx(B,SOL,-L/2,L/2,y,y+.05,h,h+.12,PE,"yYzZ",t) for y in(-.08,.03) for h in(.5,1.95)];[bx(B,SOL,x-.09,x+.09,-.09,.09,-.4,2.85,PE,"xXyYZ",t,True) for x in np.linspace(-L/2,L/2,4)];B.bloc(SOL,-L/2,L/2,-.05,.05,-.3,2.6);[kit_vt.masse(B,x,L/7,-.12,.85+.12*k,.24,k+g*5+11,.36) for k,x in enumerate((-L/4,L/4))]
def rideau_(B,g=0):
    "a tall clipped hedge in ONE mass from the ground to the top, 8.6 m long; g = 1: three rounded shrubs side by side"
    if g: [kit_vt.masse(B,x,1.62,-.12,h,.62,k+5,.05*(-1)**k,8 if B.pres else None) for k,(x,h) in enumerate(((-2.75,4.0),(0.,4.45),(2.75,4.1)))]
    else: kit_vt.masse(B,0,4.3,-.12,4.3,.6,3,0.,16 if B.pres else None)
    B.bloc(SOL,-4.3,4.3,-.5,.5,0,4.2)
def haie_t(B,L=6.):
    "one clipped mass from the ground up, between two stone posts"
    kit_vt.masse(B,0,L/2-.25,-.12,2.85,.34,31);[(bx(B,SOL,x-.22,x+.22,-.3,.3,-.5,2.5,EN['blanc'],"xXyY",0,True),bx(B,SOL,x-.28,x+.28,-.36,.36,2.5,2.62,BB,"xXyYzZ")) for x in(-L/2,L/2)];B.bloc(SOL,-L/2,L/2,-.3,.3,-.1,2.7)
def panneaux(B,L=6.):
    "painted boards in the colours of the club, with the posters of the match"
    n=5;[bx(B,SOL,-L/2+L*i/n+.02,-L/2+L*(i+1)/n-.02,-.05,.05,.1,2.7,PE,"xXyYzZ",(BLEU,BL_,JAUNE,BL_,CIELP)[i],False) for i in range(n)];[bx(B,SOL,x-.05,x+.05,-.1,.1,-.4,2.8,PE,"xXyYZ",GRIS,True) for x in np.linspace(-L/2,L/2,n+1)];B.bloc(SOL,-L/2,L/2,-.06,.06,-.1,2.7);[ec(B,R((0,s*.05,0),(-s,0,0),(0,0,1)),k,x,1.5,1.0,dz=.012) for s in(-1,1) for k,x in(('derby',-L/n),('gala',L/n))]
def mur_tir(B):
    """training wall: planks, painted targets"""
    L=8.4;h=3.2;bx(B,SOL,-L/2,L/2,-.10,.10,-.4,h,W_,"xXyYZ",0,True);[bx(B,SOL,x-.1,x+.1,-.2,.2,-.4,h+.1,PE,"xXyYZ",VERT) for x in np.linspace(-L/2,L/2,4)]
    for s in(-1,1): r=R((0,s*.11,0),(-s,0,0),(0,0,1));B.boite(r,-3.7,3.7,.1,2.54,0,.01,PE,"Z",VTENDRE if s>0 else CIELP);[B.boite(r,*q,.01,.02,PE,"Z",BL_) for q in((-3.7,3.7,2.44,2.54),(-3.7,-3.6,.1,2.54),(3.6,3.7,.1,2.54))];B.loin or [B.tube([r.p(x,y,.012),r.p(x,y,.03)],q,PE,18,c,True) for x,y in((-2.8,1.8),(2.8,1.8),(0,1.1)) for q,c in((.55,ROUGE),(.36,BL_),(.18,ROUGE))]
def pubhaut(B,g=0):
    """tall hoarding on a steel frame weighted with concrete"""
    L=7.2;h=3.4;bx(B,SOL,-L/2,L/2,-.05,.05,.12,h,PE,"xXyYzZ",(BLEU,BL_)[g],True);[(bx(B,SOL,x-.06,x+.06,-.10,.10,0,h+.1,PE,"xXyYZ",GRIS),B.tube([(x,.1,h-.6),(x,1.,.2)],.035,PE,5,GRIS),bx(B,SOL,x-.35,x+.35,.75,1.25,0,.35,BB,"xXyYZ",0,True)) for x in(-L/2+.1,0,L/2-.1)]
    for s in(-1,1): r=R((0,s*.055,0),(-s,0,0),(0,0,1));[ec(B,r,'pub%d'%((i+g*3+(s>0)*2)%6),0,.62+i*1.02,6.8,.9,.01) for i in range(3)]
def ecran_geant(B):
    """the big screen on two towers, its store below"""
    for x in(-4.6,4.6):
        [B.tube([(x+a,c,-.3),(x+a,c,12.2)],.08,PE,6,BL_) for a in(-.7,.7) for c in(-.7,.7)];B.bloc(SOL,x-.8,x+.8,-.8,.8,0,12.,"xXyY");B.loin or [B.tube([(x+a,c,1.9*k),(x-a,c,1.9*k+1.9)],.04,PE,4,BL_) for k in range(6) for a in(-.7,.7) for c in(-.7,.7)]
    bx(B,SOL,-6.2,6.2,-1.15,-.65,4.9,12.1,PE,"xXyYzZ",SOMBRE,True);ec(B,R((0,-1.16,0),(1,0,0),(0,0,1)),'ecran',0,8.5,11.8,6.74,.02);ec(B,R((0,-.64,0),(-1,0,0),(0,0,1)),'stade',0,9.,10.6,dz=.02);bx(B,SOL,-6.3,6.3,-.6,.3,4.75,4.85,LM,"xXyYzZ");bx(B,SOL,-3.6,3.6,-1.2,1.2,0,2.9,BD,"xXyYZ",0,True);bx(B,SOL,-3.7,3.7,-1.3,1.3,2.85,3.02,PE,"xXyYzZ",BLEU);r=R((0,-1.21,0),(1,0,0),(0,0,1));B.boite(r,-1.,1.,0,2.3,0,.04,'ind_tole',"xXyYZ",ORANGE);[ec(B,r,'blason',x,1.5,1.3,dz=.02) for x in(-2.3,2.3)];ec(B,R((0,1.21,0),(-1,0,0),(0,0,1)),'atelier',0,1.7,4.,dz=.02)
def portique(B):
    """the main gate: four piers, a curved beam with the name, turnstiles"""
    for x in(-8.4,-3.1,3.1,8.4): bx(B,SOL,x-.45,x+.45,-.6,.6,-.5,5.6,EN['blanc'],"xXyY",0,True);bx(B,SOL,x-.5,x+.5,-.65,.65,-.5,.5,BB,"xXyYZ");B.loin or ec(B,R((x,-.61,0),(1,0,0),(0,0,1)),'ABCD'[int((x+8.4)/5.4)],0,2.2,.7)
    bx(B,SOL,-9.2,9.2,-.55,.55,5.6,7.4,PE,"xXyYzZ",BLEU,True);bx(B,SOL,-9.3,9.3,-.62,.62,7.4,7.6,PE,"xXyYzZ",JAUNE);[ec(B,R((0,s*.56,0),(-s,0,0),(0,0,1)),'stade',0,6.5,14.,1.5,.02) for s in(-1,1)];[ec(B,R((x*1.,s*.57,0),(-s,0,0),(0,0,1)),'blason',0,6.5,1.5,dz=.02) for s in(-1,1) for x in(-8.2,8.2)]
    for x in(-7.4,-6.,-4.6,4.6,6.,7.4): bx(B,SOL,x-.14,x+.14,-.6,.6,0,1.05,PE,"xXyYZ",JAUNE,True);B.pres and [B.tube([(x+.14,0,.9),(x+.75,math.cos(a)*.2,.9+math.sin(a)*.35-.25)],.025,PE,5,GRIS) for a in(0,2.1,4.2)]
def gros_ballon(B):
    """a ball 4 m across on a round plinth"""
    B.tour((0,0,0),[(2.6,-.4),(2.6,.45),(2.7,.47),(2.7,.6),(1.6,.62),(1.5,1.1),(0,1.1)],BB,24 if B.pres else 12);B.bloc(SOL,-1.9,1.9,-1.9,1.9,0,.6,"xXyYZ");r_=2.;c=V3(0,0,3.);ph=(1+5**.5)/2;IC=np.array([N3(V3(*p)) for a in(-1,1) for d in(-ph,ph) for p in((0,a,d),(a,d,0),(d,0,a))]);n,m=(32,16) if B.pres else (14,7)
    f=lambda i,j:V3(math.cos(2*math.pi*i/n)*math.sin(math.pi*j/m),math.sin(2*math.pi*i/n)*math.sin(math.pi*j/m),-math.cos(math.pi*j/m));P=np.array([f(i,j) for j in range(m+1) for i in range(n)]);B.tri(PE,c+P*r_,P,np.zeros((len(P),2)),BL_,[t for j in range(m) for i in range(n) for t in((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n),(j*n+i,(j+1)*n+(i+1)%n,(j+1)*n+i))])
    k=5 if B.pres else 2                     # twelve true pentagons, laid on the ball
    for v in IC:
        o=N3(np.cross(v,(0.,.13,1.) if abs(v[2])<.9 else (1.,0,0)));w=np.cross(v,o);K_=[v+.40*(o*math.cos(1.2566*e)+w*math.sin(1.2566*e)) for e in range(5)];E_=[K_[e]*(1-a/k)+K_[(e+1)%5]*a/k for e in range(5) for a in range(k)];N_=[v]+[N3(v*(1-g)+q*g) for g in(.5,1.) for q in E_];N_=np.array(N_);z=len(E_);B.tri(PE,c+N_*(r_+.025),N_,np.zeros((len(N_),2)),BLEU,[(0,1+e,1+(e+1)%z) for e in range(z)]+[t for e in range(z) for t in((1+e,1+z+e,1+z+(e+1)%z),(1+e,1+z+(e+1)%z,1+(e+1)%z))])
    B.bloc(SOL,-1.5,1.5,-1.5,1.5,.6,4.6,"xXyYZ");r=[R((2.61*math.cos(a),2.61*math.sin(a),0),(-math.sin(a),math.cos(a),0),(0,0,1)) for a in(0,math.pi/2,math.pi,-math.pi/2)];[ec(B,q,'stade',0,.16,2.4,.26,.02) for q in r]
def drapeaux(B):
    for i,x in enumerate((-4.5,-1.5,1.5,4.5)): B.tube([(x,0,-.3),(x,0,8.)],.05,PE,6,BL_);B.tour((x,0,0),[(.22,0),(.22,.25),(0,.27)],BB,8);B.bloc(SOL,x-.1,x+.1,-.1,.1,0,3.,"xXyY");[quad(B,[(x+.05,s*.01,5.),(x+1.0,s*.01+.12,4.95),(x+1.0,s*.01+.12,7.8),(x+.05,s*.01,7.85)],(0,s,0),'ind_toile',(BLEU,JAUNE,BL_,CIELP)[i]) for s in(-1,1)]
def banc_touche(B):
    L=6.4;bx(B,SOL,-L/2,L/2,.0,.9,0,.12,BB,"xXyYZ",0,True);[B.tube([(x,.95,0),(x,1.0,1.4),(x,.75,2.),(x,.1,2.25),(x,-.5,2.2)],.04,PE,6,BLEU) for x in np.linspace(-L/2,L/2,5)];[(quad(B,[(-L/2,a,b_),(L/2,a,b_),(L/2,c,d),(-L/2,c,d)],n_,VE),quad(B,[(-L/2,a,b_),(L/2,a,b_),(L/2,c,d),(-L/2,c,d)],-V3(*n_),VE)) for a,b_,c,d,n_ in((.95,.1,1.,1.4,(0,1,0)),(1.,1.4,.75,2.,(0,1,.6)),(.75,2.,.1,2.25,(0,.3,1)),(.1,2.25,-.5,2.2,(0,0,1)))];B.bloc(SOL,-L/2,L/2,.9,1.,0,2.1);[bx(B,SOL,x-.22,x+.22,.35,.75,.42,.5,PE,"xXyYzZ",JAUNE) or bx(B,SOL,x-.22,x+.22,.72,.78,.5,1.15,PE,"xXyYZ",JAUNE) for x in np.linspace(-L/2+.4,L/2-.4,9)];bx(B,SOL,-L/2+.2,L/2-.2,.4,.7,.12,.42,PE,"xXyY",SOMBRE,True)
def mur_son(B): [(bx(B,SOL,x-.6,x+.6,-.5,.5,1.1*k,1.1*k+1.07,PE,"xXyYZ",(GRIS,BLEU,GRIS)[(k+i)%3],True),B.pres and [B.tube([(x+u,s*.50,1.1*k+.54),(x+u,s*.53,1.1*k+.54)],.24,PE,12,SOMBRE,True) for u in(-.28,.28) for s in(-1,1)]) for i,x in enumerate((-1.25,0,1.25)) for k in range((3,4,3)[i])]
def caisses(B): [(bx(B,sols(x,y,z,a),-w/2,w/2,-.38,.38,.14 if z==0 else 0,h,PE,"xXyYzZ",t,True),B.pres and [bx(B,sols(x,y,z,a),u-.03,u+.03,-.39,.39,.14 if z==0 else 0,h+.005,PE,"xXyYZ",GRIS) for u in(-w/2+.03,w/2-.03)],z==0 and [B.tube([sols(x,y,z,a).p(u,v-.03,.07),sols(x,y,z,a).p(u,v+.03,.07)],.07,PE,7,NOIR,True) for u in(-w/2+.1,w/2-.1) for v in(-.28,.28)]) for x,y,z,a,w,h,t in((-1.3,0,0,4,1.2,1.1,BLEU),(.1,.1,0,-6,1.3,.95,SOMBRE),(1.5,-.05,0,2,1.1,1.25,ORANGE),(-.2,.1,.95,3,1.1,.7,CIELP))]
def barrieres(B):
    for i in(-1,0,1): x=i*2.3;B.tube([(x-1.1,0,.05),(x-1.1,0,1.05),(x+1.1,0,1.05),(x+1.1,0,.05)],.022,PE,6,GRIS);B.tube([(x-1.1,0,.2),(x+1.1,0,.2)],.018,PE,5,GRIS);B.pres and [B.tube([(x+u,0,.2),(x+u,0,1.05)],.009,PE,4,GRIS) for u in np.arange(-.95,1.,.16)];[B.tube([(x+s*.9,-.3,.02),(x+s*.9,.3,.02)],.022,PE,5,GRIS) for s in(-1,1)];B.bloc(SOL,x-1.1,x+1.1,-.04,.04,0,1.05)
def terre(B): butte(B,3.,2.3,1.75,'ind_bf_terre',4);tondeuse(B,3.9,-1.4,0,70,ROUGE);[B.tour((x,y,0),[(.2,0),(.2,.04),(.13,.05),(.05,.62),(0,.64)],PE,8,ORANGE) for x,y in((-3.4,-1.8),(-3.2,1.9),(3.2,2.2))]
def pelouse_(B): pelouse(B)
def echafaud(B):
    """a covered way of scaffold for the artists: cloth on both sides, one can walk through"""
    L=8.4;[B.tube([(x,y,0),(x,y,3.)],.045,PE,5,GRIS) for x in np.linspace(-L/2,L/2,5) for y in(-1.2,1.2)];[(bx(B,SOL,-L/2,L/2,y-.02,y+.02,.05,2.9,'ind_toile',"xXyYZ",t,True),[ec(B,R((s*2.1 if 0 else k*2.,y+s*.025,0),(-s,0,0),(0,0,1)),('gala','blason','derby')[k+1],0,1.55,1.2,dz=.01) for k in(-1,0,1) for s in(-1,1)]) for y,t in((-1.2,JAUNE),(1.2,BLEU))];[quad(B,[(-L/2,s*1.3,2.95),(L/2,s*1.3,2.95),(L/2,0,3.4),(-L/2,0,3.4)],(0,s*.3,q),'ind_toile',BL_,bute=q>0) for s in(-1,1) for q in(-1,1)]
KC=dict(cf_car=car,cf_car2=lambda B:car(B,ORANGE,BL_),cf_car3=lambda B:car(B,VERT,JPALE),cf_semi=semi,cf_semi2=lambda B:semi(B,ORANGE,'derby'),cf_tv=lambda B:semi(B,VERT,'derby',True),cf_mobile=mobile,cf_mobile2=lambda B:mobile(B,ROUGE,BL_),cf_rouleaux=pile_rouleaux,cf_but=lambda B:but(B,0,0,0,0),cf_tente=tente,cf_tente2=lambda B:tente(B,ORANGE),cf_guichets=guichets,cf_fresque=fresque,cf_fresque2=fresque2,cf_mur=mur_cour,cf_mur2=lambda B:mur_cour(B,1),cf_mur_tir=mur_tir,cf_rideau=rideau_,cf_rideau2=lambda B:rideau_(B,1),cf_mobile3=lambda B:mobile(B,VERT,JPALE),cf_palis=palis,cf_palis2=lambda B:palis(B,8.,BLEU,2),cf_haie=haie_t,cf_panneaux=panneaux,cf_pub=pubhaut,cf_pub2=lambda B:pubhaut(B,1),cf_ecran=ecran_geant,cf_portique=portique,cf_ballon=gros_ballon,cf_drapeaux=drapeaux,cf_banc=banc_touche,cf_son=mur_son,cf_caisses=caisses,cf_barrieres=barrieres,cf_terre=terre,cf_tunnel=echafaud)
if __name__=='__main__':
    P=Paquet();v='vite' in sys.argv
    for n in KC:
        try: fab(P,n,KC[n],4 if v else 14)
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-500:],flush=True)
    ecrit(P,'cf_kit');P=Paquet();fab(P,'entrepot_cf_pelouse',pelouse,4);ecrit(P,'entrepot_cf_pelouse')
