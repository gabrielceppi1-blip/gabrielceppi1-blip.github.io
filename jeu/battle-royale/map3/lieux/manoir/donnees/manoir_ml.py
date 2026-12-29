"""manoir_ml.py : le manoir (48 x 19 m) : cave, rez-de-chaussee, etage, grenier, toit praticable, deux pavillons a fleche. x le long de la facade, y vers le jardin, z = 0 au sol."""
from meubles_ml import *
Z0,Z1,Z2,Z3=PM.BAT['manoir']['Z'];ZC=-3.5;TA=(-23.5,-20.4,2.7,7.5);TB=(20.4,23.5,2.7,7.5);TH=(-6.8,6.8,-4.3,3.3);TR=(-1.6,1.6,-1.6,3.2);N='entrepot_ml_manoir';CO,BU,VE_=PA['corail'],PA['bleu'],PA['vert'];BC=PLA;G=.12
def coque(B):
    BORD={(-24+G,-16,-11+G,8-G):[(-23.3,-16.3,-10.3,7.3),(-23.3,-16.3,-2.75,-2.05)],(-16,-7,-6+G,6-G):[(-15.55,-7.45,-5.3,5.3),(-15.55,-7.45,.15,.85)],(-7,7,-6+G,6-G):[(-6.75,6.95,-5.3,5.3)],(7,16,-6+G,6-G):[(7.45,15.75,-5.3,5.3),(7.45,15.75,.15,.85)],(16,24-G,-11+G,8-G):[(16.45,23.3,-10.3,7.3),(16.45,23.3,1.05,1.55)]}
    WG,CW,HL,CE,EG=(-24+G,-16,-11+G,8-G),(-16,-7,-6+G,6-G),(-7,7,-6+G,6-G),(7,16,-6+G,6-G),(16,24-G,-11+G,8-G);dl=lambda R_,z,T,m,mb,ep=.3:dalle_poly(B,rc(*R_),z,ep,T,m,mb,2.6,li=BORD.get(R_,()))
    for R_,m,T in((WG,MR,[]),(CW,PH,[]),(HL,MR,[]),(CE,PH,[]),(EG,PH,[TB])): dl(R_,Z0,T,m,PLA,.35)
    for R_,m,T in((WG,PQ_,[TA]),(CW,PQ_,[]),(HL,MR,[TH]),(CE,PQ_,[]),(EG,PQ_,[TB])): dl(R_,Z1,T,m,PF)
    for R_,T in((WG,[TA]),(CW,[]),(HL,[]),(CE,[]),(EG,[TB])): dl(R_,Z2,T,W_,PF)
    # cote par cote, piece par piece : p, q, ouvertures bas et etage, papier bas et etage, coins, rideaux bas et etage
    F_=[((-24,-11),(-16,-11),[(2.1,'A'),(5.9,'a')],[(2.1,'F'),(5.9,'f')],BC,CO,(1,1),None,ROUGE),((-16,-11),(-16,-6),[(2.5,'A')],[(2.5,'F')],BC,CO,(1,0),None,ROUGE),
     ((-16,-6),(-7,-6),[(2.5,'A'),(6.2,'P')],[(2.5,'F'),(6.2,'f')],VE_,BU,(0,0),VERT,BLEU),((-7,-6),(7,-6),[(2.4,'A'),(7.,'D'),(11.6,'A')],[(2.4,'F'),(7.,'P'),(11.6,'F')],BC,BC,(0,0),None,None),((7,-6),(16,-6),[(2.8,'P'),(6.5,'a')],[(2.8,'f'),(6.5,'F')],CO,VE_,(0,0),ROUGE,VERT),
     ((16,-6),(16,-11),[(2.5,'P')],[(2.5,'f')],CO,BU,(0,1),ROUGE,BLEU),((16,-11),(24,-11),[(2.1,'P'),(5.9,'A')],[(2.1,'f'),(5.9,'F')],CO,BU,(1,1),ROUGE,BLEU),
     ((24,-11),(24,2.2),[(2.5,'A'),(5.6,'P'),(8.7,'A'),(11.2,'a')],[(2.5,'F'),(5.6,'f'),(10.2,'F')],CO,BU,(1,0),ROUGE,BLEU),((24,2.2),(24,8),[(3.,'A')],[(3.,'a')],BC,BC,(0,1),None,None),((24,8),(16,8),[(2.2,'F'),(5.8,'d')],[(2.2,'F'),(5.8,'f')],BC,BC,(1,1),None,None),((16,8),(16,6),[],[],BC,BC,(0,0),None,None),
     ((16,6),(7,6),[(2.5,'P'),(6.3,'A')],[(2.5,'F'),(6.3,'f')],CO,VE_,(0,0),ROUGE,VERT),((7,6),(-7,6),[(2.6,'A'),(7.,'D'),(11.4,'A')],[(2.6,'A'),(7.,'A'),(11.4,'A')],BC,BC,(0,0),None,None),((-7,6),(-16,6),[(2.6,'a'),(6.4,'P')],[(2.6,'f'),(6.4,'F')],VE_,BU,(0,0),VERT,BLEU),
     ((-16,6),(-16,8),[],[],BC,BC,(0,0),None,None),((-16,8),(-24,8),[(2.2,'f'),(5.8,'F')],[(2.2,'f'),(5.8,'F')],BC,BC,(1,1),None,None),((-24,8),(-24,-2.5),[(2.4,'a'),(6.,'d'),(9.,'F')],[(3.,'A'),(8.,'f')],BC,BC,(1,0),None,None),((-24,-2.5),(-24,-11),[(2.,'A'),(6.,'P')],[(2.,'F'),(6.,'F')],BC,CO,(0,1),None,ROUGE)]
    for i,(p,q,o0,o1,m0,m1,co,r0,r1) in enumerate(F_): fac(B,p,q,Z0,Z1,o0,PS,m0,.45,i,BL_,CIELP,co,'c',rid=r0,lam=AJ,socle=2.1);fac(B,p,q,Z1,Z2,o1,PS,m1,.45,i+5,BL_,CIELP if i%2==0 else None,co,'c',rid=r1,lam=AJ if m1!=BC else None)
    0 and [lierre(B,repere(p,q)[0],x,t,w,h,k) for p,q,x,t,w,h,k in(((-24,8),(-24,-2.5),4.5,8.2,4.,7.6,3),((24,-11),(24,2.2),7.4,8.6,3.4,7.8,5),((-16,-11),(-16,-6),2.5,5.2,2.6,2.1,8),((16,6),(7,6),8.1,7.6,1.6,5.4,9))]
    zb,ze=Z1-.3,Z2-.3
    cl(B,(-16,-5.55),(-16,5.55),Z0,zb,[(1.6,1.4,2.3),(8.6,1.4,2.3)],VE_,BC);cl(B,(-7,-5.55),(-7,5.55),Z0,zb,[(.95,1.3,2.4),(9.9,1.5,2.4)],BC,VE_);cl(B,(7.2,-5.55),(7.2,5.55),Z0,zb,[(.95,1.3,2.4),(9.9,1.5,2.4)],CO,BC)
    r=mur6(B,(16.2,-5.55),(16.2,2.2),Z0,zb,.4,CO,CO,trous=[(.5,3.2,Z0,Z0+3.4),(3.95,6.55,Z0,Z0+3.4)]);[base27.arc(B,r,a,b_,Z0+2.1,Z0+3.4,.4,CO,jamb=Z0,mv=PS,l=.16) for a,b_ in((.5,3.2),(3.95,6.55))]
    cl(B,(23.55,1.3),(16,1.3),Z0,zb,[(5.6,1.4,2.3)],BC,CO);cl(B,(16.2,2.2),(16.2,5.55),Z0,zb,[(1.8,1.4,2.3)],BC,CO);cl(B,(-16,-2.3),(-23.55,-2.3),Z0,zb,[(1.6,1.5,2.3)],BC,BC)
    cl(B,(-16,-5.55),(-16,5.55),Z1,ze,[(2.6,1.3,2.3),(9.6,1.3,2.3)],BU,BC);cl(B,(-7,-5.55),(-7,5.55),Z1,ze,[(.68,1.05,2.3),(10.,1.3,2.3)],BC,BU,nu='Z');cl(B,(7.2,-5.55),(7.2,5.55),Z1,ze,[(.68,1.05,2.3),(10.,1.3,2.3)],VE_,BC,nu='z');cl(B,(16.2,-5.55),(16.2,5.55),Z1,ze,[(1.8,1.3,2.3),(9.7,1.3,2.3)],BC,VE_)
    cl(B,(-7.2,.6),(-15.8,.6),Z1,ze,[(7.2,1.3,2.3)],BU,BU);cl(B,(16,.6),(7.4,.6),Z1,ze,[(7.2,1.3,2.3)],VE_,VE_);cl(B,(-16,-2.3),(-23.55,-2.3),Z1,ze,[(1.2,1.3,2.3)],BC,CO);cl(B,(23.55,-1.8),(16,-1.8),Z1,ze,[(6.4,1.3,2.3)],BC,BU)
    # le double escalier : tapis rouge, balustres
    for s in(-1,1):
        x,L,H=s*5.8,6.7,Z1-Z0;marches(B,(x,-3.4,Z0),(0,1),L,H,1.9,MR,TP,plein=False,ep=.3);n=round(H/.18);y=lambda i:-3.4+L*i/n;h=lambda i:Z0+H*i/n+.008
        if B.pres: [(quad(B,[(x-.55,y(i),h(i+1)),(x+.55,y(i),h(i+1)),(x+.55,y(i+1),h(i+1)),(x-.55,y(i+1),h(i+1))],(0,0,1),TO,ROUGE),quad(B,[(x-.55,y(i)-.01,h(i)),(x+.55,y(i)-.01,h(i)),(x+.55,y(i)-.01,h(i+1)),(x-.55,y(i)-.01,h(i+1))],(0,-1,0),TO,ROUGE)) for i in range(n)]
        balus(B,(x-s*.95,-3.3),(x-s*.95,3.3),Z0+.1,Z1)
    balus(B,(-6.8,-4.38),(6.8,-4.38),Z1);balus(B,(4.8,3.38),(-4.8,3.38),Z1)
    [volees(B,T,zk,h,(1,1,1),w,TP if m_==PS else m_) for T,zk,h,w,m_ in((TA,Z0,Z1-Z0,1.53,PS),(TA,Z1,Z2-Z1,1.53,PS),(TB,ZC,Z0-ZC,1.53,PS),(TB,Z0,Z1-Z0,1.53,PS),(TB,Z1,Z2-Z1,1.53,PS),(TR,Z2,Z3-Z2,1.55,W_))]
    # cages fermees : murs pleins, une ouverture encadree par etage
    [cage(B,*q) for q in((-1,Z0,zb),(-1,Z1,ze),(1,ZC,Z0-.35,False,True),(1,Z0,zb,True),(1,Z1,ze))];[cage_comble(B,s,Z2,Z3) for s in(-1,1)];[grille_f(B,(T[0],T[2]-.03,Z2),(T[0]+1.5,T[2]-.03,Z2),1.) for T in(TA,TB)]
    x0,x1,y0,y1=TR;zz=Z3-.3;cl(B,(x0,-3.),(x0,y1),Z2,zz,[],PLA,PLA,nu='Z');cl(B,(x1,y1),(x1,-3.),Z2,zz,[],PLA,PLA,nu='Z');cl(B,(x0-.2,y1),(x1+.2,y1),Z2,zz,[],PLA,PLA,nu='Z');B.lampes+=[(0,-2.2,Z2+2.5,(1.5,1.35,1.),6.,False),(0,2.6,Z3-.5,(1.6,1.45,1.1),6.,False)];cl(B,(x1+.2,-3.),(x0-.2,-3.),Z2,zz,[(1.8,1.3,2.3)],PLA,PLA)
    # la cave
    dalle_poly(B,rc(16.1,23.9,-10.9,7.9),ZC,.3,(),PV,VI,2.4);C=[(16.1,-10.9),(23.9,-10.9),(23.9,7.9),(16.1,7.9)];[mp(B,C[i],C[(i+1)%4],ZC,Z0-.35,.5,[(2.5,5.3,ZC,ZC+2.65,'p')] if i==1 else [],VI,VI,i) for i in range(4)];[bloc_p(B,SOL,19.68,20.32,y-.32,y+.32,ZC,Z0-.35,PS,"xXyY") for y in(-6.4,-1.6)]
    B.dedans+=[(-24,-11,-16,8,Z0-.1,Z3-.3),(-16,-6,16,6,Z0-.1,Z3-.3),(16,-11,24,8,ZC-.1,Z3-.3)]
