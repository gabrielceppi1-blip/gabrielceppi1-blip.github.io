# bat2_vt.py : halle, parking a etages, passerelle (lu par bat_vt.py)
def halle(B):
    P=PV_.rc(-15,15,-8.5,8.5);H=4.6;V_=VERT;X=(-14.2,-8.5,-2.8,2.8,8.5,14.2);dalle_poly(B,P,0.,1.,(),PV,BB,2.6);trottoir(B,P,2.2);LA=(-10.5,10.5,-2.6,2.6);dalle_poly(B,PV_.rc(-15.8,15.8,-9.3,9.3),H,.18,[LA],DL,WC,2.8)
    for x in X:
        for y in(-7.9,7.9):
            B.tour((x,y,0),[(.30,0),(.30,.5),(.16,.62),(.13,3.4),(.26,3.7),(.26,3.82)],PE,10,V_);B.bloc(SOL,x-.2,x+.2,y-.2,y+.2,0,H-.18,"xXyY");s=-1 if y>0 else 1;B.loin or [B.tube([(x,y+s*.1,3.),(x,y+s*.7,3.9),(x,y+s*1.5,H-.3)],.045,PE,6,V_)]
        B.ipe((x,-9.2,H-.34),(x,9.2,H-.34),(0,0,1),.30,.16,PE,V_) if not B.loin else None
    for y in(-7.9,7.9,-2.6,2.6): B.boite(SOL,-15.4,15.4,y-.08,y+.08,H-.52,H-.18,PE,"xXyYz",V_)
    for x in(-10.5,-3.5,3.5,10.5):
        for y in(-2.6,2.6): B.tube([(x,y,0),(x,y,H-.5)],.09,PE,8,V_);B.bloc(SOL,x-.1,x+.1,y-.1,y+.1,0,H,"xXyY")
    # the glass lantern
    for s in(-1,1):
        quad(B,[(-10.5,s*2.6,H+.75),(10.5,s*2.6,H+.75),(10.5,0,H+2.),(-10.5,0,H+2.)],(0,s*.5,1),VE,bute=True);quad(B,[(-10.5,s*2.6,H+.75),(10.5,s*2.6,H+.75),(10.5,0,H+2.),(-10.5,0,H+2.)],(0,-s*.5,-1),VE);bx(B,SOL,-10.6,10.6,s*2.6-.1,s*2.6+.1,H-.2,H+.78,PE,"xXyYZ",V_,True);quad(B,[(s*10.5,-2.6,H+.7),(s*10.5,2.6,H+.7),(s*10.5,0,H+2.)],(s,0,0),VE,bute=True)
        B.loin or [B.barre((x,s*2.6,H+.78),(x,0,H+2.03),(0,0,1),.05,.07,PE,BL_) for x in np.linspace(-10.5,10.5,13 if B.pres else 5)]
    B.loin or B.barre((-10.6,0,H+2.05),(10.6,0,H+2.05),(0,0,1),.1,.1,PE,V_)
    # fascia, sign, rail of the terrace
    for i,(p,q) in enumerate((((-15.8,-9.3),(15.8,-9.3)),((15.8,-9.3),(15.8,9.3)),((15.8,9.3),(-15.8,9.3)),((-15.8,9.3),(-15.8,-9.3)))):
        r,L=repere(p,q);B.boite(r,0,L,H-.6,H+.04,-.02,.08,PE,"xXyYZ",V_);n=round(L/.62);B.pres and [B.face(r,[(L*j/n,H-.86,.05),(L*(j+1)/n,H-.86,.05),(L*(j+1)/n,H-.6,.05),(L*j/n,H-.6,.05)],PE,(BL_,JPALE)[j%2]) for j in range(n)]
        G_=[(0,L)] if i in(0,2) else [(0,2.8),(4.35,L)];[garde(B,[r.p(a,H,-.12),r.p(b_,H,-.12)],1.05,V_,plinthe=False) for a,b_ in G_];i in(2,3) and (B.boite(r,L/2-3.2,L/2+3.2,H-.5,H+.75,.08,.2,PE,"xXyYZ",V_),en(B,r,'halle',L/2,H+.13,6.1,1.14,.205))
    for s in(1,-1):   # two outside stairs
        x=s*(15.8+.75);y0=s*(-7.);B.escalier((x,y0+s*8.6,0),(0,-s),6.6,H,1.4,V_,SOMBRE,marche=.2);ya,yb=sorted((y0+s*2.,y0+s*.45));xa,xb=sorted((s*15.8,x+s*.75));B.tablier(xa,ya,xb,yb,H,LM,.12,SOMBRE);garde(B,[(x+s*.7,ya if s<0 else yb,H),(x+s*.7,yb if s<0 else ya,H),(s*15.9,yb if s<0 else ya,H)] if 1 else [],1.05,V_,plinthe=False)
        [B.tube([(x+s*.6,y,0),(x+s*.6,y,H)],.06,PE,6,V_) for y in(ya+.1,yb-.1)]
    # two closed shops in the middle, counters round them
    for i,(x,t,ky) in enumerate(((-6.4,CIELP,'e3'),(5.4,ORANGE,'e9'))):
        w=2.3;Q=PV_.rc(x-w,x+w,-1.7,1.7)
        for j,(p,q) in enumerate(zip(Q,Q[1:]+Q[:1])):
            r,L=repere(p,q);O=[(L*.5-1.5,L*.5+1.5,1.05,2.3)] if j%2==0 else [(1.0,2.3,0,2.2)] if (j+i)%4==1 else [];mur6(B,p,q,0,2.9,.12,CA,CR['blanc'],trous=O);B.boite(r,0,L,2.5,2.95,0,.08,PE,"xXyYZ",t);j%2==0 and (en(B,r,ky,L/2,2.72,2.6,.38,.09),store(B,r,.3,L-.3,2.5,(ROUGE,VERT)[i],1.2),B.boite(r,.4,L-.4,1.,1.06,-.2,.45,W_,"xXyYzZ"));O==[] and en(B,r,'a%d'%(i*2+1),L/2,1.5,1.1)
        dalle_poly(B,Q,3.05,.12,(),TO_,CR['blanc'],3.);B.pres and [B.garni for _ in()];meuble_=B.pres and meuble(B,x+1.2,1.2,0,0,0,1.6,1.8);
    if B.pres:
        for x in(-11.,0.,11.):
            for y in(-5.2,5.2): B.tube([(x,y,H-.2),(x,y,3.3)],.012,PE,4,SOMBRE);B.tour((x,y,3.05),[(.28,0),(.1,.25),(0,.27)],PE,10,V_)
        B.lampes.append((-6.,0.,3.6,(2.,1.7,1.2),9.,False));B.lampes.append((6.,0.,3.6,(2.,1.7,1.2),9.,False))
    q=random.Random(8);[pots(B,x,y,H,i,1.4,a,1.8) for i,(x,y,a) in enumerate(((-13,-7.6,0),(-6,-7.8,0),(2,-7.7,0),(11,-7.6,0),(-12,5.4,90),(-3,6.4,10),(5,7.4,0),(12.6,5.,90)))];B.dedans.append((-15,-8.5,15,8.5,-.1,H-.2))
    if B.pres: [tab(B,x,y,H,a,t) for x,y,a,t in((-6.,-5.2,10,ORANGE),(4.,-5.4,-15,CIELP),(9.,5.,20,JPALE),(-8.,5.,-8,VERT))]
