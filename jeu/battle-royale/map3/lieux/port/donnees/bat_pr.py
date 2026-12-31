"""bat_pr.py : les constructions de PORT-ROUILLE, d'apres plan_pr.py.  py.sh bat_pr.py [vite] [noms] -> pret/entrepot_pr_<nom>"""
from lib_pr import *
from lib_pr import _libres,_p,_v
import plan_pr as PL
rc=PL.rc;EP=.22
_b31=open(PL.S+'equipes/temoin/donnees/bat31.py',encoding='utf8').read()
for _k in('vitres','socle','linteau','murs'): exec('def '+_k+_b31.split('\ndef '+_k)[1].split('\ndef ')[0])
def trou_sol(B,X0,X1,Y0,Y1,z,T,m=W_,mb=None,ep=.24): plancher(B,X0,X1,Y0,Y1,z,ep,m,mb=mb or m,trous=T)
def rail_trou(B,x0,x1,y0,y1,z,ouvert='x',t=JAUNE):
    """a rail round a stair hole, open on one side"""
    P=[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)];garde(B,P,1.05,t,plinthe=False)
def cargo(B):
    X0,X1,Y=-46.,38.,9.;zd=3.2;fo=-2.4;wl=-1.75
    # coque : flancs droits, proue et poupe tendues
    for p,q,T in(((X1,Y),(X0,Y),[(X1+12.2,X1+16.4,0.,2.75)]),((X0,-Y),(X1,-Y),[(66.,67.6,-2.4,-.2)])):
        mur(B,p,q,-6.,wl,.2,ROU,ROU,trous=[(a,b_,-2.4,wl) for a,b_,z,_ in T if z<wl]);mur(B,p,q,wl,zd,.2,TUR,BL2,trous=[(a,b_,max(z,wl),z1) for a,b_,z,z1 in T]);r,L=repere(p,q);B.boite(r,0,L,wl-.03,wl+.13,0,.012,PE,"YZ",BL_);B.boite(r,0,L,zd-.62,zd-.18,0,.05,BLC,"yYZ");B.loin or[B.boite(r,a,min(a+q_,L),wl+.13,zd-.62,0,.012,TU2,"xXYZ") for a,q_ in((3.,5.2),(14.5,3.1),(49.,6.4),(58.,2.6),(70.5,4.4),(79.,5.)) if not any(t_[0]-.4<a+q_ and a<t_[1]+.4 for t_ in T)]
        if not B.loin:
            sale2(B,r,L,wl,zd,3,[(a-.3,b_+.3,z,z1) for a,b_,z,z1 in T]);[sg(B,r,'coule',a,1.4,1.1,3.2,.016) for a in np.arange(3,L,6.7) if not any(t[0]-1<a<t[1]+1 for t in T)]
            for a in np.arange(4.,L,9.3):
                if not any(t[0]-1.2<a<t[1]+1.2 for t in T) and abs(a-L*.62)>9: B.boite(r,a-.5,a+.5,wl+.1,zd-.6,0,.03,TUR,"xXyYZ")
        es(B,r,'halvard',(26. if p[0]<0 else 30.),1.3,14.,1.75,.03)
        T_=[(X1-26.,X1-28.4)] if p[0]>0 else []
        for a,b_ in _libres(L,[(X1-28.4,X1-26.),(X1-(-26.),X1-(-28.))] if p[0]>0 else [(66.,67.6)]): B.boite(r,a,b_,zd,zd+1.0,-.1,.0,TU2,"xXzZ");B.boite(r,a,b_,zd+1.0,zd+1.07,-.17,.07,PE,"xXyYzZ",ORANGE);B.pres and B.bloc(r,a,b_,zd,zd+1.07,-.12,.02)
    def bout(xa,xb,zt,k):
        n=9 if B.pres else 5;w=lambda f,h:Y*max(0.,1-(f*(1.0 if h>.5 else 1.12)))**.55 if f<1 else 0.
        for g in(1,-1):
            for i in range(n):
                f0,f1=(i/n)**.8,((i+1)/n)**.8
                for za,zb,ha,hb,m,t in((-6.,wl,0.,.3,ROU,0),(wl,zt,.3,1.,TU2,0),(zt,zt+1.05,1.,1.05,BLC,0)):
                    def P(f,z,h): return (xa+(xb-xa)*f*(1-.10*(1-h)*k),g*(w(f,h)),z)
                    quad(B,[P(f0,za,ha),P(f1,za,ha),P(f1,zb,hb),P(f0,zb,hb)],((xb-xa)*(.25+f0),g*4.,0),m,t,bute=True)
                    if zb>zt: quad(B,[P(f0,za,ha),P(f1,za,ha),P(f1,zb,hb),P(f0,zb,hb)],(-(xb-xa)*(.25+f0),-g*4.,0),TUR,t,bute=True)
        A=[(xa+(xb-xa)*(i/n)**.8,w((i/n)**.8,1.)) for i in range(n+1)];C=[(x,-y) for x,y in A]+[(x,y) for x,y in A[::-1]];C=net(C);C=C if sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(C,C[1:]+C[:1]))>0 else C[::-1];dalle_poly(B,C,zt,.2,(),PON,PON)
    bout(X1,52.,5.6,1.);bout(X0,-52.,zd,.6);mur(B,(X1,-Y),(X1,Y),zd,5.6,.15,BLC,BLC) if 0 else None;b3(B,X1-.02,X1+.12,-Y,Y,zd,5.6,BLC,"xXzY")
    B.escalier((X1-3.4,-5.6,zd),(1,0),3.3,2.4,1.3,JAUNE,SOMBRE);B.escalier((X1-3.4,5.6,zd),(1,0),3.3,2.4,1.3,JAUNE,SOMBRE);garde(B,[(X1+.1,-4.9,5.6),(X1+.1,4.9,5.6)],1.05,BL_,plinthe=False)
    # pont, cales
    h1,h2=(-25.,3.,-5.4,5.4),(10.,34.,-5.4,5.4);T=[h1,h2,(-25.95,-21.2,-8.72,-7.15)];trou_sol(B,X0,X1,-Y+.05,Y-.05,zd,T,VRT,BLC,.22)
    trou_sol(B,-28.,X1,-Y+.2,Y-.2,fo,(),PON,None,.3);trou_sol(B,-28.,-7.,-Y+.2,Y-.2,0.,(),PON,BLC,.2)     # fond et entrepont
    for x0,x1,y0,y1 in(h1,h2):
        for a,b_,c,d in(*(((x0-.15,x1+.15,y0-.15,y0),) if x0<0 else ((x0-.15,28.3,y0-.15,y0),(29.65,x1+.15,y0-.15,y0))),(x0-.15,x1+.15,y1,y1+.15),(x0-.15,x0,y0,y1),(x1,x1+.15,y0,y1)): b3(B,a,b_,c,d,zd-.25,zd+.85,JAU,"xXyYzZ")
    quatre_=lambda *a,**k:murs4(B,*a,**k)
    for x,s in((-28.,1),(4.,1),(9.,1),(X1,1)):
        p,q=(x,-Y+.2),(x,Y-.2);mur(B,p,q,fo,zd-.2,.16,BLC,BLC,trous=[(7.7,9.7,fo,fo+2.3)] if x in(4.,9.) else [])
        if x in(4.,9.) and not B.loin: r,_=repere(p,q);es(B,r,'raies',8.7,.12,2.2,.24,.02)
    B.escalier((-3.0,6.6,fo),(-1,0),4.0,2.4,1.3,JAUNE,SOMBRE);garde(B,[(-7.05,5.9,0),(-7.05,-8.6,0)],1.05,JAUNE,plinthe=False);garde(B,[(-7.05,8.7,0),(-7.05,7.3,0)],1.05,JAUNE,plinthe=False)
    B.escalier((-21.1,-7.95,0),(-1,0),4.8,3.2,1.35,JAUNE,SOMBRE);garde(B,[(-25.9,-7.05,zd),(-21.1,-7.05,zd),(-21.1,-8.7,zd)],1.05,JAUNE,plinthe=False)
    # cale 2 : escalier jusqu'au pont, panneaux a demi fermes, passerelle
    zig(B,29.6,-4.6,fo,zd,4,2.2,1.35,JAUNE,SOMBRE,True);b3(B,28.3,29.65,-5.6,-5.2,zd-.12,zd,PE,'xXyYzZ',JAUNE)
    for i,(a,b_) in enumerate(((10.2,14.),(14.1,17.9),(18.,21.8))): b3(B,a,b_,-5.6,5.6,zd+.86,zd+1.12,JAU,"xXyYzZ");B.loin or[b3(B,a+.1,b_-.1,y,y+.12,zd+1.12,zd+1.2,JAU,c=False) for y in(-4.,-1.4,1.4,4.)]
    b3(B,22.,25.8,-5.6,5.6,zd+1.14,zd+1.4,JAU,"xXyYzZ") if 0 else None
    # mats de charge
    for x in(-26.9,6.4): tub(B,[(x,0,zd),(x,0,zd+11.)],.32,0,ORG,12,True);b3(B,x-.12,x+.12,-3.4,3.4,zd+9.6,zd+9.9,ORG,"xXyYzZ");[tub(B,[(x+.3,s*3.1,zd+1.3),(x+(11. if x<0 else 9.),s*4.4,zd+9.2)],.12,0,ORG,7) for s in(-1,1)];B.pres and [B.cable((x,s*3.2,zd+9.8),(x+(11. if x<0 else 9.),s*4.4,zd+9.2),.1,.02) for s in(-1,1)];b3(B,x-.9,x+.9,-1.3,1.3,zd,zd+1.1,BLC)
    # chateau : trois niveaux et le toit
    a0,a1,c=-45.,-30.,7.2;z=[3.2,6.2,9.2,12.2];sx,sy=-43.0,-.55;LL=2.1;hole=(sx-.05,sx+LL+1.3,sy-.74,sy+2.2)
    F0=dict(e=[(-5.6,-4.4,z[0],z[0]+2.2),(4.4,5.6,z[0],z[0]+2.2),(-2.6,-.6,z[0]+1.,z[0]+2.1),(.6,2.6,z[0]+1.,z[0]+2.1)],w=[(-6.3,-5.0,z[0],z[0]+2.2)],n=[(-43,-41.6,z[0]+1.1,z[0]+2.),(-38,-36.6,z[0]+1.1,z[0]+2.),(-34,-32.8,z[0],z[0]+2.2)],s=[(-42,-40.6,z[0]+1.1,z[0]+2.),(-36,-34.6,z[0]+1.1,z[0]+2.)])
    F1=dict(e=[(-6,-4.2,z[1]+.95,z[1]+2.1),(-1,1,z[1]+.95,z[1]+2.1,'o'),(4.2,6,z[1]+.95,z[1]+2.1)],w=[(4.6,5.9,z[1],z[1]+2.2)],n=[(-42,-40.5,z[1]+1.,z[1]+2.),(-35,-33.5,z[1]+1.,z[1]+2.,'o')],s=[(-40.6,-39,z[1]+1.,z[1]+2.),(-34.6,-33,z[1]+1.,z[1]+2.)])
    F2=dict(e=[(-6.6,-4.6,z[2]+1.,z[2]+2.3),(-4.3,-2.3,z[2]+1.,z[2]+2.3),(-2.,2.,z[2]+1.,z[2]+2.3,'v'),(2.3,4.3,z[2]+1.,z[2]+2.3),(4.6,6.6,z[2]+1.,z[2]+2.3)],n=[(-33,-31.7,z[2],z[2]+2.2),(-37,-34.4,z[2]+1.,z[2]+2.3)],s=[(-33,-31.7,z[2],z[2]+2.2),(-37,-34.4,z[2]+1.,z[2]+2.3)],w=[(3.4,4.7,z[2],z[2]+2.2),(-5,-2.6,z[2]+1.,z[2]+2.2)])
    murs4(B,a0,a1,-c,c,z[0],z[1]-.2,F0,BLC,BLC,.14,tf=MACHINE and SOMBRE,g=1,volet=None);murs4(B,a0,a1,-c,c,z[1],z[2]-.2,F1,BL2,BLC,.14,tf=SOMBRE,g=2);r=murs4(B,a0,a1,-c,c,z[2],z[3]-.2,F2,BLC,BLC,.14,tf=SOMBRE,g=3,hab=False)
    trou_sol(B,a0-1.4,a1,-c-1.6,c+1.6,z[1],[hole],PON,BLC,.2);[B.boite(repere(p_,q_)[0],0,math.dist(p_,q_),z[1]-.24,z[1]+.02,0,.03,MAR,"xXyYZ") for X_,Y_,x_,y_ in((a0-1.4,a1,-c-1.6,c+1.6),) for P_ in([(X_,x_),(Y_,x_),(Y_,y_),(X_,y_)],) for p_,q_ in zip(P_,P_[1:]+P_[:1])];trou_sol(B,a0-1.4,a1+1.5,-c-1.8,c+1.8,z[2],[hole],PON,BLC,.2);[B.boite(repere(p_,q_)[0],0,math.dist(p_,q_),z[2]-.24,z[2]+.02,0,.03,MAR,"xXyYZ") for X_,Y_,x_,y_ in((a0-1.4,a1+1.5,-c-1.8,c+1.8),) for P_ in([(X_,x_),(Y_,x_),(Y_,y_),(X_,y_)],) for p_,q_ in zip(P_,P_[1:]+P_[:1])];trou_sol(B,a0-.2,a1+.4,-c-.3,c+.3,z[3],[hole],VRT,ORG,.2)
    for k in(0,1,2): zig(B,sx,sy,z[k],z[k+1],2,LL,1.35,BL_,SOMBRE,False,1.2);garde(B,[(sx-.05,sy+.7,z[k+1]),(sx-.05,sy-.74,z[k+1])] if k==2 else [(sx+LL+1.3,sy-.74,z[k+1]),(sx+LL+1.3,sy+2.2,z[k+1])],1.05,BL_,plinthe=False);garde(B,[(sx-.05,sy+2.22,z[k+1]),(sx+LL+1.3,sy+2.22,z[k+1])],1.05,BL_,plinthe=False);garde(B,[(sx-.05,sy-.76,z[k+1]),(sx+LL+1.3,sy-.76,z[k+1])],1.05,BL_,plinthe=False)
    garde(B,[(a1,-c-1.55,z[1]),(a0-1.35,-c-1.55,z[1]),(a0-1.35,1.2,z[1])],1.05,BL_,plinthe=False);garde(B,[(a0-1.35,3.4,z[1]),(a0-1.35,c+1.55,z[1]),(a1,c+1.55,z[1])],1.05,BL_,plinthe=False);garde(B,[(a0-1.35,c+1.75,z[2]),(a1+1.45,c+1.75,z[2]),(a1+1.45,-c-1.75,z[2]),(a0-1.35,-c-1.75,z[2]),(a0-1.35,c-3.,z[2])],1.05,BL_,plinthe=False);garde(B,[(a0-.1,-c-.2,z[3]),(a1+.3,-c-.2,z[3]),(a1+.3,c+.2,z[3]),(a0-.1,c+.2,z[3]),(a0-.1,-c-.2,z[3])],1.05,BL_,plinthe=False)
    B.escalier((-47.2,-3.2,z[0]),(0,1),4.4,3.,1.35,JAUNE,SOMBRE);B.tablier(-47.9,1.2,-46.3,3.4,z[1],LM);garde(B,[(-47.85,1.25,z[1]),(-47.85,3.35,z[1]),(-46.4,3.35,z[1])],1.05,JAUNE,plinthe=False);B.escalier((-46.95,3.4,z[1]) if 0 else (-47.,1.2,z[1]),(0,1),4.4,3.,1.05,JAUNE,SOMBRE) if 0 else zig(B,-0.,0,0,0.01,0,1.) if 0 else None
    B.loin or quad(B,[(a0+.15,-c+.15,z[0]+.012),(a1-.15,-c+.15,z[0]+.012),(a1-.15,c-.15,z[0]+.012),(a0+.15,c-.15,z[0]+.012)],(0,0,1),'ind_vt_carreau')
    # dedans : table, couchettes, timonerie
    if B.pres:
        tab(B,-33.4,4.4,z[0],0,ROUGE,2.2);meuble(B,-38.,6.7,z[0],0,BLEU);cuisine(B,-38.,-6.6,z[0],180,CIELP);mur(B,(-37.,-c+.1),(-37.,-2.),z[0],z[1]-.2,.1,BLC,BLC,trous=[(1.5,2.8,z[0],z[0]+2.2)]);canape(B,-32.,-1.5,z[0],90,BLEU)
        [lit(B,x,-5.9,z[1],0,t) for x,t in((-42.,ROUGE),(-38.6,BLEU),(-34.,VERT))];mur(B,(-40.4,-c+.1),(-40.4,-2.8),z[1],z[2]-.2,.1,BLC,BLC);mur(B,(-36.4,-c+.1),(-36.4,-3.2),z[1],z[2]-.2,.1,BLC,BLC);meuble(B,-33.,6.7,z[1],0,ROUGE);bureau(B,-37.,5.9,z[1],0,BLEU);casiers(B,-41.,6.8,z[1],0) if 0 else None
        b3(B,-31.4,-30.7,-5.6,5.6,z[2],z[2]+.95,PE,"xXyYZ",VERT);B.tour((-32.3,0,z[2]),[(.12,0),(.1,.95)],W_,8);B.tube([V3(-32.3,.42*math.cos(a),z[2]+1.05+.42*math.sin(a)) for a in np.linspace(0,6.284,15)],.035,W_,6);tab(B,-38.,4.6,z[2],0,BLEU,1.8,0);chaise_(B,-33.4,2.6,z[2],100,ROUGE);chaise_(B,-33.4,-2.8,z[2],80,ROUGE);[B.lampes.append((x,y,zz,(1.6,1.25,.85),8.,False)) for x,y in((-37,4),(-37,-4.5)) for zz in(z[0]+2.4,z[1]+2.4,z[2]+2.4)];[B.lampes.append((x,y,-.7+dz,(1.8,1.35,.9),10.,False)) for x,y,dz in((-20,0,3.),(-15,5,0),(-24,-4,0),(6.5,0,0),(14,4,2.4),(14,-5,2.4),(20,6,0))]
        enseigne(B,r['e'],'halvard',c,z[2]+2.62,5.6)
    # cheminee, mat radar, treuils, feu
    b3(B,-41.,-38.,3.2,6.0,z[3],z[3]+3.6,ROU);b3(B,-41.05,-37.95,3.15,6.05,z[3]+1.7,z[3]+2.6,BLC,c=False);tub(B,[(-39.5,4.6,z[3]+3.6),(-39.7,4.6,z[3]+4.8)],.45,SOMBRE);tub(B,[(-33.,0,z[3]),(-33.,0,z[3]+5.6)],.14,BL_,col=True);tub(B,[(-33.,-1.6,z[3]+4.2),(-33.,1.6,z[3]+4.2)],.07,BL_);b3(B,-33.15,-32.85,-1.2,1.2,z[3]+3.0,z[3]+3.2,PE,"xXyYzZ",ORANGE,False);b3(B,-36.,-34.,-6.,-4.,z[3],z[3]+1.1,BLC)
    for x,y in((43.,2.8),(43.,-2.8)): b3(B,x-.9,x+.9,y-.7,y+.7,5.6,5.85,PE,"xXyYZ",SOMBRE);B.loin or B.tube([V3(x,y-.8,6.2),V3(x,y+.8,6.2)],.42,PE,12,VERT,True);B.bloc(SOL,x-.9,x+.9,y-.8,y+.8,5.6,6.6)
    tub(B,[(48.5,0,5.6),(48.5,0,10.6)],.12,BL_,col=True);b3(B,39.5,41.,-1.,1.,5.6,6.7,WC);[b3(B,x,x+1.6,y-.6,y+.6,zd,zd+1.0,m) for x,y,m in((-47.6-1.6,5.,WC),(4.6,-7.6,BLC),(7.,7.4,WC),(35.5,0.,BLC),(-1.,7.4,WC))]
    # acces : la rampe de la porte, l'echelle de coupee, la planche de poupe, la marche cote large
    r,_=repere((X1,Y),(X0,Y));B.boite(R((-14.3,Y,0),(1,0,0),(0,0,1)) if 0 else SOL,-16.4,-12.2,Y-.1,12.9,-.16,.03,TO if 0 else PON,"xXyYzZ");B.pres and B.bloc(SOL,-16.4,-12.2,Y-.3,12.9,-.16,.03);garde(B,[(-16.35,Y+.1,.03),(-16.35,12.4,.03)],1.,JAUNE,plinthe=False);garde(B,[(-12.25,Y+.1,.03),(-12.25,12.4,.03)],1.,JAUNE,plinthe=False)
    B.tablier(9.6,Y-.02,12.1,Y+1.35,zd,LM);garde(B,[(9.65,Y+.1,zd),(9.65,Y+1.3,zd),(12.05,Y+1.3,zd)],1.05,BL_,plinthe=False);B.escalier((16.9,Y+.7,.15),(-1,0),4.8,zd-.15,1.35,BL_,SOMBRE);b3(B,16.6,18.6,Y+.1,13.2,-.06,.16,PON,"xXyYzZ")
    B.escalier((-27.2,12.6,.1),(0,-1),3.7,zd+.0,1.15,JAUNE,SOMBRE) if 0 else (b3(B,-27.95,-26.05,Y-.1,Y+.5,zd-.14,zd,PON,"xXyYzZ"),B.escalier((-22.2,Y+1.1,.15),(-1,0),3.9,zd-.15,1.35,JAUNE,SOMBRE),B.tablier(-28.,Y+.4,-26.1,Y+1.7,zd,LM),garde(B,[(-27.95,Y+.4,zd),(-27.95,Y+1.65,zd),(-26.1,Y+1.65,zd)],1.05,JAUNE,plinthe=False),b3(B,-22.5,-20.6,Y+.4,13.2,-.06,.16,PON,"xXyYzZ"))
    B.tablier(19.6,-Y-1.5,22.,-Y+.05,fo,LM);B.escalier((17.,-Y-.8,-4.6),(1,0),2.7,2.2,1.35,JAUNE,SOMBRE);tub(B,[(22.,-Y-1.45,-6),(22.,-Y-1.45,fo+1.)],.08,JAUNE)
