# autres_ml.py : orangerie, ecuries, remise, pigeonnier, maisons du gardien et du jardinier, lavoir, gloriette, etang, tunnel (lu par bat_ml.py)
def citronnier(B,x,y,z,s=1.,g=0):
    """a clipped shrub in its stone tub: one uneven ball on a short trunk, or two balls, small oranges (no flat leaves)"""
    r=sols(x,y,z,g*17%30);w=.38*s;B.bloc(r,-w,w,-w,w,0,.8*s,"xXyYZ");B.boite(r,-w,w,-w,w,0,.60*s,TP,"xXyY");B.boite(r,-w-.05,w+.05,-w-.05,w+.05,.60*s,.70*s,TP,"xXyYzZ");B.boite(r,-w-.04,w+.04,-w-.04,w+.04,0,.09*s,TP,"xXyYZ")
    B.boite(r,-w+.05,w-.05,-w+.05,w-.05,.60*s,.705*s,'ind_bf_terre',"Z");q=random.Random(g);n,m=(14,9) if B.pres else (8,5) if B.moyen else (6,4);L=[(1.72*s,.56*s)] if g%3 else [(1.32*s,.50*s),(2.02*s,.33*s)];B.loin or B.tube([(x,y,z+.6*s),(x,y,z+1.6*s)],.045*s,W_,6)
    for h0,R0 in L:
        a,b_=q.uniform(0,6),q.uniform(0,6);V=[];U=[]
        for i in range(n+1):
            for j in range(m+1): u,v=2*math.pi*(i%n)/n,math.pi*j/m;k=R0*(1+(.055*math.sin(3*u+a)*math.sin(2*v+b_)+.04*math.sin(5*u+b_+3*v)+(q.uniform(-.02,.02) if 0<i<n else 0))*math.sin(v));V.append((x+k*S__(v)*C_(u),y+k*S__(v)*S__(u),z+h0-k*.96*C_(v)));U.append((u*R0/1.1,v*R0/1.1))
        X=[t for i in range(n) for j in range(m) for t in((i*(m+1)+j,(i+1)*(m+1)+j,(i+1)*(m+1)+j+1),(i*(m+1)+j,(i+1)*(m+1)+j+1,i*(m+1)+j+1))];V=np.array(V);N=lisse(V,X);N[:m+1]=N[-m-1:]=N3_(N[:m+1]+N[-m-1:]);B.tri(HF,V,N,np.array(U),0,X)
        if B.pres:
            for i in range(6): u,v=q.uniform(0,6.3),q.uniform(.9,2.2);B.tour((x+R0*.97*S__(v)*C_(u),y+R0*.97*S__(v)*S__(u),z+h0-R0*.94*C_(v)-.05),[(0,0),(.05,.03),(.05,.08),(0,.11)],PE,6,ORANGE)
