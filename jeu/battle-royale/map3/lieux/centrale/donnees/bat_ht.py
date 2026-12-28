"""bat_ht.py : les constructions de HAUTE-TENSION, d'apres plan_ht.py.  py.sh bat_ht.py [vite] [noms] -> pret/entrepot_ht_<nom>"""
from lib_ht import *
from lib_ht import _libres
import plan_ht as PL
rc=PL.rc;BATT={}
def rf(R0,zt,k):
    """hyperbola of a cooling tower: R0 at the foot, k*R0 at the waist zt"""
    c2=zt*zt/(1/k**2-1);return lambda z:R0*k*math.sqrt(1+(z-zt)**2/c2)
def bande(j0,j1): return lambda j:TBR if j in(j0,j1) else TC
# ---------- 1. les trois tours
def tour_a(B):
    n=24;f=rf(18.,37.,.62);Z=[-.6,4.4,5.6,11.,18.,23.,29.,35.,40.,44.,47.,50.];S_={(k,0) for k in(0,6,12,18)}|{(9,4),(10,4)}
    coque(B,f,n,Z,bande(8,10),TC,.32,S_)
    for z,e in((5.5,.35),(49.9,.4)): pal_c(B,f(z)-.1,f(z)+e,0,360,z+.1,TC,TC,.45,bute=False)
    for k in(0,90,180,270):       # les quatre arches
        g=math.radians(k);r=R(po_(k,f(2)*math.cos(math.pi/n),0),(-math.sin(g),math.cos(g),0),(0,0,1));[B.boite(r,*sorted((s*2.0,s*2.5)),-.6,4.5,-.5,.45,TBR,"xXyYZ") for s in(-1,1)];B.boite(r,-2.5,2.5,4.4,5.0,-.5,.45,TBR,"xXyYzZ");[B.bloc(r,*sorted((s*2.05,s*2.5)),-.6,4.5,-.5,.45) for s in(-1,1)];eh(B,R(r.p(0,0,.46),r.x,r.y),'raies',0,4.7,4.6,.45);k in(180,90) and pan(B,R(r.p(0,0,.3),r.x,r.y),'nom',0,7.2,8.)
    # dedans : allee en rond, bassin a sec, des caillebotis, les piliers de la ruissellement
    pal_c(B,12.6,17.9,0,360,0.,MS,BB,.7);pal_c(B,0,12.7,0,360,-1.15,'ind_vt_carreau',BB,.3);[B.tube([V3(*po_(a,12.6,-1.15+h_)) for a in np.arange(0,361,15)],.09,PE,5 if B.pres else 3,CIELP) for h_ in(1.2,)]
    for i in range(24): a,b_=i*15,i*15+15;m=math.radians(a+7.5);quad(B,[po_(a,12.6,-1.2),po_(b_,12.6,-1.2),po_(b_,12.6,0),po_(a,12.6,0)],(-math.cos(m),-math.sin(m),0),TU2,bute=True)
    for a in(45,225): g=math.radians(a);marches(B,(8.9*math.cos(g),8.9*math.sin(g),-1.15),(math.cos(g),math.sin(g)),3.8,1.15,2.4,BB,BB,plein=False)
    for x,y in((-5,-3),(4,5.5),(5,-5),(-3.4,6),(0,0)): b3(B,x-.45,x+.45,y-.45,y+.45,-1.2,5.4,BB,"xXyY");b3(B,x-.62,x+.62,y-.62,y+.62,-1.2,-.7,TBR,"xXyYZ")
    b3(B,-5.4,5.4,-3.3,-2.7,4.4,5.0,BB,"xXyYzZ") if 0 else None
    for p,q in(((-5,-3),(5,-5)),((5,-5),(4,5.5)),((4,5.5),(-3.4,6)),((-3.4,6),(-5,-3))): tub(B,[(*p,5.1),(*q,5.1)],.28,0,TUR,10);tub(B,[(*p,3.9),(*q,3.9)],.12,BL_,PE,6)
    b3(B,-2.6,2.6,-1.6,1.6,-1.15,-.1,MB);b3(B,-1.2,1.2,-9.,-6.6,-1.15,.55,TUR,"xXyYzZ");tub(B,[(0,-7.8,.5),(0,-7.8,2.2),(0,-2,2.2),(0,0,2.2)],.32,0,TUR,10)
    pal_c(B,f(4.5)-3.5,f(4.5)-.34,0,360,4.5,LM,PE,.14);A=[(14,196),(232,374)]                 # l'anneau a 4,5 m et ses deux montees
    Ri=f(4.5)-3.45;garde_c(B,Ri,68,200,4.5);garde_c(B,Ri,248,380,4.5);[(pal_c(B,Ri-1.55,Ri+.1,a,a+10,4.5,LM,PE,.14),garde(B,[po_(a+.5,Ri-1.5,4.5) if 0 else po_(a+1,Ri-1.5,4.5),po_(a+10,Ri-1.5,4.5),po_(a+10,Ri,4.5)],1.05,JAUNE,plinthe=False)) for a in(58,238)]
    for a0,a1 in((20,58),(200,238)): esc_c(B,Ri-.05,1.5,a0,a1,0.,4.5,JAUNE,True,True)
    # l'ouverture de l'anneau vers chaque montee : la barriere est refaite avec un trou
    for z0,z1,a0,a1 in((4.5,11.,-2,56),(11.,18.,68,130)): esc_c(B,lambda z:f(z+2.)-.42,1.75,a0,a1,z0,z1,ORANGE,True,False,mu=f)
    pal_c(B,f(11)-3.,f(11)-.34,55.5,69,11.,LM,PE,.14);garde_c(B,f(11)-2.95,55.5,69,11.,ORANGE);pal_c(B,f(18)-3.1,f(18)-.34,129.5,174,18.,LM,PE,.14);garde_c(B,f(18)-3.05,132,174,18.,ORANGE)
    if B.pres: q=random.Random(5);[B.tube([V3(*po_(a,f(z)-.15,z)),V3(*po_(a+q.uniform(-1,1),f(z)+.2,z+s*q.uniform(.4,1.2)))],.02,PE,4,BRUN) for a in np.arange(129,157,1.6) for z,s in((18.1,1),(22.9,-1))]
    pal_c(B,f(18)-.4,f(18)+1.7,128,157,18.,LM,PE,.14);garde_c(B,f(18)+1.62,128,157,18.,ORANGE);[garde(B,[po_(a,f(18)+.05,18.),po_(a,f(18)+1.62,18.)],1.05,ORANGE,plinthe=False) for a in(128.3,156.7)];[tub(B,[po_(a,f(18)+1.5,17.9),po_(a,f(15.5)+.05,15.5)],.08,ORANGE) for a in(131,142.5,154)]
    [b3(B,x-.9,x+.9,y-.6,y+.6,0,1.1,m) for x,y,m in((14.6,-6.,ORG),(-14.4,7.2,TUR),(6.,-14.4,WC),(-7.4,-13.8,JAU))];b3(B,-15.6,-13.6,-6.4,-5.2,0,2.1,PE,"xXyYZ",BL_)
def tour_b(B):
    n=24;f=rf(15.2,32.,.62);Z=[3.4,6.,11.,17.,23.,29.,34.,38.,41.,44.];coque(B,f,n,Z,bande(7,5),TC,.3);pal_c(B,f(3.4)-.5,f(3.4)+.35,0,360,3.55,TC,TC,.55,bute=False);pal_c(B,f(44)-.4,f(44)+.35,0,360,44.05,TBR,TBR,.4,bute=False)
    for k in range(n):
        a=360*k/n+7.5
        for s in(-1,1): tub(B,[po_(a,15.7,-.5),po_(a+s*5.2,f(3.2)-.1,3.3)],.2,0,TC,6);B.pres and B.bute_barre(V3(*po_(a,15.7,-.3)),V3(*po_(a+s*5.2,f(3.2)-.1,3.3)),.2)
    E_=(0,90,180,270);D_=lambda a:any(abs((a-e+180)%360-180)<7.6 for e in E_)
    for i in range(48):          # le bassin : margelle basse, coupee ou passe le chemin
        a,b_=i*7.5,i*7.5+7.5;m=math.radians(a+3.75)
        if D_(a+3.75): continue
        P=lambda r,z:(po_(a,r,z),po_(b_,r,z));c=lambda q,p,nn,mt=BB:quad(B,[q[0],q[1],p[1],p[0]],nn,mt,bute=True);c(P(14.2,-.4),P(14.2,.95),(math.cos(m),math.sin(m),0));c(P(14.2,.95),P(13.8,.95),(0,0,1),TBR);c(P(13.8,-.4),P(13.8,.95),(-math.cos(m),-math.sin(m),0),TU2)
    pal_c(B,0,13.9,0,360,.02,'ind_vt_carreau',BB,.4)
    for sx in(-1,1):             # l'eau, quatre quartiers entre les deux chemins
        for sy in(-1,1):
            P=[(sx*1.15,sy*1.15,.52)]+[(max(1.15,13.75*math.cos(t))*sx,max(1.15,13.75*math.sin(t))*sy,.52) for t in np.linspace(.084,1.487,9)];quad(B,P[:2]+P[2:3]+P[2:3],(0,0,1),PE,CIELP) if 0 else [quad(B,[P[0],P[i],P[i+1],P[i+1]],(0,0,1),PE,CIELP) for i in range(1,len(P)-1)];B.pres and [quad(B,[(*P[0][:2],.56),(*P[i][:2],.56),(*P[i+1][:2],.56),(*P[i+1][:2],.56)],(0,0,1),VE) for i in range(1,len(P)-1)]
            for a,b_ in(((1.15,1.15),(13.8,1.15)),((1.15,1.15),(1.15,13.8))): x0,x1=sorted((a[0]*sx,b_[0]*sx));y0,y1=sorted((a[1]*sy,b_[1]*sy));b3(B,x0-(.12 if x0==x1 else 0),x1+(.12 if x0==x1 else 0),y0-(.12 if y0==y1 else 0),y1+(.12 if y0==y1 else 0),0,.8,BB,"xXyYZ")
            b3(B,sx*5.5-.35,sx*5.5+.35,sy*5.5-.35,sy*5.5+.35,-.2,7.6,BB,"xXyY");b3(B,sx*9.-1.1,sx*9.+1.1,sy*6.5-.5,sy*6.5+.5,0,1.7,TUR) if sx*sy>0 else b3(B,sx*6.5-.5,sx*6.5+.5,sy*9.-1.1,sy*9.+1.1,0,1.7,ORG)
    for s in(-1,1): tub(B,[(-13.5,s*5.5,7.8),(13.5,s*5.5,7.8)],.35,0,TUR,10);tub(B,[(s*5.5,-13.5,8.3),(s*5.5,13.5,8.3)],.3,0,TUR,10)
    for i in range(9): B.pres and tub(B,[(-12+3*i,-math.sqrt(max(0,190-(-12+3*i)**2)),8.8),(-12+3*i,math.sqrt(max(0,190-(-12+3*i)**2)),8.8)],.09,BL_,PE,5)
    b3(B,-1.6,1.6,-1.6,1.6,-.1,.14,JAU,"xXyYZ");pan(B,R((-15.0,-4.6,4.6),(0,-1,0),(0,0,1),),'eau',0,.9,4.) if 0 else None
