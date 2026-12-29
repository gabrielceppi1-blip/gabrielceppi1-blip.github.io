"""kit_gf.py : le mobilier de la fete foraine. x en long, z haut, pose sur z=0.  py.sh kit_gf.py [vite] -> pret/gf_kit.json/.bin"""
from lib2 import *
roue=kit_vt.roue
def tir(B,g=0):
    stand(B,4.1,1.8,(ROUGE,BLEU,VERT)[g],BL_,('tir','loterie','tir')[g],(1,3,0)[g]);r=FA(1.68)
    if B.loin: return
    for j,h in enumerate((1.1,1.6,2.1)):
        bx(B,SOL,-3.5,3.5,1.38,1.66,h-.05,h,W_,"xXyYzZ")
        for i in range(12): x=-3.2+i*.58;(peluche(B,SOL,x,1.5,h,(ROSE,CIELP,JPALE,ORANGE,VTENDRE)[(i*3+j)%5],1.05) if (g==1 or j==2) else boule(B,x,1.5,h+.14,.13,(ROUGE,JAUNE,CIELP,ORANGE,BL_)[(i+j*2)%5],7) if g==0 else B.tour((x,1.5,h),[(.07,0),(.07,.24),(0,.25)],PE,8,(ROUGE,BL_,CIELP)[(i+j)%3]))
    [B.barre((x,-1.45,1.14),(x+.12,-.75,1.17),(0,0,1),.05,.07,PE,SOMBRE) for x in(-2.8,-1.4,.2,1.6)]
def loto(B,g=0):
    stand(B,3.5,1.5,(JAUNE,ROUGE,CIELP)[g],BL_ if g!=0 else ROUGE,('loterie','tasses','caisses')[g] if 0 else 'loterie',(3,1,0)[g]);
    if B.loin: return
    B.tube([(0,1.28,1.65),(0,1.34,1.65)],.85,PE,24,JAUNE,True);ec(B,FA(1.27),'cible',0,1.65,1.55);[boule(B,.85*math.cos(a),1.28,1.65+.85*math.sin(a),.05,ROUGE,5) for a in np.arange(0,6.2,.52)]
    for s in(-1,1):
        for h in(.95,1.5,2.05): bx(B,SOL,s*2.2-1.05,s*2.2+1.05,1.1,1.36,h-.05,h,W_,"xXyYzZ");[peluche(B,SOL,s*2.2+u,1.22,h,(ROSE,CIELP,JPALE,ORANGE,VTENDRE,BL_)[(i+int(h*4)+s)%6],1.05) for i,u in enumerate(np.linspace(-.85,.85,5))]
def chariot(B,t,t2,k,g=0):
    """a food trailer: rounded body, open hatch, awning"""
    L=2.7;extr(B,SOL,[(p[0],p[1]) for p in arr(1.05,.42,2.55,.35)],-L,L,PE,t,tc=t2);B.bloc(SOL,-L,L,-1.05,1.05,.3,2.55,"xXyYZ");f=FA(-1.055);B.boite(f,-1.9,1.3,1.12,2.1,0,.015,PE,"Z",SOMBRE);bx(B,SOL,-2.0,1.4,-1.45,-1.05,1.04,1.10,W_,"xXyYzZ");store(B,FA(-1.04),-2.05,1.45,2.62,t2,1.0);B.loin or [B.boite(f,*q,0,.04,PE,"xXyYZ",BL_) for q in((-2.,1.4,2.1,2.2),(-2.,-1.9,1.1,2.1),(1.3,1.4,1.1,2.1))]
    [kit_vt.roue(B,x,y,.36,.2) for x in(-.4,.4) for y in(-.95,.95)];B.tube([(L,0,.5),(L+.7,0,.45)],.05,PE,6,GRIS);ec(B,f,k,-.3,2.86,2.6);bx(B,SOL,-1.65,1.05,-1.02,-.98,2.66,3.06,PE,"xXyYZz",t2);ec(B,FA(1.056,1),k,0,1.75,2.6);ec(B,f,('cornet','ballons')[g%2],2.05,1.55,.95);B.boite(FA(1.055,1),-L+.05,L-.05,.55,.95,0,.012,PE,"Z",t2)
    if B.pres:
        [B.tour((x,-1.25,1.1),[(.09,0),(.13,.16),(.0,.16)],PE,8,c) for x,c in((-1.6,JAUNE),(-1.2,ROSE),(.9,ROUGE))];boule(B,-1.2,-1.25,1.42,.17,ROSE,8) if g else bx(B,SOL,-.6,-.2,-1.35,-1.12,1.1,1.22,PE,"xXyYZ",GRIS);amp(B,[(-2.05,-2.05,1.98),(1.45,-2.05,1.98)],8)