_l=lambda *a:_libres(*a)
def rails(B,x,y0,y1): [b3(B,x-1.2,x+1.2,y-.35,y+.35,0,.0,PE) for y in()]
def bogie(B,x,y,t=SOMBRE):
    b3(B,x-1.6,x+1.6,y-.42,y+.42,.55,1.15,PE,"xXyYzZ",t);B.loin or[B.tube([V3(x+a,y-.22,.42),V3(x+a,y+.22,.42)],.4,PE,14 if B.pres else 7,GRIS,True) for a in(-1.1,-.3,.5,1.2)];B.pres and(b3(B,x-1.9,x-1.6,y-.3,y+.3,.4,1.,PE,"xXyYZ",JAUNE,False),B.bloc(SOL,x-1.7,x+1.7,y-.42,y+.42,0,1.15))
def grue_a(B):
    """the quay crane one climbs: legs, stair, machine deck, walk along the boom"""
    X,Y=6.,8.;zp=18.;t=ORANGE;m=ORG
    for x in(-X,X):
        for y in(-Y,Y): bogie(B,x,y);b3(B,x-.4,x+.4,y-.45,y+.45,1.15,zp-1.,m,"xXyY")
        b3(B,x-.35,x+.35,-Y,Y,12.4,13.3,m,"xXyYzZ");tub(B,[(x,-Y,4.2),(x,Y,12.2)],.16,0,m);b3(B,x-.45,x+.45,-Y-.6,Y+4.6,zp-1.05,zp-.12,m,"xXyYzZ")
    for y in(-Y,Y): b3(B,-X,X,y-.4,y+.4,zp-1.9,zp-1.,m,"xXyYzZ");b3(B,-X,X,y-.35,y+.35,3.6,4.3,m,"xXyYzZ")
    r=R((0,-Y-.4,0),(1,0,0),(0,0,1));enseigne(B,r,'q1',0,3.95,1.3);enseigne(B,R((0,Y+.4,0),(-1,0,0),(0,0,1)),'q1',0,3.95,1.3);enseigne(B,R((0,-Y-.4,0),(1,0,0),(0,0,1)),'port',0,zp-1.4,6.4)
    zig(B,-2.,Y+1.5,.0,zp,6,4.,1.35,JAUNE,SOMBRE,True);tour_z(B,-2.,Y+1.5,0,zp,6,4.);trou_sol(B,-X-.8,-3.05,-Y-.8,Y+4.4,zp,(),LM,PE,.14);trou_sol(B,-3.05,X+.8,-Y-.8,Y+.9,zp,(),LM,PE,.14)
    garde(B,[(-3.1,Y+4.3,zp),(-X-.75,Y+4.3,zp),(-X-.75,-Y-.75,zp),(-1.5,-Y-.75,zp)],1.05,JAUNE,plinthe=False);garde(B,[(1.5,-Y-.75,zp),(X+.75,-Y-.75,zp),(X+.75,Y+.85,zp),(-1.9,Y+.85,zp)],1.05,JAUNE,plinthe=False)
    murs4(B,1.,6.2,-2.,5.4,zp,zp+3.,dict(w=[(-1.2,.0,zp,zp+2.2),(2.6,4.2,zp+1.,zp+2.1)],s=[(3.,4.6,zp+1.,zp+2.1)],n=[(2.,3.2,zp,zp+2.2)],e=[(0.,3.,zp+1.,zp+2.1,'o')]),BLC,BLC,.12,tf=ORANGE,g=4);b3(B,.8,6.4,-2.2,5.6,zp+3.,zp+3.15,PE,"xXyYzZ",ORANGE);B.loin or(b3(B,3.4,5.2,.6,3.6,zp,zp+1.35,PE,"xXyYZ",VERT),B.lampes.append((3.,1.,zp+2.6,(1.8,1.3,.8),9.,False)))
    # la fleche au-dessus du navire et sa passerelle
    for x in(-1.35,1.35): b3(B,x-.22,x+.22,-36.,Y+.4,zp-1.0,zp+.0,m,"xXyYzZ");B.loin or[b3(B,x-.25,x+.25,y,y+.1,zp-1.05,zp+.02,m,"xXyYz",c=False) for y in np.arange(-35,8,3.)]
    trou_sol(B,-1.15,1.15,-36.,-Y-.75,zp,(),GR,PE,.08);garde(B,[(-1.3,-Y-.8,zp),(-1.3,-35.9,zp),(1.3,-35.9,zp),(1.3,-Y-.8,zp)],1.05,JAUNE,plinthe=False)
    tub(B,[(-1.2,-Y,zp),(0,-Y+1.4,zp+10.)],.22,0,m);tub(B,[(1.2,-Y,zp),(0,-Y+1.4,zp+10.)],.22,0,m);tub(B,[(0,Y,zp),(0,-Y+1.4,zp+10.)],.2,0,m)
    for x in(-1.35,1.35): [tub(B,[(0,-Y+1.4,zp+9.9),(x,y,zp)],.06,SOMBRE) for y in(-34.,-21.)]
    b3(B,-1.6,1.6,-19.6,-17.6,zp-1.5,zp-1.05,PE,"xXyYzZ",SOMBRE);[tub(B,[(x,-18.6,zp-1.5),(x*.8,-18.6,8.6)],.03,NOIR) for x in(-1.2,1.2)];b3(B,-3.,3.,-19.6,-17.6,8.1,8.6,PT['creme'],"xXyYzZ")
    murs4(B,1.9,3.9,-15.8,-13.4,zp-2.6,zp-.4,dict(s=[(2.1,3.7,zp-2.,zp-.8)],e=[(-15.4,-13.8,zp-2.,zp-.8)],w=[(-15.4,-13.8,zp-2.,zp-.8)]),PT['orange'],BLC,.08,tf=SOMBRE,hab=False);b3(B,1.8,4.,-15.9,-13.3,zp-2.7,zp-2.6,PE,"xXyYzZ",SOMBRE);b3(B,1.8,4.,-15.9,-13.3,zp-.4,zp-.3,PE,"xXyYzZ",ORANGE)