def tour_c(B):
    n=20;f=rf(12.5,28.,.66);top=lambda a:15.+7.*math.cos(math.radians(a-70))+.5*math.sin(math.radians(a*5));Z=[-.6,3.,5.,9.5,13.,17.,22.5];coque(B,f,n,Z,lambda j:TBR if j==1 else TC,TC,.34,{(0,0),(10,0),(5,0)},top)
    for k in(0,90,180): g=math.radians(k);r=R(po_(k,f(1.5)*math.cos(math.pi/n),0),(-math.sin(g),math.cos(g),0),(0,0,1));[B.boite(r,*sorted((s*1.7,s*2.1)),-.6,3.1,-.45,.3,ORG,"xXyYZ") for s in(-1,1)];B.boite(r,-2.1,2.1,3.,3.35,-.45,.3,ORG,"xXyYzZ")
    pal_c(B,0,12.2,0,360,0.,MS,BB,.5);pal_c(B,4.2,f(5)-.36,60,325,5.,BB,BB,.26);garde_c(B,4.25,60,325,5.);[garde(B,[po_(a,4.25,5.),po_(a,f(5)-.4 if a==60 else 9.6,5.)],1.05,JAUNE,plinthe=False) for a in(60,)]
    pal_c(B,6.4,f(9.5)-.36,150,325,9.5,BB,BB,.26);garde_c(B,6.45,150,325,9.5)
    esc_c(B,11.4,1.5,8,58,0.,5.,JAUNE,True,True) if 0 else esc_c(B,lambda z:f(z)-.45,1.5,325,383,0.,5.,JAUNE,True,False) if 0 else None
    esc_c(B,lambda z:f(z+2.)-.42,1.75,318,382,0.,5.,JAUNE,True,False,mu=f) if 0 else esc_c(B,lambda z:f(z+2.)-.42,1.75,386,326,0.,5.,JAUNE,True,False,mu=f);esc_c(B,lambda z:f(z+2.)-.42,1.75,88,149,5.,9.5,ORANGE,True,False,mu=f)
    for a in np.arange(66,325,37): p=po_(a,8.6,0);b3(B,p[0]-.3,p[0]+.3,p[1]-.3,p[1]+.3,0,9.3 if a>150 else 4.8,BB,"xXyY")
    # l'echafaudage dehors, du cote bas
    for a in np.arange(200,300,14): [tub(B,[po_(a,r_,-.4),po_(a,r_,12.6)],.045,OCRE,PE,5) for r_ in(13.3,14.6)];[tub(B,[po_(a,13.3,z),po_(a,14.6,z)],.04,OCRE,PE,4) for z in(2.4,5.,7.4,9.6)]
    for z in(2.4,5.,7.4,9.6): pal_c(B,13.3,14.6,200,298,z,W_,W_,.06,0,z>2.);garde_c(B,14.62,200,298,z,OCRE)
    B.pres and [voile_b(B,po_(a,14.75,0)[:2],po_(a+14,14.75,0)[:2],z,z+2.2,int(a),'ind_toile',False,.35,0,t) for a,z,t in((200,2.5,VTENDRE),(228,5.1,VTENDRE),(270,2.5,ORANGE),(256,7.5,VTENDRE))]
    q=random.Random(3);[b3(B,x-s,x+s,y-s*.7,y+s*.7,0,s*1.3,TC) for x,y,s in((-2,-3,.8),(1.6,-1.4,.6),(-.6,1.,.5),(3.6,-5.5,.7),(-5.6,-6.2,.6))];fers(B,-2,-3,1.,.8,.3,3);fers(B,1.6,-1.4,.7,.7,.2,3)
    b3(B,-9.4,-7.2,-1.5,.4,0,1.2,ORG);b3(B,4.,6.4,3.4,4.6,0,1.05,WC)
# ---------- 2. le coeur
def groupe_t(B,x,y,t,k):
    """a turbine and its generator, 11 m long, on a plinth"""
    b3(B,x-5.6,x+5.6,y-1.9,y+1.9,-.1,.95,MB);b3(B,x-5.7,x+5.7,y-2.,y+2.,.8,.97,JAU,"xXyYz",c=False);n=18 if B.pres else 9;T=lambda a,b_,r,m,tt=0,h=2.35:B.tube([V3(x+a,y,h),V3(x+b_,y,h)],r,m,n,tt,True)
    T(-5.2,-2.7,1.05,PE,CREME);T(-5.32,-5.2,.82,PE,t);T(-5.42,-5.3,.4,PE,JAUNE);T(-2.7,-2.45,1.3,PE,SOMBRE);T(-2.4,1.1,1.75,PE,t);[T(a,a+.16,1.88,PE,BL_) for a in(-2.35,-.75,.9)];T(1.1,1.7,.55,PE,GRIS);b3(B,x+1.7,x+5.1,y-1.45,y+1.45,.95,3.7,PE,"xXyYzZ",CREME,ch=.12);b3(B,x+2.,x+4.8,y-1.5,y+1.5,1.5,1.75,PE,"xXyY",t,c=False)
    for s in(-1,1): B.loin or [b3(B,x+a,x+a+.5,y+s*1.6-.25,y+s*1.6+.25,.95,2.2,PE,"xXyYZ",t,c=False) for a in(-2.,.3)];tub(B,[(x-4.,y+s*.7,3.1),(x-4.,y+s*.7,4.6),(x-.7,y+s*.7,4.6),(x-.7,y+s*.7,3.8)],.3,BL_,PE,10)
    B.bloc(SOL,x-5.2,x+1.4,y-1.5,y+1.5,.9,4.1);r=R((x+3.4,y-1.51,2.9),(1,0,0),(0,0,1));eh(B,r,'n%d'%k,-.8,0,.8);eh(B,r,'danger',.6,0,.7)