def peche(B):
    n=8;r0=2.3;cone(B,(0,0),2.6,.12,2.55,3.7,16,(CIELP,BL_),val=.4);[(B.tube([(r0*math.cos(a),r0*math.sin(a),0),(r0*math.cos(a),r0*math.sin(a),2.6)],.05,PE,6,BL_),B.bloc(SOL,r0*math.cos(a)-.05,r0*math.cos(a)+.05,r0*math.sin(a)-.05,r0*math.sin(a)+.05,0,2.5,"xXyY")) for a in np.arange(n)*math.pi/4+.3927]
    B.tour((0,0,0),[(1.75,-.2),(1.75,.72),(1.85,.74),(1.85,.8),(1.62,.8),(1.6,.66),(0,.66)],PE,24 if B.pres else 10,ROUGE);B.tour((0,0,.70),[(1.6,0),(0,.004)],PE,20,CIELP);B.tour((0,0,.66),[(.75,0),(.75,1.9),(.8,1.95),(0,1.95)],PE,16 if B.pres else 8,JAUNE);B.bloc(SOL,-1.6,1.6,-1.2,1.2,0,.8,"xXyYZ");B.bloc(SOL,-1.2,1.2,-1.6,1.6,0,.8,"xXyYZ");B.bloc(SOL,-.7,.7,-.7,.7,.8,2.6,"xXyY")
    if not B.loin: [(boule(B,1.2*math.cos(a),1.2*math.sin(a),.78,.11,JAUNE,7),boule(B,1.2*math.cos(a)+.09*math.sin(a),1.2*math.sin(a)-.09*math.cos(a),.90,.06,JAUNE,6)) for a in np.arange(0,6.28,.48)];[enseigne(B,R((2.42*math.cos(a),2.42*math.sin(a),0),(-math.sin(a),math.cos(a),0),(0,0,1)),'peche',0,2.75,1.7,ROUGE) for a in(-1.5708,1.5708)]
def roulotte(B,t=VERT,t2=JPALE,g=0):
    """a showman's caravan: rounded roof, shutters, steps, chimney"""
    L=3.2;extr(B,SOL,[(-1.15,.55),(1.15,.55),(1.22,1.7),(1.22,2.5)]+[(1.35*math.cos(a),2.5+.62*math.sin(a)) for a in np.linspace(.0,3.1416,7)]+[(-1.22,2.5),(-1.22,1.7)],-L,L,PE,t,tc=t);B.bloc(SOL,-L,L,-1.2,1.2,.3,2.9,"xXyYZ");extr(B,SOL,[(1.36*math.cos(a),2.5+.66*math.sin(a)) for a in np.linspace(-.02,3.16,9)],-L-.25,L+.25,PE,BL_)
    for s in(-1,1):
        f=FA(s*1.225,s);B.boite(f,-L+.03,L-.03,1.62,1.74,0,.03,PE,"yYZ",t2);B.boite(f,-L+.03,L-.03,.56,.66,-.05,.03,PE,"yYZ",t2)
        for x in((-1.9,0.,1.9) if s>0 else (-2.1,1.3)): B.boite(f,x-.42,x+.42,1.85,2.5,0,.03,PE,"xXyYZ",BL_);B.boite(f,x-.35,x+.35,1.92,2.43,.03,.035,PE,"Z",CIELP);B.loin or [B.boite(f,x+q*.62-.18,x+q*.62+.18,1.83,2.52,0,.04,PE,"xXyYZ",t2) for q in(-1,1)]
    f=FA(-1.23);B.boite(f,-.75,.15,.62,2.5,0,.035,PE,"xXyYZ",t2);B.boite(f,-.6,0.,1.75,2.35,.035,.04,PE,"Z",CIELP);[bx(B,SOL,-.85,.25,-1.25-.3*(k+1),-1.25-.3*k,0,.62-.2*(k+1)+.02,W_,"xXyYZ",0,True) for k in range(2)];[kit_vt.roue(B,x,y,.42,.16) for x in(-2.,2.) for y in(-1.,1.)];B.tube([(2.2,.5,2.9),(2.2,.5,3.7)],.08,PE,7,GRIS);B.tour((2.2,.5,3.7),[(.16,0),(.16,.04),(0,.16)],PE,7,GRIS);ec(B,FX(L+.01),('etoile','cheval','roue')[g%3],0,1.75,1.2);B.tube([(-L,0,.55),(-L-.8,0,.5)],.06,PE,6,GRIS);bx(B,SOL,-L-.05,L+.05,-1.12,1.12,.42,.56,PE,"xXyYz",SOMBRE)