def orangerie(B):
    X,Y,H=13.,4.2,4.9;z=.3;dalle_poly(B,rc(-X+G,X-G,-Y+G,Y-G),z,.9,(),MR,PS,2.6);n=9
    O=[(1.9+2.775*i,'g' if i in(1,4,7) else 'G') for i in range(n)];fac_kit(B,(-X,-Y),(X,-Y),z,H,O,PS,BC,.4,2,VTENDRE,None,(1,1),'c',socle=1.2);fac_kit(B,(X,-Y),(X,Y),z,H,[(4.2,'g')],PS,BC,.4,3,VTENDRE,None,(1,1),'c',socle=1.2);fac_kit(B,(X,Y),(-X,Y),z,H,[(3.,'f'),(13.,'d'),(22.6,'f')],PS,BC,.4,4,VTENDRE,VTENDRE,(1,1),True,socle=1.2,tp=VERT);fac_kit(B,(-X,Y),(-X,-Y),z,H,[(4.2,'g')],PS,BC,.4,5,VTENDRE,None,(1,1),'c',socle=1.2)
    [B.boite(SOL,-8.75,8.75,*sorted((s_*(Y-.44),s_*(Y+.01))),H-.12,H+.015,TP,'xXyYzZ') for s_ in(-1,1)]
    T=(-11.4,-8.55,2.45,3.75);r_=repere((-X,-Y),(X,-Y))[0];[(FA._bo(B,r_,x-.24,x+.24,z-.3,H-.8,-.02,.11,PS,'xXyYZ'),B.pres and [FA._bo(B,r_,x-.29,x+.29,a,b_,-.02,.16,PS) for a,b_ in((z-.3,z+.5),(H-1.02,H-.82))]) for x in [1.9+2.775*(i+.5) for i in range(n-1)]]
    for q in((-X+G,-11.4,-Y+G,Y-G),(-11.4,-8.6,-Y+G,2.45),(-11.4,-8.6,3.78,Y-G),(8.6,X-G,-Y+G,Y-G)): dalle_poly(B,rc(*q),H,.3,[],DL,PF,2.6)
    for i in range(-3,4): x=i*2.45;B.loin or [B.barre((x,s*(Y-.2),H+.05),(x,0,H+2.3),(0,0,1),.07,.09,PE,VTENDRE) for s in(-1,1)]
    for s in(-1,1): Q=[(-8.6,s*(Y-.1),H+.02),(8.6,s*(Y-.1),H+.02),(8.6,0,H+2.35),(-8.6,0,H+2.35)];n_=V3(0,s*2.3,4.1);quad(B,Q,n_,VE,bute=True);quad(B,[tuple(V3(*k)-N3(n_)*.02) for k in Q[::-1]],-n_,VE);B.loin or [B.barre((-8.6,s*(Y-.1)*(1-f),H+2.33*f+.02),(8.6,s*(Y-.1)*(1-f),H+2.33*f+.02),(0,0,1),.05,.05,PE,VTENDRE) for f in(.25,.5,.75)]
    B.barre((-8.7,0,H+2.4),(8.7,0,H+2.4),(0,0,1),.16,.16,PE,VTENDRE);B.pres and [B.tour((x,0,H+2.45),[(.09,0),(.05,.1),(.12,.24),(0,.42)],PE,8,OCRE) for x in(-8.6,0,8.6)]
    for x,s in((-8.6,-1),(8.6,1)):      # pignons de verre ; celui de gauche s'ouvre au-dessus de l'escalier
        g_=[(-Y+.1,H),(2.3,H),(2.3,H+2.33*(1-2.3/(Y-.1))),(0,H+2.33)] if s<0 else [(-Y+.1,H),(Y-.1,H),(0,H+2.33)];quad(B,[(x,*q) for q in g_],(s,0,0),VE,bute=True);quad(B,[(x-s*.02,*q) for q in g_[::-1]],(-s,0,0),VE)
        if not B.loin: B.barre((x,-Y+.1,H+.03),(x,2.3 if s<0 else Y-.1,H+.03),(0,0,1),.07,.07,PE,VTENDRE);[B.barre((x,y,H),(x,y,H+2.33*(1-abs(y)/(Y-.1))),(1,0,0),.05,.05,PE,VTENDRE) for y in(-2.3,-1.1,0.,1.1,2.3)]
    for s in(-1,1): P=[(s*8.75,-Y+.15),(s*(X-.15),-Y+.15),(s*(X-.15),Y-.15),(s*8.75,Y-.15)];[balus(B,p,q,H) for p,q in zip(P[:2],P[1:3])]
    marches(B,(-5.4,3.12,z),(-1,0),6.,H-z,1.36,PS,PS,plein=True);garde(B,[(-5.4,2.47,z),(-11.4,2.47,H)],.95,VTENDRE,plinthe=False);grille_f(B,(-8.6,2.4,H),(-11.35,2.4,H),1.);B.tablier(-12.95,Y-.12,12.95,Y+1.25,H+.02,LM,.12,VTENDRE);garde(B,[(-12.9,Y-.1,H),(-12.9,Y+1.2,H),(12.9,Y+1.2,H),(12.9,Y-.1,H)],1.05,VTENDRE,plinthe=False);grille_f(B,(-11.4,Y-.35,H),(-8.7,Y-.35,H),1.);[B.boite(SOL,x-.05,x+.05,Y,Y+1.1,H-.4,H-.1,PE,"xXyYz",VTENDRE) for x in np.arange(-12.6,12.7,2.8)]
    # passage par les cotes de la balustrade vers la coursive
    [citronnier(B,x,y,z,s,int(x*3)%11) for x,y,s in((-7.4,-2.6,1.1),(-4.4,-.4,1.3),(-1.6,-2.5,1.),(1.4,.9,1.35),(4.2,-2.6,1.05),(7.,-.2,1.25),(10.4,2.,1.1),(10.6,-2.4,1.),(-10.8,-2.2,1.05),(4.6,2.9,1.),(7.6,2.9,1.1))];[canape2(B,x,3.2,z,0,t) for x,t in((-1.4,VERT),(1.6,JPALE)) if x<0];table2(B,-1.2,1.4,z,10,VTENDRE,1.3,.9,1);[vase_j(B,x,y,H,k) for k,(x,y) in enumerate(((-9.8,-3.2),(-12.,-3.),(9.8,3.),(11.9,-3.1),(12.,2.6)))]
    B.lampes.append((-5.,0,z+3.6,(1.5,1.4,1.1),9.,False));B.lampes.append((6.,0,z+3.6,(1.5,1.4,1.1),9.,False));si(B,repere((-X,-Y),(X,-Y))[0],'orangerie',13.,4.32+.12,2.6,.1);lierre(B,repere((X,Y),(-X,Y))[0],8.,4.4,3.6,4.,2);V_.trottoir(B,[(-X,-Y),(X,-Y),(X,Y),(-X,Y)],1.5,.03);B.dedans.append((-X,-Y,X,Y,0,H-.3));[perron(B,*q) for q in ()]
def stalle(B,x,y,z,a,k):
    """a horse box: oak boards, iron bars, name plate, straw"""
    r=sols(x,y,z,a);
    for q in((-1.5,1.5,-1.55,-1.47,0),(-1.54,-1.46,-1.55,1.6,1)):
        u0,u1,v0,v1,s=q
        if s==0: u1=.2
        B.boite(r,u0,u1,v0,v1,0,1.35,W_,"xXyYZ",fil='z');B.bloc(r,u0,u1,v0,v1,0,1.35);B.loin or B.boite(r,u0,u1,v0,v1,2.1,2.18,PE,"xXyYzZ",SOMBRE);B.pres and [B.tube([r.p(*c,1.35),r.p(*c,2.12)],.014,PE,4,SOMBRE) for c in([(u,-1.51) for u in np.arange(-1.4,.2,.16)] if s==0 else [(-1.5,v) for v in np.arange(-1.5,1.6,.16)])]
    if B.pres: e=r.a(.2,-1.51,0).rz(-1.9);B.boite(e,0,1.2,-.03,.03,.08,1.3,W_,"xXyYzZ",fil='z');[B.boite(e,0,1.2,-.045,.045,h,h+.09,PE,"xXyYzZ",SOMBRE) for h in(.2,1.1)];f=R(r.p(-.65,-1.55,0),r.x,r.z);si(B,f,'c%d'%k,0,1.05,.8,.012);butte(B,1.1,.9,.22,TO,k+3,*r.p(.1,.4,0)[:2],z,False) if 0 else [foin(B,*r.p(.9,1.1,0)[:2],z,a+12*k,1+k%2)];B.tour(r.p(-1.1,1.2,0),[(.2,0),(.24,.32),(.22,.32),(.2,.05),(0,.05)],PE,10,(BLEU,ROUGE,VERT)[k%3])
