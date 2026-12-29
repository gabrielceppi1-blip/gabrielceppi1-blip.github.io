"""bat_vd.py : les batiments de VENT-DEBOUT, d'apres plan_vd.py.  py.sh bat_vd.py [vite] [noms] -> pret/entrepot_vd_<nom>.json/.bin (immeubles simples : imm_vd.py)"""
from lib_vd import *
import plan_vd as PG
exec(open(D+'donnees/imm_vd.py',encoding='utf8').read())
import kit_vd as KV
rc=PG.rc;BLC=CR['blanc'];BR=MQ
def porte1(n,x,y,z,a): BATT.setdefault('entrepot_vd_'+n,[]).append(dict(x=round(x,3),y=round(y,3),z=z,a=a,w=1.0,h=2.1,s=1,o=95,m='tf_porte',t='metal',d=[round(x+.5*math.cos(math.radians(a)),3),round(y+.5*math.sin(math.radians(a)),3)],v='s'))
ST.clear();_c=dict(volet=None,balc=lambda *a:False,bs=0,bt=SOMBRE,ens=[])
ST.update(vigie_bas=dict(_c,m0=BLC,m=lambda k,i:CR['bleu'],bande=BLC,t=BL_,tv=BLEU,mot=['fff','ff','fgf','ff'],esc=(-3.6,-2.2),sol=CA,usage='bureau',st=[BLEU]),
 aerogare=dict(_c,m0=BLC,m=lambda k,i:BLC if i in(0,6) else CR['bleu'],bande=ORANGE,t=BL_,tv=ORANGE,mot=['GGGGGG','G','G','G','G','GGGGGG','fff'],esc=(-11.,-2.4),sol=CA,usage='magasin',st=[ORANGE,BL_],big=1),
 aeroclub=dict(_c,m0=W_,m=lambda k,i:W_,bande=BLC,t=BL_,tv=JAUNE,volet=VERT,balc=lambda k,i,j,n:i==0 and j in(1,2,3),mot=['fbbbf','ff','fffff','ff'],esc=(5.,-2.2),sol=PQ_,usage='appart',st=[JAUNE,BL_]),
 pilotes=dict(_c,m0=BLC,m=lambda k,i:CR['rose'] if k<2 else BLC,bande=BLC,t=BL_,tv=BLEU,volet=CIELP,balc=lambda k,i,j,n:i==2 and j%2==1,mot=['ffffff','fff','fbffbf','ff'],esc=(-3.,-1.9),sol=PQ_,usage='hotel',st=[BLEU,ORANGE]),
 moteurs=dict(_c,m0=BL,m=lambda k,i:CR['menthe'],bande=ROUGE,t=ROUGE,tv=ROUGE,mot=['ggg','GG','ggg','fg'],esc=(4.4,-2.2),sol=MS,usage='atelier',st=[ROUGE],big=1),
 radar=dict(_c,m0=MC,m=lambda k,i:BLC,bande=ROUGE,t=BL_,tv=ROUGE,mot=['fg','fg','gf','ff'],esc=(-2.6,-2.2),sol=CA,usage='bureau',st=[ROUGE]),
 meteo=dict(_c,m0=CR['menthe'],m=lambda k,i:CR['menthe'],bande=BLC,t=BL_,tv=VERT,volet=BL_,mot=['fff','ff','gfg','ff'],esc=(3.2,-2.2),sol=CA,usage='bureau',st=[VTENDRE]),
 ecole=dict(_c,m0=AG,m=lambda k,i:CR['jaune'] if i%2==0 else BLC,bande=BLC,t=BL_,tv=VERT,balc=lambda k,i,j,n:i==0 and j==2,bs=1,bt=VERT,mot=['ggggg','ff','gfgfg','fg'],esc=(-2.,-2.2),sol=PQ_,usage='bureau',st=[VERT,BL_]),
 magasin=dict(_c,m0=CR['corail'],m=lambda k,i:CR['corail'] if i%2==0 else BLC,bande=BLC,t=BL_,tv=ORANGE,mot=['gffg','ff','fgf','fg'],esc=(5.,-2.2),sol=MS,usage='magasin',st=[OCRE]),
 fret=dict(_c,m0=BL,m=lambda k,i:MT,bande=JAUNE,t=BLEU,tv=BLEU,mot=['GfGfG','gg','fGfGf','gf'],esc=(8.,-2.1),sol=MS,usage='atelier',st=[BLEU,JAUNE],big=1))
SIGNE=dict(aerogare=[(5,'nom',12.),(0,'embarq',3.1),(6,'arrivees',3.1)],aeroclub=[(0,'aeroclub',3.1),(2,'aeroclub',3.1)],pilotes=[(2,'pilotes',3.1),(0,'bar',3.1)],moteurs=[(0,'moteurs',3.1),(2,'moteurs',3.1)],radar=[(2,'radar',3.1)],meteo=[(2,'meteo',3.1),(0,'meteo',3.1)],ecole=[(0,'ecole',3.1),(2,'ecole',3.1)],magasin=[(0,'magasin',3.1),(2,'magasin',3.1)],fret=[(0,'fret',3.1),(2,'fret',3.1)],vigie_bas=[(0,'tour',3.1)])
def imm(n):
    g=immeuble(n)
    def f(B):
        g(B);P=BAT[n]['P'];z=BAT[n]['Z'][1]
        for i,k,w in SIGNE.get(n,()): r,L=repere(P[i],P[(i+1)%len(P)]);plaque(B,r,k,L/2,z+(.1 if k!='nom' else .6),w,BLEU,.12)
    return f