def grue_b(B):
    """a luffing jib crane on four splayed legs"""
    z=6.;m=MAR
    for x in(-4,4):
        for y in(-4,4): bogie(B,x,y,SOMBRE);tub(B,[(x,y,1.1),(x*.62,y*.62,z-.6)],.34,0,m,8,True)
    trou_sol(B,-3.8,3.8,-3.8,3.8,z,(),LM,PE,.3);b3(B,-3.85,3.85,-3.85,3.85,z-.8,z-.3,m,"xXyYzZ");zig(B,-1.6,4.9,0,z,2,3.8,1.35,JAUNE,SOMBRE,True);tour_z(B,-1.6,4.9,0,z,2,3.8);trou_sol(B,-3.5,-.9,3.75,4.3,z,(),LM,PE,.14);garde(B,[(-.9,4.25,z),(-.9,3.75,z),(3.75,3.75,z),(3.75,-3.75,z),(-3.75,-3.75,z),(-3.75,3.75,z),(-3.5,3.75,z),(-3.5,4.25,z)],1.05,JAUNE,plinthe=False)
    B.tour((0,0,z),[(1.5,0),(1.5,.5),(1.2,.55)],PE,18 if B.pres else 9,SOMBRE)
    def haut(K):
        T=dict(e=[(-1.1,-.1,.95,2.1),(.1,1.1,.95,2.1)],n=[(1.2,2.2,.95,2.1)],s=[(-2.6,-1.5,0,2.15)],w=[(-.8,.8,1.,2.)]);murs4(K,-3.2,2.6,-1.5,1.5,0,2.7,T,BLC,BLC,.1,tf=BLEU,g=2);trou_sol(K,-3.3,2.7,-1.6,1.6,.02,(),LM,PE,.2);b3(K,-3.4,2.8,-1.7,1.7,2.7,2.85,PE,"xXyYzZ",BLEU);b3(K,-4.6,-3.2,-1.4,1.4,.1,1.9,BB)
        for y in(-1.1,1.1): tub(K,[(-1.4,y,2.8),(-.6,0,8.6)],.16,0,m);tub(K,[(-3.,y,2.8),(-.6,0,8.6)],.12,0,m)
        treil(K,(2.3,0,1.),(18.6,0,20.4),1.3,14,0,m);[tub(K,[(-.6,y,8.5),(18.4,y,20.2)],.04,NOIR) for y in(-.2,.2)];K.pres and K.tour((18.7,0,20.4),[(.01,-.5),(.5,-.35),(.5,.35),(.01,.5)],PE,12,SOMBRE);tub(K,[(18.9,0,20.3),(18.9,0,9.4)],.035,NOIR);b3(K,18.5,19.3,-.25,.25,8.2,9.4,PE,"xXyYzZ",JAUNE);tub(K,[(18.9,0,8.2),(18.9,.3,7.8),(18.9,0,7.5),(18.9,-.25,7.7)],.07,SOMBRE);enseigne(K,R((0,-1.5,0),(1,0,0),(0,0,1)),'q2',.6,1.5,1.2)
    pose(B,haut,0,0,z+.55,-112);b3(B,-2.1,-1.,-2.6,-1.4,z,z+.3,WC)