def ecuries(B):
    za,zb_=.15,3.9;H=6.2;V=TA_=None;T0=(-13.6,-9.,-3.95,-2.55);T1=(9.8,14.,3.,4.05);RO=FA.ROUGE_B;ZT=za-3.65
    dalle_poly(B,rc(-15+G,15-G,-4.5+G,4.5-G),za,.3,[T0],PV,PLA,2.6);dalle_poly(B,rc(7+G,15-G,4.5-G,13-G),za,.9,(),PV,VI,2.6);T2=(-3.4,1.4,2.58,4.05);dalle_poly(B,rc(-15+G,15-G,-4.5+G,4.5-G),zb_,.28,[T2,(3.4,5.6,-1.4,.8)],W_,PLA,2.6);B.loin or [B.barre((x,-4.1,zb_-.4),(x,2.4 if -3.6<x<1.5 else 4.1,zb_-.4),(0,0,1),.18,.24,W_,0,False) for x in(-13.4,-10.6,-7.8,-5.,-2.2,.6,3.,6.,8.8,11.6,14.)]
    F_=[((-15,-4.5),(15,-4.5),[(3.,'f'),(7.2,'D'),(11.4,'f'),(15.6,'F'),(19.8,'f'),(23.6,'D'),(27.4,'f')],[(4.,'f'),(9.6,'f'),(15.,'f'),(20.4,'f'),(26.,'f')],(1,1)),((15,-4.5),(15,13),[(4.5,'D'),(9.4,'f'),(14.4,'f')],[(4.5,'B')],(1,1)),((15,13),(7,13),[(4.,'D')],[],(1,1)),((7,13),(7,4.5),[(2.2,'f'),(6.,'d')],[],(1,0)),((7,4.5),(-15,4.5),[(3.,'d'),(7.,'f'),(13.,'D'),(17.,'f'),(20.,'f')],[(3.4,'f'),(9.,'f'),(14.6,'f'),(19.,'f')],(0,1)),((-15,4.5),(-15,-4.5),[(4.5,'f')],[(4.5,'B')],(1,1))]
    for i,(p,q,o0,o1,co) in enumerate(F_):
        aile=i in(2,3);L=math.dist(p,q);fac_kit(B,p,q,za,zb_,o0,RO,BC,.4,i,BL_,VERT,co,True if not aile and i!=1 else None,socle=1.2,tp=VERT)
        if aile: pass
        elif i==1: r=fac_kit(B,(15,-4.5),(15,4.5),zb_,H,o1,RO,BC,.4,i,BL_,None,(1,1),False,tp=VERT)
        else: fac_kit(B,p if i!=4 else (15,4.5),q,zb_,H,o1 if i!=4 else [(11.4,'f'),(17.,'f'),(22.6,'f'),(27.,'f'),(4.,'B') if 0 else (4.,'f')],RO,BC,.4,i+3,BL_,VERT if i!=5 else None,(1,1),False)
    [pignon_kit(B,p,q,H,3.,.4,RO,BC) for p,q in(((15,-4.5),(15,4.5)),((-15,4.5),(-15,-4.5)))];toit_kit(B,-15,15,-4.5,4.5,H,H+3.,'x',.45,.4,SL,PLA);[pignon_kit(B,(15,13),(7,13),zb_,2.6,.4,RO,BC)];toit_kit(B,7,15,4.5,13,zb_,zb_+2.6,'y',.4,.35,SL,PLA);quad(B,[(7,4.52,zb_),(15,4.52,zb_),(11,4.52,zb_+2.6)],(0,1,0),RO)
    if not B.loin: [B.barre((x,-4.3,H+.1),(x,4.3,H+.1),(0,0,1),.2,.22,W_,0,False) or (B.barre((x,0,H+.1),(x,0,H+2.9),(1,0,0),.18,.18,W_,0,False)) for x in np.arange(-12.,13.,4.)]
    r=repere((15,-4.5),(15,4.5))[0];si(B,r,'lune',4.5,H+1.2,1.1,.05);si(B,repere((-15,-4.5),(15,-4.5))[0],'ecuries',15.,3.32,2.6,.08)
    for p,q,X_ in(((-15,-4.5),(15,-4.5),(.75,13.5,29.25)),((7,4.5),(-15,4.5),(10.9,21.3))): r=repere(p,q)[0];[FA.descente(B,r,x,.1,H+.25,FA.T_GRIS) for x in X_];FA.coffret(B,r,X_[1]+1.,1.3)
    # le clocheton
    B.boite(SOL,-.7,.7,-.7,.7,H+2.2,H+3.7,PE,"xXyYZ",BL_);[B.boite(sols(0,0,H+3.7,45*k),-.95 if k%2==0 else .5,-.8 if k%2==0 else .6,-.08,.08,0,.9,PE,"xXyY",BL_) for k in range(8) if 0];[B.boite(SOL,u-.07,u+.07,v-.07,v+.07,H+3.7,H+4.6,PE,"xXyY",BL_) for u in(-.6,.6) for v in(-.6,.6)];base27.cone_toit(B,(0,0),.75,H+4.6,1.7,4,0.,.2,SL,fleche=True)
    # escalier du tunnel, piece sous le plancher
    esc(B,(T0[0]+.05,-3.25,ZT),(1,0),4.5,za-ZT,1.3,PS,VI);cl(B,(-8.4,-2.55+.2),(-12.3,-2.55+.2),ZT,za-.3,[],VI,VI,nu='zZ');pan_(B,[(-9.,-3.9,ZT),(-9.,-2.4,ZT),(-9.,-2.4,za-.3),(-9.,-3.9,za-.3)],(1,0,0),.2,VI);grille_f(B,(T0[0],T0[3]+.05,za),(T0[1],T0[3]+.05,za),1.);grille_f(B,(T0[0]-.05,T0[2],za),(T0[0]-.05,T0[3],za),1.);C=[(-14.6,-4.2),(-8.,-4.2),(-8.,4.2),(-14.6,4.2)];dalle_poly(B,C,ZT,.3,(),PV,VI,2.4);xs=XS
    for i in range(4): p,q=C[i],C[(i+1)%4];mp(B,p,q,ZT,za-.3,.4,[(-8.-xs-1.4,-8.-xs+1.4,ZT,ZT+2.65,'p')] if i==2 else [],VI,VI,i)
    tonneaux(B,-8.8,1.6,ZT,90,3);B.lampes.append((-11.,0,ZT+2.5,(1.6,1.35,.95),9.,False));image(B,-13.,-4.02+.25,180,za+1.9,'cave',.9)
    [stalle(B,x,y,za,a,k) for k,(x,y,a) in enumerate(((-5.4,-2.4,180),(-2.2,-2.4,180),(1.,-2.4,180),(4.2,-2.4,180)))];[stalle(B,x,y,za,0,k) for k,x,y in((4,-6.8,2.5),(5,-5.+1.5,2.5)) if x<-6]
    esc(B,(1.3,3.35,za),(-1,0),4.6,zb_-za,1.5,W_,W_);flanc(B,-3.4,1.3,2.58,4.1,za,zb_-.28);grille_f(B,(-3.4,2.53,zb_),(1.45,2.53,zb_),1.);grille_f(B,(1.45,2.53,zb_),(1.45,4.07,zb_),1.);[grille_f(B,p,q,1.) for p,q in(((3.4,-1.4,zb_),(5.6,-1.4,zb_)),((3.4,.8,zb_),(5.6,.8,zb_)),((3.4,-1.4,zb_),(3.4,.8,zb_)))]
    [foin(B,x,y,zb_,a,n) for x,y,a,n in((-13.,-3.2,0,3),(-11.8,-3.3,10,2),(-12.8,2.8,90,2),(-8.4,-3.,5,3),(-6.6,1.,40,2),(-1.4,-3.2,0,3),(-.3,-3.1,-12,1),(6.4,3.2,90,3),(8.4,-2.8,15,2),(9.5,-2.9,0,3),(12.6,2.8,80,2),(13.4,-1.6,0,1))];carrosse(B,11.,8.6,za,82,BLEU);armoire2(B,7.75,11.4,za,90);bx(B,sols(14.2,11.6,za,-90),-1.,1.,-.35,.35,0,.85,W_,"xXyYZ",0,True);tonneau(B,8.3,-3.4,za,0);tonneau(B,9.1,-3.6,za,0);foin(B,12.8,-3.2,za,10,2);foin(B,13.8,.9,za,80,1)
    if B.pres: [(B.tube([(14.5,y,za+1.7),(14.2,y,za+1.75)],.03,W_,5),cous(B,sols(14.1,y,za+1.8,0),-.22,.22,-.16,.16,-.1,.14,TO,t,3,3.)) for y,t in((8.,ORANGE),(8.8,ROUGE),(9.6 if 0 else 7.2,OCRE))]
    B.lampes+=[(x,0.,zb_-.6,(1.6,1.4,1.),9.,False) for x in(-6.,4.,11.)]+[(11.,8.6,zb_-.4,(1.5,1.3,.9),8.,False)]+[(x,0.,zb_+2.,(1.8,1.6,1.2),10.,False) for x in(-11.,-4.,3.,10.)];lierre(B,repere((7,13),(7,4.5))[0],4.2,3.6,2.,3.2,4);V_.trottoir(B,[tuple(map(float,p)) for p in PM.BAT['ecuries']['P']],2.3,.03);B.dedans+=[(-15,-4.5,15,4.5,0,H),(7,4.5,15,13,0,zb_)]