def camion(B,t=ROUGE,k='cirque',f_='fres0'):
    """a showman's lorry"""
    L=4.7;extr(B,SOL,arr(1.2,.85,3.55,.12,1),-L,2.7,PE,t);B.bloc(SOL,-L,2.7,-1.2,1.2,.5,3.55,"xXyYZ");bx(B,SOL,-L,L-.1,-.5,.5,.5,.85,PE,"xXyYz",SOMBRE)
    for s in(-1,1): f=FA(s*1.205,s);x0,x1=(-L,2.7) if s<0 else (-2.7,L);m=(x0+x1)/2;ec(B,f,f_,m,2.05,5.4);[B.boite(f,x0,x1,*q,0,.02,PE,"yYZ",JAUNE) for q in((.95,1.05),(3.3,3.4))];ec(B,f,k,m,3.1,3.,dz=.03) if 0 else None
    C_P=[(-1.15,.55),(1.15,.55),(1.15,2.55),(1.0,2.75),(-1.0,2.75),(-1.15,2.55)];extr(B,SOL,C_P,2.85,3.9,PE,CREME);extr(B,SOL,[(-1.15,.55),(1.15,.55),(1.15,1.5),(-1.15,1.5)],3.9,L,PE,CREME);B.bloc(SOL,2.85,L,-1.15,1.15,.4,2.6,"xXyYZ")
    quad(B,[(L-.02,-1.08,1.5),(L-.02,1.08,1.5),(3.92,.98,2.6),(3.92,-.98,2.6)],(1,0,.6),PE,SOMBRE);[quad(B,[(L-.02,s*1.1,1.5),(3.9,s*1.13,1.5),(3.9,s*1.05,2.6)],(0,s,0),PE,SOMBRE) for s in(-1,1)];[B.boite(FA(s*1.155,s),*((3.1,3.8) if s<0 else (-3.8,-3.1)),1.6,2.4,0,.01,PE,"Z",SOMBRE) for s in(-1,1)];bx(B,SOL,L-.05,L+.08,-1.15,1.15,.45,.8,PE,"xXyYZz",t);[B.boite(FX(L),s*.85-.16,s*.85+.16,.95,1.15,0,.03,PE,"xXyYZ",JPALE) for s in(-1,1)];B.loin or B.boite(FX(L),-.5,.5,.85,1.35,0,.02,PE,"xXyYZ",GRIS)
    [kit_vt.roue(B,x,y,.5,.3) for x in(-3.6,-2.5,3.7) for y in(-1.0,1.0)]
def toile(B,t=ROUGE):
    """3 m of striped canvas on posts, scalloped"""
    n=6 if B.pres else 4 if B.moyen else 2;bx(B,SOL,-1.5,1.5,-.02,.02,.05,2.75,'ind_toile',"")
    for i in range(n): a,b_=-1.5+3*i/n,-1.5+3*(i+1)/n;c=t if i%2==0 else BL_;w=(.05 if i%2 else -.05);[quad(B,[(a,s*.02,-.3),(b_,s*.02,-.3),(b_,s*.02+w*.4,2.72),((a+b_)/2,s*.02+w*.4,2.9),(a,s*.02+w*.4,2.72)],(0,s,0),'ind_toile',c) for s in(-1,1)]
    B.bloc(SOL,-1.5,1.5,-.06,.06,-.3,2.75,"yYZxX");[(B.tube([(x,.09,-.3),(x,.09,3.0)],.05,PE,6,BL_),boule(B,x,.09,3.06,.09,JAUNE,7),B.pres and B.tube([(x,.09,2.),(x,.95,-.05)],.02,PE,4,GRIS)) for x in(-1.5,1.5)];B.tube([(-1.5,.09,2.72),(1.5,.09,2.72)],.03,PE,5,BL_)
