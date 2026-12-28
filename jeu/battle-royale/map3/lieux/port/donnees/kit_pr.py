"""kit_pr.py : objets du port, tous neufs, 3 niveaux de detail.  py.sh kit_pr.py [noms] -> pret/pr_kit"""
from lib_pr import *
def filets(B,g=0,L=6.2):
    T=[ORANGE,TUR,JAUNE]
    for x in(-L/2+.1,-L/6,L/6,L/2-.1): tub(B,[(x,0,0),(x,0,2.62)],.05,0,W_,6);B.pres and(tub(B,[(x,-.55,0),(x,0,1.5)],.035,0,W_,5),tub(B,[(x,.55,0),(x,0,1.5)],.035,0,W_,5))
    for z in(2.58,1.5): tub(B,[(-L/2-.1,0,z),(L/2+.1,0,z)],.045,0,W_,6)
    a=-L/2+.15
    for i,w in enumerate(((2.3,1.5,2.1),(1.7,2.4,1.8))[g]): voile_b(B,(a,-.05),(a+w,-.05),.12+.3*((i+g)%2),2.6,i*2+g,FIL_,True,.35,.06,0);voile_b(B,(a+w,.05),(a+.2,.05),.7,2.58,i*3+g+1,FIL_,False,.4,.05);a+=w-.02
    if not B.loin: [bouee_(B,x,-.14,2.40+.03*math.sin(x*5),.09,ORANGE if i%3 else BL_) for i,x in enumerate(np.arange(-L/2+.3,L/2-.2,.34 if B.pres else 1.))]
    butte(B,.9,.6,.42,FIL_,g+3,L/2-1.2,-.9,bute=False);B.pres and anneau_corde(B,-L/2+1.,-.8)
def casiers_(B,g=0):
    q=random.Random(g+2)
    for i in range(5):
        for j in range(2):
            for k in range(q.choice((3,4,5)) if j else q.choice((2,3,4))): casier(B,-2.+i*.98+q.uniform(-.04,.04),-.34+j*.68,k*.45,q.uniform(-4,4))
    B.bloc(SOL,-2.45,2.45,-.65,.65,0,1.35);B.bloc(SOL,-2.45,2.45,.02,.65,1.35,1.8)
    if not B.loin: [bouee_(B,-2.2+i*.7,-.86+.1*(i%2),0,.17,(ORANGE,BL_,JAUNE)[i%3]) for i in range(6)];anneau_corde(B,2.3,-.95,0,.34,3)