def roue_c(B,r,x,y,R0):
    """a black wheel with its iron tyre and yellow spokes, standing along r.x"""
    if B.loin: return
    n=18 if B.pres else 8;c=r.p(x,y,R0);P=[tuple(c+r.x*C_(2*math.pi*i/n)*(R0-.045)+r.z*S__(2*math.pi*i/n)*(R0-.045)) for i in range(n+1)];B.tube(P,.045,PE,6,SOMBRE);B.pres and ([B.tube([tuple(c),P[i]],.018,PE,4,OCRE) for i in range(0,n,2)],B.tube([tuple(c-r.y*.1),tuple(c+r.y*.1)],.08,PE,8,OCRE,bouts=True))
def carrosse(B,x,y,z,a,t=BLEU):
    """a closed carriage: curved body, glass doors, lamps, four big black wheels"""
    r=sols(x,y,z,a);B.bloc(r,-1.9,1.9,-.8,.8,0,2.1,"xXyYZ");[roue_c(B,r,u,s*.78,R0) for u,R0 in((-1.15,.62),(1.25,.48)) for s in(-1,1)]
    if B.loin: B.boite(r,-1.,1.,-.62,.62,.7,2.1,PE,"xXyYZ",t);return
    C=[(-.95,1.0),(-.6,.68),(.6,.68),(.95,1.0),(1.05,1.5),(.95,2.12),(-.95,2.12),(-1.05,1.5)];w=lambda p,s:tuple(r.p(p[0],s*.62,p[1]));[quad(B,[w(p,-1),w(q,-1),w(q,1),w(p,1)],r.x*(q[1]-p[1])*1.-r.z*(q[0]-p[0]),PE,t) for p,q in zip(C,C[1:]+C[:1])];[quad(B,[w(p,s) for p in C],r.y*s,PE,t) for s in(-1,1)];B.boite(r,-1.08,1.08,-.7,.7,2.12,2.22,PE,"xXyYzZ",SOMBRE)
    B.pres and [(B.boite(r,-.34,.34,s*.62-.02,s*.62+.02,.78,2.04,PE,"xXyYzZ",CREME),B.boite(r,-.26,.26,s*.635-.02,s*.635+.02,1.4,1.95,VE,"yY"),B.tour(r.p(.95,s*.72,1.5),[(.07,0),(.09,.2),(.03,.3)],PE,6,OCRE)) for s in(-1,1)];B.boite(r,1.05,1.6,-.5,.5,1.25,1.33,TO,"xXyYzZ",ROUGE);B.boite(r,1.5,1.6,-.45,.45,.8,1.25,PE,"xXyYzZ",t);[B.barre(r.p(-1.5,s*.35,.62),r.p(1.6,s*.35,.62),(0,0,1),.08,.08,PE,OCRE) for s in(-1,1)];[B.tube([r.p(u,-.78,R0),r.p(u,.78,R0)],.04,PE,6,SOMBRE) for u,R0 in((-1.15,.62),(1.25,.48))];[B.tube([r.p(1.5,s*.3,.55),r.p(3.1,s*.35,.35)],.03,W_,5) for s in(-1,1)]
