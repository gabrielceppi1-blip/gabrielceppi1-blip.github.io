# toit_ml.py : combles, pavillons, toit praticable, fronton, portique et terrasse du manoir (lu par manoir_ml.py)
def combles(B):
    dl=lambda R_,z,T,m,mb,ep=.3:dalle_poly(B,rc(*R_),z,ep,T,m,mb,2.6);zg=Z3-.3
    BR_=[((-16,-6),(16,-6),(-16,-4.7),(16,-4.7),[2.4,6.4,10.2,21.8,25.6,29.6]),((24,-3),(24,8),(22.7,-3),(22.7,6.7),[3.,7.6]),((24,8),(16,8),(22.7,6.7),(17.3,6.7),[2.3,5.7]),((16,8),(16,6),(17.3,6.7),(17.3,4.7),[]),((16,6),(-16,6),(17.3,4.7),(-17.3,4.7),[4.4,9.,13.4,18.6,23.,27.6]),((-16,6),(-16,8),(-17.3,4.7),(-17.3,6.7),[]),((-16,8),(-24,8),(-17.3,6.7),(-22.7,6.7),[2.3,5.7]),((-24,8),(-24,-3),(-22.7,6.7),(-22.7,-3),[3.4,8.])]
    [brisis(B,p,q,p2,q2,Z2,Z3,LU,i,PLA) for i,(p,q,p2,q2,LU) in enumerate(BR_)];[dl(R_,Z3,T,DL,PLA) for R_,T in(((-22.7,-16,-3,4.7),[]),((-22.7,-17.3,4.7,6.7),[]),((16,22.7,-3,4.7),[]),((17.3,22.7,4.7,6.7),[]),((-16,16,-4.7,4.7),[TR]))]
    if not B.loin:
        for x in(-14,-10.5,-7,-3.5,3.5,7,10.5,14):
            B.barre((x,-4.75,zg-.1),(x,4.75,zg-.1),(0,0,1),.22,.24,W_,0,False)
            for y in(-2.6,3.): B.boite(SOL,x-.11,x+.11,y-.11,y+.11,Z2,zg,W_,"xXyY",fil='z');B.bloc(SOL,x-.11,x+.11,y-.11,y+.11,Z2,zg,"xXyY")
    for s in(-1,1):      # les deux pavillons : grenier droit, chambre haute, fleche
        X0,X1=(-24,-16) if s<0 else (16,24);C=[(X0,-11),(X1,-11),(X1,-3),(X0,-3)];TC=(22.2,23.5,-10.1,-5.3) if s>0 else (-23.5,-22.2,-10.1,-5.3);dl((X0+G,X1-G,-11+G,-3-G),Z3,[TC],PQ_,PLA);xm=(X0+X1)/2;pa=(CO,VE_)[s>0]
        for i in range(4):
            p,q=C[i],C[(i+1)%4];out=i==0 or (i==1 and s>0) or (i==3 and s<0);coin_=(1,1) if out else (0,0)
            fac(B,p,q,Z2,Z3,[(2.2,'F'),(5.8,'f')] if out else [(4.,'D')] if i==2 else [],PS,BC,.45,i+3,BL_,CIELP if out else None,coin_,'c' if out else False,tp=CIELP)
            if i!=2: fac(B,p,q,Z3,Z3+3.1,[(2.2,'f'),(5.8,'F')],PS,pa,.45,i,BL_,CIELP,(1,1),'c')
            else:
                c=2.2 if s<0 else 5.8;r=mur6(B,p,q,Z3,Z3+3.1,.45,PS,pa,trous=sorted([(c-.6,c+.6,Z3,Z3+2.36),(8-c-.65,8-c+.65,Z3+.8,Z3+2.65)]));fen2(B,r,(8-c-.65,8-c+.65,Z3+.8,Z3+2.65),BL_,True,.45,3);B.boite(r,-.16,8.16,Z3+2.9,Z3+3.12,0,.2,TP,"xXyYZ");o=r.p(c-.5,0,-.2);bati(B,r,c,Z3);B.pres and batt(N,o[0],o[1],Z3,math.degrees(math.atan2(r.x[1],r.x[0])))
        esc(B,(TC[0]+.65,-4.5,Z2),(0,-1),5.6,Z3-Z2,1.25,W_,W_)
        xw=s*22.2;zz=Z3-.3;pan_(B,[(xw,-10.3,Z2),(xw,-4.4,Z2),(xw,-4.4,zz),(xw,-10.3,zz)],(s,0,0));pan_(B,[(s*22.,-10.1,Z2),(s*23.56,-10.1,Z2),(s*23.56,-10.1,zz),(s*22.,-10.1,zz)],(0,1,0));B.boite(SOL,*sorted((s*22.,s*23.56)),-4.5,-4.36,Z2+2.42,zz,PLA,'xXyYz');B.boite(SOL,*sorted((s*22.,s*23.56)),-4.53,-4.33,Z2+2.3,Z2+2.42,AJ,'xXyYzZ');B.boite(SOL,*sorted((s*21.97,s*22.23)),-4.53,-4.33,Z2,Z2+2.3,AJ,'xXyY');xg=TC[0]-.06 if s>0 else TC[1]+.06;grille_f(B,(xg,TC[2]+.6,Z3),(xg,TC[3],Z3),1.);grille_f(B,(TC[0],TC[3]+.05,Z3),(TC[1],TC[3]+.05,Z3),1.)
        base27.cone_toit(B,(xm,-7.),4.,Z3+3.1,6.4,4,0.,.35,SL,fleche=True);B.lampes.append((xm,-7.,Z3+2.6,(1.6,1.4,1.),9.,False));fauteuil(B,xm-s*2.8,-9.8,Z3,160,VERT);table2(B,xm-s*.6,-6.8,Z3,20,BLEU,1.4,.9,2,False);malle(B,xm-s*.4,-9.9,Z3,4);malle(B,xm,-9.6,Z2,4);B.lampes+=[(xm-s*.6,-7.,Z2+2.6,(1.8,1.6,1.2),9.,False),(s*22.9,-6.4,Z2+2.6,(1.3,1.15,.9),6.,False)];drap(B,xm-s*2.4,-7.2,Z2,85)
    for p,q in(((-16.,-4.6),(16.,-4.6)),((22.6,-2.9),(22.6,6.6)),((22.6,6.6),(17.4,6.6)),((17.4,6.6),(17.4,4.6)),((17.4,4.6),(-17.4,4.6)),((-17.4,4.6),(-17.4,6.6)),((-17.4,6.6),(-22.6,6.6)),((-22.6,6.6),(-22.6,-2.9))): balus(B,p,q,Z3)
    [chemi_toit(B,x,y,Z3,h,a,n) for x,y,h,a,n in((-7.2,.4,2.6,90,4),(7.4,.2,2.6,90,4),(12.6,3.,2.2,0,3),(-13.2,-2.6,2.3,0,3),(20.,4.6,2.4,0,3),(-19.8,3.2,2.2,90,3))]
    x0,x1,y0,y1=-1.85,1.85,-1.85,3.45;z=Z3        # la lanterne : sortie de l'escalier, cloche doree
    for i,(p,q,O) in enumerate((((x0,y0),(x1,y0),0),((x1,y0),(x1,y1),[(2.6,'s')]),((x1,y1),(x0,y1),[(1.85,'s')]),((x0,y1),(x0,y0),[(2.6,'s')]))): fac(B,p,q,z,z+2.75,O,PS,BC,.2,i,sal=False) if i else bati(B,mur6(B,p,q,z,z+2.75,.2,PS,BC,trous=[(1.98,3.18,z,z+2.36)]),2.58,z)
    B.pres and batt(N,x0+2.08,y0+.1,z,0);toit4(B,x0,x1,y0,y1,z+2.75,1.5);base27.cone_toit(B,(0,.8),.85,z+5.4,2.3,8,22.5,.2,SL,fleche=True);B.boite(SOL,-.95,.95,-.15,1.75,z+3.2,z+4.0,PS,"xXyYZ")
    for i in range(0,8,2 if B.loin else 1): a=rd(45*i);B.boite(sols(.8*C_(a),.8+.8*S__(a),z,45*i),-.07,.07,-.07,.07,3.9,5.45,PS,"xXyY")
    B.pres and B.tour((0,.8,z+4.5),[(.42,0),(.34,.12),(.26,.5),(.1,.62),(0,.62)],PE,12,OCRE)