def turbines(B):
    X,Y=28.,11.5;h=15.5;F=[(-X+2.7+5.05*i,-X+5.3+5.05*i) for i in range(11)]
    dS=[(-15.,-13.,0,2.7),(13.,15.,0,2.7),(0.,2.,0,2.5)];dN=[(-5.,-3.,0,2.7),(21.,23.,0,2.7),(-16.,-14.,0,2.5),(12.,14.,0,2.5)];dE=[(-8.2,-5.8,0,2.8),(6.2,7.8,5.,7.4)];dW=[(-2.6,2.6,0,5.2)]
    lib=lambda D_,a,b_,z:all(b_+.3<d[0] or a-.3>d[1] or d[3]<z-.2 or d[2]>z+3 for d in D_);PA=(12.1,14.6,5.,7.4)
    haut=lambda D_,E,z0,z1:[(a,b_,z0,z1) for a,b_ in E if lib(D_,a,b_,z0)];an=[(-19.3,-10.7),(8.7,17.3)]
    S0=dS+haut(dS,[f for f in F if not(-3.6<(f[0]+f[1])/2<5.6)],1.2,3.9);N0=dN+haut(dN,[f for f in F if all(f[1]<a or f[0]>b_ for a,b_ in an)],1.2,3.9)
    murs4(B,-X,X,-Y,Y,0,4.75,dict(s=S0,n=N0,e=[d for d in dE if d[2]<1]+[(-3.,-.4,1.2,3.9),(3.,5.6,1.2,3.9)],w=[(-2.6,2.6,0,4.75)]),CW,CW,.3,tf=BLEU,g=1,croise=3,soc=.6)
    S1=[PA]+[(a,b_,5.6,9.2) for a,b_ in F if b_<PA[0]-.3 or a>PA[1]+.3];murs4(B,-X,X,-Y,Y,4.75,10.,dict(s=S1,n=[(a,b_,5.6,9.2) for a,b_ in F],e=[(6.2,7.8,5.,7.4),(-8.6,-5.4,5.6,9.2),(-3.4,-.2,5.6,9.2),(1.8,5.,5.6,9.2)],w=[(-2.6,2.6,4.75,5.2),(-9.,-5.4,5.6,9.2),(5.4,9.,5.6,9.2)]),PT['bleu'],CW,.3,tf=BL_,g=2,croise=3,hab=False,soc=None)
    murs4(B,-X,X,-Y,Y,10.,h-.3,dict(s=[(a,b_,11.2,14.) for a,b_ in F],n=[(a,b_,11.2,14.) for a,b_ in F],e=[(-6.,-1.,11.,14.2),(1.,6.,11.,14.2)],w=[(-6.,-1.,11.,14.2),(1.,6.,11.,14.2)]),CW,CW,.3,tf=BLEU,g=3,croise=3,hab=False,soc=None)
    for x,s in[(a-.35,s) for a,_ in F for s in(-1,1)]+[(X-.6,1),(X-.6,-1)]: x>-X+1 and all(not(s>0 and a-.1<x<b_+.1) for a,b_ in an) and not(s<0 and -3.4<x<5.4) and not(s<0 and abs(x-13.4)<1.4) and b3(B,x-.16,x+.16,*sorted((s*Y,s*(Y+.22))),-.3,h,PE,"xXyY",BLEU,c=False)
    r=R((-X,0,0),(0,-1,0),(0,0,1));B.boite(r,-3.1,3.1,5.2,5.6,0,.3,JAU,"xXyYZ");[B.boite(r,*sorted((s*2.6,s*3.1)),0,5.2,0,.3,JAU,"xXyYZ") for s in(-1,1)];pan(B,r,'nom',0,9.75,8.,.12,BLEU);pan(B,R((0,-Y,0),(1,0,0),(0,0,1)),'kw',-20.,10.1,4.)
    trou_sol(B,-X,X,-Y,Y,0.,(),MS,BB,.5);T=[(-20.,-12.,-2.2,2.2),(-4.,4.,-2.2,2.2),(12.,20.,-2.2,2.2),(16.7,26.4,9.75,11.3)];trou_sol(B,-X-.4,X+.4,-Y-.4,Y+.4,h,T,'ind_vt_toit',CW,.3)
    for a,b_,c,d in T[:3]:        # lanterneaux
        [b3(B,*q,h,h+.9,PE,"xXyYZ",BL_) for q in((a-.15,b_+.15,c-.15,c),(a-.15,b_+.15,d,d+.15),(a-.15,a,c,d),(b_,b_+.15,c,d))];quad(B,[(a,c,h+.8),(b_,c,h+.8),(b_,d,h+.8),(a,d,h+.8)],(0,0,1),VE);B.bloc(SOL,a,b_,c,d,h+.7,h+.85);B.loin or [b3(B,x-.04,x+.04,c,d,h+.72,h+.84,PE,"xXyYzZ",BL_,c=False) for x in np.linspace(a,b_,6)[1:-1]]
    rebord(B,[(-X-.4,-Y-.4),(X+.4,-Y-.4),(X+.4,5.4),],h,.85,BLC,.18,BLEU,(1,2));rebord(B,[(X+.4,8.6),(X+.4,Y+.4),(-X-.4,Y+.4),(-X-.4,-Y-.4)],h,.85,BLC,.18,BLEU,(3,));b3(B,X+.2,X+.4,-Y-.4,5.4,h,h+.85,BLC,"xXyYZ")
    garde(B,[(16.7,9.7,h),(26.4,9.7,h)],1.05,JAUNE,plinthe=False);garde(B,[(16.7,11.3,h),(16.7,9.7,h)],1.05,JAUNE,plinthe=False)
    for x,y in((-24,5.5),(-8.5,-6.),(8,6.2),(23,-5.5)): b3(B,x-1.3,x+1.3,y-1.,y+1.,h,h+1.7,BLC);B.pres and B.tour((x,y,h+1.7),[(.7,0),(.7,.35),(.1,.4)],PE,12,GRIS)
    for a,b_,s,g in((-19,-11,1,4),(9,17,1,5),(-3,5,-1,6)):       # trois annexes
        y0,y1=sorted((s*Y,s*18. if s>0 else -17.));m=(CJ,CM,CC)[g-4];o={('n' if s>0 else 's'):[((a+b_)/2-1.,(a+b_)/2+1.,0,2.5)],'w':[((y0+y1)/2-1.,(y0+y1)/2+1.,1.,2.4)],'e':[((y0+y1)/2-1.,(y0+y1)/2+1.,1.,2.4,'o')]};murs4(B,a,b_,y0,y1,0,3.4,o,m,CW,.22,tf=BL_,g=g,sauf='s' if s>0 else 'n');trou_sol(B,a,b_,y0,y1,0,(),'ind_vt_carreau',BB,.5);trou_sol(B,a-.3,b_+.3,*((y0,y1+.3) if s>0 else (y0-.3,y1)),3.6,(),'ind_vt_toit',CW,.24);neon(B,(a+b_)/2,(y0+y1)/2,3.3)
        if B.pres:
            if g==4: [bx(B,sols(a+1.+i*1.15,y1-1.3 if 0 else y0+3.2,0,0),-.5,.5,-.35,.35,0,2.05,PE,"xXyYZ",(CIELP,BL_)[i%2],True) for i in range(2)];bureau(B,b_-1.5,y1-1.5,0,0,BLEU)
            if g==5: cuisine(B,a+2.,y1-.5,0,0,VTENDRE);tab(B,b_-2.,y0+2.4,0,90,ROUGE,1.4)
            if g==6: tub(B,[(a+1.6,y0+1.6,0),(a+1.6,y0+1.6,2.2)],.7,TURQ,PE,14,True);tub(B,[(b_-1.6,y0+1.6,0),(b_-1.6,y0+1.6,1.9)],.7,ORANGE,PE,14,True)
    for x,t,k in((-16.,MARINE_,1),(-.5,TURQ,2),(15.,VTENDRE,3)): groupe_t(B,x,0.,t,k)
    # mezzanine en U a 5 m, coursive et pont roulant a 10 m
    for q in((-17.,X-.3,7.4,Y-.3),(-17.,X-.3,-Y+.3,-7.4),(X-4.2,X-.3,-7.4,7.4)): B.tablier(q[0],q[2],q[1],q[3],5.,LM,.16)
    garde(B,[(-17.,10.1 if 0 else 8.6,5.),(-17.,7.45,5.),(X-4.15,7.45,5.),(X-4.15,-7.45,5.),(-17.,-7.45,5.),(-17.,-8.6,5.)],1.05,JAUNE);[B.escalier((-25.4,s*9.4,0),(1,0),8.4,5.,1.5,JAUNE,SOMBRE) for s in(-1,1)];[garde(B,[(-17.,s*10.2,5.),(-17.,s*11.1,5.)],1.05,JAUNE,plinthe=False) for s in(-1,1)]
    for x in np.arange(-16.6,X,7.2): [b3(B,x-.14,x+.14,s*7.6-.14,s*7.6+.14,0,4.86,PE,"xXyY",BLEU) for s in(-1,1)]
    B.tablier(-4.,9.7,X-.3,Y-.3,10.,LM,.14);garde(B,[(-4.,11.1,10.),(-4.,9.75,10.)],1.05,JAUNE,plinthe=False) if 0 else None;B.escalier((-12.6,10.5,5.),(1,0),8.6,5.,1.3,JAUNE,SOMBRE);garde(B,[(-4.,9.75,10.),(2.7,9.75,10.)],1.05,JAUNE,plinthe=False);garde(B,[(5.3,9.75,10.),(X-.4,9.75,10.)],1.05,JAUNE,plinthe=False);B.escalier((17.4,10.5,10.),(1,0),8.9,5.5,1.3,JAUNE,SOMBRE);[b3(B,x-.1,x+.1,9.75,Y-.3,9.4,9.86,PE,"xXyYz",BLEU) for x in np.arange(-3.6,X,6.2)]
    for s in(-1,1): b3(B,-X+.4,X-.4,s*9.35-.2,s*9.35+.2,9.1,9.6,JAU,"xXyYzZ")
    b3(B,2.8,3.1,-9.6,9.7,9.6,10.,JAU,"xXyYzZ");b3(B,4.9,5.2,-9.6,9.7,9.6,10.,JAU,"xXyYzZ");B.tablier(3.1,-9.6,4.9,9.75,10.,LM,.1);[garde(B,[(x,-9.5,10.),(x,9.7,10.)],1.05,JAUNE,plinthe=False) for x in(2.9,5.1)];garde(B,[(2.9,-9.5,10.),(5.1,-9.5,10.)],1.05,JAUNE,plinthe=False);b3(B,3.3,4.7,-4.6,-3.2,9.,9.6,PE,"xXyYz",ROUGE);tub(B,[(4,-3.9,9.),(4,-3.9,6.2)],.03,SOMBRE);b3(B,3.75,4.25,-4.1,-3.7,5.7,6.2,PE,"xXyYzZ",JAUNE);eh(B,R((2.79,0,9.8),(0,-1,0),(0,0,1)),'raies',0,0,6.,.3)
    for x in np.arange(-21,X,7.): b3(B,x-.12,x+.12,-Y+.3,Y-.3,14.6,15.2,PE,"xXyYz",BLEU) if not B.loin else None
    if B.pres:
        for x,y,a in((-21,-10.4,0),(-6,-10.6,0),(6.4,-10.6,0),(18,-10.6,0)): x<0 or bx(B,sols(x,y,0,180),-1.6,1.6,-.35,.35,0,2.05,PE,"xXyYZ",CIELP,True);eh(B,R((x,y+.36,1.4),(-1,0,0),(0,0,1)),'pup',0,0,1.8)
        for x,y in((9.,9.8),(-9.,-9.8),(22.,-3.)): bureau(B,x,y,5.,0 if y>0 else 180,ORANGE)
        for x in(-22,-9,6.5,21): [neon(B,x,y,4.8,2.,'x') for y in(-9.5,9.5)];lampe_(B,x,0,12.,(2.3,2.05,1.6),15.)
        cartons(B,-26.6,-9.8,0,90,0);pots(B,-26.8,5.4,0,0,1.,90);pots(B,-26.8,-5.4,0,1,1.,90)
    BATT['turbines']=[*double(1.,-17.+.11,0,0,1.6,2.3,'s')] if 0 else []