XS=PM.XS
def remise(B):
    """the carriage house: three great doors, a wooden gallery, a tiled roof"""
    X,Y,za,zg,H=8.5,4.8,.15,3.6,5.6;JA=ENDUIT;dalle_poly(B,rc(-X+G,X-G,-Y+G,Y-G),za,.9,(),PV,VI,2.6);T=(-1.2,3.4,2.88,4.32)
    dalle_poly(B,rc(-X+G,X-G,.6,Y-G),zg,.22,[T],W_,PLA,2.4);B.loin or [B.barre((x,.7,zg-.33),(x,2.7 if -1.4<x<3.6 else 4.4,zg-.33),(0,0,1),.16,.22,W_,0,False) for x in(-7.4,-5.6,-3.6,-1.6,0.,2.,3.8,5.6,7.4)]
    for i,(p,q,O,o1) in enumerate((((-X,-Y),(X,-Y),[(3.,'D'),(8.5,'D'),(14.,'D')],[(5.7,'f'),(11.3,'f')]),((X,-Y),(X,Y),[(2.6,'f'),(7.2,'d')],[(4.8,'f')]),((X,Y),(-X,Y),[(3.4,'f'),(8.2,'f'),(13.6,'d')],[(3.4,'f'),(13.6,'f')]),((-X,Y),(-X,-Y),[(4.8,'f')],[(4.8,'B')]))): fac_kit(B,p,q,za,zg,O,FA.ROUGE_B,BC,.4,i,BL_,None,(1,1),False,socle=1.2,tp=BORDEAUX);fac_kit(B,p,q,zg,H+.6,o1,JA,BC,.4,i+4,BL_,VERT if i!=3 else None,(1,1),False);B.boite(repere(p,q)[0],-.05,math.dist(p,q)+.05,zg-.1,zg+.1,0,.09,PS,"xXyYZ")
    [pignon_kit(B,p,q,H+.6,3.,.4,JA,BC) for p,q in(((X,-Y),(X,Y)),((-X,Y),(-X,-Y)))];toit_kit(B,-X,X,-Y,Y,H+.6,H+3.6,'x',.5,.45,TLM,PLA);garde(B,[(-X+.4,.65,zg),(X-.4,.65,zg)],1.,BORDEAUX,plinthe=False);esc(B,(3.4,3.64,za),(-1,0),4.6,zg-za,1.5,W_,W_);flanc(B,-1.2,3.4,2.88,4.4,za,zg-.22);grille_f(B,(-1.2,2.83,zg),(3.45,2.83,zg),1.);grille_f(B,(3.45,2.83,zg),(3.45,4.37,zg),1.);[(B.boite(SOL,x-.12,x+.12,.5,.74,za,zg-.2,W_,"xXyY",fil='z'),B.bloc(SOL,x-.12,x+.12,.5,.74,za,zg-.2,"xXyY")) for x in(-5.6,0.,5.6)];[B.loin or B.barre((x,-Y+.2,H+.5),(x,Y-.2,H+.5),(0,0,1),.2,.2,W_,0,False) for x in(-4.,0.,4.)]
    carrosse(B,-5.4,-1.6,za,94,BORDEAUX);carrosse(B,5.7,-1.4,za,86,VERT);[roue_c(B,sols(x,y,za,a),0,0,R0) for x,y,a,R0 in((-7.7,3.9,0,.6),(-6.6,4.15,4,.48))];tonneau(B,7.4,3.6,za,0);bx(B,sols(1.2,1.7,za,0),-1.2,1.2,-.4,.4,.8,.88,W_,"xXyYzZ",0);B.bloc(sols(1.2,1.7,za,0),-1.2,1.2,-.4,.4,0,.88,"xXyYZ");[bx(B,sols(1.2,1.7,za,0),u-.06,u+.06,-.34,.34,0,.8,W_,"xXyY") for u in(-1.,1.)];[malle(B,x,y,zg,a,k) for k,(x,y,a) in enumerate(((-7.4,4.,0),(-6.2,4.1,8),(6.8,3.9,-6),(5.6,2.,60)))];[foin(B,x,y,zg,a,2) for x,y,a in((-4.6,1.8,20),(7.4,1.6,85))];B.lampes+=[(x,-1.5,4.6,(1.7,1.5,1.1),10.,False) for x in(-4.5,4.5)];V_.trottoir(B,rc(-X,X,-Y,Y),1.4,.03);B.dedans.append((-X,-Y,X,Y,0,H+.6))
def pigeonnier(B):
    n,rot,ape,ep=12,0.,4.25,.6;Z=[.2,3.6,6.8,10.];O=(0.,0.);ouv={}
    for k in range(n):
        a=round(360.*k/n,1);v=ouv.setdefault(a,[])
        if k in(3,9): v.append((1.3,Z[0],Z[0]+2.4,'p'))
        elif k%3==1: v.append((.8,Z[0]+1.1,Z[0]+2.3,'f'))
        for j,z in enumerate(Z[1:-1]): (k+j)%3==0 and v.append((.95,z+.8,z+2.3,'f'))
    zt=Z[-1];FA=base27.tour_murs(B,O,ape,ep,-1.2,zt,n,rot,ouv,me=PS,mi=BC,chaine=False,bandes=[z-.25 for z in Z[1:]]);base27.anneau(B,O,ape-ep+.02,Z[0],n,rot,0,PV,.3)
    for z in Z[1:]: base27.anneau(B,O,ape-(ep if z<zt else 0)+.02,z,n,rot,1.75,W_ if z<zt else DL,.24,PLA)
    K=[(0,Z[0])];a=0
    for z in Z[1:]: K+=[(a+315,z),(a+360,z)];a+=360
    base27.colimacon(B,O,.2,1.68,K,m=W_,mb=W_,noyau=(Z[0],zt+1.05));[garde(B,[(1.66*C_(rd(g)),1.66*S__(rd(g)),z0_+(z1_-z0_)*g/315.+.05) for g in np.linspace(14,306,11)],.95,SOMBRE,plinthe=False) for z0_,z1_ in zip(Z,Z[1:])];[base27.rond_garde(B,O,1.8,z,60,300,.98) for z in Z[1:]]
    A8=base27.facettes(O,ape,n,rot)      # en haut : une galerie ouverte sous la fleche
    for k,(p,q) in A8.items(): r,L=repere(p,q);B.boite(r,-.16,.16,zt,zt+2.7,-.32,0,PS,"xXzZ");B.bloc(r,-.16,.16,zt,zt+2.7,-.32,0,"xXzZ");balus(B,r.p(.16,0,-.16)[:2],r.p(L-.16,0,-.16)[:2],zt) if B.pres else (B.boite(r,0,L,zt,zt+.95,-.25,-.05,PS,"zZY"),B.bloc(r,0,L,zt,zt+.95,-.25,-.05));B.boite(r,0,L,zt+2.6,zt+2.95,-.36,.06,PS,"xXyYzZ")
    base27.cone_toit(B,O,ape,zt+2.95,5.4,n,rot,.45,SL,fleche=True)
    if B.pres:
        for k in range(n):       # les nids, en rangs dans l'epaisseur du mur
            a=rd(360*k/n)
            for j,z in enumerate(Z[1:-1]):
                if (k+j)%3: r=R(((ape-ep)*C_(a),(ape-ep)*S__(a),z),(S__(a),-C_(a),0),(0,0,1));[(B.boite(r,u-.15,u+.15,h,h+.26,0,.02,PE,"xXyYZ",SOMBRE),B.boite(r,u-.2,u+.2,h-.05,h,0,.14,PS,"xXyYZ")) for u in(-.6,0,.6) for h in(.5,1.1,1.7,2.3)]
    [foin(B,3.*C_(rd(a)),3.*S__(rd(a)),Z[0],a+90,1) for a in(30,200)];malle(B,2.9,.4,Z[1],80);tonneau(B,-2.8,1.1,Z[0],0);malle(B,-2.7,-1.,Z[2],110,1);[B.lampes.append((2.4,.6,z+2.3,(1.4,1.2,.9),7.,False)) for z in Z[:-1]];lierre(B,repere(*FA[5])[0],1.1,7.2,2.2,5.6,3);lierre(B,repere(*FA[6])[0],1.1,6.,2.2,4.6,4);[pied(B,repere(p,q)[0],math.dist(p,q),0.,k,1.2,.4) for k,(p,q) in FA.items() if k%2];B.dedans.append((-4,-4,4,4,0,zt+2.6))