def palis(B,g=0):
    """3 m of painted boards: two colours, rounded heads, a rail of bulbs"""
    a,b_=((BT,BC),(BR_,BC))[g];n=10 if B.pres else 5
    for i in range(n): u=-1.5+3*i/n;h=2.55+.18*math.sin(math.pi*(i+.5)/n);bx(B,SOL,u+.005,u+3/n-.005,-.03,.03,-.35,h,a if (i//2)%2==0 else b_,"xXyYZ" if B.pres else "yYZ")
    B.bloc(SOL,-1.5,1.5,-.05,.05,-.35,2.7,"xXyYZ");[bx(B,SOL,-1.5,1.5,.03,.09,h-.05,h+.05,W_,"yzZ") for h in(.5,2.1)];[bx(B,SOL,x-.08,x+.08,-.08,.1,-.35,2.85,PE,"xXyYZ",JAUNE if g else CREME) for x in(-1.5,1.5)];bx(B,SOL,-1.5,1.5,-.07,-.03,2.2,2.3,PE,"yzZ",JAUNE);amp(B,[(-1.4,-.10,2.25),(1.4,-.10,2.25)],6)
def fresque(B,g=0):
    """a painted panel, 7 m, on its frame"""
    m=(BT,BR_)[g];bx(B,SOL,-3.5,3.5,-.06,.06,-.4,3.3,m,"xXyYZ",0,True);[(bx(B,SOL,x-.09,x+.09,-.12,.14,-.4,3.5,PE,"xXyYZ",JAUNE),boule(B,x,.0,3.62,.13,ROUGE if g==0 else CIELP,8)) for x in(-3.5,0,3.5)];bx(B,SOL,-3.5,3.5,-.16,-.04,3.2,3.36,PE,"yYzZ",CREME)
    for s in(-1,1): f=FA(s*.062,s);ec(B,f,'fres%d'%((g+(s>0))%2),0,1.75,5.9);[B.boite(f,*q,0,.04,PE,"xXyYZ",CREME) for q in((-3.05,-2.95,.5,3.),(2.95,3.05,.5,3.),(-3.05,3.05,.44,.54),(-3.05,3.05,2.95,3.05))]
    amp(B,[(-3.4,-.2,3.28),(3.4,-.2,3.28)],16)
def haie(B): bx(B,SOL,-1.45,1.45,-.38,.38,-.3,.5,BC,"xXyYZ",0,True);[bx(B,SOL,x-.06,x+.06,-.42,.42,-.3,.56,PE,"xXyYZ",ROUGE) for x in(-1.42,1.42)];touffe(B,0,0,.45,1.45,.40,2.0,3);B.bloc(SOL,-1.4,1.4,-.28,.28,.4,2.3,"xXyYZ")
def caisse(B):
    n=8;r_=1.15;P=[(r_*math.cos(i*math.pi/4+.3927),r_*math.sin(i*math.pi/4+.3927)) for i in range(n)]
    for i in range(n):
        p,q=P[i],P[(i+1)%n];r,_=repere(p,q);L=math.dist(p,q);B.boite(r,0,L,-.3,1.05,-.06,0,(BR_,BC)[i%2],"xXYZz");B.boite(r,0,L,2.15,2.75,-.06,0,(BR_,BC)[i%2],"xXyYZz");B.boite(r,-.05,.05,1.05,2.15,-.06,.03,PE,"xXYZz",JAUNE);i%2 or B.boite(r,.08,L-.05,1.05,2.15,-.04,-.02,VE,"Zz")
    B.tour((0,0,2.75),[(1.42,-.04),(1.42,.05),(.7,.75),(.16,1.3),(0,1.35)],PE,16 if B.pres else 8,CIELP);boule(B,0,0,4.2,.16,JAUNE);B.bloc(SOL,-1.05,1.05,-1.05,1.05,0,2.8,"xXyYZ");[enseigne(B,FA(s*1.12,s),'caisses',0,2.45,1.5,JAUNE) for s in(-1,1)];amp(B,[(1.44*math.cos(a),1.44*math.sin(a),2.76) for a in np.linspace(0,6.283,9)],3)
def groupe(B): bx(B,SOL,-2.5,1.6,-1.05,1.05,.55,2.35,PE,"xXyYZz",VERT,True);[[B.boite(FA(s*1.055,s),-1.9+i*.9,-1.2+i*.9,.9,2.05,0,.03,PE,"xXyYZ",GRIS) for i in range(4)] for s in(-1,1)];B.pres and [[B.boite(FA(s*1.055,s),-1.85+i*.9,-1.25+i*.9,1.+.13*j,1.05+.13*j,.03,.06,PE,"yYZ",SOMBRE) for i in range(4) for j in range(8)] for s in(-1,1)];bx(B,SOL,-2.6,2.7,-.6,.6,.4,.55,PE,"xXyYz",SOMBRE);[kit_vt.roue(B,x,y,.42,.22) for x in(-1.,0.) for y in(-.9,.9)];B.tube([(-2.,.5,2.35),(-2.,.5,3.1),(-2.2,.5,3.25)],.08,PE,7,GRIS);bx(B,SOL,1.7,2.5,-.45,.45,.55,1.4,PE,"xXyYZ",ORANGE,True);[B.tube([(2.0,s*.2,.6),(2.6,s*.5,.05),(2.9,s*.9,.04),(2.6,s*1.4,.04)],.045,PE,5,SOMBRE) for s in(-1,1)];ec(B,FX(-2.51,-1),'prive',0,1.6,1.6)
def malles(B):
    for x,y,z,a,w,h,t,t2 in((-1.1,0,0,4,1.4,1.0,ROUGE,JAUNE),(.55,.05,0,-7,1.5,1.15,CIELP,CREME),(-.9,0,1.0,-9,1.2,.8,JAUNE,ROUGE),(.6,0,1.15,10,1.1,.8,CREME,ROUGE)): r=sols(x,y,z,a);bx(B,r,-w/2,w/2,-.45,.45,.02,h,PE,"xXyYzZ",t,True);[bx(B,r,u-.04,u+.04,-.465,.465,.02,h+.012,PE,"xXyYZ",t2) for u in(-w/2+.05,0,w/2-.05)];ec(B,R(tuple(r.p(0,-.47,0)),tuple(r.x),(0,0,1)),'etoile',-w/4,h*.52,.42)
def wagon_(B): wagon(B,0,0,.35,0,ROUGE);[bx(B,SOL,u-.12,u+.12,-.75,.75,0,.35,W_,"xXyYZ",0,True) for u in(-.8,.8)]
def arche(B):
    for s in(-1,1): bx(B,SOL,s*3.6-.35,s*3.6+.35,-.35,.35,-.4,3.6,(BR_,BR_)[0],"xXyY",0,True);bx(B,SOL,s*3.6-.42,s*3.6+.42,-.42,.42,3.6,3.75,PE,"xXyYzZ",JAUNE);boule(B,s*3.6,0,4.05,.3,JAUNE);B.loin or [ec(B,FA(q*.355,q),'af%d'%(2+s+q),s*3.6*-q,1.7,.6) for q in(-1,1)]
    n=14 if B.pres else 7;A=[(3.3*math.cos(math.pi*i/n),3.3+1.5*math.sin(math.pi*i/n)) for i in range(n+1)]
    for (a,b_),(c,d) in zip(A,A[1:]): B.barre((a,0,b_),(c,0,d),(0,1,0),.34,.34,PE,CREME)
    amp(B,[(a,-.2,b_) for a,b_ in A],2);[enseigne(B,FA(s*.1,s),'nom',0,4.0,4.6,JAUNE) for s in(-1,1)]
def barriere_(B):
    for i in range(4): x=-3.3+2.2*i;B.tour((x,0,0),[(.2,0),(.2,.04),(.03,.08),(.03,1.0),(.06,1.03),(0,1.1)],PE,8,JAUNE)
    if not B.loin: [B.tube([(-3.3+2.2*i+2.2*q/6,0,.95-.22*math.sin(math.pi*q/6)) for q in range(7)],.028,PE,6,ROUGE) for i in range(3)]
    [bx(B,SOL,x-.95,x+.95,-.03,.03,.15,.75,PE,"xXyYzZ",(ROUGE,CREME,CIELP)[i]) for i,x in enumerate((-2.2,0,2.2))];B.bloc(SOL,-3.3,3.3,-.05,.05,0,1.,"xXyYZ")
def force(B): bx(B,SOL,-.75,.75,-.8,.7,-.2,.35,BR_,"xXyYZ",0,True);bx(B,SOL,-.3,.3,.3,.45,.35,5.2,PE,"xXyYZ",CREME,True);[B.boite(FA(.3),-.22,.22,.6+.72*i,1.2+.72*i,0,.02,PE,"Z",(VERT,JPALE,JAUNE,ORANGE,ROUGE,ROUGE)[i]) for i in range(6)];B.tour((0,.36,5.2),[(.42,.0),(.42,.1),(.3,.42),(0,.5)],PE,12,JAUNE);B.tour((0,-.4,.35),[(.24,0),(.24,.12),(0,.14)],PE,10,NOIR);B.tube([(.5,-.5,.36),(.62,.2,1.35)],.025,PE,5,W_ and BRUN);B.tube([(.36,-.5,.44),(.66,-.5,.44)],.13,PE,10,ROUGE,True);ec(B,FA(-.81),'point',0,.05,.4)
def canon(B): B.tube([(-1.2,0,.95),(1.35,0,1.75)],.42,PE,16 if B.pres else 8,ROUGE,True);[B.tube([(-1.2+2.55*q,0,.95+.8*q),(-1.2+2.55*q+.16,0,.95+.8*q+.05)],.47,PE,16 if B.pres else 8,JAUNE,True) for q in(.02,.45,.93)];[B.tube([(-.35,s*.5,.7),(-.35,s*.66,.7)],.7,PE,16 if B.pres else 9,CREME,True) for s in(-1,1)];B.pres and [B.tube([(-.35,s*.66,.7),(-.35,s*.69,.7)],q,PE,16,c,True) for s in(-1,1) for q,c in((.56,ROUGE),(.2,JAUNE))];B.bloc(SOL,-1.4,1.4,-.6,.6,0,1.5,"xXyYZ");ec(B,FA(-.43),'etoile',.35,1.4,.5)
def tasses(B):
    """the teacups: a round floor and seven cups"""
    n=32 if B.pres else 12;B.tour((0,0,0),[(4.8,-.4),(4.8,.18),(4.7,.2),(0,.2)],PE,n,CIELP);[quad(B,[(1.2*math.cos(a),1.2*math.sin(a),.212),(4.6*math.cos(a),4.6*math.sin(a),.212),(4.6*math.cos(a+.2618),4.6*math.sin(a+.2618),.212),(1.2*math.cos(a+.2618),1.2*math.sin(a+.2618),.212)],(0,0,1),PE,CREME) for a in np.arange(12)*.5236];B.bloc(SOL,-3.4,3.4,-3.4,3.4,-.3,.2,"xXyYZ");B.bloc(SOL,-4.7,4.7,-1.6,1.6,-.3,.2,"xXyYZ");B.bloc(SOL,-1.6,1.6,-4.7,4.7,-.3,.2,"xXyYZ")
    for i in range(7):
        a=i*1.0472;x,y=(0,0) if i==6 else (3.35*math.cos(a),3.35*math.sin(a));t=(ROUGE,JAUNE,VERT,ORANGE,BLEU,ROSE,CREME)[i];k=1.25 if i==6 else 1.;m=16 if B.pres else 8;B.tour((x,y,.2),[(.95*k,0),(1.12*k,.12),(1.05*k,.14),(.5*k,.1)],PE,m,CREME if i<6 else JAUNE);B.tour((x,y,.3),[(.45*k,0),(.62*k,.12),(.98*k,.55),(1.06*k,1.0),(1.0*k,1.0),(.88*k,.55),(0,.45)],PE,m,t);B.tour((x,y,.75),[(.05,0),(.05,.45),(.3,.47),(0,.52)],PE,10,GRIS);B.bloc(SOL,x-.8*k,x+.8*k,y-.8*k,y+.8*k,.2,1.3,"xXyYZ")
        if B.pres: c=a+1.;B.tube([(x+q*math.cos(c),y+q*math.sin(c),h) for q,h in((.9*k,1.15),(1.3*k,1.1),(1.32*k,.8),(.85*k,.66))],.05,PE,7,t)
    B.tour((0,0,1.),[(.06,0),(.06,2.6)],PE,6,GRIS) if 0 else None;enseigne(B,FA(-4.75),'tasses',0,.75,2.4,JAUNE) if 0 else None
def avions(B):
    """the little planes round their mast"""
    B.tour((0,0,0),[(4.2,-.4),(4.2,.12),(0,.14)],PE,24 if B.pres else 10,CREME);B.tour((0,0,.1),[(1.05,0),(1.05,.5),(.8,.6),(.62,2.8),(.9,3.0),(.9,3.25),(.3,3.6),(.12,4.8),(0,4.85)],PE,16 if B.pres else 8,ROUGE);B.bloc(SOL,-.8,.8,-.8,.8,0,3.4,"xXyY");boule(B,0,0,5.,.25,JAUNE);B.loin or [ec(B,R((.97*math.cos(a),.97*math.sin(a),0),(-math.sin(a),math.cos(a),0),(0,0,1)),'etoile',0,3.2,.5) for a in(0,1.57,3.14,4.71)]
    for i in range(6):
        a=i*1.0472;h=.75+.55*(i%3);t=(ROUGE,JAUNE,BLEU,VERT,ORANGE,CIELP)[i];c,s=math.cos(a),math.sin(a);B.tube([(.7*c,.7*s,2.6),(3.*c,3.*s,h+.3)],.06,PE,6,BL_);r=sols(3.2*c,3.2*s,h,math.degrees(a)+90);n=9 if B.pres else 6;B.tube([r.p(-1.1,0,.28),r.p(-.5,0,.2)],.2,PE,n,t,True);B.tube([r.p(-.5,0,.2),r.p(.75,0,.2)],.36,PE,n,t,True);B.tube([r.p(.75,0,.2),r.p(.95,0,.2)],.26,PE,n,CREME,True);[bx(B,r,-.05,.5,q*.3-(.0 if q>0 else 1.),q*.3+(1. if q>0 else 0.),.02,.09,PE,"xXyYzZ",CREME) for q in(-1,1)];bx(B,r,-1.2,-.85,-.5,.5,.3,.35,PE,"xXyYzZ",CREME);bx(B,r,-1.2,-.85,-.03,.03,.3,.8,PE,"xXyYzZ",CREME);bx(B,r,1.0,1.04,-.45,.45,.15,.25,PE,"xXyYzZ",SOMBRE);B.barre(r.p(-.3,0,.56),r.p(.3,0,.56),(0,0,1),.4,.05,PE,SOMBRE);B.bloc(r,-1.,.95,-.4,.4,-.1,.7,"xXyYZz")
def drapeaux(B):
    for i,x in enumerate((-4.5,-1.5,1.5,4.5)): B.tube([(x,0,-.3),(x,0,7.4)],.05,PE,6,BL_);boule(B,x,0,7.5,.1,JAUNE,7);B.tour((x,0,0),[(.24,0),(.24,.25),(0,.27)],PE,8,ROUGE);B.bloc(SOL,x-.1,x+.1,-.1,.1,0,3.,"xXyY");[quad(B,[(x+.05,s*.01,4.4),(x+.5,s*.01+.08,4.0),(x+.95,s*.01+.12,4.4),(x+.95,s*.01+.12,7.2),(x+.05,s*.01,7.25)],(0,s,0),'ind_toile',(ROUGE,JAUNE,CIELP,ORANGE)[i]) for s in(-1,1)]
def guirlande(B):
    """a lamp mast with garlands of small flags to four sides (14 m)"""
    B.tube([(0,0,-.4),(0,0,5.6)],.09,PE,8,CREME);B.tour((0,0,0),[(.3,-.2),(.3,.35),(.12,.55),(0,.55)],PE,8,ROUGE);[boule(B,.42*math.cos(a),.42*math.sin(a),5.0,.2,BL_,8) for a in(0,2.09,4.19)];boule(B,0,0,5.75,.24,JPALE,8);B.bloc(SOL,-.15,.15,-.15,.15,0,4.,"xXyY");B.tube([(.42,0,4.8),(-.21,.36,4.8),(-.21,-.36,4.8),(.42,0,4.8)],.02,PE,4,GRIS)
def lisse(B):
    """2 m of low white pickets with a red rail: the fence of a ride"""
    [bx(B,SOL,-1.+.25*i+.05,-1.+.25*i+.2,-.02,.02,-.25,.92+.06*(i%2),PE,"xXyYZ",CREME) for i in range(8)] if B.pres else bx(B,SOL,-1.,1.,-.02,.02,-.25,.92,PE,"yYZ",CREME)
    [bx(B,SOL,-1.,1.,.02,.07,h,h+.09,PE,"yYzZ",ROUGE) for h in(.2,.7)];[bx(B,SOL,x-.05,x+.05,-.06,.08,-.3,1.08,PE,"xXyYZ",ROUGE) for x in(-1.,)];B.bloc(SOL,-1.,1.,-.05,.05,-.25,1.)
def double(f): return lambda B:[pose(B,f,x,0) for x in(-1.5,1.5)]
KG=dict(gf_lisse=lisse,gf_haie2=double(haie),gf_toile3=double(lambda B:toile(B,ROUGE)),gf_palis3=double(palis),gf_palis4=double(lambda B:palis(B,1)),gf_tir=tir,gf_tir2=lambda B:tir(B,1),gf_tir3=lambda B:tir(B,2),gf_loto=loto,gf_loto2=lambda B:loto(B,1),gf_loto3=lambda B:loto(B,2),gf_gaufre=lambda B:chariot(B,CREME,ROUGE,'gaufres'),gf_gaufre2=lambda B:chariot(B,CIELP,JAUNE,'gaufres'),gf_gaufre3=lambda B:chariot(B,JAUNE,ROUGE,'gaufres'),gf_barbe=lambda B:chariot(B,ROSE,BLEU,'barbe',1),gf_peche=peche,gf_roulotte=roulotte,gf_roulotte2=lambda B:roulotte(B,ROUGE,JAUNE,1),gf_roulotte3=lambda B:roulotte(B,BLEU,CREME,2),gf_camion=camion,gf_camion2=lambda B:camion(B,BLEU,'autos','fres1'),gf_camion3=lambda B:camion(B,VERT,'cirque','fres1'),gf_toile=toile,gf_toile2=lambda B:toile(B,BLEU),gf_palis=palis,gf_palis2=lambda B:palis(B,1),gf_fresque=fresque,gf_fresque2=lambda B:fresque(B,1),gf_haie=haie,gf_caisse=caisse,gf_groupe=groupe,gf_malles=malles,gf_nacelle=nacelle,gf_wagon=wagon_,gf_arche=arche,gf_barriere=barriere_,gf_force=force,gf_canon=canon,gf_tasses=tasses,gf_avions=avions,gf_drapeaux=drapeaux,gf_lampe=guirlande)
OB=VR.objet
KG.update(gf_billetterie=OB('billetterie'),gf_snack_r=OB('snack_r','stand',1.12),gf_snack_c=OB('snack_c','stand',1.12),gf_popcorn=OB('popcorn'),gf_barbapapa=OB('barbapapa','stand',1.1),gf_glaces_b=OB('glaces_b','stand',1.05),gf_glaces_p=OB('glaces_p'),
 gf_cafe=OB('cafe','stand',1.05),gf_roue_loterie=OB('roue_loterie',[(-.7,.7,-.36,.36,0,.5),(-.62,.62,-.12,.12,.5,2.1)]),gf_ballons=OB('ballons',[(-.12,.12,-.12,.12,0,.6)]),gf_fusee=OB('fusee'),gf_parasol=OB('parasol',[(-.55,.55,-.55,.55,0,.72)]),
 gf_lampe=OB('lampe',[(-.14,.14,-.14,.14,0,4.4)],lampes=((-.5,0,4.3),(.5,0,4.3))),gf_camion_glace=OB('camion_glace',[(-2.9,2.9,-1.15,1.15,0,3.0)]),gf_camion_pizza=OB('camion_pizza',[(-3.,3.05,-.55,1.68,0,2.9)]),
 gf_caravane=OB('caravane',[(-3.25,2.2,-1.02,1.02,0,2.38),(2.2,3.2,-.2,.2,0,.6)]),gf_caravane_n=OB('caravane_n',[(-2.4,1.3,-.95,.95,0,2.4),(1.3,2.4,-.15,.15,0,.6)]),gf_caravane_snack=OB('caravane_snack',[(-.95,.95,-2.5,1.3,0,2.7),(-.15,.15,1.3,2.5,0,.6)]),
 gf_wagons=OB('wagons'),gf_motorhome=OB('motorhome'),gf_wagon=OB('wagonnet',dz=.30,extra=lambda B:[bx(B,SOL,u-.12,u+.12,-.8,.8,0,.31,W_,"xXyYZ",0,True) for u in(-.75,.75)]),gf_places=VR.places)
if __name__=='__main__':
    P=Paquet();v='vite' in sys.argv
    import plan_gf as PP,re as r_;US={q[0] for q in PP.FIXES+PP.cloture()}|set(r_.findall(r"'(gf_[a-z0-9]+)'",open(D+'donnees/lieu_gf.py',encoding='utf8').read()))
    for n in [n for n in KG if n in US]:
        try: fab(P,n,KG[n],3 if v else 12)
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-420:],flush=True)
    ecrit(P,'gf_kit')