def hangar(B):
    X,Y,z0,he,hr=18.,10.5,.1,8.2,8.6;z1=4.3;pi_=[(-11.,-7.),(-2.,-.0)]
    T=dict(s=[(6.5,11.,z0,4.2),(24.5,29.5,z0,4.4),(1.2,5.,5.4,7.2),(12.6,16.8,5.4,7.2),(18.2,22.6,5.4,7.2),(31.,35.,5.4,7.2)],e=[(5.2,7.,z0,2.3),(9.,14.,5.4,7.2)],n=[(16.,20.,z0,4.),(2.,6.,5.4,7.2),(8.,13.4,5.4,7.2),(22.,27.,5.4,7.2),(29.6,31.,z1,z1+2.25)],w=[(6.8,8.4,z0,2.3),(2.,5.4,5.4,7.2),(11.,15.,5.4,7.2)])
    r=murs(B,X,Y,z0,he,T,BL2,PT['creme'],g=2,soc=1.,ty=0,prof="tole",tj=ORANGE);[B.boite(r[c],0,2*(X if c in'sn' else Y),4.62,5.02,.0,.09,PT['orange'],"yYZ") for c in'sewn' if 1]
    plancher(B,-X+.05,X-.05,-Y+.05,Y-.05,z0,.3,MS);[B.boite(r[c],a,b_,-.4,z0,-.3,.9,QUA,"xXYZ") for c,a,b_ in(('s',6.5,11.),('s',24.5,29.5),('n',16.,20.))];[B.bute([r[c].p(a,z0,0),r[c].p(b_,z0,0),r[c].p(b_,-.12,1.6),r[c].p(a,-.12,1.6)][::-1]) for c,a,b_ in(('s',6.5,11.),('s',24.5,29.5),('n',16.,20.),('e',5.2,7.),('w',6.8,8.4))]
    B.vantail(r['s'],3.6,6.4,.15,4.3,TU2,0,SOMBRE,z=.16);B.vantail(r['s'],21.4,24.4,.15,4.5,TU2,0,SOMBRE,z=.16);B.vantail(r['n'],20.1,22.9,.15,4.1,TUR,0,SOMBRE,z=.16)
    # etage en U, poteaux, deux escaliers, celui du toit
    e1=(-13.4,-8.5,-3.4,-1.0);trou_sol(B,-X+.3,-4.,-Y+.3,Y-.3,z1,[(-15.6,-11.1,-1.85,1.1)],W_,PE,.22);trou_sol(B,-4.,X-.3,5.6,Y-.3,z1,(),W_,PE,.22);zig(B,-15.5,-1.1,z0,z1,2,3.,1.35,JAUNE,SOMBRE,False);B.tablier(-12.5,-1.65,-11.4,.65,(z0+z1)/2,LM) if 0 else None
    B.escalier((9.6,4.6,z0),(1,0),5.6,z1-z0,1.35,JAUNE,SOMBRE);B.tablier(15.2,3.95,16.6,5.6,z1,LM);garde(B,[(16.55,3.98,z1),(16.55,5.5,z1)],1.05,JAUNE,plinthe=False);garde(B,[(15.2,5.65,z1),(-3.95,5.65,z1),(-3.95,-Y+.4,z1)],1.05,JAUNE,plinthe=False);garde(B,[(-15.6,1.12,z1),(-11.05,1.12,z1),(-11.05,-1.87,z1),(-15.6,-1.87,z1)],1.05,JAUNE,plinthe=False)
    for x in(-17.4,-11.,-4.2,3.,10.,17.4):
        for y in(-9.9,-3.4,5.8,9.9):
            if (x>-4 and y==-3.4): continue
            b3(B,x-.12,x+.12,y-.12,y+.12,z0,he if abs(y)>9 or y==5.8 or y==-3.4 else z1,PE,"xXyY",TUR and VERT)
        B.loin or(treil(B,(x,-Y+.3,he-.5),(x,Y-.3,he-.5),.3,10,VERT,PE,.7))
    # toit en terrasse de tole : lanterneaux, garde-corps, escalier dehors
    trou_sol(B,-X-.3,X+.3,-Y-.3,Y+.3,hr,(),MAR,PT['creme'],.3);[(b3(B,x-2.2,x+2.2,-6.,3.,hr,hr+.5,BL2,"xXyY"),[quad(B,[(x+s*2.2,-6,hr+.5),(x+s*2.2,3,hr+.5),(x,3,hr+1.5),(x,-6,hr+1.5)],(s*.4,0,1),MT if s>0 else VE,bute=True) for s in(-1,1)],[quad(B,[(x-2.2,y,hr+.5),(x+2.2,y,hr+.5),(x,y,hr+1.5)][::g],(0,-g,0),BL2) if 0 else B.tri(BLC,np.array([(x-2.2,y,hr+.5),(x+2.2,y,hr+.5),(x,y,hr+1.5)][::-g]),V3(0,g,0),np.array([(0,0),(1.4,0),(.7,.3)]),0) for y,g in((-6.,-1),(3.,1))]) for x in(-11.,0.,11.)]
    for p,q in(((-X-.2,-Y-.2),(X+.2,-Y-.2)),((X+.2,-Y-.2),(X+.2,Y+.2)),((X+.2,Y+.2),(-11.6,Y+.2)),((-14.6,Y+.2),(-X-.2,Y+.2)),((-X-.2,Y+.2),(-X-.2,-Y-.2))): rr,l=repere(p,q);B.boite(rr,0,l,hr-.5,hr+.75,-.14,.04,PT['orange'],"xXyYzZ");B.pres and B.bloc(rr,0,l,hr,hr+.75,-.14,.04)
    pose(B,lambda K:(zig(K,0,0,0,z1,2,3.2,1.35,JAUNE,SOMBRE,True),zig(K,0,0,z1,hr,2,3.2,1.35,JAUNE,SOMBRE,True),tour_z(K,0,0,-.3,hr,2,3.2)),-11.7,Y+1.0,0,0);B.tablier(-13.,Y+.0,-11.7,Y+1.,z1,LM);B.tablier(-13.,Y+.0,-11.7,Y+1.,hr,LM)
    enseigne(B,r['s'],'h4',17.6,5.0 if 0 else 6.2,4.6,.12) if 0 else enseigne(B,r['s'],'h4',17.8,3.4,5.);enseigne(B,r['e'],'h4',3.,5.8,3.6);enseigne(B,r['n'],'q3',26.,3.,1.6)
    if B.pres:
        for x in(-1.,5.): rack(B,x,1.2,z0,0,5.4,1.05,haut=3.6,niv=(.12,1.75),tl=ORANGE)
        rack(B,10.5,-5.6,z0,90,5.4,1.05,haut=3.6,niv=(.12,1.75),tl=ORANGE);bureau(B,-14.,7.,z1,0,BLEU);bureau(B,-8.,7.,z1,0,VERT);meuble(B,-5.,-8.,z1,90,ROUGE);meuble(B,2.,9.8,z1,0,BLEU,2.6);mur(B,(-9.,3.2),(-9.,Y-.3),z1,z1+2.8,.12,BLC,BLC,trous=[(1.2,2.5,z1,z1+2.2)])
        for f,x,y,z,a in((lambda K:casiers_(K),-14.,-7.,z1,4),(lambda K:caisses_(K,1),6.5,8.2,z1,92),(lambda K:cordages(K),12.,8.4,z1,0),(lambda K:caisses_(K),-15.,4.6,z0,88),(lambda K:bobines3(K),2.6,-6.4,z0,6),(lambda K:filets(K,1),-6.4,-8.4,z0,4),(lambda K:fenwick(K),14.6,1.2,z0,215),(lambda K:casiers_(K,3),14.8,8.6,z0,0)): pose(B,f,x,y,z,a)
        [B.lampe(x,y,he-.4,he-2.2,VERT,3.0,port=15.) for x in(-11,2,12) for y in(-5,)];[B.lampe(x,2.4,z1-.1,z1-.7,VERT,1.9,.24,9.) for x in(-9,)];[B.lampe(x,8.,he-.4,he-1.6,VERT,2.,.24,9.) for x in(-12,2)]
        for q in((-9.3,-10.3,-9.3,10.),(4.,-10.3,4.,-2.)): B.ligne(*q,z0+.012,.1,"jaune")