def maison(hx,hy,mur,toit,tv,LV_,fr,porche):
    """a small two-level house: door and window all round, a stair, a bedroom under the roof, a balcony on the gable"""
    def f(B):
        za,zb_=.2,3.2;H=zb_+2.35;T=(-hx+1.35,-hx+5.05,hy-1.85,hy-.42);dalle_poly(B,rc(-hx+G,hx-G,-hy+G,hy-G),za,.9,(),PH if fr else MR,VI,2.4);dalle_poly(B,rc(-hx+G,hx-G,-hy+G,hy-G),zb_,.26,[T],PQ_,BC,2.4);a,b_=2*hx,2*hy
        for i,(p,q,o0,o1) in enumerate((((-hx,-hy),(hx,-hy),[(a*.2,'f'),(a*.5,'d'),(a*.8,'F')],[(a*.28,'f'),(a*.72,'F')]),((hx,-hy),(hx,hy),[(b_*.5,'f')],[(b_*.5,'B')]),((hx,hy),(-hx,hy),[(a*.335,'d')],[(a*.3,'f')]),((-hx,hy),(-hx,-hy),[(b_*.62,'F')],[(b_*.6,'f')]))): fac_kit(B,p,q,za,zb_,o0,mur,PA['vert'] if fr else BC,.35,i,BL_,tv,(1,1),False,socle=1.2,tp=tv,rid=ROUGE if fr else CIELP);fac_kit(B,p,q,zb_,H,o1,mur,PA['bleu'],.35,i+3,BL_,tv if i%2==0 else None,(1,1),False);B.boite(repere(p,q)[0],-.05,math.dist(p,q)+.05,zb_-.12,zb_+.06,0,.08,PS,"xXyYZ")
        [pignon_kit(B,p,q,H,hy*.72,.35,mur,PA['bleu']) for p,q in(((hx,-hy),(hx,hy)),((-hx,hy),(-hx,-hy)))];toit_kit(B,-hx,hx,-hy,hy,H,H+hy*.72,'x',.45,.4,toit,PLA);esc(B,(T[1]-.02,hy-1.1,za),(-1,0),3.7,zb_-za,1.48,W_,W_);flanc(B,T[0],T[1],hy-1.85,hy-.35,za,zb_-.26);grille_f(B,(T[0],T[2]-.04,zb_),(T[1],T[2]-.04,zb_),1.);grille_f(B,(T[1]+.04,T[2],zb_),(T[1]+.04,T[3],zb_),1.);chemi_toit(B,hx*.5,.3,H+hy*.72-.9,1.9,90,2)
        chem2(B,hx-.68,hy*.1 if fr else -.2,za,-90,zb_-.26,'q2' if fr else 'q0') if 0 else chem2(B,hx*.72,hy-.68,za,0,zb_-.26,'p0' if fr else 'p2');table2(B,hx*.42,-hy*.2,za,12,tv,1.4,.9,2);fauteuil(B,hx*.3,hy*.3,za,-40,LV_);armoire2(B,-hx+.68,-hy*.35,za,90,0,1.2,2.0);commode2(B,hx-.7,hy*.62,za,-90,tv,1.);lit2(B,hx*.35,hy-1.6,zb_,0,LV_) if 0 else lit2(B,hx-1.6,-hy*.0-.6,zb_,0,LV_) if hy>3.5 else fauteuil(B,hx-1.6,1.4,zb_,0,LV_,1.95);armoire2(B,-hx+.68,-hy*.45,zb_,90,0,1.2,1.9);commode2(B,-.6,-hy+.68,zb_,180,CREME,1.,2);tapis2(B,.4,-.6,zb_,10,LV_,2.4,1.6);B.lampes+=[(0,0,zb_-.6,(1.6,1.4,1.),7.,False),(0,0,zb_+2.,(1.5,1.3,1.),7.,False)]
        if porche:       # une treille devant la porte
            [(B.boite(SOL,x-.08,x+.08,-hy-2.1,-hy-1.94,0,2.6,W_,"xXyY",fil='z'),B.bloc(SOL,x-.08,x+.08,-hy-2.1,-hy-1.94,0,2.6,"xXyY")) for x in(-2.2,0,2.2) if x];B.barre((-2.5,-hy-2.02,2.65),(2.5,-hy-2.02,2.65),(0,0,1),.12,.14,W_,0,False);B.loin or [B.barre((x,-hy,2.8),(x,-hy-2.3,2.74),(0,0,1),.08,.1,W_,0,False) for x in np.arange(-2.3,2.4,.65)];r=repere((-2.5,-hy-2.05),(2.5,-hy-2.05))[0];lierre(B,r,.9,2.7,1.8,1.5,3);lierre(B,r,4.1,2.7,1.8,1.7,6);banc(B,-1.4,-hy-.5,0,180)
        lierre(B,repere((-hx,hy),(-hx,-hy))[0],1.4,4.6,2.,4.2,5);V_.trottoir(B,rc(-hx,hx,-hy,hy),1.1,.03);[vase_j(B,x,-hy-.6,0,k,.4) for k,x in enumerate((-1.3,1.3)) if not porche];B.dedans.append((-hx,-hy,hx,hy,0,H))
    return f