def arete(n,l,f): return arc_(l,f,n)
def hangar(B):
    """the great vaulted hangar: open at both ends, a gallery with workshops, a lit vault"""
    X,Y,H=19.,14.,5.;P=rc(-X,X,-Y,Y);F_=6.8;dalle_poly(B,P,0,.9,(),MS,LI,3.2);zm=4.6
    A=arc_(Y,F_,16 if B.pres else 10 if B.moyen else 8);n=len(A)-1
    for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
        r,L=repere(p,q)
        if i%2==0:       # long sides: doors, windows, buttresses
            C=(11.,19.) if i==0 else (11.,);O=sorted([(c-1.4,c+1.4,0,2.8) for c in C]+[(x-1.5,x+1.5,1.4,3.7) for x in(3.4,15.,23.4,28.6,34.2) if all(abs(x-c)>3.2 for c in C)]);r=mur6(B,p,q,0,H,.3,BLC,LI,trous=O);[fen(B,r,o,BLEU,(k%2==0),.3,k,None,2) for k,o in enumerate(O) if o[2]>.5];[B.boite(r,x-.25,x+.25,-.8,H,0,.35,BB,"xXyYZ") for x in np.arange(.25,L+.1,6.25)];B.boite(r,-.1,L+.1,H-.2,H+.12,-.05,.4,PE,"xXyYzZ",ORANGE);B.boite(r,0,L,-.9,.35,-.04,.05,BB,"YZ");sale2(B,r,L,0,H,i,O);B.loin or [sn(B,r,'p%d'%((k+i)%6),x,1.75,1.2,None,.03) for k,x in enumerate((7.2,31.4))]
        else:            # the ends: a door 13 m wide and 5,4 m high, leaves pushed aside, a fan of glass above
            w=6.5;O=[(L/2-w,L/2+w,0,H)];r=mur6(B,p,q,0,H,.3,BLC,LI,trous=O)
            for s in(-1,1):
                for k in range(2): c=L/2+s*(w+1.6+k*.5);bx(B,r.a(c,0,.12+k*.16),-1.9,1.9,.05,H,-.05,.05,'ind_tole',"xXyYzZ",(BLEU,CIELP)[k],True)
            Q=[(L/2+a*(1),H+h) for a,h in A]
            for j,((a,h),(b_,k)) in enumerate(zip(Q,Q[1:])):
                for s in(1,-1): g_=2<=j<n-2;quad(B,[r.p(a,H,-.15),r.p(b_,H,-.15),r.p(b_,max(H,k),-.15),r.p(a,max(H,h),-.15)],r.z*s,VE if g_ and B.pres and 0 else 'ind_tole',(BL_ if j%2 else CIELP),bute=s>0)
                B.barre(r.p(a,h,-.05),r.p(b_,k,-.05),r.z,.6,.3,PE,ORANGE)
            B.boite(r,.0,L,H-.05,H+.45,-.25,.25,PE,"xXyYzZ",ORANGE);plaque(B,r,'nom',L/2,H+2.6,11.,BLEU,-.1,.12);sn(B,r,'cocarde',L/2,H+4.9,1.9,None,.02)
    for j,((a,h),(b_,k)) in enumerate(zip(A,A[1:])):       # the vault, in bays of 4,75 m: metal, two strips of glass
        N=(0,(a+b_)/2,(h+k)/2+5.);cl=j in(n//4,n-1-n//4)
        for m in range(8 if B.pres else 1): x0,x1=(-X+m*4.75,-X+(m+1)*4.75) if B.pres else (-X-.4,X+.4);e0,e1=(x0-(.4 if m==0 else 0),x1+(.4 if m==7 else 0)) if B.pres else (x0,x1);v=cl and (m%2==0 and B.pres);feuille(B,[(e0,a,H+h),(e1,a,H+h),(e1,b_,H+k),(e0,b_,H+k)],N,VE if v else MT if 0 else 'ind_tole',0 if v else (CIELP if (j//2)%2 else BL_),True,VE if v else CREME,.05)
    for x in(np.arange(-X+.2,X+.1,4.7) if B.pres else (-9.,0,9.) if B.moyen else ()):
        for (a,h),(b_,k) in zip(A,A[1:]): B.barre((x,a*.985,H+h*.97-.2),(x,b_*.985,H+k*.97-.2),(1,0,0),.14,.26,PE,ORANGE)
        B.loin or B.pres and [B.tube([(x,-Y+.4,H+.1),(x,Y-.4,H+.1)],.04,PE,5,GRIS)]
    # gallery along the north wall and its two stairs, the glazed offices on it
    g0=8.6;dalle_poly(B,rc(-12.4,12.4,g0,Y-.3),zm,.24,(),W_,LI,2.4);[B.poteau(x,g0+.15,0,zm-.24,"x",.2,.2,ORANGE) for x in(-12.2,-6.2,0,6.2,12.2)];garde(B,[(-12.4,g0+.06,zm),(12.4,g0+.06,zm)],1.05,JAUNE,plinthe=False)
    for s in(-1,1): B.escalier((s*16.1,11.5,0),(-s,0),3.6,zm,1.3,JAUNE,SOMBRE,marche=.2) if s>0 else B.escalier((-16.1,11.5,0),(1,0),3.6,zm,1.3,JAUNE,SOMBRE,marche=.2)
    for a_,b_ in((-16.4,-12.5),(12.5,16.4)): mur_m(B,(a_,12.3),(b_,12.3),0,zm-.02,BLC,(),.14,4,LI,lint=False)      # a full wall behind each stair
    for x0,x1 in((-8.6,-2.2),(2.2,8.6)): mur_m(B,(x0,g0+1.6),(x1,g0+1.6),zm,zm+2.6,W_,[(1.,2.4,zm,zm+2.3),(3.2,5.6,zm+.95,zm+2.2)],.14,3,LI,lint=False);[mur_m(B,(x,g0+1.6),(x,Y-.4),zm,zm+2.6,LI,(),.14,2,LI,lint=False) for x in(x0+.1,x1)];dalle_poly(B,rc(x0,x1,g0+1.6,Y-.3),zm+2.7,.14,(),W_,LI,3.)
    B.dedans.append((-X,-Y,X,Y,-.1,H+F_-.4))
    if not B.pres: return
    [(bureau(B,x+a,12.6,zm,0,c),meuble(B,x+a+2.,13.35,zm,0,0,1.6,1.8,4)) for x,a,c in((-7.6,.6,BLEU),(3.2,.6,ROUGE))]
    KV.pose_=pose;pose(B,KV.bimoteur,-4.,-2.5,0,24);pose(B,lambda Q:KV.chasseur(Q,JAUNE,BLEU),11.,1.5,0,200)
    for x,y,a in((-15.5,-11.8,0),(-12.6,-12.6,0),(15.,-12.6,0)): meuble(B,x,-13.35,0,180,0,2.4,2.1,5,1,.5)
    pose(B,KV.helices,5.,-11.6,0,4);pose(B,KV.groupe,-14.6,4.4,0,80);pose(B,lambda Q:KV.fret(Q,VTENDRE,ORANGE),14.2,-8.6,0,60);cartons(B,8.6,11.6,0,20,0);bx(B,sols(-2.,11.4,0,0),-2.4,2.4,-.5,.5,0,.92,W_,"xXyYZ",0,True,'x');[bidon(B,x,12.6,0.,c) for x,c in((2.6,'bleu'),(3.3,'orange'),(4.1,'bleu'))];[B.lampes.append((x,y,8.6,(2.2,2.,1.6),14.,False)) for x in(-12.,0,12.) for y in(-4.,5.)];[B.tube([(x,y,8.8),(x,y,10.6)],.02,PE,4,GRIS) or B.tour((x,y,8.6),[(.42,0),(.2,.22),(.05,.3)],PE,12,VERT) for x in(-12.,0,12.) for y in(-4.,5.)];sn(B,R((0,Y-.32,0),(1,0,0),(0,0,1)),'ateliers',0,3.4,3.1,None,.02);sn(B,R((0,0,.012),(1,0,0),(0,1,0)),'cocarde',12.,-3.,5.,None,.01)
def ateliers(B):
    """repair shops: three saw-teeth of glass, and a block of two floors with its terrace"""
    X,Y,H=17.,9.,4.2;XB=8.;P=rc(-X,X,-Y,Y);T=(XB+3.8,XB+7.4,-2.2,2.25);Z=(3.8,7.);dalle_poly(B,P,0,.9,(),MS,LI,3.);tv=BLEU
    G=rc(-X,XB,-Y,Y);K=rc(XB,X,-Y,Y)
    r=mur6(B,G[0],G[1],0,H,.3,CR['jaune'],LI,trous=sorted(O:=[(6.4,9.6,0,3.),(1.4,4.6,1.1,3.2),(11.6,14.8,1.1,3.2),(16.,17.6,0,2.4),(19.,23.6,1.1,3.2)]));[fen(B,r,o,tv,k%2==0,.3,k,None,3) for k,o in enumerate(O) if o[2]>.5];sale2(B,r,25,0,H,2,sorted(O));plaque(B,r,'ateliers',12.6,3.72,3.1,BLEU,.02)
    r=mur6(B,G[2],G[3],0,H,.3,CR['jaune'],LI,trous=sorted(O:=[(6.4,9.6,0,3.),(1.4,4.6,1.1,3.2),(12.,15.2,1.1,3.2),(18.,22.8,1.1,3.2)]));[fen(B,r,o,tv,k%2==1,.3,k,None,3) for k,o in enumerate(O) if o[2]>.5];sale2(B,r,25,0,H,5,sorted(O));sn(B,r,'p1',10.8,1.7,1.2);sn(B,r,'p3',16.6,1.7,1.2)
    r=mur6(B,G[3],G[0],0,H,.3,CR['jaune'],LI,trous=sorted(O:=[(5.4,8.6,0,3.2),(1.4,4.2,1.1,3.2),(11.6,15.8,1.1,3.2)]));[fen(B,r,o,tv,False,.3,k,None,2) for k,o in enumerate(O) if o[2]>.5];sale2(B,r,18,0,H,7,sorted(O))
    w=25/3
    for k in range(3):       # saw-teeth, glass to the west
        x0,x1=-X+k*w,-X+(k+1)*w;h=2.8
        for s in(1,-1): quad(B,[(x0+s*.03,-Y,H),(x0+s*.03,Y,H),(x0+s*.03,Y,H+h),(x0+s*.03,-Y,H+h)],(-s,0,0),VE,0,bute=s>0) if k or s else None
        feuille(B,[(x0-.25,-Y-.3,H+h+.05),(x0-.25,Y+.3,H+h+.05),(x1,Y+.3,H+.05),(x1,-Y-.3,H+.05)],(h,0,w),'ind_tole',(CIELP,BL_,CIELP)[k],True,CREME,.08);B.loin or [B.barre((x0,y,H),(x0,y,H+h),(1,0,0),.07,.07,PE,BL_) for y in(np.arange(-Y,Y+.1,1.5) if B.pres else (-Y,0,Y))];B.barre((x0,-Y,H+h),(x0,Y,H+h),(0,0,1),.16,.16,PE,BLEU);B.barre((x0,-Y,H),(x0,Y,H),(0,0,1),.2,.25,PE,BLEU)
        for s in(-1,1): [quad(B,[(x0,s*(Y-.02*e),H-.02),(x1,s*(Y-.02*e),H-.02),(x0,s*(Y-.02*e),H+h)],(0,s if e<5 else -s,0),CR['jaune'],bute=e<5) for e in(0,12)]
        B.pres and [B.barre((x0,y,H+h-.25),(x1,y,H-.1),(0,1,0),.1,.16,PE,BL_) for y in(-4.5,0,4.5)]
    for lv,(z,zt) in enumerate(((0,Z[0]),(Z[0],Z[1]))):
        dalle_poly(B,K,zt,.24,[T],PQ_ if lv==0 else DL,LI,2.6)
        for i,(p,q) in enumerate(((K[0],K[1]),(K[1],K[2]),(K[2],K[3]),(K[3],K[0]))):
            L=math.dist(p,q)
            if i==3: O=[(3.,4.4,0,2.3),(12.6,14.,0,2.3)] if lv==0 else [(3.,4.4,z+.9,z+2.2),(12.6,14.,z+.9,z+2.2)]
            else: O=[(c-1.1,c+1.1,z+.95,z+2.6) for c in np.arange(2.2,L-1,3.3)];lv==0 and i==1 and O.__setitem__(1,(4.8,6.2,0,2.3))
            r=mur6(B,p,q,z,zt-.24,.28,BLC if lv else CR['bleu'],LI,trous=sorted(O));[fen(B,r,o,tv,k%3==0,.28,k,None,1) for k,o in enumerate(O) if o[2]>z+.5];B.boite(r,0,L,zt-.24,zt+.02,0,.1,PE,"xXyYZ",ORANGE);i<3 and sale2(B,r,L,z,zt-.24,i+lv*3,sorted(O),lv==0)
        volees(B,T[0]+.9,T[1]-.9,T[2],T[2]+3.,T[3],z,zt-z,1.45,BB);B.pres and B.lampes.append((XB+2.4,0,zt-.5,(2.,1.8,1.5),8.,False))
    dessus(B,'ateliers',Z[1],K,T,dict(tv=ORANGE))
    [garde_c(B,p,q,Z[1],BLEU,'mur') for p,q in zip(K,K[1:]+K[:1])];B.dedans.append((-X,-Y,X,Y,-.1,6.8))
    if not B.pres: return
    for x,y in((-13.,-4.4),(-5.,4.6)): N=lambda Q:(coque(Q,[(-1.,.3,.3,1.25),(-.2,.62,.62,1.25),(.7,.66,.66,1.25),(1.1,.4,.4,1.25)],16,lambda i,j:(GRIS,ORANGE,SOMBRE)[i]),helice(Q,1.2,0,1.25,1.,3,SOMBRE,.3),[Q.barre((a,b_,0),(0,0,.9),(0,1,0),.09,.09,PE,BLEU) for a in(-.8,.8) for b_ in(-.6,.6)]);pose(B,N,x,y,0,30+x*9)
    bx(B,sols(-9.,1.,0,8),-1.9,1.9,-.5,.5,0,.92,W_,"xXyYZ",0,True,'x');bx(B,sols(2.4,-4.2,0,-6),-1.7,1.7,-.5,.5,0,.92,W_,"xXyYZ",0,True,'x');[meuble(B,x,8.45,0,0,0,2.2,2.1,5,1,.45) for x in(-2.6,6.2)];pose(B,lambda Q:KV.voilure(Q,(1.,-3.,.9),(.6,3.,1.),1.9,1.3,.3,.2,VTENDRE,(0,0,1),ORANGE),2.6,2.4,0,80);[bx(B,sols(2.6+s*.2,2.4+s*2.,0,0),-.6,.6,-.1,.1,0,.8,WC,"xXyYZ",0,True) for s in(-1,1)];cartons(B,-15.6,6.4,0,20,0);bureau(B,10.,-6.6,0,180,VERT);bureau(B,10.4,5.6,3.8,0,BLEU);tab(B,10.4,-5.4,3.8,10,ORANGE);meuble(B,16.4,6.6,3.8,-90,0,1.8,1.9,4);[B.lampes.append((x,0,4.6,(2.1,1.9,1.5),11.,False)) for x in(-13.,-4.6,4.)]
def tour(B):
    """the control tower: a round shaft, a ring of glass on top with its outside gallery, stairs from the ground to the roof"""
    P=BAT['tour']['P'];Z=BAT['tour']['Z'];T=(-1.8,1.8,-2.2,2.25);n=len(Z)-1;dalle_poly(B,P,0,1.,(),CA,LI,2.6);w=math.dist(P[0],P[1]);gr=lambda r_:PG.rond(r_,12,15.)
    for k in range(1,n+1): dalle_poly(B,P if k<n else gr(6.6),Z[k],.26,[T],(PQ_ if k%2 else CA) if k<n else DL,LI,2.6)
    for k in range(n-1):
        z,zt=Z[k],Z[k+1]-.26
        for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
            mi=((p[0]+q[0])/2,(p[1]+q[1])/2);a=math.degrees(math.atan2(mi[1],mi[0]))%360;O=[(w/2-.72,w/2+.72,z,z+2.4)] if k==0 and (a<5 or a>355 or abs(a-180)<5) else [(w/2-.5,w/2+.5,z+.9,z+2.5)] if (i+k)%3==0 and not(k==0 and a>180 and a<200) else [];r=mur6(B,p,q,z,zt,.3,BLC if (k%2==0) else CR['corail'],LI,trous=O);[fen(B,r,o,BLEU,i%2==0,.3,k,None,1) for o in O if o[2]>z+.5];B.boite(r,-.02,w+.02,zt-.04,Z[k+1]+.02,0,.12,BLC,"yYZ");k==0 and B.boite(r,0,w,-1.,.3,-.04,.06,BB,"YZ");k in(0,2) and sale2(B,r,w,z,zt,i+k,O,k==0)
            if k==1 and i in(8,2): plaque(B,r,'tour',w/2,z+2.9,w-.2,BLEU,.02)
    z=Z[n-1];zt=Z[n]-.26;ga=gr(7.5)
    for i in range(12):
        p,q,a,b_=P[i],P[(i+1)%12],ga[i],ga[(i+1)%12];quad(B,[(*p,z),(*a,z),(*b_,z),(*q,z)],(0,0,1),LM,bute=True);quad(B,[(*p,z-.2),(*a,z-.2),(*b_,z-.2),(*q,z-.2)],(0,0,-1),PE,ORANGE,bute=True);quad(B,[(*a,z-.2),(*b_,z-.2),(*b_,z),(*a,z)],(a[0]+b_[0],a[1]+b_[1],0),PE,ORANGE,bute=True);B.loin or B.barre((p[0],p[1],z-1.5),(a[0]*.97,a[1]*.97,z-.2),(-a[1],a[0],0),.1,.14,PE,BL_);garde(B,[(a[0]*.985,a[1]*.985,z),(b_[0]*.985,b_[1]*.985,z)],1.05,BL_,plinthe=False)
        r,w=repere(p,q)
        if i in(2,8): B.boite(r,0,.55,z,zt,-.12,0,PE,"xXzZ",BL_);B.boite(r,w-.75,w,z,zt,-.12,0,PE,"xXzZ",BL_);B.bloc(r,0,.55,z,zt,-.12,0);B.bloc(r,w-.75,w,z,zt,-.12,0)
        else: B.boite(r,0,w,z,z+.85,-.12,0,PE,"xXyYzZ",BL_);B.bloc(r,0,w,z,z+.85,-.12,0);o=[r.p(.05,z+.85,-.02),r.p(w-.05,z+.85,-.02),r.p(w-.05,zt-.2,.0),r.p(.05,zt-.2,.0)];quad(B,[tuple(v) for v in o],tuple(r.z),VE);B.bloc(r,0,w,z+.85,zt,-.06,0)
        B.boite(r,-.06,.06,z,zt,-.14,.03,PE,"xXzZ",BLEU);B.boite(r,0,w,zt-.25,zt,-.14,.05,PE,"xXyYzZ",BLEU)
    for k in range(n): RUN=3.;volees(B,-.9,.9,T[2],T[2]+RUN,T[3],Z[k],Z[k+1]-Z[k],1.45,BB);B.pres and B.lampes.append((0,-3.2,Z[k+1]-.6,(1.9,1.8,1.6),7.,False))
    z=Z[n];Q=gr(6.6);cage(B,T,T[2],z,z+2.6,True);[garde_c(B,p,q,z,BLEU,'mur',h=.95) for p,q in zip(Q,Q[1:]+Q[:1])]
    B.tube([(3.4,3.2,z),(3.4,3.2,z+5.5)],.09,PE,7,ROUGE);B.loin or [B.tube([(3.4-d_,3.2,z+h),(3.4+d_,3.2,z+h)],.03,PE,5,BL_) for d_,h in((1.,3.2),(.7,4.),(.4,4.8))];B.tour((-3.4,2.8,z),[(.5,0),(.4,.9),(.15,1.)],PE,12 if B.pres else 6,BL_);B.barre((-4.8,2.8,z+1.5),(-2.,2.8,z+1.5),(0,0,1),.9,.12,PE,ORANGE);B.dedans.append((-5.2,-5.2,5.2,5.2,-.1,Z[n]-.3))
    if B.pres:
        z=Z[n-1]
        for a in(20,80,150,215,325): r=sols(4.1*math.cos(math.radians(a)),4.1*math.sin(math.radians(a)),z,a-90);bx(B,r,-.95,.95,-.35,.35,0,.78,PE,"xXyYZ",CIELP,True);[bx(B,r.a(u,.1,.78),-.25,.25,-.04,.04,0,.36,PE,"xXyYZ",SOMBRE) for u in(-.55,.1)];bx(B,r,.5,.85,-.2,.1,.78,.84,PE,"xXyYZ",(ROUGE,VERT,JAUNE)[a%3]);chaise_(B,3.05*math.cos(math.radians(a)),3.05*math.sin(math.radians(a)),z,a+80,ORANGE)
        for k in range(1,n-1): (bureau if k%2 else tab)(B,*((-3.,-3.2) if k%2 else (3.1,-2.9)),Z[k],(140 if k%2 else 40),(BLEU,VERT)[k%2]);meuble(B,3.6 if k%2 else -3.7,.6,Z[k],-90 if k%2 else 90,0,1.4,1.9,4);cartons(B,.4,3.6,Z[k],10,0)
        comptoir(B,2.9,-3.1,0,35,BLEU,2.);sn(B,R((-1.66,0,0),(0,-1,0),(0,0,1)),'carte',1.,2.6,1.6,None,.02) if 0 else None
def pompiers(B):
    X,Y,H=11.,6.5,4.6;XB=4.;P=rc(-X,X,-Y,Y);K=rc(XB,X,-Y,Y);T=(XB+2.4,XB+6.,-2.2,2.25);H2=7.8;dalle_poly(B,P,0,.9,(),MS,LI,2.8);RO=MQ
    D_=[L_-1. for L_ in(0,)];OP=[(X-x-1.95,X-x+1.95,0,3.7) for x in(1.2,-3.4,-8.)]
    for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
        L=math.dist(p,q);O=[[(4.,5.04,0,2.15),(1.,3.,1.3,2.9),(6.6,9.4,1.3,2.9),(11.4,14.,1.3,2.9),(17.,19.4,1.,2.6)],[(3.8,5.2,0,2.4),(8.4,11.2,1.,2.6)],sorted(OP+[(2.8,4.2,0,2.4)]),[(2.,5.,1.3,2.9),(7.6,10.6,1.3,2.9)]][i];r=mur6(B,p,q,0,H-.26,.3,CR['corail'],LI,trous=sorted(O));[fen(B,r,o,BL_,k%2==0,.3,k,None,2) for k,o in enumerate(O) if o[2]>.5];B.boite(r,-.05,L+.05,H-.3,H+.02,0,.14,PE,"xXyYZ",BL_);sale2(B,r,L,0,H-.3,i,sorted(O));B.boite(r,0,L,-.9,.3,-.04,.05,BB,"YZ")
        if i==2:
            for k,o in enumerate(OP): [B.boite(r,*b_,-.02,.1,PE,"xXyYZ",ROUGE) for b_ in((o[0]-.18,o[0],0,3.9),(o[1],o[1]+.18,0,3.9),(o[0]-.18,o[1]+.18,3.7,3.95))];h=(2.9,3.3,2.7)[k];bx(B,r,o[0],o[1],h,3.7,-.2,-.12,'ind_tole',"xXyYzZ",ROUGE,True)
            plaque(B,r,'pompiers',X+3.4,4.24,3.,ROUGE,.15)
        i==0 and plaque(B,r,'pompiers',8.,3.5,3.,ROUGE,.02)
    dalle_poly(B,P,H,.26,[T],DL,LI,2.6);dalle_poly(B,K,H2,.26,[T],TO_,LI,2.6)
    for i,(p,q) in enumerate(zip(K,K[1:]+K[:1])):
        L=math.dist(p,q);O=[(1.,2.8,H+.9,H+2.3),(4.2,6.,H+.9,H+2.3)] if i%2==0 else [(c-.9,c+.9,H+.9,H+2.3) for c in(2.2,6.5,10.8)] if i==1 else [(2.2,3.6,H,H+2.3),(8.6,11.2,H+.9,H+2.3)];r=mur6(B,p,q,H,H2-.26,.26,BLC,LI,trous=O);[fen(B,r,o,ROUGE,k%2==0,.26,k,None,1) for k,o in enumerate(O) if o[2]>H+.5];B.boite(r,0,L,H2-.28,H2+.02,0,.12,PE,"xXyYZ",ROUGE)
    mur_m(B,(XB,-Y+.3),(XB,Y-.3),0,H-.26,LI,[(2.,3.4,0,2.3),(9.4,10.8,0,2.3)],.14,2,LI,lint=False)
    for z,h in((0,H),(H,H2-H)): volees(B,T[0]+.9,T[1]-.9,T[2],T[2]+3.,T[3],z,h,1.45,BB)
    dessus(B,'pompiers',H2,K,T,dict(tv=ROUGE))
    [garde_c(B,p,q,H,ROUGE,'mur') for p,q in(((-X,-Y),(XB,-Y)),((XB,Y),(-X,Y)),((-X,Y),(-X,-Y)))];[garde_c(B,p,q,H2,ROUGE,'mur') for p,q in zip(K,K[1:]+K[:1])];B.dedans.append((-X,-Y,X,Y,-.1,H-.3));B.dedans.append((XB,-Y,X,Y,H,H2-.3))
    if not B.pres: return
    pose(B,KV.pompier,-3.4,-.2,0,90);[(bx(B,sols(-10.4,y,0,0),-.28,.28,-.42,.42,0,1.95,PE,"xXyYZ",(ROUGE,JAUNE)[k%2],True)) for k,y in enumerate((-4.6,-3.7,-2.8,-1.9))];[B.tube([(x,-6.12,1.),(x+.35,-6.12,1.),(x+.35,-6.12,1.6),(x,-6.12,1.6),(x,-6.12,1.)],.07,'ind_toile',7,BL_) for x in(-1.6,.8)];tab(B,8.6,-4.9,0,0,ROUGE);bureau(B,5.6,5.,0,0,BLEU);[lit(B,5.2,y,H,90,c) for y,c in((-5.4,BLEU),(4.2,ROUGE))];canape(B,9.,5.7,H,0,JPALE);cuisine(B,9.2,-5.9,H,180,ROUGE);[B.lampes.append((x,y,3.8,(2.,1.9,1.6),9.,False)) for x,y in((-8.,0),(-.4,0),(8.,-4.))]
def sechoir(B):
    """the tower where the hoses dry: stairs all the way, an open top"""
    X=2.1;Y=3.7;Y2=2.55;Z=BAT['sechoir']['Z'];P=rc(-X,X,-Y,Y2);T=(-1.8,1.8,-2.2,2.25);n=len(Z)-1;dalle_poly(B,P,0,.9,(),MS,LI,2.6)
    for k in range(1,n+1): dalle_poly(B,P,Z[k],.24,[T],DL if k==n else MS,LI,2.6)
    for k in range(n):
        z,zt=Z[k],Z[k+1]-.24
        for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
            L=math.dist(p,q);O=([(L/2-.52,L/2+.52,0,2.15)] if k==0 and i==0 else [(.3,1.1,0,2.3) if 0 else (L-1.35,L-.3,0,2.3)] if k==0 and i==3 else [(L/2-.6,L/2+.6,z+.9,z+2.4)] if i==0 else [(.35,1.15,z+1.,z+2.4)] if i==1 else []);r=mur6(B,p,q,z,zt,.26,CR['corail'] if k<n-1 else BLC,LI,trous=O);[fen(B,r,o,BL_,True,.26,k,None,1) for o in O if o[2]>z+.5];B.boite(r,0,L,zt-.02,Z[k+1]+.02,0,.1,BLC,"xXyYZ");k==0 and (sale2(B,r,L,z,zt,i,O),B.boite(r,0,L,-.9,.3,-.04,.05,BB,"YZ"));k==2 and i in(0,2) and plaque(B,r,'pompiers',L/2,z+.5,2.6,ROUGE,.02)
            if B.pres and k==n-1 and i in(1,3): [B.boite(r,u,u+.16,Z[k]-5.,Z[n]+1.4,.16,.2,'ind_toile',"xXyYZ",(BL_,JPALE)[int(u*3)%2]) for u in(1.2,1.6,4.9,5.4)]
        volees(B,-.9,.9,T[2],T[2]+3.,T[3],z,Z[k+1]-z,1.45,BB);B.pres and B.lampes.append((0,-2.8,zt-.4,(1.9,1.7,1.4),6.,False))
    z=Z[n];garde(B,[(T[0]+.05,T[2],z),(T[0]+.05,T[3],z)],1.05,ROUGE,plinthe=False,pas=1.) if 0 else None;garde(B,[((T[0]+T[1])/2,T[2],z),((T[0]+T[1])/2,T[3],z)],1.05,ROUGE,plinthe=False,pas=1.);garde(B,[(T[0],T[2]+.02,z),((T[0]+T[1])/2,T[2]+.02,z)],1.05,ROUGE,plinthe=False,pas=1.);[garde_c(B,p,q,z,ROUGE,'mur') for p,q in zip(P,P[1:]+P[:1])];[B.poteau(x,y,z,z+3.,"x",.12,.12,ROUGE) for x in(-X+.15,X-.15) for y in(-Y+.15,Y2-.15)]
    for s in(-1,1): feuille(B,[(-X-.4,-.57+s*(3.1+.4),z+2.95),(X+.4,-.57+s*(3.1+.4),z+2.95),(X+.4,-.57,z+4.),(-X-.4,-.57,z+4.)],(0,s*.3,1),'ind_tole',ROUGE,True,CREME)
    B.dedans.append((-X,-Y,X,Y2,-.1,z-.3))
def soufflerie(B):
    """the wind tunnel: one walks through 38 m of tube; the test chamber in the middle has a control room above"""
    XC,Y,H,H2=6.5,4.6,3.4,6.8;ri=1.62;T=(-5.95,-2.35,-.6,3.85);co=lambda i,j:(VTENDRE,BL_)[i%2]
    for s in(-1,1):
        N=Kit(5,B.loin,B.moyen);x1=19.-XC+.02;ST_=[(0,ri+.1,ri+.1,1.5)]+[(x,ri+.1,ri+.1,1.5) for x in(2.4,4.8,7.2,9.)]+[(11.,2.3,2.3,2.1),(x1,3.1,3.1,2.8)];coque(N,ST_,24,co,(),.1,CREME,True,None,(0,0));bx(N,SOL,-.05,9.4,-1.25,1.25,-.5,.42,W_,"xXyYZ",0,True,'x');bx(N,SOL,9.4,x1,-1.5,1.5,-.5,.22,W_,"xXyYZ",0,True,'x');[bx(N,SOL,x-.25,x+.25,-1.9,1.9,-.7,.9,BB,"xXyYZ",0,True) for x in(2.4,4.8,7.2,10.4)] if 0 else [bx(N,SOL,x-.22,x+.22,e*1.55-.35,e*1.55+.35,-.7,1.,BB,"xXyYZ",0,True) for x in(2.4,5.,7.6,10.6) for e in(-1,1)]
        N.loin or [N.tube([(x,math.sin(a)*(ri+.17),1.5-math.cos(a)*(ri+.17)) for a in np.linspace(0,6.283,21 if N.pres else 11)],.07,PE,5,ORANGE) for x in(1.2,3.6,6.,8.4)];marches(N,(x1+1.2,0,0),(-1,0),1.2,.24,2.4,BB,BB,True) if 0 else None
        N.pres and [N.tube([(.0+x,0,3.02),(x+.02,0,3.0)],.12,PE,8,JPALE,True) for x in(4.,)]
        g=0 if s>0 else math.pi;c_,s_=math.cos(g),math.sin(g);M=np.array([[c_,s_,0],[-s_,c_,0],[0,0,1]]);o=V3(s*XC,0,0);[B.T.setdefault(k,[]).extend([np.concatenate([A[...,:3]@M+o,A[...,3:6]@M,A[...,6:]],-1) for A in v]) for k,v in N.T.items()];B.col.extend([[V3(*(np.asarray(p)@M+o)) for p in t] for t in N.col]);B.pres and B.lampes.append((s*(XC+6),0,2.7,(1.9,1.8,1.5),7.,False))
    P=rc(-XC,XC,-Y,Y);dalle_poly(B,P,0,.9,(),CA,LI,2.6);dalle_poly(B,P,H,.24,[T],PQ_,LI,2.6);dalle_poly(B,P,H2,.24,[T],TO_,LI,2.6)
    for lv,(z,zt) in enumerate(((0,H-.24),(H,H2-.24))):
        for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
            L=math.dist(p,q);O=([(L/2-1.25,L/2+1.25,0,2.9)] if i%2 else [(2.4,4.,0,2.4),(6.4,8.8,1.,2.6),(9.6,11.8,1.,2.6)] if i==0 else [(2.4,4.,0,2.4),(5.6,8.4,1.,2.6)]) if lv==0 else [(c-1.1,c+1.1,z+.95,z+2.5) for c in np.arange(1.9,L-1,3.)];r=mur6(B,p,q,z,zt,.26,CR['menthe'] if lv==0 else BLC,LI,trous=O);[fen(B,r,o,VERT,k%2==0,.26,k,None,1) for k,o in enumerate(O) if o[2]>z+.5];B.boite(r,0,L,zt-.02,zt+.26,0,.12,PE,"xXyYZ",VERT);lv==0 and (sale2(B,r,L,0,zt,i,O),B.boite(r,0,L,-.9,.25,-.04,.05,BB,"YZ"));lv and i%2==0 and plaque(B,r,'soufflerie',L/2,z-.12,3.1,VERT,.14)
        volees(B,T[0]+.9,T[1]-.9,T[2],T[2]+3.,T[3],z,zt+.24-z,1.45,BB)
    dessus(B,'soufflerie',H2,P,T,dict(tv=VERT))
    [garde_c(B,p,q,H2,VERT,'mur') for p,q in zip(P,P[1:]+P[:1])];B.dedans.append((-XC,-Y,XC,Y,-.1,H2-.3))
    if B.pres: pose(B,lambda Q:(coque(Q,[(-1.1,.03,.06,1.5),(-.5,.14,.16,1.5),(.4,.18,.2,1.5),(1.,.05,.05,1.5)],12,lambda i,j:ORANGE),[voilure(Q,(.4,e*.1,1.5),(.1,e*1.2,1.55),.5,.25,.07,.04,BL_) for e in(-1,1)],Q.tube([(0,0,0),(0,0,1.35)],.06,PE,7,GRIS)),2.6,-2.6,0,20);bureau(B,4.4,3.2,H,0,VERT);bureau(B,1.2,3.2,H,0,VERT);meuble(B,-4.4,-4.1,H,180,0,2.,1.8,4);tab(B,2.6,-2.4,H,10,ORANGE);meuble(B,5.6,3.9,0,0,0,1.4,2.,4);B.lampes+=[(1.,0,z,(2.,1.9,1.6),8.,False) for z in(2.8,6.2)]
def pompes(B):
    X,Y,H=5.,4.,3.6;P=rc(-X,X,-Y,Y);dalle_poly(B,P,0,.6,(),DL,LI,2.6);[B.poteau(x,y,0,H-.3,"x",.26,.26,ORANGE) for x in(-X+.6,X-.6) for y in(-Y+.6,Y-.6)];bx(B,SOL,-X-.7,X+.7,-Y-.5,Y+.5,H-.35,H,PE,"xXyYzZ",BL_,True);[plaque(B,r,'carburant',w,H-.17,1.4,ORANGE,.0,.03) or B.boite(r,-.2,L+.2,H-.42,H+.06,.0,.06,PE,"xXyYZ",ORANGE) for r,L,w in[(repere(*q)+(4.,)) for q in(((-X-.7,-Y-.5),(X+.7,-Y-.5)),((X+.7,Y+.5),(-X-.7,Y+.5)))]]
    K=rc(-1.5,1.5,-1.4,1.4)
    for i,(p,q) in enumerate(zip(K,K[1:]+K[:1])): L=math.dist(p,q);O=[(.9,2.1,0,2.2)] if i==2 else [(.5,L-.5,1.,2.2)];r=mur6(B,p,q,0,H-.35,.16,CR['bleu'],LI,trous=O);i!=2 and fen(B,r,O[0],BL_,i==0,.16,i,None,1)
    for x in(-3.3,3.3): bx(B,sols(x,0,0,0),-.35,.35,-.9,.9,0,.16,BB,"xXyYZ",0,True);bx(B,sols(x,0,.16,0),-.26,.26,-.45,.45,0,1.55,PE,"xXyYZ",ROUGE if x<0 else ORANGE,True);B.loin or [sn(B,R((x+s*.27,0,0),(0,s,0),(0,0,1)),'horloge',0,1.4,.42,None,.01) for s in(-1,1)];B.loin or B.tube([(x,.5,1.1),(x,.8,.9),(x,.85,.35),(x,.55,.5),(x,.5,.9)],.035,PE,5,NOIR)
    if B.pres: comptoir(B,-.4,-.5,0,0,ORANGE,1.6);B.lampes.append((0,2.6,3.,(2.,1.9,1.6),8.,False))
def jetee(B):
    """the boarding gallery from the terminal to the apron, coloured panels and a band of glass, a walk on its roof"""
    X,Y,H=2.8,12.6,3.6;P=rc(-X,X,-Y,Y);dalle_poly(B,P,0,.8,(),CA,LI,2.6);dalle_poly(B,P,H,.24,(),DL,LI,2.6)
    for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
        L=math.dist(p,q);O={0:[(X-1.2,X+1.2,0,2.6)],2:[(X-1.2,X+1.2,0,2.6)],1:[(Y-3.8,Y-2.2,0,2.4)],3:[(Y-3.8,Y-2.2,0,2.4),(Y+7.2,Y+8.8,0,2.4)]}[i];G=[(a,a+2.5,1.95,2.95) for a in np.arange(.5,L-2,3.) if i%2 and all(a+2.6<o[0] or a-.1>o[1] for o in O)];r=mur6(B,p,q,0,H-.24,.2,BLC if i%2 else CR['bleu'],LI,trous=sorted(O+G));[fen(B,r,o,ORANGE,k%3==0,.2,k,None,1) for k,o in enumerate(G)];B.boite(r,-.05,L+.05,H-.26,H+.02,0,.14,PE,"xXyYZ",ORANGE);B.boite(r,0,L,-.8,.12,-.04,.05,BB,"YZ");sale2(B,r,L,0,H-.24,i,sorted(O))
        B.loin or i%2 and [bx(B,r,a+.1,a+2.4,.35,1.7,.0,.04,PE,"xXyYZ",(BLEU,ORANGE,CIELP,JPALE)[k%4]) for k,a in enumerate(np.arange(.5,L-2,3.)) if all(a+2.6<o[0] or a-.1>o[1] for o in O)];i==2 and plaque(B,r,'embarq',L/2,3.02,2.4,JAUNE,.02)
    garde(B,[(-X+.1,-Y+.1,H),(-X+.1,Y-.1,H),(X-1.3,Y-.1,H)],1.05,ORANGE,plinthe=False);garde(B,[(-X+.1,-Y+.1,H),(X-.1,-Y+.1,H),(X-.1,Y-.1,H)],1.05,ORANGE,plinthe=False);B.escalier((X-.65,Y+5.2,0),(0,-1),5.1,H,1.2,ORANGE,SOMBRE,marche=.2);B.dedans.append((-X,-Y,X,Y,-.1,H-.3))
    if B.pres:
        for y,s in((-10.,1),(-6.4,1),(5.4,1),(1.2,-1),(7.4,-1),(-3.,1)): r=sols(s*2.1,y,0,90);[bx(B,r,u-.27,u+.27,-.25,.25,.28,.42,'ind_toile',"xXyYzZ",(BLEU,ORANGE)[k%2]) for k,u in enumerate((-.9,-.3,.3,.9))];bx(B,r,-1.2,1.2,s*(-.3) if s>0 else .25,s*(-.24) if s>0 else .31,.42,.95,PE,"xXyYzZ",GRIS);bx(B,r,-1.1,1.1,-.04,.04,0,.28,PE,"xXyY",SOMBRE);B.bloc(r,-1.2,1.2,-.28,.28,0,.45)
        sn(B,R((0,-Y+.24,0),(-1,0,0),(0,0,1)),'departs',0,3.,1.6,None,.01) if 0 else None;sn(B,R((-X+.22,0,0),(0,1,0),(0,0,1)),'departs',-1.6,1.45,2.,None,.02);[sn(B,R((s*(-X+.22),0,0),(0,s,0),(0,0,1)),'p%d'%k,-y,1.15,1.1,None,.02) for k,(s,y) in enumerate(((1,-4.),(1,10.6),(-1,-9.),(-1,9.4),(-1,3.6)))];B.lampes+=[(0,y,3.1,(2.,1.95,1.7),7.,False) for y in(-8.,0,8.)]
F={**{'entrepot_vd_'+n:imm(n) for n in ST},**{'entrepot_vd_'+f.__name__:f for f in(hangar,ateliers,tour,pompiers,sechoir,soufflerie,pompes,jetee)}}
for n,x,y,z,a in(('sechoir',-.5,-3.57,0,0),('pompiers',-6.98,-6.35,0,0)): porte1(n,x,y,z,a)
if __name__=='__main__':
    vite='vite' in sys.argv;N=[a for a in sys.argv[1:] if a!='vite'] or list(F)
    for n in N:
        n=n if n in F else 'entrepot_vd_'+n
        try:
            P=Paquet();fab(P,n,F[n],5 if vite else 12);n in BATT and P.assets[n].update(battants=BATT[n][:2]);n in BATT and fab(P,'tf_porte',KIT['tf_porte'],8);[a.pop('vieux',None) for a in P.assets.values()];ecrit(P,n)
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-800:],flush=True)