from kit_pr import casiers_,caisses_,cordages,filets,bobines3,fenwick,etal
def criee(B):
    X,Y,z0,z1,zr=14.,7.5,.15,4.2,8.;A=[(-12.6,-9.4),(-8.4,-5.2),(-3.2,3.2),(5.2,8.4),(9.4,12.6)]
    T=dict(s=[(a,b_,z0,3.1,'v') for a,b_ in A],n=[(-12.,-9.6,1.2,2.8),(-6.,-3.6,1.2,2.8),(1.4,6.6,z0,3.),(9.,11.6,1.2,2.8)],e=[(.6,3.4,z0,2.9),(-5.,-2.6,1.2,2.8)],w=[(-1.6,1.6,z0,2.9)]);r=murs4(B,-X,X,-Y,Y,z0,z1-.1,T,CR['corail'],CR['blanc'],.26,tf=BLEU,g=1,soc=.9)
    F=dict(s=[(x-.9,x+.9,z1+.9,z1+2.3) for x in(-11,-6.8,-2.2,2.2,6.8,11)],n=[(x-.9,x+.9,z1+.9,z1+2.3) for x in(-10.,-4.,2.)]+[(8.,9.3,z1,z1+2.2)],e=[(-5,-3.2,z1+.9,z1+2.3),(1,3,z1+.9,z1+2.3,'o')],w=[(-1,1,z1+.9,z1+2.3),(3.6,5.4,z1+.9,z1+2.3)]);rr=murs4(B,-X,X,-Y,Y,z1,zr-.1,F,CR['blanc'],CR['blanc'],.24,tf=BLEU,g=5,volet=None)
    if not B.loin: [B.boite(r['s'],a+X-.22,b_+X+.22,3.1,3.36,-.05,.1,BB,"xXyYZ") for a,b_ in A];[store(B,r['s'],a+X-.1,b_+X+.1,3.95,(BLEU,ROUGE)[i%2],1.5,i) for i,(a,b_) in enumerate(A)]
    [B.boite(q,0,28. if c in'sn' else 15.,z1-.28,z1+.05,0,.12,BB,"xXyYZ") for c,q in r.items()];plancher(B,-X+.05,X-.05,-Y+.05,Y-.05,z0,.35,CA);[B.boite(r[c],a,b_,-.35,z0-.05,0,1.2,QUA,"xXYZ") for c,a,b_ in(('s',1.2,26.8),('n',7.2,12.8),('e',7.8,11.2),('w',5.7,9.4))];[B.bute([r[c].p(a,z0,0),r[c].p(b_,z0,0),r[c].p(b_,-.15,2.),r[c].p(a,-.15,2.)][::-1]) for c,a,b_ in(('s',1.2,26.8),('n',7.2,12.8),('e',7.8,11.2),('w',5.7,9.4))]
    # galerie a l'etage autour du vide
    v=(-7.,6.2,-3.4,2.6);es2=(8.2,12.6,-6.9,-4.5);trou_sol(B,-X+.2,X-.2,-Y+.2,Y-.2,z1,[v,(8.3,12.75,-7.02,-4.1)],CA,BLC,.24);garde(B,[(v[0],v[2],z1),(v[1],v[2],z1),(v[1],v[3],z1),(v[0],v[3],z1),(v[0],v[2],z1)],1.05,BLEU,plinthe=False);zig(B,8.35,-6.3,z0,z1,2,3.1,1.35,BLEU,SOMBRE,False);garde(B,[(8.3,-4.08,z1),(12.77,-4.08,z1),(12.77,-6.9,z1)],1.05,BLEU,plinthe=False)
    [b3(B,x-.2,x+.2,y-.2,y+.2,z0,z1-.2,CR['blanc'],"xXyY") for x in(-7.2,0.,7.2) for y in(-3.6,2.8)];[b3(B,x-.15,x+.15,y-.15,y+.15,z1,zr-.2,PE,"xXyY",BLEU) for x in(-7.2,7.2) for y in(-3.6,2.8)]
    # toit : terrasse, lanterneau, acces par dehors
    trou_sol(B,-X-.35,X+.35,-Y-.35,Y+.35,zr,(),QUA,BLC,.26)
    for p,q in(((-X-.2,-Y-.2),(X+.2,-Y-.2)),((X+.2,-Y-.2),(X+.2,Y+.2)),((X+.2,Y+.2),(9.7,Y+.2)),((7.9,Y+.2),(-X-.2,Y+.2)),((-X-.2,Y+.2),(-X-.2,-Y-.2))): parap(B,p,q,zr,.95,CR['corail'])
    B.tablier(7.9,Y+.0,9.7,Y+1.2,z1,LM);B.tablier(7.9,Y+.0,9.7,Y+1.2,zr,LM);pose(B,lambda K:(zig(K,0,0,-.05,z1,2,3.3,1.35,BLEU,SOMBRE,True),zig(K,0,0,z1,zr,2,3.3,1.35,BLEU,SOMBRE,True),tour_z(K,0,0,-.3,zr,2,3.3,1.35,BLEU)),9.75,Y+1.3,0,0)
    b3(B,-9.,-4.,-2.,2.,zr,zr+1.5,BLC);b3(B,2.,3.6,2.,3.4,zr,zr+1.2,PE,"xXyYZ",GRIS);enseigne(B,rr['s'],'criee',14.,z1+3.05,6.4,.1);enseigne(B,rr['w'],'criee',4.4,z1+3.05 if 0 else z1+2.95,3.6)
    if B.pres:
        for i,(x,y,a) in enumerate(((-10.6,-3.2,90),(-10.6,1.2,90),(-4.2,-1.6,0),(-.6,-1.6,0),(3.4,-1.6,0),(-4.2,.9,180),(-.6,.9,180),(3.4,.9,180),(10.,2.2,90))): pose(B,lambda K:etal(K,i%2),x,y,z0,a)
        for i,(x,y) in enumerate(((-9.,6.4),(-5.4,6.5),(-1.4,6.4),(12.9,-2.),(8.2,6.4),(-12.8,5.4),(12.6,5.6))): [caisse_p(B,x+k*.86,y,z0,3*k,(6,4,7)[(k+i)%3],(CIELP,ORANGE,BLEU)[(i+k)%3]) for k in range(3 if x<11.5 else 1)];B.bloc(SOL,x-.42,x+(2.2 if x<11.5 else .5),y-.3,y+.3,z0,z0+1.3)
        comptoir(B,-11.,-5.6,z1,0,BLEU);bureau(B,-11.,5.6,z1,0,BLEU);bureau(B,-3.,5.6,z1,0,VERT);meuble(B,3.6,7.05,z1,0,ROUGE,2.4);tab(B,-1.,-5.4,z1,0,ROUGE,1.9);canape(B,12.6,2.4,z1,90,BLEU);tab(B,10.4,5.4,z1,0,BLEU);[B.lampe(x,y,zr-.4,z1-1.2+1.,VERT,3.,port=13.) for x in(-3.6,3.6) for y in(-.4,)];[B.lampe(x,y,z1-.24,z1-1.,BLEU,1.9,.24,9.) for x in(-10.6,10.4) for y in(-2.,4.8)];[B.lampe(x,5.,zr-.3,zr-1.3,BLEU,1.7,.24,9.) for x in(-9,1,9)]
def parap(B,p,q,z,h,m,ep=.2): r,L=repere(p,q);B.boite(r,0,L,z-.02,z+h-.08,-ep,0,m,"xXzZ");B.boite(r,-.04,L+.04,z+h-.08,z+h,-ep-.05,.05,BB,"xXyYzZ");B.pres and B.bloc(r,0,L,z,z+h,-ep,0)
def capi(B):
    X,Y=7.,5.5;Z=[.15,3.45,6.75,10.05];sx,sy,LL=-5.2,2.55,2.3;hole=(sx-.05,sx+LL+1.3,sy-.74,sy+2.2);t=BLEU
    D0=dict(s=[(-1.,.8,Z[0],Z[0]+2.35),(-5.4,-3.,Z[0]+.95,Z[0]+2.3),(2.8,5.6,Z[0]+.95,Z[0]+2.3)],w=[(-1.,.5,Z[0],Z[0]+2.3)],n=[(2.4,3.8,Z[0],Z[0]+2.3),(-1.2,.6,Z[0]+1.,Z[0]+2.2)],e=[(-3.2,-.8,Z[0]+.95,Z[0]+2.3),(1.6,3.6,Z[0]+.95,Z[0]+2.3)]);r=murs4(B,-X,X,-Y,Y,Z[0],Z[1]-.1,D0,MQ,CR['blanc'],.26,tf=BL_,g=2,soc=.6)
    D1=dict(s=[(a,a+1.7,Z[1]+.95,Z[1]+2.35) for a in(-6.,-2.6,1.,4.3)],e=[(-3.4,-1.2,Z[1]+.95,Z[1]+2.35,'o'),(1.4,3.6,Z[1]+.95,Z[1]+2.35)],n=[(4.2,5.5,Z[1],Z[1]+2.2),(-.8,1.2,Z[1]+.95,Z[1]+2.3)],w=[(-3.6,-1.6,Z[1]+.95,Z[1]+2.35)]);r1=murs4(B,-X,X,-Y,Y,Z[1],Z[2]-.1,D1,CR['blanc'],CR['blanc'],.24,tf=t,g=4)
    D2=dict(s=[(-6.4,-2.4,Z[2]+.85,Z[2]+2.6),(-2.1,2.1,Z[2]+.85,Z[2]+2.6,'v'),(2.4,6.4,Z[2]+.85,Z[2]+2.6)],e=[(-5.,-1.6,Z[2]+.85,Z[2]+2.6),(-1.3,0.,Z[2],Z[2]+2.3),(.4,5.,Z[2]+.85,Z[2]+2.6)],w=[(-5.,-1.,Z[2]+.85,Z[2]+2.6),(-.6,1.6,Z[2]+.85,Z[2]+2.6)],n=[(-.6,3.,Z[2]+.85,Z[2]+2.6),(4.2,5.5,Z[2],Z[2]+2.2)]);r2=murs4(B,-X,X,-Y,Y,Z[2],Z[3]-.1,D2,CR['bleu'],CR['blanc'],.22,tf=BL_,g=6,croise=2,hab=False)
    plancher(B,-X+.05,X-.05,-Y+.05,Y-.05,Z[0],.4,CA);[(B.boite(r[c],a,b_,-.4,Z[0]-.04,0,1.3,BB,"xXYZ"),B.bute([r[c].p(a,Z[0],0),r[c].p(b_,Z[0],0),r[c].p(b_,-.12,1.9),r[c].p(a,-.12,1.9)][::-1])) for c,a,b_ in(('s',5.7,8.1),('w',4.7,6.8),('n',2.9,4.9))]
    trou_sol(B,-X+.1,X-.1,-Y+.1,Y-.1,Z[1],[hole],PQ_,BLC,.24);trou_sol(B,-X-.02,X+1.7,-Y-1.7,Y-.1,Z[2],[hole],PQ_,BLC,.24);trou_sol(B,-X-.4,X+.4,-Y-.4,Y+.4,Z[3],[hole],QUA,BLC,.24)
    for k in range(3): zig(B,sx,sy,Z[k],Z[k+1],2,LL,1.35,t,SOMBRE,False,1.2);garde(B,[(sx-.05,sy-.76,Z[k+1]),(sx+LL+1.3,sy-.76,Z[k+1]),(sx+LL+1.3,sy+2.22,Z[k+1])]+([(sx-.05,sy+2.22,Z[k+1])] if k==2 else []),1.05,t,plinthe=False);k==2 and garde(B,[(sx-.05,sy-.74,Z[3]),(sx-.05,sy+.7,Z[3])],1.05,t,plinthe=False)
    garde(B,[(-X-.0,-Y-.1,Z[2]),(-X-.0,-Y-1.65,Z[2]),(X+1.65,-Y-1.65,Z[2]),(X+1.65,Y-.15,Z[2]),(X+.1,Y-.15,Z[2])],1.05,BL_,plinthe=False)
    for p,q in(((-X-.3,-Y-.3),(X+.3,-Y-.3)),((X+.3,-Y-.3),(X+.3,Y+.3)),((X+.3,Y+.3),(5.7,Y+.3)),((4.,Y+.3),(-X-.3,Y+.3)),((-X-.3,Y+.3),(-X-.3,-Y-.3))): parap(B,p,q,Z[3],.95,CR['blanc'])
    [B.tablier(4.,Y,5.7,Y+1.2,z,LM) for z in Z[1:]];pose(B,lambda K:([zig(K,0,0,a,b_,2,2.5,1.35,BL_,SOMBRE,True) for a,b_ in((-.05,Z[1]),(Z[1],Z[2]),(Z[2],Z[3]))],tour_z(K,0,0,-.3,Z[3],2,2.5,1.35,BL_)),5.75,Y+1.25,0,0)
    enseigne(B,r1['s'],'capi',7.,Z[1]+2.85,5.4,.1);b3(B,2.2,5.4,-3.4,.4,Z[3],Z[3]+2.5,BLC);b3(B,2.,5.6,-3.6,.6,Z[3]+2.5,Z[3]+2.65,PE,"xXyYzZ",ROUGE);tub(B,[(3.8,-1.5,Z[3]+2.6),(3.8,-1.5,Z[3]+8.)],.09,BL_);tub(B,[(3.8,-3.,Z[3]+6.),(3.8,0,Z[3]+6.)],.05,BL_);B.loin or(voile_b(B,(3.85,-1.5),(5.5,-1.5),Z[3]+6.6,Z[3]+7.7,2,'ind_toile',False,.3,0,ROUGE),b3(B,3.3,4.3,-1.62,-1.38,Z[3]+4.4,Z[3]+4.6,PE,"xXyYzZ",ORANGE,False))
    if B.pres:
        comptoir(B,3.6,-2.4,Z[0],90,BLEU);canape(B,-5.6,-3.6,Z[0],180,ROUGE);meuble(B,5.9,2.6,Z[0],-90,BLEU);mur(B,(1.6,Y-.2),(1.6,-1.2),Z[0],Z[1]-.24,.12,CR['jaune'],CR['blanc'],trous=[(3.6,5.,Z[0],Z[0]+2.2)]);bureau(B,-4.,-3.8,Z[1],180,BLEU);bureau(B,4.4,-3.6,Z[1],180,VERT);meuble(B,.6,-5.0,Z[1],180,ROUGE,1.6);mur(B,(1.2,-Y+.2),(1.2,.6),Z[1],Z[2]-.24,.12,CR['menthe'],CR['blanc'],trous=[(3.6,5.,Z[1],Z[1]+2.2)]);tab(B,4.6,1.4,Z[1],90,JAUNE)
        b3(B,-5.6,5.4,-4.9,-4.2,Z[2],Z[2]+.8,PE,"xXyYZ",CIELP);[b3(B,x-.35,x+.35,-4.8,-4.7,Z[2]+.85,Z[2]+1.3,PE,"xXyYZ",SOMBRE) for x in(-4.6,-3.4,3.2,4.6)];[chaise_(B,x,-3.4,Z[2],180,ROUGE) for x in(-4,0.4,3.8)];tab(B,3.4,2.4,Z[2],0,BLEU,1.9);[B.lampes.append((x,y,z+2.6,(1.7,1.3,.85),8.5,False)) for x,y in((-3.5,-2.5),(3.8,-1)) for z in Z[:3]]