def lavoir(B):
    """the wash-house: a long stone trough under a tiled roof, two closed sides"""
    X,Y=4.2,2.5;B.loin and (quad(B,[(-X,Y-.4,.15),(X,Y-.4,.15),(X,Y-.4,2.9),(-X,Y-.4,2.9)],(0,-1,0),VI),quad(B,[(-X+.4,-Y,.15),(-X+.4,Y,.15),(-X+.4,Y,2.9),(-X+.4,-Y,2.9)],(1,0,0),VI));dalle_poly(B,rc(-X,X,-Y,Y),.15,1.,(),PV,VI,2.4);mp(B,(X,Y),(-X,Y),.15,2.9,.4,[(3.4,4.9,.15,2.5,'p')],VI,VI,2);mp(B,(-X,Y),(-X,-Y),.15,2.9,.4,[(1.7,3.2,1.1,2.4,'f')],VI,VI,4)
    for x in(-X+.2,-1.3,1.3,X-.2): B.boite(SOL,x-.12,x+.12,-Y+.1,-Y+.34,.15,2.9,W_,"xXyY",fil='z');B.bloc(SOL,x-.12,x+.12,-Y+.1,-Y+.34,.15,2.9,"xXyY")
    B.boite(SOL,X-.34,X-.1,.6,.84,.15,2.9,W_,"xXyY",fil='z');B.barre((-X,-Y+.22,2.9),(X,-Y+.22,2.9),(0,0,1),.22,.24,W_,0,False);B.barre((X-.22,-Y,2.9),(X-.22,Y,2.9),(0,0,1),.22,.24,W_,0,False);toit_kit(B,-X,X,-Y,Y,3.,4.7,'x',.5,.4,TLM,W_);B.loin and quad(B,[(-X,Y,2.98),(X,Y,2.98),(X,-Y,2.98),(-X,-Y,2.98)],(0,0,-1),W_);[pignon_kit(B,p,q,3.,1.6,.12,W_,W_) for p,q in(((X,-Y),(X,Y)),((-X,Y),(-X,-Y)))]
    for q in((-2.8,2.8,-1.1,-.8),(-2.8,2.8,.5,.8),(-2.8,-2.5,-.8,.5),(2.5,2.8,-.8,.5)): B.boite(SOL,*q,.15,.8,PS,"xXyYZ");B.bloc(SOL,*q,.15,.8,"xXyYZ")
    quad(B,[(-2.5,-.8,.62),(2.5,-.8,.62),(2.5,.5,.62),(-2.5,.5,.62)],(0,0,1),PE,CIELP);B.bute([(-2.5,-.8,.6),(2.5,-.8,.6),(2.5,.5,.6),(-2.5,.5,.6)]);tonneau(B,3.5,1.6,.15,0);[lierre(B,repere((X,Y),(-X,Y))[0],7.,2.9,2.,2.4,3)];B.dedans.append((-X,-Y,X,Y,0,2.9))
def gloriette(B):
    """a round temple of eight columns with a copper dome, a gilded moon in the middle"""
    B.loin and quad(B,[(2.9*C_(rd(45*i)),2.9*S__(rd(45*i)),3.36) for i in range(8)],(0,0,-1),PE,CREME);O=(0.,0.);P=[(3.1*C_(rd(22.5+45*i)),3.1*S__(rd(22.5+45*i))) for i in range(8)];dalle_poly(B,P,.5,2.6,(),MR,PS,2.);[(B.tour((x*.86,y*.86,.5),[(.3,0),(.3,.12),(.21,.2),(.17,2.5),(.27,2.65),(.27,2.85)],PS,12 if B.pres else 6),B.bloc(SOL,x*.86-.2,x*.86+.2,y*.86-.2,y*.86+.2,.5,3.3,"xXyY")) for x,y in P];base27.anneau(B,O,2.95,3.75,8,0.,1.9,PS,.42,PS)
    D_=[(3.1,3.7),(2.95,4.2),(2.4,4.95),(1.5,5.5),(.5,5.75),(.0,5.8)];n=24 if B.pres else 12 if B.moyen else 8;B.tour((0,0,0),D_,PE,n,VTENDRE);B.tour((0,0,0),[(q-.02,z-.12) for q,z in D_[::-1]],PE,n,CREME);B.tour((0,0,5.75),[(.14,0),(.07,.2),(.2,.42),(0,.9)],PE,8,OCRE);B.tour((0,0,.5),[(.9,0),(.9,.2),(.62,.3),(.62,1.3),(.78,1.42),(.78,1.5),(0,1.5)],PS,12);B.bloc(SOL,-.7,.7,-.7,.7,.5,2.9,"xXyYZ")
    A=[rd(a) for a in range(60,301,20 if B.pres else 60)];[quad(B,[(.0*0+.62*C_(a0),y,2.75+.62*S__(a0)),(.62*C_(a1),y,2.75+.62*S__(a1)),(.2+.5*C_(a1)*.72,y,2.75+.5*S__(a1)),(.2+.5*C_(a0)*.72,y,2.75+.5*S__(a0))][::s],(0,s,0),PE,OCRE) for a0,a1 in zip(A,A[1:]) for y,s in((-.07,-1),(.07,1))]