def caisses_(B,g=0):
    q=random.Random(g+5);T=(CIELP,BLEU,ORANGE,VTENDRE)
    for i in range(6):
        for j in range(2): caisse_p(B,-2.12+i*.86,-.29+j*.58,.12,q.uniform(-3,3),q.choice((5,7,8)) if j else q.choice((2,4,6,8)),T[(i//2+g)%4])
    [palette(B,x,0,0,0,False) for x in(-1.7,0,1.7)];B.bloc(SOL,-2.55,2.6,-.58,.58,0,1.2);B.bloc(SOL,-2.55,2.6,.02,.58,1.2,2.0)
def bateau(B,c=0,ber=True):
    mb,mh,t,ta=((ROU,TUR,0,BL_),(MAR,ROU,0,JPALE),(ROU,BLC,0,BLEU),(ROU,JAU,0,BL_))[c];dz=.35 if ber else 0.;Q=Kit(3+c,B.loin,B.moyen);zp=coque_b(Q,10.4,3.4,1.95,mb,mh,t,ta);z=zp;q=Q
    T=dict(e=[(-.45,.45,z+1.0,z+1.75)],s=[(-1.6,-.4,z+1.,z+1.75)],n=[(-1.6,-.4,z+1.,z+1.75)],w=[(-.45,.45,z,z+1.95)]) if c!=2 else dict(e=[(-.8,-.1,z+1.0,z+1.75),(.1,.8,z+1.,z+1.75)],n=[(-1.5,-.5,z+1.,z+1.75)],s=[(-1.5,-.5,z+1.,z+1.75)],w=[(-.45,.45,z,z+1.95)])
    x0=(-1.9,-.6,-1.9,.4)[c];T={k:[(a+(x0+1.9),b_+(x0+1.9),*r) for a,b_,*r in v] if k in 'sn' else v for k,v in T.items()};murs4(q,x0,x0+2.2,-1.0,1.0,z,z+2.05,T,BLC,BLC,.07,tf=(ORANGE,BL_,BLEU,ROUGE)[c],hab=False,saleté=False,g=c+1);b3(q,x0-.35,x0+2.45,-1.2,1.2,z+2.05,z+2.15,PE,"xXyYzZ",(ORANGE,BL_,BLEU,ROUGE)[c]);b3(q,x0+1.6,x0+2.05,-.7,.7,z,z+.95,W_)
    tub(q,[(x0+.4,0,z+2.1),(x0+.4,0,z+4.6)],.05,0,W_,6);tub(q,[(x0+.4,0,z+3.0),(-4.6,0,z+2.4)],.04,0,W_,6);q.pres and [q.cable((x0+.4,0,z+4.5),p,.12,.01) for p in((5.2,0,z+1.0),(-4.9,1.1,z+.5),(-4.9,-1.1,z+.5))]
    b3(q,-4.4,-3.4,-.8,.8,z,z+.55,PE,"xXyYZ",GRIS);q.pres and tube_creux(q,-3.0,-2.95,0,z+.5,.01,.4,10,PE);butte(q,.8,.7,.5,FIL_,c+2,-3.0,0,z,bute=False);anneau_corde(q,3.4,0,z+.1,.32);[bouee_(q,x,s*1.62,1.2,.16,(ORANGE,BL_)[i%2]) for i,x in enumerate((-3.4,-1.6,.4)) for s in(-1,1)]
    r1=R((1.6,-1.63,1.62),(1,0,0),(0,0,1));es(q,r1,('n1','n2','n3','n1')[c],1.2,.05,2.1,.26,.03);es(q,R((1.6,1.63,1.62),(-1,0,0),(0,0,1)),('n1','n2','n3','n1')[c],-1.2,.05,2.1,.26,.03)
    pose(B,lambda K:[K.T.setdefault(k,[]).extend(v) for k,v in Q.T.items()] and (K.col.extend(Q.col),),0,0,dz,0)
    if ber:
        for x in(-3.2,0,2.8): b3(B,x-.14,x+.14,-1.7,1.7,0,.36,W_);[tub(B,[(x,s*1.75,.05),(x,s*1.45,1.4+dz)],.08,0,W_,6) for s in(-1,1)]
        b3(B,-4.9,-4.5,-2.2,-1.6,0,.55,W_);b3(B,-4.5,-4.0,-2.2,-1.6,0,1.05,WC);b3(B,-4.0,-3.4,-2.2,-1.55,0,1.55,WC)
def tracteur(B,c=0):
    """a container lorry of the harbour: cab, chassis, box"""
    t,m=((ORANGE,TUR),(BLEU,JAU))[c];b3(B,-5.4,5.5,-.45,.45,.75,1.0,PE,"xXyYzZ",SOMBRE);b3(B,-2.9,5.6,-1.2,1.2,1.05,1.22,PE,"xXyYzZ",SOMBRE);[b3(B,-2.75+i*.0,5.5,-1.2,1.2,1.24,3.78,m) for i in(0,)];r,L=repere((-2.75,-1.2),(5.5,-1.2));r2,_=repere((5.5,1.2),(-2.75,1.2))
    if not B.loin:
        for q in(r,r2): [B.boite(q,u-.05,u+.05,1.32,3.70,0,.045,m,"xXyYZ") for u in np.arange(.2,L-.1,.36 if B.pres else 1.1)];B.boite(q,0,L,3.62,3.8,0,.06,m,"xXyYZ");B.boite(q,0,L,1.24,1.36,0,.06,m,"xXyYZ");es(B,q,'halvard',L/2,2.75,4.6,.56,.052);sale2(B,q.a(0,0,.05),L,1.3,3.7,3+c)
    b3(B,-5.55,-3.2,-1.2,1.2,.62,1.75,PE,"xXyYzZ",t,ch=.05);P=[(-5.5,1.75),(-3.2,1.75),(-3.2,3.05),(-5.05,3.05)];prisme(B,P,-1.18,1.18,PE,t);b3(B,-4.9,-3.25,-1.05,1.05,3.05,3.35,PE,"xXyYZ",t)
    if not B.loin:
        f=R((-5.5,1.18,1.75),(0,-1,0),N3(V3(.45,0,1.3)));B.face(f,[(.12,.1,.012),(2.24,.1,.012),(2.24,1.2,.012),(.12,1.2,.012)],VE)
        for s in(-1,1): q=R((-4.45,s*1.185,0),(-s*-1,0,0),(0,0,1));B.face(q,[(-.5,1.85,.008),(.75,1.85,.008),(.75,2.85,.008),(-.3,2.85,.008)] if s<0 else [(-.75,1.85,.008),(.5,1.85,.008),(.3,2.85,.008),(-.75,2.85,.008)],VE)
        b3(B,-5.62,-5.5,-1.1,1.1,.5,.85,PE,"xXyYzZ",GRIS,False);[b3(B,-5.6,-5.54,s*.85-.18,s*.85+.18,.95,1.15,PE,"xXyYZ",BL_,False) for s in(-1,1)];b3(B,-5.57,-5.54,-.6,.6,.95,1.5,PE,"xyYZ",SOMBRE,False)
    for x in(-4.6,-2.2,3.3,4.6): [B.tour(V3(0,0,0),[(0,0)],PE,3) if 0 else B.tube([V3(x,s*.72,.5),V3(x,s*1.2,.5)],.5,PE,14 if B.pres else 7,NOIR,True) for s in(-1,1)];B.pres and [B.tube([V3(x,s*1.2,.5),V3(x,s*1.215,.5)],.26,PE,10,GRIS,True) for s in(-1,1)]
    B.pres and(B.bloc(SOL,-5.4,5.5,-1.2,1.2,.3,1.2))
def remorque(B,c=0):
    """a curtain trailer left on its legs: chassis, floor, sheets held by straps, the end doors"""
    t,t2,k=((BL_,ROUGE,'halvard'),(VERT,JPALE,'port'))[c];X,Y=6.0,1.24;b3(B,-X,X,-.45,.45,.82,1.06,PE,"xXyYzZ",SOMBRE);b3(B,-X,X,-Y,Y,1.06,1.24,PE,"xXyYzZ",SOMBRE);b3(B,-X,X,-Y,Y,3.78,3.92,PE,"xXyYzZ",GRIS)
    for s,p,q in((-1,(-X,-Y),(X,-Y)),(1,(X,Y),(-X,Y))):
        r,L=repere(p,q);n=20 if B.pres else 8 if B.moyen else 1
        for i in range(n): a,b_=L*i/n,L*(i+1)/n;d=(.03 if i%2 else -.03) if n>1 else 0.;m=(a+b_)/2;[B.face(r,[(x0,z0,d0),(x1,z0,d1),(x1,z1,d1),(x0,z1,d0)],'ind_toile',t if z0<2.9 or 1 else t2) for x0,x1,d0,d1 in((a,m,0.,d),(m,b_,d,0.)) for z0,z1 in((1.24,3.8),)]
        B.boite(r,0,L,1.62,1.86,.03,.04,PE,"YZz",t2);B.boite(r,0,L,3.6,3.82,-.02,.05,PE,"xXyYZ",t2);es(B,r,k,L/2,2.72,5.4,.68,.05)
        if B.pres: [B.boite(r,u-.03,u+.03,1.1,1.9,.03,.055,PE,"xXyYZ",SOMBRE) for u in np.arange(.5,L,.92)]
        if not B.loin: [B.boite(r,u-.05,u+.05,1.24,3.8,-.06,.035,PE,"xXYZ",GRIS) for u in(.05,L-.05)]
    for s in(-1,1): b3(B,*sorted((s*X,s*(X-.06))),-Y,Y,1.24,3.8,PE,"xXyYzZ",t2 if s>0 else GRIS,False)
    if B.pres: [tub(B,[(X+.04,y,1.3),(X+.04,y,3.72)],.022,GRIS,PE,5) for y in(-.75,-.25,.25,.75)]
    for x in(2.6,3.75,4.9): [B.tube([V3(x,s*.72,.5),V3(x,s*1.2,.5)],.5,PE,14 if B.pres else 7,NOIR,True) for s in(-1,1)];B.pres and [B.tube([V3(x,s*1.2,.5),V3(x,s*1.215,.5)],.26,PE,10,GRIS,True) for s in(-1,1)]
    [b3(B,-3.7,-3.55,s*.8-.07,s*.8+.07,.03,.9,PE,"xXyYz",SOMBRE,False) or b3(B,-3.85,-3.4,s*.8-.2,s*.8+.2,0,.05,PE,"xXyYZ",SOMBRE,False) for s in(-1,1)];b3(B,X-.12,X,-1.2,1.2,.45,.62,PE,"xXyYzZ",ROUGE,False)
    B.pres and(B.bloc(SOL,-X,X,-Y,Y,1.0,3.92),B.bloc(SOL,2.1,5.4,-1.2,1.2,0,1.0),B.bloc(SOL,-3.85,-3.4,-1.,1.,0,1.0))
def bobines3(B):
    for i,(x,r_) in enumerate(((-1.6,.85),(.1,.78),(1.75,.88))): tube_creux(B,-1.0+.1*i,.75+.1*i,0,0,.28,r_-.28,20 if B.pres else 9,TO,bute=False) if 0 else pose(B,lambda K,r_=r_:tube_creux(K,-.85,.85,0,r_+.1,.28,r_-.28,18,MT,bute=False),x,.05*i,0,90)
    [b3(B,-2.5,2.6,y-.08,y+.08,0,.14,W_) for y in(-.6,.6)];[b3(B,x-.1,x+.1,-.8,.8,.1,.3,W_,c=False) for x in(-.75,.95,-2.35,2.5)];B.bloc(SOL,-2.45,2.6,-.85,.9,0,1.65)
def mur_p(B,k=0,L=6.1,H=2.6):
    m=(MQ,BB)[k%2];n=max(1,round(L/6.1))
    for i in range(n):
        a,b_=-L/2+L*i/n,-L/2+L*(i+1)/n;h=H-(.35 if (i+k)%2 and n>1 else 0);T=[(1.6,2.9,1.05,1.75)] if (i+k)%2 else []
        for p,q,g in(((a,-.17),(b_,-.17),0),):
            mur(B,p,q,-.4,h,.34,m if (i+k)%2==0 else MC,m if (i+k)%2==0 else MC,trous=T);b3(B,a-.02,b_+.02,-.23,.23,h,h+.12,BB,"xXyYzZ")
        for r in(repere((a,-.17),(b_,-.17))[0],repere((b_,.17),(a,.17))[0]): B.loin or(sale2(B,r,b_-a,0,h,k*5+i),es(B,r,('mouil','q2','q3','mouil','q1')[(k+i*2)%5],1.0 if T else 3.,1.75,.9 if T else 1.5))
        b3(B,a-.2,a+.2,-.27,.27,-.4,H+.18,BB,"xXyYZ",ch=.02)
    b3(B,L/2-.2,L/2+.2,-.27,.27,-.4,H+.18,BB,"xXyYZ",ch=.02)
def cabane(B,g=0):
    """a fishermen's hut on a concrete footing that goes down into the ground, its doors open on both sides: one walks through. The player refused the goods vans of before (brown wheels, no rails)"""
    X,Y,z,h=6.5,1.42,.14,2.75;m,m2,tt=((ROU,W_,GRIS),(TUR,W_,BORDEAUX),(BLC,W_,BLEU))[g];b3(B,-X-.12,X+.12,-Y-.12,Y+.12,-.9,z-.03,BB,"xXyYzZ");plancher(B,-X+.05,X-.05,-Y+.05,Y-.05,z,.05,W_)
    for s,p,q in((-1,(-X,-Y),(X,-Y)),(1,(X,Y),(-X,Y))):
        r,L=repere(p,q);F=[(2.2,3.3,1.15,2.05),(10.2,11.3,1.15,2.05)];mur(B,p,q,z,h,.09,m,m2,trous=[F[0],(5.5,7.5,z,2.4),F[1]])
        if not B.loin:
            for o in F: [B.boite(r,*b_,-.02,.05,PE,"xXyYZz",BL_) for b_ in((o[0]-.08,o[0],o[2]-.08,o[3]+.08),(o[1],o[1]+.08,o[2]-.08,o[3]+.08),(o[0],o[1],o[3],o[3]+.08),(o[0]-.12,o[1]+.12,o[2]-.12,o[2]))];B.pres and B.boite(r,(o[0]+o[1])/2-.025,(o[0]+o[1])/2+.025,o[2],o[3],-.06,-.02,PE,"xXYZ",BL_)
            [B.boite(r,u,u+.1,z,2.5,-.09,.05,PE,"xXyYZ",BL_) for u in(5.4,7.5)];B.boite(r,5.4,7.6,2.4,2.5,-.09,.05,PE,"xXyYZz",BL_);B.boite(r,7.7,9.6,z+.05,2.38,.05,.11,W_,"xXyYZz");B.boite(r,5.3,9.8,2.52,2.58,.03,.13,PE,"xXyYzZ",SOMBRE)
            [B.boite(r,u-.07,u+.07,z,h,0,.05,PE,"xXYZ",BL_) for u in(.07,L-.07)];sale2(B,r,L,z,h,g*3+2);s<0 and es(B,r,('n1','n2','n3')[g],4.3,2.38,1.7,dz=.016)
    for x0,x1 in((-X,-X+.09),(X-.09,X)): b3(B,x0,x1,-Y,Y,z,h,m,"xXyYzZ")
    P=[(-Y-.32,h-.10),(0,h+.72),(Y+.32,h-.10)];prisme(B,P,-X-.25,X+.25,MT,0,R((0,0,0),(0,1,0),(-1,0,0),(0,0,1)))
    if B.pres: b3(B,-5.9,-4.5,-1.25,-.55,z,z+.8,WC);b3(B,4.4,5.9,.45,1.25,z,z+.75,W_);[bouee_(B,-2.75+.42*i,-Y-.13,1.80-.25*(i%2),.11,(ORANGE,JAUNE,BL_)[(i+g)%3]) for i in range(4)];anneau_corde(B,5.,.85,z+.75,.3,3)
def glace(B):
    r=murs4(B,-1.7,1.7,-1.2,1.2,.1,2.6,dict(s=[(-1.2,.3,1.05,2.1,'v'),(.65,1.5,.1,2.2)]),BLC,BLC,.1,tf=BLEU,g=3,hab=False);b3(B,-1.8,1.8,-1.3,1.3,-.2,.1,BB);b3(B,-1.9,1.9,-1.45,1.35,2.6,2.75,PE,"xXyYzZ",BLEU);enseigne(B,r['s'],'glace',1.7,3.05,1.9);b3(B,-1.3,.4,-1.45,-1.15,.98,1.05,W_);store(B,r['s'],.35,2.2,3.1,BLEU,1.) if B.pres else None;b3(B,-1.4,1.4,.5,1.0,.1,1.0,PE,"xXyYZ",CIELP)
def bitte(B): B.tour((0,0,0),[(.30,0),(.30,.06),(.19,.10),(.17,.42),(.30,.50),(.31,.60),(.22,.68),(0,.70)],PE,14 if B.pres else 7,SOMBRE);b3(B,-.4,.4,-.4,.4,-.05,.03,PE,"xXyYZ",JAUNE,False);B.bloc(SOL,-.26,.26,-.26,.26,0,.68);B.pres and anneau_corde(B,0,0,.08,.27,3)
def cordages(B): anneau_corde(B,0,0,0,.62,6);anneau_corde(B,1.2,.3,0,.45,4,CREME);anneau_corde(B,.4,1.,0,.38,5,BLEU);bouee_(B,1.3,-.5,0,.26);B.bloc(SOL,-.6,.6,-.6,.6,0,.5)
def bouees_(B):
    for x,y,r_,t in((0,0,.62,ROUGE),(1.35,.3,.55,JAUNE),(.55,1.15,.5,VERT)): B.tour((x,y,0),[(0,0),(r_*.9,.05),(r_,.35),(r_*.92,.75),(r_*.35,1.0),(.12,1.85),(.16,1.9),(.16,2.1),(0,2.15)],PE,14 if B.pres else 7,t);B.pres and B.tour((x,y,.42),[(r_*1.005,0),(r_*1.005,.18)],PE,14,BL_)
    B.bloc(SOL,-.6,1.85,-.5,.85,0,1.05);tub(B,[(-.5,-.8,.08),(1.6,-.9,.08)],.07,BRUN)
def ancre(B): b3(B,-.9,.9,-.5,.5,0,.4,BB);tub(B,[(0,0,.4),(0,.15,2.3)],.11,SOMBRE,col=True);tub(B,[(-.7,.15,2.1),(.7,.15,2.1)],.07,SOMBRE);tub(B,[(-.95,-.1,1.35),(-.6,-.1,.75),(0,0,.55),(.6,-.1,.75),(.95,-.1,1.35)],.13,SOMBRE,col=True);B.pres and tub(B,[(.2*math.cos(a)*1.,.15,2.5+.2*math.sin(a)) for a in np.linspace(0,6.28,10)],.04,SOMBRE)
def etal(B,g=0):
    r=sols(0,0,0,0);b3(B,-1.4,1.4,-.5,.5,-.12,.82,PE,"xXyYz",(BLEU,TUR and VERT)[g%2]);s=R((0,0,.88),(1,0,0),N3(V3(0,1,.12)));B.boite(s,-1.45,1.45,-.58,.58,-.06,.04,PE,"xXyYzZ",BL_);[b3(B,x,x+.03,-.56,.56,.9,1.0,PE,"xXyYZ",GRIS,False) for x in(-1.45,-.48,.48,1.42)]
    for i in range(3): poissons(B,s,-1.4+i*.95,-.5+i*.95,-.5,.5,.045,g*7+i,13,(ROSE,ORANGE,CIELP)[(i+g)%3])
    B.pres and(B.boite(R((-1.0,.52,1.2),(1,0,0),(0,0,1)),-.32,.32,-.3,.3,-.02,.02,W_),es(B,R((-1.0,.49,1.2),(1,0,0),(0,0,1)),'prix',0,0,.58))
def lampe_q(B):
    b3(B,-.28,.28,-.28,.28,-.3,.45,BB,ch=.02);tub(B,[(0,0,.45),(0,0,7.6)],.085,VERT,PE,8,True);[tub(B,[(0,0,7.2),(s*.7,0,7.75),(s*1.3,0,7.7)],.05,VERT) for s in(-1,1)]
    for s in(-1,1): B.tour((s*1.35,0,7.42),[(.30,0),(.24,.16),(.07,.26),(.05,.34)],PE,10 if B.pres else 5,VERT);B.pres and B.tour((s*1.35,0,7.36),[(0,-.06),(.14,-.02),(.18,.07)],LA_,8)
    B.pres and(bouee_(B,.16,0,1.6,.0) if 0 else tub(B,[(.02+.33*math.cos(a),-.14,1.55+.33*math.sin(a)) for a in np.linspace(0,6.284,13)],.07,ORANGE,PE,6))
def fenwick(B):
    b3(B,-.9,.75,-.55,.55,.28,.95,PE,"xXyYzZ",JAUNE,ch=.05);b3(B,-1.05,-.6,-.52,.52,.5,1.25,PE,"xXyYzZ",SOMBRE,ch=.05);b3(B,-.45,.05,-.26,.26,.95,1.1,PE,"xXyYZ",NOIR);[tub(B,[(-.75,s*.48,1.2),(-.6,s*.48,2.1),(.35,s*.48,2.1),(.6,s*.48,.95)],.035,SOMBRE) for s in(-1,1)];b3(B,-.65,.4,-.5,.5,2.1,2.15,PE,"xXyYzZ",JAUNE)
    [b3(B,.85,.95,s*.3-.05,s*.3+.05,.1,2.5,PE,"xXyYZ",SOMBRE) for s in(-1,1)];b3(B,.95,1.0,-.5,.5,.35,.75,PE,"xXyYzZ",SOMBRE);[b3(B,1.0,2.05,s*.28-.06,s*.28+.06,.3,.35,PE,"xXyYzZ",GRIS) for s in(-1,1)];[B.tube([V3(x,s*.36,.28),V3(x,s*.56,.28)],.28,PE,12 if B.pres else 6,NOIR,True) for x in(-.65,.5) for s in(-1,1)]
    B.bloc(SOL,-1.05,.95,-.56,.56,0,1.25)
KPR=dict(pr_filets=filets,pr_filets2=lambda B:filets(B,1),pr_casiers=casiers_,pr_casiers2=lambda B:casiers_(B,4),pr_caisses=caisses_,pr_caisses2=lambda B:caisses_(B,3),pr_bateau=bateau,pr_bateau2=lambda B:bateau(B,1),pr_barque=lambda B:bateau(B,2,False),pr_barque2=lambda B:bateau(B,3,False),pr_tracteur=tracteur,pr_tracteur2=lambda B:tracteur(B,1),pr_bobines=bobines3,pr_mur=mur_p,pr_mur2=lambda B:mur_p(B,1),pr_mur12=lambda B:mur_p(B,0,12.2),pr_mur12b=lambda B:mur_p(B,1,12.2),pr_cabane=cabane,pr_cabane2=lambda B:cabane(B,1),pr_cabane3=lambda B:cabane(B,2),pr_glace=glace,pr_remorque=remorque,pr_remorque2=lambda B:remorque(B,1),pr_bitte=bitte,pr_cordages=cordages,pr_bouees=bouees_,pr_ancre=ancre,pr_etal=etal,pr_etal2=lambda B:etal(B,1),pr_lampe=lampe_q,pr_fenwick=fenwick)
if __name__=='__main__':
    P=Paquet();A=sys.argv[1:]
    for n in KPR:
        if A and not any(n.startswith(a) for a in A): continue
        try: fab(P,n,KPR[n],10)
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-420:],flush=True)
    ecrit(P,'pr_kit' if not A else '../essai/pr_kit_essai')