def cale(B):
    """the dry dock: walls in steps, stairs, a ramp at the land end, the gate towards the sea; local z 0 = the quay"""
    X,Y0,Y1,zf=7.,-26.5,14.,-2.8;Yr=26.5;plancher(B,-X,X,Y0,Y1+.3,zf,.3,QUA)
    for s in(-1,1):
        p,q=((-X,Y1),(-X,Y0)) if s<0 else ((X,Y0),(X,Y1));p,q=q,p
        L=math.dist(p,q);T=[(9.,11.6),(26.,28.6)] if s>0 else [(20.,22.6)]
        for a,b_ in _libres(L,T): r,_=repere(p,q);mur(B,tuple(r.p(a,0)[:2]),tuple(r.p(b_,0)[:2]),zf-.1,0.,.5,BB,BB);B.boite(r,a,b_,zf,zf+.95,0,.42,BB,"xXYZ",ch=.03);B.pres and B.bloc(r,a,b_,zf,zf+.95,0,.42);B.boite(r,a,b_,zf-.02,zf+.62,.42,.44,ALG,"Z") if not B.loin else None;B.loin or [sg(B,r,'coule',x,-1.1,1.,1.9,.015) for x in np.arange(a+1.2,b_-.6,3.1)]
        for a,b_ in T:                       # stairs let into the wall
            r,_=repere(p,q);c=r.p((a+b_)/2,0,-3.3);o=r.p((a+b_)/2,0,.9);d=(-r.z[0],-r.z[1]);marches(B,(*r.p((a+b_)/2,0,.75)[:2],zf),d,4.1,2.8,2.4,BB,BB,plein=True,z0=zf-.2,ep=.2);[mur(B,tuple(r.p(x,0,za)[:2]),tuple(r.p(x,0,zb)[:2]),zf-.1,0.,.3,BB,BB) for x,za,zb in((a,-3.5,.0),(b_,.0,-3.5))]
            garde(B,[(*r.p(a-.1,0,0.2)[:2],.14),(*r.p(a-.1,0,-3.4)[:2],.14)],1.05,JAUNE,plinthe=False);garde(B,[(*r.p(b_+.1,0,0.2)[:2],.14),(*r.p(b_+.1,0,-3.4)[:2],.14)],1.05,JAUNE,plinthe=False)
    # margelle large : elle couvre le bord du terrain ; elle s'ouvre aux escaliers
    for s in(-1,1):
        T=[(-X-0,0)] ;ys=[(Y1-11.6,Y1-9.),(Y1-28.6,Y1-26.)] if s>0 else [(Y1-22.6,Y1-20.)];ys=sorted([(Y0+14.-(y1-14.) if 0 else y0,y1) for y0,y1 in ys]);ys=[(a,b_) for a,b_ in ys]
        if s>0: ys=[(Y0+a,Y0+b_) for a,b_ in((40.5-11.6,40.5-9.),(40.5-28.6,40.5-26.))];ys.sort()
        else: ys=[(Y0+20.,Y0+22.6)]
        y=Y0
        for a,b_ in ys+[(Yr,Yr)]:
            if a-y>.2: x0,x1=sorted((s*(X-.05),s*(X+3.6)));plancher(B,x0,x1,y,a,.14,.5,QUA);b3(B,*sorted((s*(X-.08),s*(X+.35))),y,a,.14,.17,JAU,"xXyYZ",c=False);b3(B,*sorted((s*(X+.05),s*(X+.3))),y+.1,min(a-.1,y+3.),.14,.55,BB) if y>Y0 else None
            y=b_
    r=R((0,Y0,0),(-1,0,0),(0,0,1));b3(B,-X,X,Y0-2.9,Y0,zf-3.,.12,ROU,"xXyYZz");[b3(B,x-.12,x+.12,Y0,Y0+.3,zf,.1,ROU) for x in(-5.4,-3.2,-1.,1.2,3.4,5.6)];[b3(B,-X,X,Y0,Y0+.25,z,z+.16,ROU,"yYZ",c=False) for z in(-2.,-1.,-.2)];garde(B,[(-X,Y0-2.8,.12),(X,Y0-2.8,.12)],1.05,JAUNE,plinthe=False);garde(B,[(-X,Y0-.05,.12),(X,Y0-.05,.12)],1.05,JAUNE,plinthe=False)
    # rampe cote terre
    q=[(-X,Y1,zf),(X,Y1,zf),(X,Yr,.12),(-X,Yr,.12)];quad(B,q,(0,-.2,1),QUA,bute=True)
    for s in(-1,1):
        P=[(s*X,Y1,zf),(s*X,Yr,.1),(s*X,Yr,.14),(s*X,Y1,.14)];quad(B,P,(-s,0,0),BB,bute=True);garde(B,[(s*(X+.2),Y1-1.,.14),(s*(X+.2),Yr-1.5,.14)],1.05,JAUNE,plinthe=False)
    if not B.loin: [sg(B,R((x,y,zf+.006),(1,0,0),(0,1,0)),'tache',0,0,2.6,2.,.004) for x,y in((-4,-20),(4.6,-8),(-3,6))];enseigne(B,R((-X,2.,0),(0,-1,0),(0,0,1)) if 0 else R((-X+.44,2.,0),(0,1,0),(0,0,1)),'cale',0,-.9,3.4)
    for x,y,a in((-4.6,-21.,0),(5.,8.6,90)): b3(B,x-1.2,x+1.2,y-.6,y+.6,zf,zf+1.15,WC)
    for y in(8.,11.): b3(B,-2.6,-.4,y-.25,y+.25,zf,zf+.6,W_)
    B.pres and [B.lampes.append((x,y,zf+2.4,(1.6,1.25,.9),9.,False)) for x,y in((-5.8,-14),(5.8,2))]
def chalutier(B):
    """the trawler under repair: on its blocks, a scaffold with stairs, plates missing"""
    def K_(K): global _zp;_zp=coque_b(K,21.,5.6,3.4,ROU,MAR,0,BL_,trou=(-2.,.8))
    pose(B,K_,0,0,.7,0);z=.7+3.4*.74;[b3(B,x-.25,x+.25,-1.4,1.4,0,.72,W_) for x in np.arange(-9.,8.,2.8)];[(tub(B,[(x,s*3.4,0),(x,s*2.5,2.6)],.11,0,W_,6,True)) for x in(-7.6,-2.,4.) for s in(-1,1)]
    zc=z+2.35;T=dict(e=[(-1.5,-.2,z+1.,z+1.9),(.2,1.5,z+1.,z+1.9)],w=[(-.6,.6,z,z+2.15)],s=[(-6.4,-5.2,z+1.,z+1.9),(-3.9,-2.7,z,z+2.15)],n=[(-6.2,-5.,z+1.,z+1.9,'o')]);murs4(B,-7.4,-2.2,-1.75,1.75,z,zc,T,BLC,BLC,.1,tf=ORANGE,g=3);b3(B,-7.9,-1.7,-2.1,2.1,zc,zc+.12,PON,"xXyYzZ");garde(B,[(-7.8,-2.,zc+.12),(-1.8,-2.,zc+.12)],1.,BL_,plinthe=False);garde(B,[(-1.8,-2.,zc+.12),(-1.8,.3,zc+.12)],1.,BL_,plinthe=False);garde(B,[(-1.8,1.9,zc+.12),(-1.8,2.,zc+.12),(-7.8,2.,zc+.12)],1.,BL_,plinthe=False)
    murs4(B,-6.6,-4.2,-1.3,1.3,zc+.12,zc+2.4,dict(e=[(-1.1,1.1,zc+1.,zc+2.)],w=[(-.6,.6,zc+.12,zc+2.25)],s=[(-6.,-4.8,zc+1.,zc+2.)],n=[(-6.,-4.8,zc+1.,zc+2.)]),BLC,BLC,.09,tf=ORANGE,g=4,hab=False);b3(B,-6.8,-3.9,-1.5,1.5,zc+2.4,zc+2.52,PE,"xXyYzZ",ORANGE);B.escalier((-9.6,-1.2,z),(1,0),1.75,zc+.12-z,.95,JAUNE,SOMBRE) if 0 else B.escalier((-1.1+2.6,1.1,z),(-1,0),3.2,zc+.12-z,1.3,JAUNE,SOMBRE)
    tub(B,[(4.6,0,z),(4.6,0,z+6.4)],.13,0,JAU,8,True);tub(B,[(4.6,0,z+1.6),(-.6,0,z+5.)],.09,0,JAU);b3(B,2.6,3.8,-1.1,1.1,z,z+.95,PE,"xXyYZ",VERT);butte(B,1.,.9,.6,FIL_,4,7.2,0,z+.1);tub(B,[(-9.8,-1.8,z),(-9.8,-1.6,z+2.6),(-9.8,1.6,z+2.6),(-9.8,1.8,z)],.1,0,JAU,8,True)
    # echafaudage cote sud, planches a 1,9 et au pont
    for x in np.arange(-6.6,5.,2.3):
        for y in(-3.75,-5.4): b3(B,x-.03,x+.03,y-.03,y+.03,0,z+1.,PE,"xXyY",GRIS)
    B.tablier(-6.7,-5.45,4.9,-3.7,z+.02,LM,.1);garde(B,[(-6.7,-5.4,z+.02),(4.85,-5.4,z+.02),(4.85,-3.75,z+.02)],1.05,ORANGE,plinthe=False);b3(B,-1.6,.2,-3.75,-2.35,z-.06,z+.02,W_,"xXyYzZ")
    B.escalier((-6.9-4.4,-4.58,0),(1,0),4.6,z+.02,1.35,JAUNE,SOMBRE);b3(B,-1.6,.4,-3.0,-2.75,z,z+.0,W_) if 0 else None
    r=R((0,-2.88,0),(1,0,0),(0,0,1));B.loin or(es(B,r,'n2',4.6,3.05,2.8,.36,-.02),voile_b(B,(-6.6,-5.47),(-2.4,-5.47),.3,z+1.,3,BA,False,.4))
    b3(B,6.4,7.6,-3.9,-2.9,0,1.05,WC);B.pres and B.lampes.append((-4.6,0,z+2.1,(1.6,1.2,.8),7.,False))