def etang(B):
    """the square pool: stone quays, clear water, lilies, a wooden bridge to the temple. Local origin: the middle of the pool"""
    x0,x1,y0,y1=[c-o for c,o in zip((-11.,11.,-10.,10.),(0,0,0,0))];e=.9;B.sol_ext=-99.
    for q in((x0,x1,y0,y0+e),(x0,x1,y1-e,y1),(x0,x0+e,y0+e,y1-e),(x1-e,x1,y0+e,y1-e)): B.boite(SOL,*q,-2.2,.22,PS,"xXyYZ");B.bloc(SOL,*q,-2.2,.22,"xXyYZ");B.pres and B.boite(SOL,q[0]-.06,q[1]+.06,q[2]-.06,q[3]+.06,.16,.26,PS,"xXyYzZ")
    k=6 if B.pres else 1;xs,ys=np.linspace(x0+e,x1-e,k+1),np.linspace(y0+e,y1-e,k+1);[quad(B,[(a,c,-.42),(b_,c,-.42),(b_,d,-.42),(a,d,-.42)],(0,0,1),PE,CIELP) for a,b_ in zip(xs,xs[1:]) for c,d in zip(ys,ys[1:])];B.bute([(x0,y0,-.95),(x1,y0,-.95),(x1,y1,-.95),(x0,y1,-.95)]);q=random.Random(3)
    if not B.loin:
        for i in range(46): a=q.uniform(0,6.28);R0=q.uniform(4.6,8.2);x,y=R0*C_(a)*1.05,R0*S__(a);s=q.uniform(.2,.46);abs(y)>1.5 and abs(x)<x1-1.5 and (B.tour((x,y,-.41),[(s,0),(s*.9,.02),(0,.012)],PE,9,(VERT,VTENDRE)[i%2]),i%5==0 and B.pres and B.tour((x,y,-.40),[(.05,0),(.16,.12),(.10,.1),(.0,.06)],PE,7,(BL_,ROSE)[i%2]))
        [touffe(B,x,y,-.6,1.5,k_) for k_,(x,y) in enumerate(((-9.4,-8.4),(-8.6,-8.8),(9.5,8.5),(9.2,7.6),(-9.6,8.),(8.8,-8.6),(9.6,-7.8),(-9.7,-6.9)))]
    V_.trottoir(B,rc(x0,x1,y0,y1),2.,.03)
    n=6 if B.pres else 3      # le pont bombe, a l'ouest
    X_=np.linspace(x0+.2,-2.7,n+1);h=lambda x:.3+.55*math.sin(math.pi*(x-X_[0])/(X_[-1]-X_[0]));[(quad(B,[(a,-.95,h(a)),(b_,-.95,h(b_)),(b_,.95,h(b_)),(a,.95,h(a))],(0,0,1),W_,bute=True),quad(B,[(a,-.95,h(a)-.16),(b_,-.95,h(b_)-.16),(b_,.95,h(b_)-.16),(a,.95,h(a)-.16)],(0,0,-1),W_),[quad(B,[(a,s*.95,h(a)-.16),(b_,s*.95,h(b_)-.16),(b_,s*.95,h(b_)),(a,s*.95,h(a))],(0,s,0),PE,VTENDRE) for s in(-1,1)],[grille_f(B,(a,s*.9,h(a)),(b_,s*.9,h(b_)),.95,VTENDRE) for s in(-1,1)]) for a,b_ in zip(X_,X_[1:])];[B.boite(SOL,x-.1,x+.1,s*.75-.1,s*.75+.1,-1.2,.5,W_,"xXyY") for x in(-7.6,-5.2) for s in(-1,1)]
def tunnel(B):
    """cellar -> well of light -> stables, 3.5 m under the ground, paved above. Origin: the well"""
    import inspect;c=PM.TUN[1];P=[(p[0]-c[0],p[1]-c[1]) for p in PM.TUN];ZG=TG;s_=inspect.getsource(FS_.couloir).replace('def couloir','def couloir_p').replace("r=sols(p[0],p[1],0,a)","r=R((p[0],p[1],h0),((q[0]-p[0])/L,(q[1]-p[1])/L,(h1-h0)/L),(-(q[1]-p[1])/L,(q[0]-p[0])/L,0),(0,0,1))").replace("g=1,z_=0.)","g=1,z_=0.,h0=0.,h1=0.)");g_=dict(FS_.__dict__);exec(s_,g_);cp=g_['couloir_p'];d=2.75;zf=-3.5
    al=FS_.allee;u=lambda a,b_,k:(a[0]+(b_[0]-a[0])*k/math.dist(a,b_),a[1]+(b_[1]-a[1])*k/math.dist(a,b_));g_['allee']=lambda B,r,L,z_,g:al(B,r,L,z_,g)
    cp(B,u(P[0],P[1],-.05),u(P[1],P[0],d),zf,True,2,0.,ZG[0]-ZG[1],0.);cp(B,u(P[1],P[2],d),u(P[2],P[1],-.3),zf,True,5,0.,0.,ZG[2]-ZG[1]);an=[math.degrees(math.atan2(p[1],p[0]))%360 for p in(P[0],P[2])];noeud(B,(0.,0.),an,d,zf,1.2,(an[0]+120,an[0]-70,an[0]-140) if 0 else (30,75,120,330 if 0 else 220),zc=-.55,g=1);B.dedans.append((-10,-13,4,3,zf-.2,-.6))
TG=PM.TG if hasattr(PM,'TG') else (0.,-.6,-2.3)
F.update(entrepot_ml_orangerie=orangerie,entrepot_ml_ecuries=ecuries,entrepot_ml_remise=remise,entrepot_ml_pigeonnier=pigeonnier,entrepot_ml_gardien=maison(4.6,3.6,FA.ROUGE_B,SL,VERT,ROUGE,True,False),entrepot_ml_jardinier=maison(5.4,3.4,ENDUIT,TLM,BLEU,JPALE,False,True),entrepot_ml_lavoir=lavoir,entrepot_ml_gloriette=gloriette,entrepot_ml_etang=etang,entrepot_ml_tunnel=tunnel)