def dehors(B):
    r,_=repere((-16,-6),(16,-6));z=Z2;A=[(11.6,z+.02),(20.4,z+.02),(20.4,z+.9),(16,z+3.3),(11.6,z+.9)];quad(B,[r.p(*k,.22) for k in A],r.z,PS,bute=True)
    for k0,k1,s in(((11.3,z+.86),(16,z+3.45),1),((16,z+3.45),(20.7,z+.86),-1)): df=lambda k:-1.3*min(1.,(k[1]-z)/(Z3-Z2))-.04;Q=[r.p(*k0,.45),r.p(*k1,.45),r.p(*k1,df(k1)),r.p(*k0,df(k0))];n=r.y*4.4+r.x*(-2.4*s);quad(B,Q,n,SL,bute=True);B.loin or (quad(B,[tuple(V3(*k)-N3(n)*.14) for k in Q[::-1]],-n,TP),quad(B,[r.p(*k0,.45),r.p(*k1,.45),tuple(V3(*r.p(*k1,.45))-N3(n)*.14),tuple(V3(*r.p(*k0,.45))-N3(n)*.14)],r.z,TP))
    [quad(B,[r.p(x,z,.22),r.p(x,z+.9,.22),r.p(x,z+.9,-.5),r.p(x,z,-.5)],r.x*s,TP) for x,s in((11.6,-1),(20.4,1))];si(B,r,'heure',16,z+1.42,1.7,.25);[si(B,r,k,16+u,z+.8,.95,.25) for k,u in(('lune',-2.4),('soleil',2.4))]
    B.loin or [B.boite(r,x-.28,x+.28,Z0,z-.34,0,.14,TP,"xXZ") for x in(11.6,13.9,18.1,20.4)]
    dalle_poly(B,rc(-3.,3.,-8.6,-6.),Z0,1.6,(),MR,TP,2.);dalle_poly(B,rc(-2.7,2.7,-8.3,-6.),Z1,.35,(),DL,TP,2.);[(B.tour((x,-7.95,Z0),[(.3,0),(.3,.14),(.22,.2),(.21,1.6),(.18,3.65),(.28,3.8),(.28,4.05)],TP,14 if B.pres else 7),B.bloc(SOL,x-.2,x+.2,-8.15,-7.75,Z0,Z1-.3,"xXyY")) for x in(-2.35,-1.45,1.45,2.35)];[balus(B,p,q,Z1) for p,q in(((-2.55,-6.2),(-2.55,-8.15)),((-2.55,-8.15),(2.55,-8.15)),((2.55,-8.15),(2.55,-6.2)))]
    marches(B,(0,-11.4,0),(0,1),2.8,Z0,5.2,TP,TP,plein=True,z0=-.6);[balus(B,(s*2.8,-11.3),(s*2.8,-8.6),0.,Z0) for s in(-1,1)];[vase_j(B,s*2.8,-11.8,-.1,2,.9) for s in(-1,1)]
    dalle_poly(B,rc(-15.9,15.9,6.,9.8),Z0,1.7,(),DL,TP,2.4);[balus(B,p,q,Z0) for p,q in(((-15.8,9.65),(-2.4,9.65)),((2.4,9.65),(15.8,9.65)),((-15.8,8.1),(-15.8,9.65)),((15.8,8.1),(15.8,9.65)))];marches(B,(0,12.6,0),(0,-1),2.8,Z0,4.4,TP,TP,plein=True,z0=-.6)
    [fauteuil_j(B,x,8.3,Z0,a) for x,a in((-11.4,190),(-10.2,160),(8.,185),(12.,170))];B.pres and rev(B,(-10.8,7.7,Z0),[(.2,0),(.04,.05),(.04,.68),(.42,.7),(.42,.73),(0,.73)],PE,12,BL_);[vase_j(B,x,9.1,Z0,int(x)%5) for x in(-14.6,-6.,-3.1,3.1,5.6,14.4)]
    [perron(B,*q) for q in((-9.8,-6,(0,1),1.9),(9.8,-6,(0,1),1.9),(16,-8.5,(1,0),1.9),(18.1,-11,(0,1),1.9),(24,-5.4,(-1,0),1.9),(-24,2.,(1,0),1.7),(-24,-8.5,(1,0),1.9),(18.2,8.,(0,-1),1.7))]
    P=[tuple(map(float,p)) for p in PM.BAT['manoir']['P']];V_.trottoir(B,P,2.4,.03)