def phare(B):
    c=(0,0);b3(B,-4.1,4.1,-4.1,4.1,-6.,.2,BB,"xXyYZ",ch=.05)
    for za,zb,m,o in((.2,4.6,BLC,{180.:[(1.9,.2,3.3,'p')],0.:[(.7,2.9,3.9,'f')]}),(4.6,9.,ROU,{90.:[(.7,6.,7.1,'f')],270.:[(.7,7.2,8.2,'f')]}),(9.,13.,BLC,{0.:[(.7,10.,11.,'f')],225.:[(.7,10.6,11.6,'f')]})): tour_murs(B,c,3.5,.32,za,zb,8,0.,o,me=m,mi=CR['blanc'])
    zig(B,-1.05,-.71,.2,13.05,8,2.1,1.3,JAUNE,SOMBRE,False,1.08,LM);P=[(4.6*math.cos((i+.5)*math.pi/6),4.6*math.sin((i+.5)*math.pi/6)) for i in range(12)];dalle_poly(B,P,13.05,.3,((-1.08,2.18,-1.4,1.4),),QUA,BLC);garde(B,[(p[0]*.97,p[1]*.97,13.05) for p in P+P[:1]],1.1,ROUGE,plinthe=False);garde(B,[(-1.1,-.04,13.05),(-1.1,-1.42,13.05),(2.2,-1.42,13.05),(2.2,1.42,13.05),(-1.1,1.42,13.05)],1.05,JAUNE,plinthe=False)
    [tub(B,[(2.5*math.cos(a),2.5*math.sin(a),13.05),(2.5*math.cos(a),2.5*math.sin(a),16.)],.07,ROUGE,col=True) for a in np.arange(0,6.2,math.pi/4)];B.tour((0,0,16.),[(2.85,0),(2.75,.18),(1.6,.9),(.35,1.5),(.3,1.9),(0,2.1)],ROU,16 if B.pres else 8);B.tour((2.0,0,13.05) if 0 else (0,0,14.7),[(0,0),(.35,.05),(.5,.5),(.35,1.),(0,1.1)],LA_,10);tub(B,[(0,0,15.7),(0,0,16.1)],.1,SOMBRE);B.tour((0,0,12.75),[(3.6,-.5),(4.,-.1),(4.6,.0)],BLC,12)
    enseigne(B,R((-3.52,0,0),(0,-1,0),(0,0,1)),'port',0,4.1,1.8);B.lampes.append((0,0,3.,(1.4,1.1,.8),7.,False));B.lampes.append((0,0,9.,(1.4,1.1,.8),7.,False));B.lampes.append((0,0,15.2,(2.6,2.2,1.4),16.,False))
def jetee(B):
    """the fishermen's jetty: planks on piles 1.3 m above the water, a ramp down from the quay, steps into the water"""
    z=-1.9
    def pont(x0,x1,y0,y1,axe):
        if B.pres:
            n=int(((x1-x0) if axe=='x' else (y1-y0))/.3);[b3(B,*( (x0+i*.3+.01,x0+i*.3+.29,y0,y1) if axe=='x' else (x0,x1,y0+i*.3+.01,y0+i*.3+.29)),z-.07+.008*(i*7%3),z+.008*(i*7%3),W_,"xXyYZ",c=False) for i in range(n)];B.bloc(SOL,x0,x1,y0,y1,z-.25,z,"xXyYzZ")
        else: b3(B,x0,x1,y0,y1,z-.07,z,W_)
        for u in((y0+.1,y1-.3) if axe=='x' else (x0+.1,x1-.3)): b3(B,*((x0,x1,u,u+.2) if axe=='x' else (u,u+.2,y0,y1)),z-.32,z-.07,W_,"xXyYz",c=False)
    pont(-1.6,1.6,-21.,17.4,'y');pont(-9.,9.,-24.,-21.,'x')
    for y in np.arange(-20.4,17.,4.1): [tub(B,[(s*1.65,y,-7.),(s*1.65,y,z+(1.0 if int(y*3)%2 else .7))],.15,0,W_,8,True) for s in(-1,1)]
    for x in(-8.6,-4.4,4.4,8.6): [tub(B,[(x,y,-7.),(x,y,z+.85)],.15,0,W_,8,True) for y in(-24.1,-20.9)]
    q=[(-1.6,17.3,z),(1.6,17.3,z),(1.6,24.2,.16),(-1.6,24.2,.16)];quad(B,q,(0,-.3,1),W_,bute=True);quad(B,[(a,b_,c-.1) for a,b_,c in q],(0,.3,-1),W_);garde(B,[(-1.55,17.3,z),(-1.55,23.6,.0)],1.05,BL_,plinthe=False);garde(B,[(1.55,17.3,z),(1.55,23.6,.0)],1.05,BL_,plinthe=False)
    for x,s in((-1.6,-1),(1.6,1)): marches(B,(x+s*3.2,-5.,-4.4) if 0 else (x+s*4.1,-3.,-4.7),(-s,0),4.1,2.8,1.5,W_,W_,plein=False,ep=.15)
    marches(B,(-6.,-28.1,-4.7),(0,1),4.1,2.8,1.6,W_,W_,plein=False,ep=.15);[b3(B,x-.6,x+.6,y-.45,y+.45,z,z+.9,m) for x,y,m in((.8,-20.2,WC),(-7.6,-22.,WC))];pose(B,casiers_,5.4,-21.9,z,0) if not B.loin else None
    if not B.loin: [bouee_(B,s*1.75,y,-3.4,.2,(ORANGE,BL_,JAUNE)[int(y)%3]) for y in(-17.,-9.,2.,9.,14.) for s in(-1,1)];anneau_corde(B,-.9,4.,z,.4);anneau_corde(B,1.,-12.,z,.35,3,BLEU)
def filets_(B):
    X,Y=9.5,5.5;Z=[.15,3.75,7.35];sx,sy,LL=-7.6,2.6,2.6;hole=(sx-.05,sx+LL+1.3,sy-.74,sy+2.2)
    A0=dict(s=[(-5.6,-2.4,Z[0],Z[0]+2.9),(.4,2.6,Z[0]+.95,Z[0]+2.5),(4.6,6.8,Z[0]+.95,Z[0]+2.5)],e=[(-1.2,.6,Z[0],Z[0]+2.4),(2.4,4.4,Z[0]+.95,Z[0]+2.5)],n=[(2.2,4.,Z[0],Z[0]+2.4),(-3.,-1.,Z[0]+.95,Z[0]+2.4),(6.,8.,Z[0]+.95,Z[0]+2.4)],w=[(-3.6,-1.6,Z[0]+.95,Z[0]+2.4)]);r=murs4(B,-X,X,-Y,Y,Z[0],Z[1]-.1,A0,MQ,MC,.3,tf=VERT,g=3,soc=.5)
    A1=dict(s=[(-7.4,-5.4,Z[1]+.9,Z[1]+2.4),(-2.6,.6,Z[1],Z[1]+2.4,'v'),(3.4,5.4,Z[1]+.9,Z[1]+2.4,'o')],e=[(-3.4,-1.4,Z[1]+.9,Z[1]+2.4),(1.8,3.8,Z[1]+.9,Z[1]+2.4)],n=[(5.4,6.8,Z[1],Z[1]+2.2),(-2.,.0,Z[1]+.9,Z[1]+2.4)],w=[(-3.4,-1.4,Z[1]+.9,Z[1]+2.4)]);r1=murs4(B,-X,X,-Y,Y,Z[1],Z[2]-.1,A1,CR['jaune'],MC,.26,tf=VERT,g=5,volet=VERT)
    plancher(B,-X+.05,X-.05,-Y+.05,Y-.05,Z[0],.4,MS);trou_sol(B,-X+.1,X-.1,-Y+.1,Y-.1,Z[1],[hole],W_,W_,.24);trou_sol(B,-X-.35,X+.35,-Y-.35,Y+.35,Z[2],[hole],QUA,W_,.24);[(B.boite(r[c],a,b_,-.4,Z[0]-.04,0,1.2,BB,"xXYZ"),B.bute([r[c].p(a,Z[0],0),r[c].p(b_,Z[0],0),r[c].p(b_,-.12,1.8),r[c].p(a,-.12,1.8)][::-1])) for c,a,b_ in(('s',3.7,7.3),('e',4.1,6.3),('n',5.3,7.5))]
    for k in range(2): zig(B,sx,sy,Z[k],Z[k+1],2,LL,1.35,VERT,SOMBRE,False,1.2);garde(B,[(sx-.05,sy-.76,Z[k+1]),(sx+LL+1.3,sy-.76,Z[k+1]),(sx+LL+1.3,sy+2.22,Z[k+1])]+([(sx-.05,sy+2.22,Z[k+1])] if k==1 else []),1.05,VERT,plinthe=False)
    for p,q in(((-X-.25,-Y-.25),(X+.25,-Y-.25)),((X+.25,-Y-.25),(X+.25,Y+.25)),((X+.25,Y+.25),(7.,Y+.25)),((5.2,Y+.25),(-X-.25,Y+.25)),((-X-.25,Y+.25),(-X-.25,-Y-.25))): parap(B,p,q,Z[2],.9,MQ)
    [B.tablier(5.2,Y,7.,Y+1.2,z,LM) for z in Z[1:]];pose(B,lambda K:([zig(K,0,0,a,b_,2,2.8,1.35,VERT,SOMBRE,True) for a,b_ in((-.05,Z[1]),(Z[1],Z[2]))],tour_z(K,0,0,-.3,Z[2],2,2.8,1.35,VERT)),7.05,Y+1.25,0,0)
    b3(B,-1.,1.,-Y-1.9,-Y+.1,Z[1]-.16,Z[1],W_,"xXyYzZ") if 0 else B.tablier(-2.7,-Y-1.4,.7,-Y+.05,Z[1],LM);garde(B,[(-2.65,-Y,Z[1]),(-2.65,-Y-1.35,Z[1]),(.65,-Y-1.35,Z[1]),(.65,-Y,Z[1])],1.05,VERT,plinthe=False);tub(B,[(-1.,-Y+.3,Z[2]-.4),(-1.,-Y-1.9,Z[2]-.4)],.12,VERT);enseigne(B,r['s'],'filets',12.4,3.12,4.4,.09);b3(B,2.,4.2,-2.,.4,Z[2],Z[2]+1.4,BLC)
    if B.pres:
        for f,x,y,z,a in((lambda K:filets(K,1),3.4,-1.6,Z[0],2),(casiers_,6.6,4.2,Z[0],0),(lambda K:cordages(K),-7.6,-3.8,Z[0],0),(lambda K:filets(K),-3.4,-2.2,Z[1],90),(lambda K:filets(K,1),4.4,.9,Z[1],3),(lambda K:caisses_(K,2),7.9,-1.2,Z[1],88)): pose(B,f,x,y,z,a)
        table_=tab(B,-1.4,3.4,Z[0],0,VERT,2.4,2);bureau(B,-8.,-3.9,Z[1],180,VERT);[B.lampe(x,-1.,z+3.2,z+2.5,VERT,2.2,.26,10.) for x in(-4.5,4.) for z in Z[:2]]