FA_=lambda:sys.modules['facade']
def meuble(B):
    zb,ze=Z1-.3,Z2-.3;L_=lambda x,y,z,h,r_=.62,n=8,f=1.7:lustre2(B,x,y,z,h,r_,n,f)
    L_(0,-.6,Z1+1.5,ze,1.25,12,2.6);B.lampes+=[(s*4.6,y,Z1+1.6,(.62,.52,.37),8.,False) for s in(-1,1) for y in(-3.2,2.4)];soleil_sol(B,0,-.6,Z0+.006);horloge(B,-2.45,5.34,Z0,0);commode2(B,2.45,5.27,Z0,0,CIELP);[FA_().lanterne_mur(B,repere((x,y),(x-s,y))[0],0.,Z0+2.85,1.,8.) for y,s in((5.55,-1),(-5.55,1)) for x in(-2.45,2.45)];B.lampes+=[(0,2.,Z0+3.2,(.8,.68,.5),9.,False),(0,-3.5,Z0+3.4,(.8,.68,.5),9.,False)];fauteuil(B,-2.5,-5.05,Z0,180,ROUGE);[vase_j(B,s*2.4,-5.1,Z0,3) for s in(-1,1)]
    # cuisine et office
    fourneau(B,-21.,-2.72,Z0,0,zb);crochets(B,-21.,-2.5,Z0+2.5,0,2.4);table2(B,-20,-7.,Z0,90,CREME,2.8,1.1,3);armoire2(B,-23.22,-6.4,Z0,90,0,1.4);r=sols(-16.75,-7.6+3.3,Z0,-90);bx(B,r,-.9,.9,-.35,.3,0,.86,PS,"xXyYZ",0,True);bx(B,r,-.7,.2,-.25,.18,.86,.875,PE,"Z",GRIS);commode2(B,-20.,-10.2,Z0,180,VERT,1.3);L_(-20,-7.,Z0+2.7,zb);canape2(B,-18.3,7.,Z0,0,VERT);table2(B,-18.6,1.8,Z0,0,BLEU,1.4,.9,2,False)
    L_(-18.3,4.6,Z0+2.7,zb,.5,6);L_(-18.2,2.6,Z1+2.4,ze,.5,6);L_(18.2,4.4,Z0+2.7,zb,.5,6);L_(18.2,3.2,Z1+2.4,ze,.5,6)
    # bibliotheque
    [biblio(B,*q) for q in((-15.58,-.9,Z0,90,2.6,3.5,3),(-7.45,-2.7,Z0,-90,2.4,3.5,1),(-7.45,2.27,Z0,-90,2.4,3.5,2),(-11.6,2.15,Z0,180,2.4,2.7,1),(-11.6,1.73,Z0,0,2.4,2.7,3))];chem2(B,-7.5,-.1,Z0,-90,zb,'p1');bureau2(B,-12.2,-2.3,Z0,176);globe(B,-14.8,-3.,Z0);fauteuil(B,-9.4,-1.2,Z0,60,ROUGE);fauteuil(B,-9.5,.7,Z0,115,ROUGE);tapis2(B,-10.6,-1.4,Z0,0,BLEU,4.,2.6);fauteuil(B,-14.6,3.4,Z0,115,VERT);commode2(B,-9.6,5.22,Z0,0,JPALE);L_(-11.4,-2.,Z0+2.9,zb);L_(-11.4,3.8,Z0+2.9,zb)
    if B.pres: q=R((-15.05,-1.6,Z0),(0,1,0),N3(V3(-.12,0,1)));[B.tube([q.p(e,0,0),q.p(e,3.2,0)],.022,AJ,5) for e in(-.2,.2)];[B.tube([q.p(-.2,h,0),q.p(.2,h,0)],.016,AJ,4) for h in np.arange(.3,3.1,.32)]
    # salle de bal
    piano(B,12.4,-.8,Z0,-28);chem2(B,11.6,5.22,Z0,0,zb,'p3');[L_(x,y,Z0+2.9,zb,.8,10,1.9) for x,y in((11.6,-1.4),(20.,-6.4),(20.,-.6))];canape2(B,7.66,.8,Z0,90,ROUGE);canape2(B,23.08,.2,Z0,-90,ROUGE);(billard(B,20.,-3.3,Z0,90) if 'billard' in TA_ else table2(B,20.,-3.3,Z0,8,CREME,2.6,1.05,3));[chaise2(B,x,y,Z0,a,JPALE) for x,y,a in((14.9,5.15,0),(8.2,5.15,0),(18.9,.75,0),(19.9,.75,0),(11.3,-5.1,180),(16.85,-10.1,90),(23.1,-7.,-90))];tapis2(B,20,-3.3,Z0,90,VERT,4.6,3.2);tapis2(B,9.6,-1.8,Z0,90,ROUGE,3.2,2.);commode2(B,20.,2.7,Z0,180,JPALE) if 0 else None
    # etage : chambres, bain, salon
    lit2(B,-20.6,-3.75,Z1,0,ROUGE);armoire2(B,-23.22,-6.5,Z1,90);commode2(B,-20.,-10.2,Z1,180,CIELP,1.2,2);fauteuil(B,-17.2,-9.,Z1,-60,JPALE);tapis2(B,-20.4,-6.6,Z1,0,ROUGE,3.6,2.4);L_(-20,-7.3,Z1+2.4,ze,.5,6);baignoire(B,-17.4,.6,Z1,90);commode2(B,-17.6,7.4,Z1,0,CIELP);tapis2(B,-19.,.6,Z1,90,CIELP,1.8,1.1)
    lit2(B,-12.2,-.75,Z1,0,BLEU);commode2(B,-10.2,.05,Z1,0,CREME,1.1,2);armoire2(B,-7.55,-2.,Z1,-90);bureau2(B,-12.,-4.6,Z1,180);tapis2(B,-10.6,-3.,Z1,0,CIELP,2.8,1.9);lit2(B,-10.4,1.95,Z1,180,VERT);chem2(B,-7.5,2.7,Z1,-90,ze,'q1');fauteuil(B,-9.2,4.7,Z1,-20,JPALE);armoire2(B,-15.5,2.2,Z1,90)
    canape2(B,11.6,.1,Z1,0,BLEU);fauteuil(B,9.5,-2.4,Z1,110,JPALE);fauteuil(B,13.4,-2.5,Z1,-100,JPALE);table2(B,11.4,-2.3,Z1,0,CREME,1.2,.8,1,False);tapis2(B,11.4,-2.2,Z1,0,VERT,3.4,2.4);biblio(B,15.75,-1.6,Z1,-90,2.2,2.7,2);chem2(B,15.72,2.4,Z1,-90,ze,'q3');lit2(B,11.8,1.95,Z1,180,JPALE);commode2(B,13.7,1.15,Z1,180,ROUGE,1.1,2);armoire2(B,7.75,2.6,Z1,90)
    lit2(B,20.6,-3.2,Z1,0,BLEU);armoire2(B,23.2,-3.4,Z1,-90);bureau2(B,18.6,-9.6,Z1,178);fauteuil(B,22.4,-9.2,Z1,-130,ROUGE);tapis2(B,20.4,-6.4,Z1,0,BLEU,3.4,2.2);L_(20,-7.,Z1+2.4,ze,.5,6);canape2(B,18.,7.,Z1,0,ROUGE);commode2(B,19.4,-1.3,Z1,180,VERT);[L_(x,y,Z1+2.5,ze,.42,6,1.3) for x,y in((-11.5,-3.),(-11.5,3.6),(11.5,-3.),(11.5,3.6))]
    [image(B,*q) for q in((-15.77,-3.4,90,Z1+1.7,'q0',.8),(-15.77,3.6,90,Z0+1.9,'q2',1.),(6.97,-1.,-90,Z1+2.,'grand',2.6),(-6.97,-1.,90,Z1+2.,'p0',2.1),(-17.6,-2.28,180,Z1+1.9,'p2',1.) if 0 else (-22.9,-2.53,0,Z1+1.9,'p2',1.),(19.4,1.07,0,Z0+2.2,'q4',1.),(21.6,1.07,0,Z0+2.3,'grand',1.9),(7.43,2.6,90,Z0+2.4,'p0',1.7),(7.43,-2.4,90,Z0+2.3,'q0',1.),(9.2,.57,0,Z1+1.8,'p1',1.2))]
    # grenier et cave
    [tas(B,x,y,Z2,a,i) for i,(x,y,a) in enumerate(((-13.,-3.6,8),(-12.2,1.,70),(-9,3.6,-10),(-8.6,-1.6,100),(-5.2,.8,20),(-4.8,-3.4,5),(4.8,-3.4,-12),(5.4,1.6,85),(8.8,-1.2,15),(9.2,3.6,0),(12.4,.4,60),(12.8,-3.4,-6),(18.2,-.6,40),(18.8,5.2,10),(-18.6,-.8,-30),(-18.4,4.8,95)))];cheval(B,2.9,-2.8,Z2,30);armoire2(B,-15.,2.2,Z2,90,0,1.3,1.95);[B.lampes.append((x,0. if x else -4.,Z2+2.4,(2.,1.8,1.4),11.,False)) for x in(-19.,-10.,0.,10.,19.)]
    tonneaux(B,17.3,-4.,ZC,90,4);tonneaux(B,18.6,-9.8,ZC,0,3);[casier_vin(B,x,2.2,ZC,0) for x in(17.6,19.2)];tonneaux(B,22.7,-1.2,ZC,90,3);[B.lampes.append((x,y,ZC+2.6,(1.6,1.35,.95),9.,False)) for x,y in((18.2,-7.8),(21.8,-3.8),(19.,.6),(18.,5.))]
exec(open(D+'donnees/toit_ml.py',encoding='utf8').read())
def manoir(B): coque(B);meuble(B);combles(B);dehors(B)