def chaudiere(B):
    Z=[0,5.,10.,15.5,21.];sx,sy=-11.2,-11.2;LL=3.5;POL={1:[(-14,12,-13,3),(-14,6,3,13)],2:[(-14,12,-13,3),(-14,6,3,13)],3:[(-14,12,-13,3),(-14,-2,3,13)],4:[(-14,2,-13,3)]};c0=(-7.,3.,-6.4,8.)
    h_=(sx-.05,sx+LL+1.3,sy-.74,sy+2.2);trou_sol(B,-14.,12.,-13.,3.,0,(),MS,BB,.5);trou_sol(B,-14.,6.,3.,13.,0,(),MS,BB,.5)
    for k,Q in POL.items():
        for i,(a,b_,c,d) in enumerate(Q):
            T=[t for t in(h_,(c0[0],c0[1],max(c,c0[2]),min(d,c0[3]))) if t[0]>=a-.1 and t[1]<=b_+3 and t[3]>c and t[2]<d and t[3]>t[2]];T=[(t[0],min(t[1],b_),t[2],t[3]) for t in T]
            trou_sol(B,a,b_,c,d,Z[k],T if k<4 or i else [h_],LM,PE,.16)
            for y in(c,d): b3(B,a,b_,y-.12,y+.12,Z[k]-.5,Z[k]-.1,ORG,"xXyYzZ",c=False)
            for x in(a,b_): b3(B,x-.12,x+.12,c,d,Z[k]-.5,Z[k]-.1,ORG,"xXyYzZ",c=False)
    cage(B,sx,sy,Z,LL)
    H_={1:15.5,2:15.5,3:21,4:24.}
    for x,y,z in((-13.8,-12.8,24.),(-13.8,-3.2,24.),(-13.8,2.8,24.),(-13.8,12.8,15.5),(-4.,-12.8,24.),(1.8,-12.8,24.),(11.8,-12.8,15.5),(11.8,-4.,15.5),(11.8,2.8,15.5),(5.8,12.8,10.),(-4.,12.8,15.5),(1.8,2.8+0*1,24.) if 0 else (5.8,3.1,15.5)): b3(B,x-.2,x+.2,y-.2,y+.2,-.3,z,ORG,"xXyY")
    for z0,z1 in zip(Z[:-1],Z[1:]):
        z1=z1-.3;z0=z0 if z0 else 2.9
        if z1<=16: tub(B,[(11.8,-12.6,z0+0),(11.8,-4.2,z1)],.07,ORANGE);tub(B,[(-3.8,-12.8,z1),(1.6,-12.8,z0)],.07,ORANGE) if z0>3 else None
        tub(B,[(-13.9,-3.,z0),(-13.9,2.6,z1)],.07,ORANGE)
    G_=lambda z,*P:garde(B,[(*p,z) for p in P],1.08,JAUNE,plinthe=False)
    for z in(5.,10.): G_(z,(-13.9,-12.9),(11.9,-12.9),(11.9,-9.6 if z>6 else 2.9));z>6 and G_(z,(11.9,-6.),(11.9,2.9));G_(z,(11.9,2.9),(5.9,3.),(5.9,12.9),(-13.9,12.9),(-13.9,11.9) if z<6 else (-13.9,-12.9));z<6 and G_(z,(-13.9,10.1),(-13.9,-12.9))
    G_(15.5,(-13.9,-12.9),(11.9,-12.9),(11.9,2.9),(-2.1,3.),(-2.1,12.9),(-13.9,12.9),(-13.9,12.4));G_(15.5,(-13.9,9.6),(-13.9,-12.9));G_(21.,(-13.9,-12.9),(1.9,-12.9),(1.9,2.9),(-13.9,2.9),(-13.9,-12.9))
    # la chaudiere elle-meme : caisse habillee, ceintures, gros conduits, ballon
    b3(B,*c0,-.1,20.,BLC,"xXyYzZ");[b3(B,c0[0]-.12,c0[1]+.12,c0[2]-.12,c0[3]+.12,z,z+.35,PE,"xXyYzZ",ORANGE,c=False) for z in(1.1,3.4,6.6,8.8,12.,14.2,17.4,19.6)]
    r=R((c0[0],1.,0),(0,-1,0),(0,0,1));[pan(B,R((x_,c0[2],0),(1,0,0),(0,0,1)),k,0,z,w) for x_,k,z,w in((-2.,'danger',2.4,.9),(0.6,'mort',2.3,1.8),(-2.,'n2',7.7,.9))]
    B.loin or [b3(B,x-.55,x+.55,c0[2]-.22,c0[2],z,z+1.1,PE,"xXyYzZ",SOMBRE,c=False) for x in(-5.2,2.) for z in(1.2+.3,6.9,12.6)]
    for x,y,t in((4.6,-4.,TUR),(4.6,1.2,TUR),(-9.6,2.4,BLC)): tub(B,[(x,y,0),(x,y,17. if x<0 else 13.4),(max(-6.,min(2.,x)),y,17. if x<0 else 13.4)],.62,0,t,14,True)
    B.tube([V3(-9.,-6.,22.6),V3(-1.6,-6.,22.6)] if 0 else [V3(-6.4,-1.,22.4),V3(1.,-1.,22.4)],1.15,TUR,18 if B.pres else 9,0,True);B.bloc(SOL,-6.4,1.,-2.1,.1,21.,23.5);[b3(B,x-.2,x+.2,-1.9,-.1,21.,21.7,ORG,"xXyYZ",c=False) for x in(-5.2,0.)]
    # toit leger tout en haut, cheminee rouge et blanche
    b3(B,-14.3,2.3,-13.3,3.3,24.,24.3,VRT,"xXyYzZ");n=16 if B.pres else 9;P=[(-10.2,10.6)]
    for x,y in P:
        for i in range(8): a,b_=i*5.4,(i+1)*5.4;B.tour((x,y,0),[(1.75-.09*i,a),(1.66-.09*i,b_)],TBR if i in(3,5,7) else TC,n,0)
        B.tour((x,y,43.2),[(1.25,-.4),(1.25,0),(.7,0)],PE,n,SOMBRE);B.bloc(SOL,x-1.5,x+1.5,y-1.5,y+1.5,-.2,43.)
        tub(B,[(-7.,7.,13.),(-10.,10.2,13.)],.9,0,BLC,12)
    b3(B,-14.,-7.05,5.,9.,0,3.2,BLC,"xXyYzZ",c=True) if 0 else None
    B.tablier(-18.2,-10.9,-13.9,-7.3,5.,LM,.16) if 0 else (B.tablier(-18.3,-10.9+0,-13.9,-7.2,5.,LM,.16) if 0 else None)
    # passerelles vers la salle des turbines (niveau 5 et toit)
    for z,y0,y1 in((5.,10.1,11.9),(15.5,9.6,12.4)): B.tablier(-18.2,y0,-13.9,y1,z,LM,.16);[garde(B,[(-17.9,y,z),(-13.9,y,z)],1.05,JAUNE,plinthe=False) for y in(y0+.04,y1-.04)];[b3(B,-18.,-13.9,y-.08,y+.08,z-.45,z-.16,ORG,"xXyYz") for y in(y0+.1,y1-.1)]
    if B.pres:
        for x,y,a,k in((8.8,-10.,180,'pup'),(8.8,-1.,90,'pup'),(-11.,10.4,0,'pup')):
            if k and y<10: r=sols(x,y,0,a);bx(B,r,-1.2,1.2,-.35,.35,0,1.9,PE,"xXyYZ",VTENDRE,True);eh(B,R(r.p(0,-.36,1.35),r.x,r.z),k,0,0,1.8)
        for z in(5.,10.,15.5): b3(B,8.4,10.4,-1.6,-.2,z,z+1.2,PE,"xXyYZ",(TURQ,BL_,ROUGE)[int(z)//5-1]);b3(B,-2.,.4,10.,11.2,z,z+1.3,PE,"xXyYZ",BLEU) if z<11 else None
        for z in(4.4,9.4,14.9): [lampe_(B,x,y,z,(2.,1.7,1.25),10.) for x,y in((-9.,-7.8),(7.8,-6.),(0,10.5))]
        for x,y in((7.5,-11.),(-11.6,6.2)): b3(B,x-.6,x+.6,y-.6,y+.6,0,1.1,PE,"xXyYZ",JAUNE)
def controle(B):
    ap=4.8;ARC=[(9.+4.6*math.cos(t),7.*math.sin(t)) for t in np.linspace(-math.pi/2,math.pi/2,9)];P=[(-13.,-7.)]+ARC+[(-13.,7.)];Z=[0,3.6,7.4];ne=len(P)
    DO={0:[(8.2,9.8,0,2.3)],ne-1:[(6.2,7.8,0,2.3)],ne-2:[(8.,9.6,0,2.3)]}
    facades(B,P,0,3.6,DO,CB,CW,.24,BL_,g=1,sans=set(range(1,ne-2)));DV={ne-2:[(8.,9.6,3.6,5.9)]}
    H=set(range(1,ne-2))
    for i in range(ne):
        p,q=P[i],P[(i+1)%ne];L=math.dist(p,q);r,_=repere(p,q)
        if i in H: mur(B,p,q,3.6,4.35,.24,BLC,BLC);mur(B,p,q,6.7,7.3,.24,BLC,BLC);B.face(r.a(0,0,-.1),[(0,4.35),(L,4.35),(L,6.7),(0,6.7)],VE);i%3==1 or B.bloc(r,0,L,4.35,6.7,-.13,-.07);[B.boite(r,u-.05,u+.05,4.3,6.75,-.2,.05,PE,"xXyYZz",BLEU) for u in(0,L)]
        else: facades(B,[p,q,q] if 0 else P,3.6,7.3,{**DV,**{j:[] for j in ()}},BLC,CW,.24,BLEU,g=2,sans=set(range(ne))-{i},hab=False,soc=None) if 0 else None
    for i in(0,ne-2,ne-1):
        p,q=P[i],P[(i+1)%ne];L=math.dist(p,q);r,_=repere(p,q);D_=DV.get(i,[]);n=int(L/3.);T=D_+[(L*(k+.5)/n-.8,L*(k+.5)/n+.8,4.5,5.9) for k in range(n) if all(abs(L*(k+.5)/n-(d[0]+d[1])/2)>2. for d in D_)];mur(B,p,q,3.6,7.3,.24,BLC,CW,0,0,trous=sorted(T));[fen(B,r,t,BLEU,k%3==1,.24,k) for k,t in enumerate(T) if t not in D_];sale2(B,r,L,3.6,7.3,i,[],False);B.pres and [B.boite(r,0,L,z,z+.16,0,.05,PE,"yYZ",BLEU) for z in(3.55,7.05)]
    dalle_poly(B,P,0.,.5,(),'ind_vt_carreau',BB);sx,sy=-10.4,-5.6;LL=2.4;h_=(sx-.05,sx+LL+1.3,sy-.74,sy+2.2);dalle_poly(B,P,3.6,.26,(h_,),'ind_vt_parquet',CW);dalle_poly(B,offset(P,.35),7.4,.28,(h_,),'ind_vt_toit',CW);cage(B,sx,sy,Z,LL,1.35,BLEU);cage_murs(B,-12.76,-6.5,-6.76,-3.2,Z,(3.34,3.5),'ne',('n',-12.3,-10.95),CW,BLEU,2.45,CB);rebord(B,offset(P,.35),7.4,.8,BLC,.16,BLEU)
    [mur(B,(a,-6.8),(a,-1.),0,3.3,.15,CW,CW,trous=[(4.2,5.6,0,2.3)]) for a in(-4.4,)];mur(B,(-4.4,1.2),(8.,1.2),0,3.3,.15,CW,CW,trous=[(2.,3.5,0,2.3),(9.,10.5,0,2.3)])
    for i in(3,5,7): q=ARC[i];pan(B,R(((q[0]+ARC[i-1][0])/2+.1,(q[1]+ARC[i-1][1])/2,0),repere(ARC[i-1],q)[0].x,(0,0,1)),('danger','n1','danger')[i//2-1],0,2.,.8) if B.pres else None
    pan(B,R((-2.,-7.,0),(1,0,0),(0,0,1)),'controle',5.4,2.95,3.5)
    # le grand pupitre en arc et le mur d'ecrans
    for k in range(7):
        a=-66+22*k;g=math.radians(a);c=(6.6+4.2*math.cos(g),4.6*math.sin(g));r=sols(*c,3.6,a-90);bx(B,r,-.86,.86,-.42,.42,0,.78,PE,"xXyY",BL_);B.bloc(r,-.86,.86,-.42,.42,0,1.05);B.loin or(quad(B,[r.p(-.88,-.46,.78),r.p(.88,-.46,.78),r.p(.88,.42,1.05),r.p(-.88,.42,1.05)],r.z,PE,VTENDRE),eh(B,R(r.p(0,-.06,.915),r.x,N3(r.y*.88+r.z*.27)),'pup',0,0,1.6,.6));B.pres and(bx(B,r,-.5,.5,.3,.36,1.1,1.75,PE,"xXyYzZ",SOMBRE),eh(B,R(r.p(0,.295,1.42),r.x,r.z),'e%d'%(k%4),0,0,.94,.58),k%2==0 and chaise_(B,*r.p(0,-1.05,0)[:2],3.6,a+90,BLEU))
    mur(B,(1.2,-5.2),(1.2,3.6),3.6,6.9,.16,CW,CW);r=R((1.28,-.8,0),(0,1,0),(0,0,1));[(B.boite(r,u-1.02,u+1.02,4.7,6.05,0,.08,PE,"xXyYZ",SOMBRE),eh(B,R(r.p(0,0,.085),r.x,r.y),'e%d'%i,u,5.375,1.95,1.25)) for i,u in enumerate((-3.2,-1.07,1.07,3.2))] if not B.loin else None
    # passerelle fermee vers les turbines : 26 m, elle monte de 1,4 m
    ya,yb=6.9,33.2;xa,xb=-1.,1.;f=lambda y:3.6+1.4*np.clip((y-ya)/(yb-ya-.6),0,1);nn=9 if B.pres else 3;X0=(P[ne-2][0]) ;cx=ARC[-1][0]-8.8
    for i in range(nn):
        y0,y1=ya+(yb-ya)*i/nn,ya+(yb-ya)*(i+1)/nn;z0,z1=f(y0),f(y1);q=lambda x,dz:[(cx+x,y0,z0+dz),(cx+x,y1,z1+dz)];sq=lambda a,b_,da,db,n_,m,t=0,bu=True:quad(B,[q(a,da)[0],q(b_,db)[0],q(b_,db)[1],q(a,da)[1]],n_,m,t,bute=bu);sq(xa-.1,xb+.1,0,0,(0,0,1),LM);sq(xa-.1,xb+.1,-.3,-.3,(0,0,-1),PE,BLEU);sq(xa-.2,xb+.2,2.55,2.55,(0,0,1),PE,BLEU);sq(xa-.2,xb+.2,2.45,2.45,(0,0,-1),PE,BL_)
        for x,s in((xa-.1,-1),(xb+.1,1)): sq(x,x,-.3,.95,(s,0,0),BLC);sq(x-s*.1,x-s*.1,0,.95,(-s,0,0),BLC);sq(x,x,2.2,2.55,(s,0,0),BLC);sq(x-s*.03,x-s*.03,.95,2.2,(s,0,0),VE,0,i%3!=1);sq(x-s*.13,x+s*.03,.96,.96,(0,0,1),PE,BLEU);sq(x-s*.13,x+s*.03,2.19,2.19,(0,0,-1),PE,BLEU);sq(x-s*.12,x-s*.12,2.19,2.5,(-s,0,0),CW);b3(B,cx+x-.07,cx+x+.07,y0-.07,y0+.07,z0-.3,z0+2.5,PE,"xXyY",BLEU,c=False)
    for y in(12.2,25.2): [tub(B,[(cx+s*.8,y,f(y)-.3),(cx+s*1.7,y,-.6)],.16,ORANGE,PE,8,True) for s in(-1,1)];b3(B,cx-1.3,cx+1.3,y-.15,y+.15,f(y)-.6,f(y)-.3,PE,"xXyYzZ",ORANGE)
    if B.pres:
        bureau(B,-9.,5.2,0,0,BLEU);bureau(B,-1.6,5.4,0,0,ORANGE);tab(B,3.4,4.2,0,90,TURQ,2.,4);canape(B,6.6,-3.4,0,140,ORANGE);comptoir(B,2.,-2.6,0,0,TURQ);meuble(B,-1.6,-6.4,0,180,BLEU);pots(B,9.4,4.,0,1,1.2,60);bureau(B,-8.2,5.2,3.6,0,VERT);canape(B,-4.4,5.9,3.6,0,ROUGE);meuble(B,-1.6,-6.3,3.6,180,ORANGE);pots(B,-12.2,3.,3.6,2,1.2,90)
        [neon(B,x,y,z) for x,y,z in((-9,3,3.2),(1.5,4.2,3.2),(3,-3.5,3.2),(-8.6,2.,6.9),(-3.,-3.,6.9))];[lampe_(B,x,y,6.5,(1.9,1.85,1.7),10.) for x,y in((5.,-2.),(5.,2.5),(8.6,0))];tab(B,4.,-1.,7.4,20,ROUGE,1.4,4);b3(B,7.,9.6,2.2,4.,7.4,8.7,BLC)
        tub(B,[(-1.,4.4,7.4),(-1.,4.4,13.)],.07,BL_);[b3(B,-1.6,-.4,4.36,4.44,z,z+.06,PE,"xXyYzZ",ROUGE,c=False) for z in(11.,12.)]
    BATT['controle']=[*double(-13.+9.,-7.+.12,0,0,1.6,2.3,'s'),*double(-13.+.12,0.,0,90,1.6,2.3,'w'),*double(9.-8.8,7.-.12,0,0,1.6,2.3,'n')]
# ---------- 3. autour
def bureaux(B):
    P=[(-17.,-5.5),(17.,-5.5),(17.,5.5),(3.,5.5),(3.,12.),(-6.,12.),(-6.,5.5),(-17.,5.5)];Z=[0,3.4,6.8,10.2];sx,sy=-3.6,7.4;LL=2.3;h_=(sx-.05,sx+LL+1.3,sy-.74,sy+2.2)
    DO={0:[(8.2,9.8,0,2.3),(26.2,27.8,0,2.3)],1:[(4.7,6.3,0,2.3)],4:[(3.7,5.3,0,2.3)]}
    for k in range(3): facades(B,P,Z[k],Z[k+1]-.2,DO if k==0 else {},(CM,CW,CJ)[k],CW,.24,BL_,1.9,2.85,(.85,2.4),g=k*2+1,volet=None,hab=k!=1,soc=MB if k==0 else None,ouv=4)
    for k,z in enumerate(Z):
        m='ind_vt_carreau' if k==0 else 'ind_vt_parquet' if k<3 else 'ind_vt_toit';e=.5 if k==0 else .24;trou_sol(B,-17.,17.,-5.5,5.5,z,(),m,CW,e);trou_sol(B,-6.,3.,5.5,12.,z,[h_] if k else (),m,CW,e)
        if k and not B.loin: [B.boite(repere(P[i],P[(i+1)%8])[0],-.04,math.dist(P[i],P[(i+1)%8])+.04,z-.26,z+.02,0,.07,PE,"xXyYZ",(VTENDRE,ORANGE,BL_)[k-1]) for i in range(8)]
    cage(B,sx,sy,Z,LL,1.35,VTENDRE);cage_murs(B,-5.76,.25,6.5,9.8,Z,(3.16,3.16,3.16),'sne',('s',-5.35,-4.),CW,VTENDRE,2.45,CM);rebord(B,P,Z[3],.9,CW,.22,VTENDRE)
    r=R((0,-5.5,0),(1,0,0),(0,0,1));pan(B,r,'bureaux',-8.,3.05,3.6);b3(B,-10.2,-5.8,-7.4,-5.5,2.72,2.86,PE,"xXyYzZ",VTENDRE);[tub(B,[(x,-7.2,-.3),(x,-7.2,2.72)],.05,BL_) for x in(-10.,-6.)]
    if B.loin: return
    for k,z in enumerate(Z[:3]):    # couloir au nord, pieces au sud
        mur(B,(-16.8,2.1),(16.8,2.1),z,z+3.1,.14,CW,CW,trous=[(3.,4.5,z,z+2.3),(11.6,13.1,z,z+2.3),(20.4,21.9,z,z+2.3),(29.4,30.9,z,z+2.3)]);[mur(B,(x,-5.3),(x,2.05),z,z+3.1,.14,CW,(CB,CJ,CRS)[k]) for x in(-8.7+(k%2)*.2,.1,8.6)]
        if B.pres:
            for i,x in enumerate((-13.,-4.4,4.3,12.8)):
                w=(i+k*3)%6;t=(BLEU,ORANGE,VERT,ROUGE)[(i+k)%4];neon(B,x,-1.6,z+3.1)
                if w==0: comptoir(B,x+1.4,-1.2,z,90,t);canape(B,x-2.6,-2.8,z,90,t);pots(B,x+3.,-4.6,z,1,1.1)
                elif w==1: bureau(B,x-1.6,-3.4,z,180,t);bureau(B,x+1.8,-3.4,z,180,t);meuble(B,x,1.8,z,0,t,1.6)
                elif w==2: tab(B,x,-2.2,z,0,t,3.,6);eh(B,R((x,2.04,z+1.6),(1,0,0),(0,0,1)),'e%d'%k,0,0,1.8)
                elif w==3: cuisine(B,x-1.4,-4.9,z,180,t);tab(B,x+1.6,-1.8,z,90,t,1.5);canape(B,x-2.2,-.2,z,90,t)
                elif w==4: meuble(B,x-3.6,-2.,z,90,t);meuble(B,x+.6,-4.9,z,180,t);bureau(B,x+1.8,-1.4,z,90,t);tapis(B,x-.6,-1.6,z,0,t)
                else: bureau(B,x,-2.,z,0,t);canape(B,x-2.8,-3.,z,90,ROUGE);pots(B,x+3.2,-4.7,z,2,1.2);meuble(B,x+2.,1.8,z,0,t,1.5)
            pots(B,-16.2,3.6,z,k,1.2,90);pots(B,16.2,4.4,z,k+1,1.,90);k and canape(B,9.5,4.6,z,0,(VERT,ORANGE)[k%2]);neon(B,-9,3.7,z+3.1);neon(B,9,3.7,z+3.1);neon(B,1.4,9.,z+3.1)
    if B.pres: z=Z[3];[b3(B,x-1.2,x+1.2,-1.,1.,z,z+1.5,BLC) for x in(-12.,11.)];[bx(B,sols(x,-2.8,z,0).rx(.5) if hasattr(R,'rx') else sols(x,-2.8,z,0),-1.1,1.1,-.7,.7,.4,.46,PE,"xXyYzZ",MARINE_) for x in(-6.,-3.4,3.,5.6)];tab(B,1.,2.4,z,10,ORANGE,1.6,4)
    BATT['bureaux']=[*double(-8.,-5.5+.12,0,0,1.6,2.3,'s'),*double(10.,-5.5+.12,0,0,1.6,2.3,'s'),*double(17.-.12,0.,0,90,1.6,2.3,'e'),*double(-1.5,12.-.12,0,0,1.6,2.3,'n')]
def atelier(B):
    X,Y=11.,6.5;P=[(-X,-Y),(X,-Y),(X,Y),(-X,Y)];DO={0:[(2.,5.6,0,3.1),(8.,11.6,0,3.1),(14.6,18.2,0,3.1)],1:[(8.,9.6,0,2.3)],2:[(9.8,11.4,0,2.3)]};facades(B,P,0,4.4,DO,CJ,CW,.24,BLEU,1.8,3.2,(1.,2.5),g=3,ouv=3);facades(B,P,4.4,7.2,{},PT['creme'],CW,.2,BLEU,2.,3.6,(.7,1.9),g=5,hab=False,soc=None)
    trou_sol(B,-X,X,-Y,Y,0,(),MS,BB,.5);r=R((0,-Y,0),(1,0,0),(0,0,1));pan(B,r,'atelier',0,3.8,4.)
    for i,(a,b_) in enumerate(((-9.,-5.4),(3.6,7.2))): f=r.a(0,0,-.12);B.boite(f,a,b_,(2.2,0)[i],3.1,-.03,.03,PE,"xXyYzZ",(BL_,ORANGE)[i]);[B.boite(f,a,b_,z,z+.04,.03,.05,PE,"yYZ",GRIS) for z in np.arange(.4,3.,.45) if z>(2.2,0)[i]];B.bloc(f,a,b_,(2.2,0)[i],3.1,-.03,.03)
    for i in range(4):            # toit en dents de scie, vitres au nord
        a,b_=-X-.3+i*5.65,-X-.3+(i+1)*5.65;quad(B,[(a,-Y-.3,7.2),(b_,-Y-.3,9.2),(b_,Y+.3,9.2),(a,Y+.3,7.2)],(-.35,0,1),VRT,bute=True);quad(B,[(a,-Y-.3,7.1),(b_,-Y-.3,9.1),(b_,Y+.3,9.1),(a,Y+.3,7.1)],(.35,0,-1),CW,bute=True);quad(B,[(b_,-Y-.3,7.2),(b_,Y+.3,7.2),(b_,Y+.3,9.2),(b_,-Y-.3,9.2)],(1,0,0),VE,bute=True);quad(B,[(b_-.02,-Y-.3,7.2),(b_-.02,Y+.3,7.2),(b_-.02,Y+.3,9.2),(b_-.02,-Y-.3,9.2)],(-1,0,0),VE)
        for y in(-Y-.3,Y+.3): quad(B,[(a,y,7.1),(b_,y,7.1),(b_,y,9.2),(b_,y,9.2)],(0,1 if y>0 else -1,0),PT['creme'],bute=True)
        B.loin or [b3(B,b_-.08,b_+.08,y-.06,y+.06,7.1,9.2,PE,"xXyY",BLEU,c=False) for y in np.linspace(-Y,Y,6)]
    B.tablier(-X+.25,1.6,X-.25,Y-.25,4.,LM,.16);garde(B,[(-X+.3,1.65,4.),(5.6,1.65,4.)],1.05,JAUNE);B.escalier((-1.6,.85,0),(1,0),6.8,4.,1.35,JAUNE,SOMBRE);B.tablier(5.2,.15,7.6,1.62,4.,LM,.16);garde(B,[(5.25,.2,4.),(5.25,.2,4.)],1.) if 0 else garde(B,[(5.4,.2,4.),(7.55,.2,4.),(7.55,1.6,4.),(X-.3,1.65,4.)],1.05,JAUNE,plinthe=False);[b3(B,x-.1,x+.1,1.7,1.9,0,3.85,PE,"xXyY",BLEU) for x in(-8.,-3.,9.)]
    if B.pres:
        for x,y,a in((-9.6,3.,90),(-4.,5.8,0),(9.8,-3.8,270)): etabli_(B,x,y,0,a)
        fenwick_(B,-7.,-2.6,20);b3(B,2.,5.,-4.4,-2.4,0,.8,PE,"xXyYZ",ROUGE);B.tube([V3(2.2,-3.4,1.5),V3(4.8,-3.4,1.5)],.6,PE,16,BLEU,True);meuble(B,5.8,5.9,0,0,ORANGE,2.2);bureau(B,-8.,5.2,4.,0,BLEU);tab(B,-2.6,4.2,4.,0,ROUGE,1.6);canape(B,4.6,5.6,4.,0,VERT);meuble(B,9.6,4.4,4.,270,BLEU);[neon(B,x,y,z) for x,y,z in((-6,-2,6.6),(3,-2,6.6),(-6,4,3.7),(6,4,3.7),(-4,4.4,6.8),(5,4.4,6.8))]
    BATT['atelier']=[*double(X-.12,-Y+8.8,0,90,1.6,2.3,'e'),*double(X-10.6,Y-.12,0,0,1.6,2.3,'n')]
def etabli_(B,x,y,z,a): r=sols(x,y,z,a);bx(B,r,-1.3,1.3,-.35,.4,.82,.9,W_,"xXyYzZ");bx(B,r,-1.25,-.5,-.3,.36,0,.82,PE,"xXyY",ROUGE);bx(B,r,.5,1.25,-.3,.36,0,.82,PE,"xXyY",ROUGE);B.bloc(r,-1.3,1.3,-.35,.4,0,.9);bx(B,r,-1.3,1.3,.36,.42,1.05,1.9,PE,"xXyYzZ",CIELP);[bx(B,r,u-.03,u+.03,.32,.36,1.2,1.2+h,PE,"xXyYzZ",t) for u,h,t in((-1.,.5,ROUGE),(-.7,.35,SOMBRE),(-.4,.55,JAUNE),(0.,.3,ROUGE),(.4,.5,BLEU),(.8,.4,SOMBRE))];bx(B,r,.6,.95,-.2,.1,.9,1.12,PE,"xXyYZ",BLEU)
def fenwick_(B,x,y,a):
    r=sols(x,y,0,a);bx(B,r,-.9,.75,-.55,.55,.28,.95,PE,"xXyYzZ",JAUNE);bx(B,r,-1.05,-.6,-.52,.52,.5,1.25,PE,"xXyYzZ",SOMBRE);[bx(B,r,u-.03,u+.03,s*.48-.03,s*.48+.03,.9,2.1,PE,"xXyY",SOMBRE) for u in(-.7,.5) for s in(-1,1)];bx(B,r,-.8,.6,-.55,.55,2.1,2.16,PE,"xXyYzZ",JAUNE);[bx(B,r,.8,.9,s*.3-.05,s*.3+.05,.05,2.4,PE,"xXyYZ",SOMBRE) for s in(-1,1)];[bx(B,r,.9,1.9,s*.28-.06,s*.28+.06,.06,.11,PE,"xXyYZ",GRIS) for s in(-1,1)];[B.tube([r.p(u,s*.36,.28),r.p(u,s*.56,.28)],.28,PE,12,NOIR,True) for u in(-.6,.5) for s in(-1,1)];B.bloc(r,-1.05,.95,-.56,.56,0,1.25)
def pompes(B):
    X,Y=8.,5.;P=[(-X,-Y),(X,-Y),(X,Y),(-X,Y)];facades(B,P,0,3.4,{0:[(4.2,5.8,0,2.3)],1:[(4.2,5.8,0,2.3)],3:[(3.,7.,0,2.7)]},CB,CW,.26,BL_,1.6,3.,(1.1,2.5),g=2);trou_sol(B,-X,X,-Y,Y,0,(),MS,BB,1.6);trou_sol(B,-X-.3,X+.3,-Y-.3,Y+.3,3.6,(),'ind_vt_toit',CW,.24);rebord(B,offset(P,.3),3.6,.8,BLC,.18,TURQ,(2,));B.escalier((-5.2,Y+1.05,-.2),(1,0),6.6,3.8,1.4,JAUNE,SOMBRE);B.tablier(1.35,Y+.25,3.4,Y+1.8,3.6,LM);garde(B,[(1.4,Y+1.75,3.6),(3.35,Y+1.75,3.6),(3.35,Y+.3,3.6),(X+.2,Y+.2,3.6)],1.05,JAUNE,plinthe=False);garde(B,[(-X-.2,Y+.2,3.6),(1.35,Y+.3,3.6)],1.05,JAUNE,plinthe=False);b3(B,1.4,1.6,Y+1.6,Y+1.8,-.8,3.5,PE,"xXyY",JAUNE);b3(B,3.2,3.4,Y+1.6,Y+1.8,-.8,3.5,PE,"xXyY",JAUNE)
    for i,(x,t) in enumerate(((-4.6,TURQ),(-.2,ORANGE),(4.4,BLEU))): b3(B,x-1.1,x+1.1,-1.6,1.4,0,.4,MB);tub(B,[(x,-.8,.4),(x,-.8,2.)],.62,t,PE,16,True);tub(B,[(x,-.8,1.),(x,1.6,1.),(x,3.6,1.),(x,3.6,-.4)],.3,BL_,PE,12,True);B.pres and tub(B,[(x-.5,1.6,1.5),(x+.5,1.6,1.5)],.05,ROUGE,PE,6)
    pan(B,R((0,-Y,0),(1,0,0),(0,0,1)),'eau',2.6,2.95,4.);tub(B,[(-X-.1,-3.,.9),(-X-3.,-3.,.9),(-X-3.,-3.,-1.2)],.8,0,TUR,14,True)
    if B.pres: bureau(B,6.2,3.8,0,0,BLEU);meuble(B,6.4,-4.6,0,180,TURQ,1.8);[neon(B,x,0,3.3) for x in(-4,3)];b3(B,-4.,-1.6,-2.,0.,3.6,4.8,BLC);tab(B,4.,0,3.6,30,BLEU,1.4,3)
def chateau(B):
    n=12;c=(0.,0.);ang=0;K=[(-90,0.)];tz=19.;tour_=tz/3.1*360;aend=-90+tour_;aend=round(aend/30)*30;a_=aend%360
    tour_murs(B,c,3.5,.28,-.3,tz,n,0,{270:[(1.4,0.,2.3,'x')],**{((270+k*120)%360):[(.7,3.*k+1.2,3.*k+2.4,'s')] for k in(1,2,4,5)}},(),TC,CW);tour_murs(B,c,3.5,.28,tz,21.8,n,0,{(a_+30)%360:[(1.4,tz,tz+2.25,'x')]},(),CB,CW)
    pal_c(B,0,3.4,0,360,0.,MS,BB,.4);B.loin or B.tube([V3(0,0,0),V3(0,0,tz+2.8)],.26,PE,10,BLEU);B.bloc(SOL,-.25,.25,-.25,.25,0,tz+2.8,"xXyY");esc_c(B,3.2,2.75,-90,aend,0.,tz,BLEU,False,False);pal_c(B,.3,3.35,aend,aend+60,tz,LM,PE,.12)
    garde(B,[po_(aend+60,.4,tz),po_(aend+60,3.1,tz)],1.05,JAUNE,plinthe=False);pal_c(B,3.55,5.7,0,360,tz,LM,TC,.3);garde_c(B,5.62,0,360,tz,BL_);m=20 if B.pres else 12
    B.tour((0,0,21.8),[(3.6,-.2),(5.2,.6),(5.6,1.6)],TC,m,0);B.tour((0,0,21.8),[(5.6,1.6),(5.6,3.1)],PT['bleu'],m,0);B.tour((0,0,21.8),[(5.6,3.1),(5.6,4.4)],PT['creme'],m,0);B.tour((0,0,21.8),[(5.75,4.4),(5.75,4.65),(3.,5.7),(.3,6.1),(.05,6.1)],PE,m,BLEU);B.bloc(SOL,-4.,4.,-4.,4.,22.6,27.);tub(B,[(0,0,27.8),(0,0,30.5)],.05,ROUGE)
    B.tour((0,0,0),[(4.4,-.6),(4.2,.1),(3.75,.9)],BB,12,0) if B.loin else None
    for k in range(n):
        if k!=9 and not B.loin: r=repere(*facettes(c,3.5,n,0)[k])[0];L=2*3.5*math.tan(math.pi/n);B.boite(r,-.05,L+.05,-.4,.7,0,.14,BB,"xXyYZ")
    pan(B,R((3.5*0,-3.52,0),(1,0,0),(0,0,1)),'n1',0,3.2,1.);B.pres and [lampe_(B,1.4*math.cos(a),1.4*math.sin(a),z,(1.8,1.6,1.3),7.) for a,z in((0,3.),(2,8.),(4,13.),(1,18.),(3,21.4))]
def citerne(R0,H,m,ban,a0,a1,g):
    def f(B):
        n=20;Zc=[-.4,H*.36,H*.46,H];coque(B,R0,n,Zc,lambda j:ban if j==1 else m,m,.2,bute=True);pal_c(B,0,R0+.02,0,360,H,m,m,.2);B.tour((0,0,0),[(R0+.35,-.5),(R0+.35,.12),(R0,.12)],BB,n,0);esc_c(B,R0+1.35,1.2,a0,a1,-.1,H,JAUNE,False,True);sg_=1 if a1>a0 else -1;pal_c(B,R0-.05,R0+1.4,*sorted((a1,a1+16*sg_)),H,LM,PE,.12);garde_c(B,R0+1.35,a1,a1+16*sg_,H);garde(B,[po_(a1+16*sg_,R0+1.35,H),po_(a1+16*sg_,R0-.1,H)],1.05,JAUNE,plinthe=False);garde_c(B,R0-.1,a1+16*sg_,a1+358*sg_,H)
        B.loin or [B.tube([V3(*po_(a,R0+.03,z)) for a in np.arange(0,361,18)],.05,PE,5 if B.pres else 3,BL_) for z in(H*.2,H*.7,H*.9)]
        q=random.Random(g);x,y,_=po_(a1+190,R0*.45,0);b3(B,x-.9,x+.9,y-.7,y+.7,H,H+1.15,PE,"xXyYZ",ORANGE);x,y,_=po_(a1+80,R0*.5,0);B.tour((x,y,H),[(.8,0),(.8,.5),(.1,.6)],PE,14,BL_);B.bloc(SOL,x-.7,x+.7,y-.7,y+.7,H,H+.55)
        aa=(a0+a1)/2+180;gg=math.radians(aa);r=R(po_(aa,R0*math.cos(math.pi/n)+.0,0),(-math.sin(gg),math.cos(gg),0),(0,0,1));pan(B,r,'danger',0,2.1,.9,.12);tub(B,[po_(aa+30,R0-.1,.9),po_(aa+30,R0+1.2,.9),po_(aa+30,R0+1.2,-.4)],.22,TURQ,PE,10,True)
    return f
def garde_h(B):
    X,Y=5.,3.2;P=[(-X,-Y),(X,-Y),(X,Y),(-X,Y)];facades(B,P,0,3.,{2:[(4.2,5.8,0,2.3)],1:[(2.4,4.,0,2.3)]},CC,CW,.22,BL_,1.9,2.6,(1.,2.4),g=4,ouv=2);trou_sol(B,-X,X,-Y,Y,0,(),'ind_vt_carreau',BB,.5);trou_sol(B,-X-.6,X+.6,-Y-.6,Y+.6,3.2,(),'ind_vt_toit',CW,.22);rebord(B,offset(P,.5),3.2,.8,BLC,.16,ROUGE,(3,));B.escalier((-X-1.4,-Y+.3 if 0 else 3.4,-.17),(0,-1),4.8,3.37,1.3,JAUNE,SOMBRE);B.tablier(-X-2.05,-3.2,-X-.4,-1.35,3.2,LM);garde(B,[(-X-2.,-1.4,3.2),(-X-2.,-3.15,3.2),(-X-.5,-3.15,3.2)],1.05,JAUNE,plinthe=False);garde(B,[(-X-.5,-1.3,3.2),(-X-.5,Y+.5,3.2)],1.05,JAUNE,plinthe=False);b3(B,-X-2.,-X-1.85,-3.1,-2.95,-.6,3.1,PE,"xXyY",JAUNE)
    pan(B,R((0,Y,0),(-1,0,0),(0,0,1)),'accueil',2.6,2.72,1.9);tub(B,[(3.,-1.,3.2),(3.,-1.,7.5)],.05,BL_);B.loin or voile_b(B,(3.05,-1.),(4.7,-1.),6.2,7.3,2,'ind_toile',False,.3,0,BLEU)
    if B.pres: comptoir(B,-1.,.4,0,180,BLEU);bureau(B,-3.4,-1.8,0,180,ORANGE);canape(B,3.2,-2.4,0,180,ROUGE);meuble(B,-4.5,1.4,0,90,VERT,1.8);neon(B,0,0,2.95);pots(B,4.4,2.4,0,1,1.);tab(B,0,-1.,3.2,0,ORANGE,1.4,2)
    BATT['garde']=[*double(0.,Y-.11,0,0,1.6,2.3,'n'),*double(X-.11,0.,0,90,1.6,2.3,'e')]
def cantine(B):
    P=[(-10.,-5.),(10.,-5.),(10.,5.),(0.,5.),(-10.,1.)];DO={0:[(5.2,6.8,0,2.3),(8.4,11.2,.5,2.8),(11.7,14.5,.5,2.8),(15.,17.8,.5,2.8)],1:[(4.2,5.8,0,2.3)],2:[(3.2,4.8,0,2.3)]};facades(B,P,0,3.6,DO,CC,CW,.24,BL_,1.7,2.8,(.9,2.5),g=1,volet=VTENDRE);r=R((-10.,-5.,0),(1,0,0),(0,0,1));[vitrine(B,r,q,BL_,False,.24,i) for i,q in enumerate(DO[0][1:])];[store(B,r,a-.1,b_+.1,3.35,t,1.5) for a,b_,t in((4.4,7.6,ROUGE),(8.4,11.2,VERT),(11.7,14.5,ROUGE),(15.,17.8,VERT))];pan(B,r,'cantine',2.4,2.9,3.6)
    dalle_poly(B,P,0.,.5,(),'ind_vt_carreau',BB);dalle_poly(B,offset(P,.3),3.8,.24,(),W_,CW);rebord(B,offset(P,.3),3.8,.8,CW,.18,ROUGE,(1,));B.escalier((11.25,3.6,-.17),(0,-1),5.6,3.97,1.35,JAUNE,SOMBRE);B.tablier(10.2,-3.9,11.95,-1.9,3.8,LM);garde(B,[(11.9,-1.95,3.8),(11.9,-3.85,3.8),(10.2,-3.85,3.8)],1.05,JAUNE,plinthe=False);garde(B,[(10.2,-1.9,3.8),(10.2,5.2,3.8)],1.05,JAUNE,plinthe=False);garde(B,[(10.2,-5.2,3.8),(10.2,-3.9,3.8)],1.05,JAUNE,plinthe=False);b3(B,11.75,11.95,-3.9,-3.7,-.6,3.7,PE,"xXyY",JAUNE)
    mur(B,(-9.8,-1.) if 0 else (1.4,1.4),(9.8,1.4),0,3.5,.15,CW,CW,trous=[(1.,2.6,0,2.3),(4.,7.4,1.,2.2)])
    if B.pres:
        for x,y,t in((-7.6,-2.6,ROUGE),(-4.4,-.8,VERT),(-1.4,-3.2,BLEU),(2.6,-3.,JAUNE),(6.6,-3.,ROUGE),(-1.4,2.,ORANGE)): tab(B,x,y,0,(0,90)[int(abs(x))%2],t,1.5,4)
        comptoir(B,7.1,.7,0,0,ROUGE,3.);cuisine(B,6.6,4.4,0,0,VTENDRE,3.2);cuisine(B,2.6,4.4,0,0,VTENDRE,2.);pots(B,-9.4,-4.2,0,1,1.1);[neon(B,x,y,3.4) for x,y in((-6,-2),(0,-2),(6,-2),(5.5,3.2))];eh(B,R((3.4,1.33,2.7),(1,0,0),(0,0,1)),'menu',.2,0,1.6)
        for x,y,t in((-5.,-1.8,ROUGE),(0.,-2.4,JAUNE),(5.,1.6,VERT)): tab(B,x,y,3.8,20,BL_,1.3,4);tub(B,[(x,y,3.8),(x,y,6.3)],.04,BL_);[B.tri('ind_toile',np.array([(x,y,6.5),(*(np.array((x,y))+1.6*np.array((math.cos(a),math.sin(a)))),5.95),(*(np.array((x,y))+1.6*np.array((math.cos(a+.785),math.sin(a+.785)))),5.95)]),np.array((math.cos(a+.39)*.3,math.sin(a+.39)*.3,.95)),np.array([(0,0),(1,0),(1,1)])*.7,t if i%2 else BL_) for i,a in enumerate(np.arange(0,6.28,.7854))]
        [pots(B,x,-4.7,3.8,i,.9) for i,x in enumerate((-8.,-2.4,2.6,8.))]
    BATT['cantine']=[*double(-4.,-5.+.12,0,0,1.6,2.3,'s'),*double(10.-.12,0.,0,90,1.6,2.3,'e'),*double(6.,5.-.12,0,0,1.6,2.3,'n')]
def halle(B):
    X,Y=9.5,6.;trou_sol(B,-X,X,-Y,Y,0,(),MS,BB,.5)
    for x in(-9.2,-3.1,3.1,9.2):
        for y in(-5.7,5.7): b3(B,x-.2,x+.2,y-.2,y+.2,-.3,7.,WC,"xXyY");b3(B,x-.35,x+.35,y-.35,y+.35,-.3,.5,BB)
        b3(B,x-.14,x+.14,-5.7,5.7,6.6,7.,WC,"xXyYzZ",c=False);[tub(B,[(x,s*5.7,7.),(x,0,9.2)],.12,0,WC,4) for s in(-1,1)];tub(B,[(x,0,6.9),(x,0,9.2)],.1,0,WC,4)
    for s in(-1,1): q=[(-X-.6,s*6.7,6.75),(X+.6,s*6.7,6.75),(X+.6,0,9.5),(-X-.6,0,9.5)];quad(B,q,(0,s*.38,1),VRT,bute=True);quad(B,[(x,y,z-.12) for x,y,z in q],(0,-s*.38,-1),W_,bute=True)
    [quad(B,[(x,-6.3,6.9),(x,6.3,6.9),(x,0,9.45),(x,0,9.45)],(x,0,0),PT['orange']) for x in(-X-.3,X+.3)];[quad(B,[(x*.995,-6.3,6.9),(x*.995,6.3,6.9),(x*.995,0,9.45),(x*.995,0,9.45)],(-x,0,0),W_) for x in(-X-.3,X+.3)]
    mur(B,(-X,5.9),(X,5.9),0,2.8,.2,CJ,CJ,trous=[(8.6,10.4,0,2.4)]) if 0 else mur(B,(X,5.9),(-X,5.9),0,2.8,.2,CJ,CW,trous=[(8.6,10.4,0,2.4)]);mur(B,(-X,-5.9),(-4.,-5.9),0,2.8,.2,CM,CW);mur(B,(4.6,-5.9),(X,-5.9),0,2.8,.2,CM,CW);pan(B,R((0,-6.75,6.35),(1,0,0),(0,0,1)),'bois',0,-.1,2.6)
    butte(B,3.4,2.4,2.3,SA_,3,5.4,-2.6);butte(B,2.8,2.2,1.9,SA_,5,-6.2,-3.);b3(B,1.4,1.6,-5.6,-.6,0,1.5,WC);b3(B,-2.9,-2.7,-5.6,-1.,0,1.5,WC)
    B.tablier(-X+.1,2.6,X-.1,5.6,4.,LM,.16);B.escalier((8.4,1.75,0),(-1,0),6.6,4.,1.4,JAUNE,SOMBRE);B.tablier(-.6,1.0,1.8,2.62,4.,LM,.16);garde(B,[(1.75,1.05,4.),(-.55,1.05,4.),(-.55,2.65,4.),(-X+.2,2.65,4.)],1.05,JAUNE,plinthe=False) ;garde(B,[(1.8,2.65,4.),(X-.2,2.65,4.),(X-.2,5.55,4.),(-X+.2,5.55,4.)],1.05,JAUNE,plinthe=False);[b3(B,x-.1,x+.1,2.7,2.9,0,3.85,PE,"xXyY",ORANGE) for x in(-6.,6.)]
    yc=4.2;x0,x1=-X-.1,-32.3;f=lambda x:4.+6.*np.clip((-x-9.6)/22.,0,1);nn=8 if B.pres else 3          # la galerie du tapis, praticable
    for i in range(nn):
        a,b_=x0+(x1-x0)*i/nn,x0+(x1-x0)*(i+1)/nn;za,zb=f(a),f(b_);q=lambda y,dz:[(a,yc+y,za+dz),(b_,yc+y,zb+dz)];sq=lambda y0,y1,d0,d1,n_,m,t=0,bu=True:quad(B,[q(y0,d0)[0],q(y1,d1)[0],q(y1,d1)[1],q(y0,d0)[1]],n_,m,t,bute=bu);sq(-1.4,1.4,0,0,(.27,0,1),LM);sq(-1.4,1.4,-.35,-.35,(-.27,0,-1),PT['orange']);sq(-1.5,1.5,2.6,2.6,(.27,0,1),VRT);sq(-1.5,1.5,2.5,2.5,(-.27,0,-1),CW)
        for y,s in((-1.4,-1),(1.4,1)): sq(y,y,-.35,1.,(0,s,0),PT['orange']);sq(y-s*.1,y-s*.1,0,1.,(0,-s,0),CW);sq(y,y,2.15,2.6,(0,s,0),PT['orange']);sq(y-s*.03,y-s*.03,1.,2.15,(0,s,0),VE,0,i%3!=1);sq(y-s*.13,y+s*.03,1.01,1.01,(0,0,1),PE,BL_);sq(y-s*.13,y+s*.03,2.14,2.14,(0,0,-1),PE,BL_);sq(y-s*.12,y-s*.12,2.14,2.5,(0,-s,0),CW);b3(B,a-.08,a+.08,yc+y-.08,yc+y+.08,za-.35,za+2.55,PE,"xXyY",BL_,c=False)
        sq(.45,1.25,.62,.62,(.27,0,1),PE,SOMBRE,True);sq(.45,.45,.0,.62,(0,-1,0),PE,JAUNE,True);B.pres and [b3(B,x-.18,x+.18,yc+.6,yc+1.1,f(x)+.62,f(x)+.82,WC,"xXyYZ",c=False) for x in np.linspace(a,b_,4)[:-1]]
    for x in(-15.,-25.6): [tub(B,[(x,yc+s*1.1,f(x)-.3),(x,yc+s*2.1,-.8)],.17,ORANGE,PE,8,True) for s in(-1,1)];b3(B,x-.15,x+.15,yc-1.7,yc+1.7,f(x)-.65,f(x)-.3,ORG,"xXyYzZ");tub(B,[(x,yc-1.9,.8),(x,yc+1.4,f(x)-.6)],.07,ORANGE)
    B.pres and [neon(B,x,y,z) for x,y,z in((-5,4,3.7),(5,4,3.7),(0,-2,6.5),(-17,yc,f(17)*0+8.1),(-27,yc,11.))]
def galerie(B):
    X,Y=17.,1.9;h=2.9;C_=[-12.5,-7.,-1.5,4.,9.5,14.2]
    for s,D_ in((-1,[(5.,7.,0,2.3)]),(1,[(-7.,-5.,0,2.3)])):
        p,q=((-X,-Y),(X,-Y)) if s<0 else ((X,Y),(-X,Y));T=[(a,b_,z0,z1) for a,b_,z0,z1 in D_]+[(c-.8,c+.8,1.05,1.75) for c in C_ if all(c+1.<d[0] or c-1.>d[1] for d in D_)];T=sorted([(a+X,b_+X,z0,z1) if s<0 else (X-b_,X-a,z0,z1) for a,b_,z0,z1 in T]);mur(B,p,q,0,h,.25,BB,CW,trous=T);r,L=repere(p,q);[B.boite(r,a,b_,2.35,2.7,0,.03,TUR,"xXyYZ") for a,b_ in((0,L),)];sale2(B,r,L,0,h,s+3,T);B.loin or [B.boite(r,u-.2,u+.2,-.3,h,0,.12,BB,"xXyYZ") for u in np.arange(.2,L,5.6) if all(u+.3<t[0] or u-.3>t[1] for t in T)];pan(B,r,'volts',3.4 if s<0 else 30.,1.9,1.5);pan(B,r,'mort',24. if s<0 else 19.,1.75,1.6)
    [b3(B,x-.12,x+.12,*sorted((s*.95,s*Y)),0,h,BB,"xXyYzZ") for x in(-X+.12,X-.12) for s in(-1,1)];trou_sol(B,-X,X,-Y,Y,0,(),MS,BB,.45);trou_sol(B,-X-.2,X+.2,-Y-.2,Y+.2,3.1,(),BB,CW,.22)
    B.escalier((X+5.4,-1.1,-.17),(-1,0),5.3,3.27,1.3,JAUNE,SOMBRE);garde(B,[(X+.15,-.4,3.1),(X+.15,2.05,3.1),(X-9.,2.05,3.1)],1.05,JAUNE,plinthe=False);garde(B,[(-X-.15,2.05,3.1),(-X-.15,-2.05,3.1),(-X+9.,-2.05,3.1)],1.05,JAUNE,plinthe=False);[b3(B,x-1.5,x+1.5,y-.35,y+.35,3.1,4.15,PE,"xXyYZ",t) for x,y,t in((-9.,.9,CIELP),(1.,-.9,VTENDRE),(9.,.8,CIELP))]
    if not B.loin:
        for z,t in((2.2,ORANGE),(2.35,BLEU),(2.5,JAUNE)): [tub(B,[(a,1.45,z),(b_,1.45,z)],.05,t,PE,5) for a,b_ in((-X+.2,X-.2),)]
        B.pres and [b3(B,x-.03,x+.03,1.2,1.65,2.05,2.12,PE,"xXyYzZ",SOMBRE,c=False) for x in np.arange(-16,17,2.6)];B.pres and [neon(B,x,0,2.85) for x in(-12,-4,4,12)];[bx(B,sols(x,-1.4 if 0 else y,0,a),-.8,.8,-.25,.25,0,1.95,PE,"xXyYZ",t,True) for x,y,a,t in((-3.4,1.38,0,CIELP),(10.6,-1.38,180,VTENDRE))]
def poste(B):
    for k,(x,Y,n_) in enumerate(((-16.8,13.,'t1'),(-5.95,9.,'t2'),(6.05,9.,'t3'),(16.8,13.,'t4'))):       # murs pare-feu
        T=[(6.,8.6,0,3.),(17.6,20.2,0,3.)] if Y>10 else [(7.8,10.2,0,3.)];mur(B,(x,-Y),(x,Y),-.5,4.6,.36,MB if k%2 else BB,MB if k%2 else BB,trous=T);r,L=repere((x,-Y),(x,Y));B.boite(r,-.1,L+.1,4.6,4.75,-.5,.12,PE,"xXyYzZ",JAUNE)
        if not B.loin:
            for rr,f in((r,lambda u:u),(R(r.p(0,0,-.36),r.x,r.y,-r.z) if 0 else R((x-.36,Y,0),(0,-1,0),(0,0,1)),lambda u:L-u)): sale2(B,rr,L,-.2,4.6,k,[(*sorted((f(t[0]),f(t[1]))),0,3) for t in T]);[eh(B,rr,'raies',f((t[0]+t[1])/2),3.2,2.6,.32,.02) for t in T];pan(B,rr,('mort','danger')[k%2],f(L*.5 if Y>10 else L*.2),2.3,(2.,1.)[k%2]);eh(B,rr,n_,f(L*.88),3.4,1.8,.9,.02)
            [B.boite(r,u-.22,u+.22,-.5,4.6,0,.2,MB,"xXyYZ") for u in np.arange(.3,L,4.4) if all(u+.3<t[0] or u-.3>t[1] for t in T)]
    for x,y,a,t,k in((-11.4,-7.4,90,VTENDRE,'t1'),(-11.4,6.4,90,CIELP,'t2'),(.05,-5.6,90,ORANGE,'t3'),(.05,6.6,90,CIELP,'t4'),(11.4,-7.,90,VTENDRE,'t5')): transfo(B,x,y,0,a,t,k)
    for i in range(3): x,y=9.4+i*2.,6.4;b3(B,x-.7,x+.7,y-2.2,y+2.2,-.4,.25,MB);b3(B,x-.55,x+.55,y-1.9,y+1.9,.25,2.3,PE,"xXyYZ",(BL_,CIELP,BL_)[i]);[isol(B,x,y+v,2.3,1.,.16,BRUN) for v in(-1.2,0,1.2)] if not B.loin else None;eh(B,R((x,y-1.91,1.5),(1,0,0),(0,0,1)),'danger',0,0,.6)
    PX=(-11.4,.05,11.4);h=12.4       # trois portiques en treillis, chaines d'isolateurs, cables
    for x in PX:
        for s in(-1,1): treil(B,(x,s*12.7,-.4),(x,s*12.7,h),.85,8,0,JAU if 0 else BLC,.85);b3(B,x-.75,x+.75,s*12.7-.75,s*12.7+.75,-.6,.35,MB);B.pres and B.bloc(SOL,x-.45,x+.45,s*12.7-.45,s*12.7+.45,0,h)
        treil(B,(x,-12.7,h-.3),(x,12.7,h-.3),.8,14,0,BLC,.8);b3(B,x-.42,x+.42,-12.9,12.9,h+.12,h+.2,PE,"xXyYzZ",ROUGE,c=False)
    ys=(-8.,-4.,0.,4.,8.)
    for y in ys:
        for x in PX: B.loin or isol(B,x,y,h-2.1,1.4,.17,(BRUN,CIELP)[int(y)%3==0])
        if not B.loin:
            for a,b_ in zip(PX,PX[1:]): B.cable((a,y,h-2.1),(b_,y,h-2.1),.55,.03)
            B.cable((PX[0],y,h-2.1),(-16.7,y*.8,9.) if 0 else (PX[0]-.1,y*.9,4.2),.05,.025)
    b3(B,-13.,-9.8,-.9,.9,0,2.5,CB,"xXyYZ");b3(B,-13.2,-9.6,-1.1,1.1,2.5,2.65,PE,"xXyYzZ",BL_);eh(B,R((-11.4,-.91,1.4),(1,0,0),(0,0,1)),'danger',0,0,.8)
def conduite(nom):
    Pt=[(x-PL.BAT[nom]['u'],y-PL.BAT[nom]['v']) for x,y in PL.CONDUITE[nom]]
    def f(B):
        r0=1.05;zc=1.22;S_=[0.];[S_.append(S_[-1]+math.dist(a,b_)) for a,b_ in zip(Pt,Pt[1:])]
        def at(s):
            for i in range(len(Pt)-1):
                if s<=S_[i+1]+1e-6: t=(s-S_[i])/(S_[i+1]-S_[i]);return (Pt[i][0]+(Pt[i+1][0]-Pt[i][0])*t,Pt[i][1]+(Pt[i+1][1]-Pt[i][1])*t),((Pt[i+1][0]-Pt[i][0])/(S_[i+1]-S_[i]),(Pt[i+1][1]-Pt[i][1])/(S_[i+1]-S_[i]))
        PO=PORT_[nom];pts=[(*at(0.)[0],zc)];s=0.;ev=sorted([(q,'c') for q in S_[1:-1]]+[(c,(w,h)) for c,w,h in PO],key=lambda e:e[0])
        for c,k in ev:
            if k=='c': pts.append((*at(c)[0],zc))
            else: w,h=k;w=w/2+r0;zz=h+r0;pts+=[(*at(c-w)[0],zc),(*at(c-w)[0],zz),(*at(c+w)[0],zz),(*at(c+w)[0],zc)]
        pts.append((*at(S_[-1])[0],zc));m=TUR if nom[-1]=='a' else ORG;B.tube([V3(*p) for p in pts],r0,m,16 if B.pres else 8,0)
        for p,q in zip(pts,pts[1:]):
            p,q=V3(*p),V3(*q);L=np.linalg.norm(q-p);e=(q-p)/L;hz=abs(e[2])<.5
            if B.pres: 
                if hz: r=R(p,e,N3(np.cross((0,0,1),e)));B.bloc(r,-.6,L+.6,-r0*.9,r0*.9,-r0*.9,r0*.95)
                else: B.bloc(SOL,p[0]-r0*.9,p[0]+r0*.9,p[1]-r0*.9,p[1]+r0*.9,min(p[2],q[2])-r0,max(p[2],q[2])+r0*.9)
            if B.loin: continue
            for u in ([L/2] if L<5 else np.arange(1.6,L-1.,5.)): B.tube([p+e*(u-.12),p+e*(u+.12)],r0+.16,PE,16 if B.pres else 8,JAUNE if nom[-1]=='a' else BL_,True)
            if hz and p[2]<2:
                for u in np.arange(1.,L-.5,4.2): r=R(p+e*u,e,N3(np.cross((0,0,1),e)));B.boite(r,-.3,.3,-1.25,1.25,-zc-.9,-.62,BB,"xXyYZ")
                if L>7: r=R(p+e*(L*.5)+N3(np.cross(e,(0,0,1)))*(r0+.02)*1.,e,(0,0,1));eh(B,r,'eau',0,.1,3.4,.42,.03)
        for c,w,h in PO:             # marches pour passer par-dessus, juste a cote de chaque portique
            pass
    return f
PORT_=dict(conduite_a=[(9.5,3.4,2.7),(25.,3.4,2.7),(39.,3.4,2.7),(57.5,3.4,2.7),(71.,7.4,4.4),(83.5,2.6,2.7)],conduite_b=[(12.,3.4,2.7),(27.,3.4,2.7),(40.5,7.4,4.4),(52.,2.8,2.7)])
F_=dict(tour_a=tour_a,tour_b=tour_b,tour_c=tour_c,turbines=turbines,chaudiere=chaudiere,controle=controle,bureaux=bureaux,atelier=atelier,pompes=pompes,chateau=chateau,citerne_a=citerne(6.2,8.4,ROU,BLC,20,230,1),citerne_b=citerne(5.,6.2,BLC,TUR,200,20,2),garde=garde_h,cantine=cantine,poste=poste,halle=halle,galerie=galerie,conduite_a=conduite('conduite_a'),conduite_b=conduite('conduite_b'))
if __name__=='__main__':
    A=sys.argv[1:];vite='vite' in A;A=[a for a in A if a!='vite']
    for n in F_:
        if A and n not in A: continue
        try:
            F_[n](Kit(3,False,False));P=Paquet();fab(P,'entrepot_ht_'+n,F_[n],4 if vite else 12,plus=dict(battants=BATT[n]) if BATT.get(n) else None);[fab(P,m,VANT[m],6) for m in sorted({q['m'] for q in BATT.get(n,[])})];ecrit(P,'entrepot_ht_'+n)
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-600:],flush=True)