def douane(B):
    X,Y=5.,3.8;Z=[.15,3.4];r=murs4(B,-X,X,-Y,Y,Z[0],Z[1]-.1,dict(s=[(.2,1.6,Z[0],Z[0]+2.3),(-4.,-1.6,Z[0]+.95,Z[0]+2.3),(2.6,4.2,Z[0]+.95,Z[0]+2.3)],w=[(-.8,.6,Z[0],Z[0]+2.3)],e=[(-2.6,-.4,Z[0]+.95,Z[0]+2.3,'o'),(1.,2.8,Z[0]+.95,Z[0]+2.3)],n=[(-3.6,-2.,Z[0]+1.,Z[0]+2.2),(1.,3.,Z[0]+1.,Z[0]+2.2)]),CR['menthe'],CR['blanc'],.24,tf=BL_,g=7,soc=.7)
    plancher(B,-X+.05,X-.05,-Y+.05,Y-.05,Z[0],.4,CA);trou_sol(B,-X-.9,X+.9,-Y-1.4,Y+.4,Z[1],(),QUA,BLC,.26);[b3(B,x-.08,x+.08,-Y-1.3,-Y-1.14,-.2,Z[1]-.26,PE,"xXyY",BL_) for x in(-5.6,0,5.6)];[(B.boite(r[c],a,b_,-.4,Z[0]-.04,0,1.2,BB,"xXYZ"),B.bute([r[c].p(a,Z[0],0),r[c].p(b_,Z[0],0),r[c].p(b_,-.12,1.8),r[c].p(a,-.12,1.8)][::-1])) for c,a,b_ in(('s',4.9,6.9),('w',2.9,5.))]
    for p,q in(((-X-.85,-Y-1.35),(X+.85,-Y-1.35)),((X+.85,-Y-1.35),(X+.85,Y+.35)),((X+.85,Y+.35),(-2.4,Y+.35)),((-4.2,Y+.35),(-X-.85,Y+.35)),((-X-.85,Y+.35),(-X-.85,-Y-1.35))): parap(B,p,q,Z[1],.9,CR['blanc'],.16)
    B.tablier(-3.7,Y+.2,-2.35,Y+1.2,Z[1],LM);pose(B,lambda K:(zig(K,0,0,-.05,Z[1],2,2.7,1.35,BL_,SOMBRE,True),tour_z(K,0,0,-.3,Z[1],2,2.7,1.35,BL_)),-2.35,Y+1.25,0,0);enseigne(B,R((0,-Y-1.36,0),(1,0,0),(0,0,1)),'douane',0,Z[1]+.36,3.6);b3(B,1.6,3.2,.4,2.,Z[1],Z[1]+1.1,PE,"xXyYZ",GRIS);tub(B,[(5.4,3.4,Z[1]),(5.4,3.4,Z[1]+5.)],.06,BL_);B.loin or voile_b(B,(5.45,3.4),(7.1,3.4),Z[1]+3.6,Z[1]+4.8,2,'ind_toile',False,.3,0,BLEU)
    if B.pres: comptoir(B,-1.6,1.,Z[0],90,VERT);meuble(B,3.4,3.35,Z[0],0,BLEU);bureau(B,-3.8,2.4,Z[0],0,ROUGE);canape(B,3.6,-2.9,Z[0],180,BLEU);B.lampes.append((0,0,2.7,(1.8,1.35,.9),9.,False))
ESC_Q=[(-113.,1),(-83.5,-1),(-58.,1),(-30.,1),(-2.,1),(27.5,-1),(50.,1),(84.,-1),(119.,1)]
def quai(k,U0,U1,TR=()):
    """the edge of the quay, k-th length: slabs, rails, nose, fenders, bollards, stairs going down into the water (their number: ESC_Q)"""
    um=(U0+U1)/2
    def f(B):
        for a,b_ in _libres(U1-U0,[(t0-U0,t1-U0) for t0,t1 in TR]):
            a+=U0-um;b_+=U0-um;n=max(1,round((b_-a)/6));q=random.Random(k)
            for i in range(n):
                x0,x1=a+(b_-a)*i/n,a+(b_-a)*(i+1)/n;dz=.0
                for y0,y1 in((-89.35,-85.75),(-85.65,-81.)): b3(B,x0+.02,x1-.02,y0+.02,y1-.02,-.5,.15+q.uniform(-.008,.008),QUA,"xXyYZ")
            b3(B,a,b_,-89.45,-89.0,-.55,.2,JAU,"xXyYzZ",ch=.02);quad(B,[(a,-89.4,-.5),(b_,-89.4,-.5),(b_,-89.4,-3.6),(a,-89.4,-3.6)],(0,-1,0),ALG,bute=True)
            if not B.loin:
                for x in np.arange(a+2.2,b_-1.,7.3): b3(B,x-.22,x+.22,-89.75,-89.38,-3.7,.05,W_,"xXyYz")
                for x in np.arange(a+5.6,b_-1.,14.6): B.tube([V3(x+.42*math.cos(t_),-89.78,-.9+.42*math.sin(t_)) for t_ in np.linspace(0,6.284,11 if B.pres else 7)],.17,PE,7 if B.pres else 4,NOIR)
        for y in(-86.,-70.):
            if k in(0,1,3) and 1:
                X0,X1=(U0-um,U1-um) if k!=1 or y>-90 else (U0-um,U1-um);X1=min(X1,(29. if k==1 else 1e9)-um) if k==1 else X1
                [b3(B,X0+.05,X1-.05,y+d-.035,y+d+.035,.13 if y<-81 else -.02,.22 if y<-81 else .10,PE,"yYZ",BRUN,False) for d in(-.0,)]
                if y>-81 and not B.loin: b3(B,X0+.05,X1-.05,y-.45,y+.45,-.4,.05,QUA,"yYZ",c=True)
        for u,s in ESC_Q:
            if U0<=u<U1:
                x=u-um;marches(B,(x-s*3.6,-90.35,-4.9),(s,0),7.2,5.0,1.4,BB,BB,plein=False,ep=.22);x0,x1=sorted((x+s*3.6,x+s*5.2));b3(B,x0,x1,-91.1,-89.3,-.2,.12,QUA,"xXyYzZ");b3(B,*sorted((x+s*3.5,x+s*5.2)),-91.15,-91.05,.12,.5,JAU,"xXyYZ");tub(B,[(x-s*3.6,-91.1,-3.9),(x+s*3.5,-91.1,1.05)],.035,JAUNE,PE,6)
                b3(B,x-.18,x+.18,-91.0,-90.7,-7.,-2.8,BB,"xXyY",c=False)
        for u in np.arange(math.ceil((U0+4)/11.)*11,U1-1,11.):
            if not any(t0-1<u<t1+1 for t0,t1 in TR) and all(abs(u-e)>4.6 or abs(u-e-s*4.4)>1.6 for e,s in ESC_Q): pose(B,_bit,u-um,-88.3,.15,0)
        if not B.loin: [es(B,R((x,-83.2,.165),(1,0,0),(0,1,0)),'train',0,0,3.,.5) for x in(-12.,14.)];[sg(B,R((x,-79.4-6*(i%3)*.0-5,.17),(1,0,0),(0,1,0)),'tache',0,0,2.8,2.2,.004,i) for i,x in enumerate(np.arange(U0-um+4,U1-um-4,9.7))]
    return f
from kit_pr import bitte as _bit
F_=dict(cargo=cargo,grue_a=grue_a,grue_b=grue_b,hangar=hangar,criee=criee,capi=capi,cale=cale,chalutier=chalutier,phare=phare,jetee=jetee,filets=filets_,douane=douane,quai_a=quai(0,-131.,-66.),quai_b=quai(1,-66.,0.),quai_c=quai(2,0.,66.,((31.,45.),)),quai_d=quai(3,66.,131.))
QUAIS=dict(quai_a=-98.5,quai_b=-33.,quai_c=33.,quai_d=98.5)
if __name__=='__main__':
    A=sys.argv[1:];vite='vite' in A;A=[a for a in A if a!='vite']
    for n in F_:
        if A and n not in A: continue
        try: P=Paquet();fab(P,'entrepot_pr_'+n,F_[n],4 if vite else 12);ecrit(P,'entrepot_pr_'+n)
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-600:],flush=True)