def parking(B):
    X0,X1,Y0,Y1=-19.,19.,-12.5,12.5;Z=BAT['parking']['Z'];ep=.26;RA=(-12.,10.,8.,12.2);T=(-18.6,-15.4,-12.1,-7.65);P=PV_.rc(X0,X1,Y0,Y1);COL=(JPALE,ORANGE,BLEU,BL_,CIELP,BL_);dalle_poly(B,P,0.,1.3,(),MS,BB,3.2);trottoir(B,P,2.2)
    for k in(1,2,3): dalle_poly(B,P,Z[k],ep,[RA,T],MS,BB,3.2)
    CX,CY=(-18.6,-12.4,-4.8,2.8,10.4,18.6),(-12.1,-4.4,3.3,7.75)
    for k in range(3):
        z,zt=Z[k],Z[k+1]-ep
        for x in CX:
            for y in CY+(12.35,):
                if y>12 and x in(-12.4,-4.8,2.8,10.4) or not(T[0]<x+.5 and x-.5<T[1] and y<T[3]+.3): pilier(B,x,y,z,zt,.42 if y<12 else .3,0,BB);B.pres and y<12 and (B.boite(sols(x,y,z),-.222,.222,-.222,.222,.0,1.1,PE,"xXyY",COL[k*2]))
        L=RA[1]-RA[0];d=N3(V3(L,0,3.));r=R((RA[0],RA[2]+.08,z),d,(0,1,0));w=RA[3]-RA[2]-.16;H_=math.hypot(L,3.)
        n=9 if B.pres else 3;[B.boite(r,H_*i/n,H_*(i+1)/n,0,w,-.24,0,MS,"yYzZ",dec=(0,0)) for i in range(n)];B.bloc(r,0,H_,0,w,-.24,0,"yYzZ")
        for s in(0,w): B.boite(r,0,H_,s-.09 if s else 0,s if s else .09,0,.85,BB,"xXyYZ");B.bloc(r,0,H_,s-.09 if s else 0,s if s else .09,0,.85)
        B.pres and [B.boite(r,u,u+.9,w/2-.07,w/2+.07,0,.004,PE,"Z",BL_) for u in np.arange(1.,H_-1,2.4)]
        k and garde(B,[(RA[1]-.05,RA[2]-.05,z),(RA[0]+3.2,RA[2]-.05,z)],1.05,JAUNE,plinthe=False)
        if B.pres:
            for x in np.arange(-10.8,16.,2.65): B.boite(SOL,x-.05,x+.05,-12.,-7.2,z,z+.006,PE,"Z",BL_)
            for x in np.arange(-10.8,9.,2.65): B.boite(SOL,x-.05,x+.05,-1.2,3.2,z,z+.006,PE,"Z",BL_) if k else None
            for x in(-6.,2.,10.): sg(B,sols(x,-4.4+.6,z,90),'tache',0,0,1.8,1.5,.008);B.boite(SOL,x-.06,x+.06,-9.,-7.,zt-.1,zt-.02,PE,"xXyYz",BL_)
        k and B.lampes.append((0.,-3.,zt-.3,(1.5,1.5,1.4),10.,False))
    garde(B,[(RA[0]+3.2,RA[2]-.05,Z[3]),(RA[1]-.05,RA[2]-.05,Z[3])],1.05,JAUNE,plinthe=False);garde(B,[(RA[0]-.05,RA[2],Z[3]),(RA[0]-.05,RA[3],Z[3])],1.05,JAUNE,plinthe=False)
    # the faces: coloured panels, gaps to shoot through
    for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
        r,L=repere(p,q);n=round(L/1.9);w=L/n
        for k in range(4):
            z=Z[k]
            B.boite(r,0,L,z-ep-.02,z+.04,-.02,.09,BB,"xXyYZ") if k else None
            for j in range(n):
                x=(j+.5)*w;g=(j*7+k*5+i*3)%11
                if k==0:
                    if i==1 and 3<j*w+w<L-.5 or i==3 and (j*w<9.5) or i==0 and 26.<x<29. or i==2 and L-24<0: continue
                    if g%4==3: B.loin or garde(B,[r.p(j*w,0,-.08),r.p((j+1)*w,0,-.08)],1.05,GRIS,plinthe=False);continue
                    m=(MQ,BL)[(j//3)%2];B.boite(r,j*w,(j+1)*w,0,1.05 if g%3 else 2.5,-.18,-.0,m,"xXYzZ");B.bloc(r,j*w,(j+1)*w,0,1.05 if g%3 else 2.5,-.18,0);g%3==0 and en(B,r,'a%d'%(g%6),x,1.4,1.2)
                else:
                    if i==0 and k and abs(x-(31.-(3.2 if k%2 else -3.2)))<.95: continue
                    h=1.02 if k==3 or g%4 else 2.6 if g%8 else 1.9;B.boite(r,j*w+.04,(j+1)*w-.04,z,z+h,.02,.09,PE,"xXyYzZ" if B.pres else "zZ",COL[(g+j)%6]);B.bloc(r,j*w,(j+1)*w,z,z+h,-.02,.09)
        sale(B,r,L,0,1.,i)
    r,L=repere(P[1],P[2]);B.boite(r,2.8,L-4.,2.35,2.68,.02,.2,PE,"xXyYzZ",BLEU);en(B,r,'parking',11.,3.7,6.4,1.,.12);en(B,r,'sortie',5.6,2.52,.6,.3,.205);en(B,r,'P',18.4,2.52,.31,dz=.205)
    # stairs up to the roof
    a,b_,c,d=T;xc=(a+b_)/2
    for k in range(3): volees(B,xc-.775,xc+.775,c+.05,c+3.05,d,Z[k],3.,1.45,BB) if 0 else pose(B,lambda q_:volees(q_,-.775,.775,-4.45+0,-1.45,0.,Z[k],3.,1.45,BB),xc,c,0,180)
    for k in range(3): mur_m(B,(b_+.1,c),(b_+.1,d-.0),Z[k],Z[k+1]-ep,CR['jaune'],[],.14,k,lint=False)
    z=Z[3];[mur_m(B,p,q,z,z+2.6,CR['jaune'],t,.14,3) for p,q,t in(((b_+.1,c),(b_+.1,d),[]),((b_+.1,d),(a-.1,d),[(.4,1.7,z,z+2.15)]),((a-.1,d),(a-.1,c),[(1.5,2.6,z+1.1,z+2.)]),((a-.1,c),(b_+.1,c),[]))];dalle_poly(B,PV_.rc(a-.35,b_+.35,c-.2,d+.8),z+2.75,.16,(),TO_,BB,3.);bx(B,sols(xc,c+.7,z+2.75),-1.5,1.5,-.12,.12,0,3.,PE,"xXyYZ",BLEU);[en(B,s_,'P',0,1.5,2.5,dz=.125) for s_ in(R((xc,c+.7,z+2.75),(1,0,0),(0,0,1)),R((xc,c+.7,z+2.75),(-1,0,0),(0,0,1)))]
    pose(B,lambda q_:tour_esc(q_,list(Z),.1,5.,1.3,ORANGE),12.,Y0,0.,180)
    for x,y in((-6.,-3.),(8.,-3.)): B.tube([(x,y,z),(x,y,z+4.6)],.07,PE,6,GRIS);[bx(B,sols(x,y,z+4.6),*sorted((s*.1,s*1.1)),-.14,.14,-.08,.02,PE,"xXyYzZ",GRIS) for s in(-1,1)]
    [pots(B,x,y,z,i,1.5,a,2.) for i,(x,y,a) in enumerate(((-9,-11.6,0),(1.,-11.4,0),(17.6,-2,90),(17.7,6,90),(-4,2,0),(6,1.6,10)))];pots(B,-14,3.,z,3,1.3,30,2.)
    clp=((13.,4.),(-14.,-3.));[(bx(B,sols(x,y,z,15),-1.,1.,-.6,.6,.1,1.45,PE,"xXyYZ",GRIS,True)) for x,y in clp];B.dedans.append((X0,Y0,X1,Y1,-.1,Z[3]-.3))
_g,_d=PV_.tourne([(13,-5)],*[BAT['proue'][q] for q in('u','v','a')])[0],PV_.tourne([(-13,.85)],*[BAT['gradins'][q] for q in('u','v','a')])[0];PONT=((_g[0]+_d[0])/2,(_g[1]+_d[1])/2,BAT['proue']['Z'][3],math.degrees(math.atan2(_d[1]-_g[1],_d[0]-_g[0])),math.dist(_g,_d))
def pont(B):
    L=PONT[4]/2+.5;w=1.05;B.boite(SOL,-L,L,-w,w,-.22,0,WC,"xXyYzZ",fil='x');B.bloc(SOL,-L,L,-w,w,-.22,0);n=8
    for s in(-1,1):
        B.boite(SOL,-L,L,s*w-.09,s*w+.09,-.5,.06,PE,"xXyYzZ",BLEU);B.boite(SOL,-L,L,s*w-.09,s*w+.09,2.45,2.62,PE,"xXyYzZ",BLEU);garde(B,[(-L+.7,s*w,0),(L-.7,s*w,0)],1.05,BLEU,plinthe=False)
        for i in range(n+1): x=-L+.6+(2*L-1.2)*i/n;B.loin or B.boite(SOL,x-.05,x+.05,s*w-.05,s*w+.05,0,2.5,PE,"xXyY",BLEU)
        for i in range(n):
            x,y=-L+.6+(2*L-1.2)*i/n,-L+.6+(2*L-1.2)*(i+1)/n;B.loin or B.tube([(x,s*w,.05),(y,s*w,2.45)] if i%2 else [(x,s*w,2.45),(y,s*w,.05)],.03,PE,5,BLEU)
            if i%3!=1: B.face(R((x,s*w,0),(1,0,0),(0,0,1)),[(0,.1),(y-x,.1),(y-x,1.),(0,1.)],VE)
    B.boite(SOL,-L,L,-w-.2,w+.2,2.62,2.72,'ind_tf_tole',"xXyYzZ");B.bloc(SOL,-L,L,-w-.2,w+.2,2.62,2.72)
F2={'entrepot_vt_halle':halle,'entrepot_vt_parking':parking,'entrepot_vt_pont':pont}
