"""Les batiments et les sols de TOLE-FROIDE. python bat31.py [vite] [noms…]"""
from kit31 import *
import plan31 as PL, terrain31 as TE
from halles import Halle
from objets import rack,etabli,armoire_elec,casiers,table,chaise,extincteur,sacs,etagere,pupitre,bureau_vitre,pont_roulant
import lieu_tf as LT
HH,SS=LT.terrain()
def sol_h(u,v): return float(LT.lit(HH,*LT.W(u,v))-LT.DZ)
def pose(B,f,x,y,z=0.,a=0,mur=True):
    q=Kit(int(abs(x*7+y*13))+1,B.loin,B.moyen);f(q);g=math.radians(a);c,s=math.cos(g),math.sin(g);M=np.array([[c,s,0],[-s,c,0],[0,0,1]])
    for k,v in q.T.items():
        for A in v: A=A.copy();A[...,:3]=A[...,:3]@M+V3(x,y,z);A[...,3:6]=A[...,3:6]@M;B.T.setdefault(k,[]).append(A)
    mur and B.col.extend([[V3(*(np.asarray(p)@M+V3(x,y,z))) for p in t] for t in q.col])
kt=lambda B,n,x,y,z=0.,a=0:pose(B,KIT[n],x,y,z,a)
def vitres(B,r,T,t=SOMBRE,ep=.3,sauf=()):
    for q in T:
        if q in sauf: continue
        B.fenetre(r,*q,max(2,round((q[1]-q[0])/.8)),max(1,round((q[3]-q[2])/.8)),t=t,prof=ep*.5,casse=.14,appui=BE,ep=.06);B.bloc(r,*q,-ep*.5-.03,-ep*.5+.03,"zZ")
def socle(B,r,L,T,h=.75,z=-1.):
    x=0.
    for q in sorted([q for q in T if q[2]<h])+[(L,L,0,0)]:
        if q[0]-x>.05: B.boite(r,x,q[0],z,h,0,.07,MB,"xXyYZ",ch=.02)
        x=max(x,q[1])
def linteau(B,r,q,t=JAUNE): B.boite(r,q[0]-.25,q[1]+.25,q[3],q[3]+.34,-.02,.09,MB,"xXyYZ",ch=.015);B.loin or[B.boite(r,u-.05,u+.05,q[2],q[3],-.32,.06,PE,"xXyYZ",t) for u in(q[0]-.04,q[1]+.04)]
def battant(x,y,z,a): c=[round(x+.5*math.cos(math.radians(a)),3),round(y+.5*math.sin(math.radians(a)),3)];return dict(x=round(x,3),y=round(y,3),z=z,a=a,w=1.0,h=2.1,s=1,o=95,m='tf_porte',t='metal',d=c,v='s')
BATT={}
def murs(B,X,Y,z0,he,T,me,mi,ep=.3,prof="plat",soc=.75,g=0,sauf=(),tj=JAUNE,ty=0):
    """four walls with all they carry. T[side]: openings (a0,a1,z0,z1), a along the wall, the outside on the right hand"""
    out={}
    for i,(c,p,q) in enumerate((("s",(-X,-Y),(X,-Y)),("e",(X,-Y),(X,Y)),("n",(X,Y),(-X,Y)),("w",(-X,Y),(-X,-Y)))):
        t=T.get(c,[]);lg=2*X if c in"sn" else 2*Y;r=mur6(B,p,q,z0,he,ep,me,mi,ty,0,trous=t,prof=prof);out[c]=r;B.bloc(r,0,lg,-1.,z0,-ep,.02);socle(B,r,lg,t,soc)
        vitres(B,r,[w for w in t if w[2]>z0+.5],SOMBRE,ep,sauf);[linteau(B,r,w,tj) for w in t if w[1]-w[0]>2.2 and w[2]<z0+.3]
        if prof=="plat" and not B.moyen:
            for u in np.linspace(.25,lg-.25,max(2,round(lg/6.8)+1)):
                if all(u+.35<w[0] or u-.35>w[1] for w in t): B.boite(r,u-.24,u+.24,-.6,he-.02,0,.12,MB if me!=MB else MQ,"xXyYZ",ch=.015)
            B.boite(r,0,lg,he-.42,he,0,.09,MB,"yYZ")
        habille(B,r,lg,t,g+i*2,he-.4);B.loin or habille(B,R(r.p(lg,0,-ep-.01),-r.x,r.y,-r.z),lg,[(lg-w[1],lg-w[0],w[2],w[3]) for w in t],g+i*2+1,min(he-.4,4.),True)
    return out
def hangar_a(B):
    X,Y,z0,he,hr=14.,9.,.1,7.6,10.5;pa=(10.5,12.7,4.1,6.4)
    T=dict(s=[(5,9.4,z0,4.3),pa,(16.35,17.35,z0,2.25),(17.6,22.4,5.,6.7),(23.2,27.4,5.,6.7),(.6,4.6,5.,6.7)],n=[(.8,5.4,5.,6.7),(6,10,z0,4.3),(11.2,16,5.,6.7),(17,21.8,5.,6.7),(22.8,27.2,5.,6.7)],e=[(.9,5,5.,6.7),(6,10.4,z0,4.3),(11.6,17,5.,6.7)],w=[(3,6,1.05,2.35),(7.2,12.6,5.,6.7),(13.5,14.5,z0,2.25)])
    h=Halle(B,x0=-X,y0=-Y,x1=X,y1=Y,he=he,hr=hr,mur='brique',lignes=[-13.4,-6.8,0.,6.8,13.4],tc=ROUGE,jours=[("s",-11,-7.6,3.,6.4),("s",1.6,5.,3.,6.4),("n",-5,-1.6,3.,6.4),("n",8,11.4,3.,6.4)],acier=VERT)
    h.toit();h.portiques(poteaux=True);r=murs(B,X,Y,z0,he,T,MQ,MC,sauf=((3,6,1.05,2.35),pa),g=1)
    for s in(1,-1): pignon(B,(s*X,-s*Y),(s*X,s*Y),he,hr-he-.12,.16,PT['bleu'],MT)
    B.dalle(-X+.02,-Y+.02,X-.02,Y-.02,z0,MS,1.3);[B.boite(r[c],a,b_,-.35,z0,-.32,.55,MB,"xXYZ") for c,a,b_ in(("s",5,9.4),("n",6,10),("e",6,10.4),("s",16.35,17.35),("w",13.5,14.5))];[B.bute([r[c].p(a,z0,.0),r[c].p(b_,z0,0),r[c].p(b_,-.05,.6),r[c].p(a,-.05,.6)][::-1]) for c,a,b_ in(("s",5,9.4),("n",6,10),("e",6,10.4))]
    for c,a,b_ in(("s",5,9.4),("n",6,10),("e",6,10.4)): w=(b_-a)/2+.1;B.vantail(r[c],a-w-.1,a-.1,.15,4.3,TO,BLEU,SOMBRE,z=.14);B.vantail(r[c],b_+.1,b_+.1+(.9 if c=='s' else w),.15,4.3,TO,BLEU,SOMBRE,z=.14);B.rail_porte(r[c],a-w-.2,b_+w*.9,4.42,z=.18)
    sg(B,r["s"],'nom',20.2,4.45,7.4,.72,.14);sg(B,r["e"],'n07',14.2,3.9,2.2,dz=.05);sg(B,r["w"],'marnac',9.8,4.2,4.6,dz=.05);sg(B,r["n"],'n07',19,3.9,2.2,dz=.05)
    # the mezzanine, its bridge to the slab over the road, the stairs
    m=4.1;B.tablier(-13.68,.6,2.2,8.68,m,LM);B.tablier(-3.5,-8.72,-1.3,.6,m,LM);[B.poteau(x,y,z0,m-.14,"x",.2,.16,VERT) for x in(-13.4,-8.2,-3.,2.) for y in(.75,)];[B.poteau(x,-4.,z0,m-.14,"x",.16,.14,VERT) for x in(-3.4,-1.4)]
    B.garde([(-13.6,.66,m),(-3.5,.66,m),(-3.5,-8.6,m)],1.08,JAUNE);B.garde([(-1.3,-8.6,m),(-1.3,.66,m),(2.14,.66,m)],1.08,JAUNE);B.garde([(2.14,2.1,m),(2.14,8.6,m)],1.08,JAUNE);B.escalier((8.,1.4,z0),(-1,0),5.8,m-z0,1.2,JAUNE,SOMBRE,gardes=(1,1))
    kt(B,'tf_planches',-11.2,6.9,m,2);kt(B,'tf_caisse_g',-5.2,7.6,m,8);kt(B,'tf_caisse_p',-4.,7.7,m,-15);kt(B,'tf_bidons_bleus',.9,7.4,m,40);kt(B,'tf_caisse_g',-8.2,2.,m,3);kt(B,'tf_bobine',-1.2,3.6,m,80)
    rack(B,-10.4,7.9,z0,180,5.4,1.05,haut=3.4,niv=(.12,1.75),tl=ORANGE);rack(B,-10.4,3.2,z0,0,5.4,1.05,haut=3.4,niv=(.12,1.75),tl=ORANGE);kt(B,'tf_conteneur_orange_traversant',8.8,-5.2,z0,0);kt(B,'tf_planches',-10.6,-6.7,z0,1);kt(B,'tf_planches',-12.,-2.6,z0,90);kt(B,'tf_caisse_g',1.2,-3.4,z0,12);kt(B,'tf_caisse_p',2.5,-3.1,z0,-20);kt(B,'tf_caisse_g',11.9,6.6,z0,90);kt(B,'tf_caisse_g',11.9,5.1,z0,84);kt(B,'tf_caisse_p',11.8,6.,z0+1.1,30);kt(B,'tf_bidons_uses',-7.2,-1.6,z0,20);kt(B,'tf_chariot',-1.6,-6.4,z0,70);kt(B,'tf_palette',4.6,-1.,z0,15);kt(B,'tf_palette',4.62,-1.02,z0+.144,18);etabli(B,-1.6,8.1,z0,0,2.4);armoire_elec(B,1.4,8.25,z0,0);kt(B,'tf_bloc',9.8,2.,z0,85)
    [B.lampe(x,y,7.6,5.9,VERT,3.2,port=15.) for x in(-9.,.2,8.6) for y in(-4.6,)];[B.lampe(x,5.,3.95,3.4,VERT,1.8,.24,9.) for x in(-9.,-3.)];B.lampe(8.6,5.,7.6,5.9,VERT,3.,port=14.);z=z0+.006;[B.ligne(*q,z,.1,"jaune") for q in((-6.6,-8.4,-6.6,.4),(-6.6,.4,13.4,.4))];B.au_sol("fleche",-6.,-5.,1.,1.3,0,z);B.au_sol("huile1",5.6,3.,2.2,1.8,30,z);B.au_sol("huile2",-4.6,-4.,2.,1.6,70,z);B.au_sol("pneus",-6.4,-5.,6.,.9,88,z);B.au_sol("pneus",8.,1.6,7.,.9,4,z)
BATT['entrepot_tf_a']=[battant(2.35,-9.,.1,0),battant(-14.,-4.5,.1,-90)]
def hangar_b(B):
    X,Y,z0,he,hr=13.,8.,.1,6.2,8.9;T=dict(s=[(3,7.4,z0,4.),(9,14,4.3,5.6),(15.4,20.4,4.3,5.6),(21.4,22.4,z0,2.25)],n=[(5.6,10,z0,4.),(11.4,16.4,4.3,5.6),(17.4,22.4,4.3,5.6),(23.4,24.4,z0,2.25)],e=[(5.6,10.4,z0,4.),(.7,4.6,4.3,5.6),(11.2,15.4,4.3,5.6)],w=[(2.,6.,1.05,2.3),(7,11,4.3,5.6),(12.4,13.4,z0,2.25)])
    h=Halle(B,x0=-X,y0=-Y,x1=X,y1=Y,he=he,hr=hr,mur='tole',lignes=[-12.5,-6.2,0.,6.2,12.5],tc=CREME,jours=[("s",-9,-5.6,2.6,5.8),("n",-1.7,1.7,2.6,5.8),("s",5.4,8.8,2.6,5.8)],acier=BLEU)
    h.toit(MT,0);h.portiques();r=murs(B,X,Y,z0,he,T,PT['vert'],MT,ep=.16,prof="tole",soc=1.0,g=4,sauf=((2.,6.,1.05,2.3),))
    for s in(1,-1): pignon(B,(s*X,-s*Y),(s*X,s*Y),he,hr-he-.12,.12,PT['creme'],MT)
    B.dalle(-X+.02,-Y+.02,X-.02,Y-.02,z0,MS,1.3);[B.boite(r[c],a,b_,-.35,z0,-.2,.5,MB,"xXYZ") for c,a,b_ in(("s",3,7.4),("n",5.6,10),("e",5.6,10.4),("s",21.4,22.4),("n",23.4,24.4),("w",12.4,13.4))]
    for c,a,b_ in(("s",3,7.4),("n",5.6,10),("e",5.6,10.4)): B.boite(r[c],a-.2,b_+.2,4.02,4.6,.02,.5,PE,"xXyYZ",ORANGE);B.pres and[B.boite(r[c],a,b_,3.5+k*.1,3.58+k*.1,-.08,-.03,PE,"yYZ",ORANGE) for k in range(5)]
    sg(B,r["n"],'brumal',19.6,3.4,5.,1.2,.05);sg(B,r["s"],'n12',11.4,3.2,2.6,dz=.05);sg(B,r["e"],'n12',2.6,3.4,2.4,dz=.05)
    # a gangway round two sides, reached by stairs and from the roof of the container
    m=2.76;B.tablier(-12.8,5.6,6.,7.8,m,LM);B.tablier(-12.8,-2.,-10.6,5.6,m,LM);[B.poteau(x,5.7,z0,m-.14,"x",.14,.12,BLEU) for x in(-10.5,-5.,.5,5.8)];B.poteau(-10.7,-1.9,z0,m-.14,"x",.14,.12,BLEU);B.garde([(-10.6,-2.,m),(-10.6,5.6,m),(-3.4,5.6,m)],1.05,JAUNE);B.garde([(-.6,5.6,m),(6.,5.6,m)],1.05,JAUNE);B.garde([(-12.8,-2.,m),(-10.6,-2.,m)],1.05,JAUNE);B.escalier((9.8,6.7,z0),(-1,0),3.8,m-z0,1.2,JAUNE,SOMBRE)
    kt(B,'tf_conteneur_bleu',-2.,4.2,z0,0);kt(B,'tf_conteneur_creme_ouvert',-6.4,-1.4,z0,90);rack(B,5.6,-1.,z0,0,5.4,1.05,haut=3.4,niv=(.12,1.75),tl=ORANGE);rack(B,5.6,.1,z0,180,5.4,1.05,haut=3.4,niv=(.12,1.75),tl=ORANGE);kt(B,'tf_planches',10.9,-6.6,z0,0);kt(B,'tf_planches',-1.4,-4.6,z0,92);kt(B,'tf_caisse_g',1.4,-6.8,z0,4);kt(B,'tf_caisse_g',2.9,-6.9,z0,-6);kt(B,'tf_caisse_p',2.1,-6.8,z0+1.1,22);kt(B,'tf_caisse_g',-11.6,-4.4,z0,90);kt(B,'tf_bidons_bleus',11.6,4.6,z0,0);kt(B,'tf_bidons_uses',-3.6,-7.,z0,60);kt(B,'tf_bloc',9.6,2.8,z0,30);kt(B,'tf_benne',-10.6,2.2,z0,90)
    [B.lampe(x,-1.,6.4,5.,BLEU,3.,port=14.) for x in(-8.,0.,8.)];z=z0+.006;B.au_sol("pneus",-7.6,-5.,5.,.9,90,z);B.au_sol("huile2",8.6,-3.6,2.,1.6,30,z);B.au_sol("huile1",0.,1.8,1.8,1.5,30,z);[B.ligne(*q,z,.1,"jaune") for q in((-3.8,-7.6,-3.8,1.8),(-3.8,1.8,12.6,1.8))]
BATT['entrepot_tf_b']=[battant(8.4,-8.,.1,0),battant(-10.4,8.,.1,180),battant(-13.,-4.4,.1,-90)]
def atelier(B):
    X,Y,z0,z1,z2=8.,5.5,.1,3.5,6.9
    T0=dict(s=[(1.,2.8,1.,2.4),(4.,5.,z0,2.25),(6.4,8.6,1.,2.4),(10.,13.4,z0,2.9)],e=[(1.2,3.,1.,2.4),(8.,9.,z0,2.25)],n=[(1.4,3.4,1.,2.4),(5.2,6.4,z0,2.3),(9.,11.,1.,2.4),(12.6,14.6,1.,2.4)],w=[(1.4,3.4,1.,2.4),(7.,9.2,1.,2.4)])
    T1=dict(s=[(x,x+1.7,z1+.95,z1+2.45) for x in(1.,3.9,6.9,10.,12.9)],e=[(1.2,2.9,z1+.95,z1+2.45),(5.,6.,z1,z1+2.2),(7.8,9.6,z1+.95,z1+2.45)],n=[(x,x+1.7,z1+.95,z1+2.45) for x in(1.4,5.6,9.2,12.8)],w=[(1.4,3.1,z1+.95,z1+2.45),(7.4,9.1,z1+.95,z1+2.45)])
    ouvertes=(T0['s'][2],T0['n'][2],T0['w'][0],T1['s'][1],T1['s'][3],T1['n'][1],T1['w'][1],T1['e'][0])
    r=murs(B,X,Y,z0,z1-.02,T0,MC,MC,g=2,sauf=ouvertes,tj=ORANGE);B.dedans.append((-X,-Y,X,Y,-.2,z2-.1))
    for i,(c,p,q) in enumerate((("s",(-X,-Y),(X,-Y)),("e",(X,-Y),(X,Y)),("n",(X,Y),(-X,Y)),("w",(-X,Y),(-X,-Y)))):
        lg=16. if c in"sn" else 11.;f=mur6(B,p,q,z1-.02,z2+.95,.3,MQ,MQ,trous=T1[c]);vitres(B,f,[w for w in T1[c] if w[2]>z1+.3],SOMBRE,.3,ouvertes);B.boite(f,-.06,lg+.06,z1-.2,z1+.12,0,.12,MB,"xXyYZ",ch=.02);B.boite(f,-.05,lg+.05,z2+.93,z2+1.06,-.36,.07,MB,"xXyYzZ",ch=.015);[B.boite(f,w[0]-.12,w[1]+.12,w[2]-.12,w[2],-.02,.12,MB,"xXyYZ") for w in T1[c] if w[2]>z1+.3];[B.boite(f,w[0]-.15,w[1]+.15,w[3],w[3]+.2,-.02,.05,MB,"xXyYZ") for w in T1[c]];habille(B,R(f.p(0,z1),f.x,f.y,f.z),lg,[(w[0],w[1],w[2]-z1,w[3]-z1) for w in T1[c]],5+i,3.6,False)
    B.dalle(-X+.02,-Y+.02,X-.02,Y-.02,z0,MS,1.3);tr=(-3.8,.3,3.9,5.2);t2=(-6.2,-2.1,-5.2,-3.9);plancher(B,-X+.28,X-.28,-Y+.28,Y-.28,z1,.22,MS,0,MB,0,trous=[tr],bords="");plancher(B,-X+.28,X-.28,-Y+.28,Y-.28,z2,.24,MB,0,MB,0,trous=[t2],bords="")
    B.escalier((.4,4.55,z0),(-1,0),4.15,z1-z0,1.15,JAUNE,SOMBRE,gardes=(1,0));B.garde([(.3,5.2,z1),(.3,3.9,z1),(-3.8,3.9,z1)],1.05,JAUNE);B.escalier((-2.,-4.55,z1),(-1,0),4.15,z2-z1,1.15,JAUNE,SOMBRE,gardes=(0,1));B.garde([(-2.1,-5.2,z2),(-2.1,-3.9,z2),(-6.2,-3.9,z2)],1.05,JAUNE)
    # outside stairs to the first floor, on the east side
    e=r["e"];B.tablier(X+.02,-1.1,X+1.6,1.4,z1,LM);[B.poteau(X+1.45,y,-.1,z1-.14,"x",.12,.1,SOMBRE) for y in(-1.,1.3)];B.escalier((X+.85,6.1,0.),(0,-1),4.7,z1,1.2,JAUNE,SOMBRE);B.garde([(X+1.56,1.4,z1),(X+1.56,-1.06,z1),(X+.1,-1.06,z1)],1.05,JAUNE)
    # an awning over the great door, the name, the roof things
    s=r["s"];a=R(s.p(11.7,3.15,.02),(1,0,0),N3(V3(0,-1,-.28)));B.nappe(a,-2.1,2.1,0,1.7,PT['orange'],0,"onde",rangs=(0,));B.nappe(a,-2.1,2.1,0,1.7,MT,0,"plat",rangs=(0,),dz=-.02,envers=True);B.loin or[B.corn(s.p(11.7+u,3.05,.05),s.p(11.7+u,2.72,1.55),(1,0,0),.05,PE,SOMBRE) for u in(-1.9,0,1.9)];sg(B,R(s.p(0,0,0),s.x,s.y,s.z),'marnac',8.2,6.55,5.2,.9,.02);sg(B,r["e"],'atelier',5.5,6.4,3.6,.9,.02)
    B.boite(SOL,3.4,5.,.4,1.8,z2,z2+1.2,PE,"xXyYZ",CREME,ch=.02);B.bloc(SOL,3.4,5.,.4,1.8,z2,z2+1.2);grille_aer(B,R((3.4,.4,z2),(1,0,0),(0,0,1)),.8,.6,1.3,.8);B.tuyau([(5.,1.1,z2+.8),(6.4,1.1,z2+.8),(6.4,1.1,z2+2.2)],.16,PE,GRIS);kt(B,'tf_caisse_g',-4.6,2.6,z2,10);kt(B,'tf_caisse_p',-3.4,2.9,z2,35);kt(B,'tf_bloc',.4,-3.,z2,0);kt(B,'tf_palette',-5.6,.8,z2,12)
    if not B.loin: B.tube([(-6.6,-4.2,z2),(-6.6,-4.2,z2+4.6)],.03,PE,6,GRIS);[B.tube([(-7.2,-4.2,z2+z),(-6.,-4.2,z2+z)],.012,PE,4,GRIS) for z in(3.2,3.7,4.2)]
    etabli(B,-4.6,-4.5,z0,180,2.4);etabli(B,3.,1.6,z0,0,2.4);etagere(B,-7.3,0.,z0,90,2.);casiers(B,6.6,4.8,z0,0,4,BLEU);kt(B,'tf_caisse_g',-.4,.2,z0,14);kt(B,'tf_caisse_p',.9,-.3,z0,-12);kt(B,'tf_bidons_bleus',6.8,-3.9,z0,30);kt(B,'tf_bobine',-4.4,.6,z0,40);table(B,-4.,-2.6,z1,90,1.7,.8);chaise(B,-3.1,-2.6,z1,-80);casiers(B,-7.2,3.4,z1,90,4,GRIS);etagere(B,4.4,-4.7,z1,180,2.);etagere(B,1.4,-4.7,z1,180,2.);kt(B,'tf_caisse_g',5.4,2.8,z1,8);kt(B,'tf_caisse_p',4.2,3.2,z1,-9);kt(B,'tf_caisse_g',0.,.4,z1,84);kt(B,'tf_palette',-5.6,1.2,z1,0)
    [B.lampe(x,-.6,z1-.2,2.7,ORANGE,2.2,.24,9.) for x in(-4.,3.)];[B.lampe(x,-.6,z2-.2,z1+2.7,ORANGE,2.2,.24,9.) for x in(-4.,3.)]
BATT['entrepot_tf_atelier']=[battant(-4.,-5.5,.1,0),battant(8.,2.5,.1,90)]
def cheminee_(B):
    H=36.;ra=lambda z:1.95-.85*z/H;n=30;B.boite(SOL,-2.7,2.7,-2.7,2.7,-1.,1.1,MQ,"xXyYZ");B.boite(SOL,-2.85,2.85,-2.85,2.85,1.1,1.35,MB,"xXyYzZ",ch=.03);[habille(B,R((q.p(-2.7,0,0)),q.x,q.y,q.z),5.4,(),3+i,1.2) for i,q in enumerate(fr4(5.4,5.4))]
    Z=[1.35,5,9,13,17.,20.2,23.4,26.6,29.8,33.,H]
    for i,(a,b_) in enumerate(zip(Z,Z[1:])): B.tube([(0,0,a),(0,0,(a+b_)/2),(0,0,b_)],[ra(a),ra((a+b_)/2),ra(b_)],MQ if i<4 else PE,n,0 if i<4 else (ROUGE if i%2==0 else BLANC_));B.loin or B.tube([(0,0,b_-.12),(0,0,b_+.12)],ra(b_)+.06,PE if i>=4 else MB,n if B.pres else 14,SOMBRE)
    B.tube([(0,0,H-.5),(0,0,H+.25)],ra(H)+.16,MB,n);B.tri("ind_noir",[(ra(H)*math.cos(a),ra(H)*math.sin(a),H+.2) for a in np.linspace(0,6.283,13)[:-1]],(0,0,1),np.zeros((12,2)));[B.tube([(2.2*math.cos(a),2.2*math.sin(a),17.+z) for a in np.linspace(0,6.284,25)],.03,PE,5,JAUNE) for z in(0,.55,1.05)] if not B.loin else None
    if not B.loin:
        B.tri(LM,[(q*math.cos(a),q*math.sin(a),17.-.02) for a in np.linspace(0,6.284,25) for q in(ra(17.),2.25)],(0,0,1),[(math.cos(a)*q,math.sin(a)*q) for a in np.linspace(0,6.284,25) for q in(ra(17.),2.25)],0,[f for i in range(24) for f in((i*2,i*2+1,i*2+3),(i*2,i*2+3,i*2+2))]);[B.tube([(x,-ra(1.4)-.16,1.4),(x,-ra(35)-.16,35.)],.025,PE,5,SOMBRE) for x in(-.22,.22)];B.pres and[B.tube([(-.22,-ra(z)-.16,z),(.22,-ra(z)-.16,z)],.012,PE,4,SOMBRE) for z in np.arange(1.7,34.8,.33)]
    [sg(B,R((0,-ra(z)-.02,z),(1,0,0),(0,0,1)),'coule',0,0,1.4,2.6) for z in(8.,15.)];B.bloc(SOL,-2.75,2.75,-2.75,2.75,-1.,1.35);[B.bute([(1.9*math.cos(a),1.9*math.sin(a),1.3),(1.9*math.cos(b_),1.9*math.sin(b_),1.3),(1.1*math.cos(b_),1.1*math.sin(b_),H),(1.1*math.cos(a),1.1*math.sin(a),H)]) for a,b_ in [(i*math.pi/4,(i+1)*math.pi/4) for i in range(8)]]
BLANC_=20
def dalle_(B):
    x0,x1,y0,y1,t,e=-5.,5.,-12.4,12.,4.1,.42;plancher(B,x0,x1,y0,y1,t,e,MS,0,MB,0,bords="xXyY",pas=1.2)
    for y in(-11.6,-4.2,6.3,11.2):
        B.boite(SOL,x0-.1,x1+.1,y-.35,y+.35,t-e-.42,t-e+.02,MB,"xXyYz");B.bloc(SOL,x0-.1,x1+.1,y-.35,y+.35,t-e-.42,t-e,"xXyYz")
        for x in(-4.2,4.2):
            B.boite(R((x,y,0),(1,0,0),(0,1,0)),-.36,.36,-.36,.36,-1.3,t-e-.4,MB,"xXyY");B.bloc(SOL,x-.36,x+.36,y-.36,y+.36,-1.3,t-e-.4,"xXyY")
            for i,q in enumerate(fr4(.72,.72)): f=R(q.o+V3(x,y,0),q.x,q.y,q.z);sg(B,f,'raies',0,1.35,.72,.34,.006,coupe=.4);sg(B,f,'bas',0,.35,.72,.7,.005);sg(B,f,'coule',0,2.6,.7,1.2,.005)
    for s,x in((-1,x0),(1,x1)):
        r=R((x,0,0),(0,s,0),(0,0,1));B.boite(r,y0 if s>0 else -y1,y1 if s>0 else -y0,t-.62,t+.02,0,.10,MB,"xXyYZ");[sg(B,r,'coule',v,t-.36,1.6,.56,.105) for v in np.arange(-11,11.5,2.3)];sg(B,r,'raies',s*.6,t-.32,8.,.36,.108);sg(B,r,'tare',s*-5.4,t-.3,1.1,dz=.108)
        G=[(y0+.1,-1.2),(1.2,y1-.2)] if s<0 else [(-9.8,-3.),(-1.,y1-.2)]
        for a,b_ in G: B.boite(SOL,min(x,x-s*.16),max(x,x-s*.16),a,b_,t,t+.52,MB,"xXyYZ",ch=0);B.bloc(SOL,min(x,x-s*.16),max(x,x-s*.16),a,b_,t,t+.52);B.garde([(x-s*.08,a+.05,t+.5),(x-s*.08,b_-.05,t+.5)],.6,ROUGE,plinthe=False)
    B.garde([(x0+.1,y0+.08,t),(x1-.1,y0+.08,t)],1.08,ROUGE);B.escalier((x1+5.2,-11.1,-.08),(-1,0),5.2,t+.08,1.25,JAUNE,SOMBRE);z=t+.006;B.au_sol("fissure",1.,-4.,3.,2.4,20,z);B.au_sol("huile1",-2.,3.,2.,1.6,50,z);B.au_sol("pneus",.6,2.,8.,.9,88,z);sg(B,R((0,0,z),(1,0,0),(0,1,0)),'tache',-1.6,-7.6,3.6,3.);sg(B,R((0,0,z),(1,0,0),(0,1,0)),'tache',2.2,7.6,3.2,2.6)
    c=R((0,0,t-e-.004),(1,0,0),(0,-1,0));[sg(B,c,'tache',x,y,3.2,2.8,.0) for x,y in((-2.,1.),(2.4,-3.),(1.,8.5))];[(B.boite(SOL,x-.5,x+.5,y-.09,y+.09,t-e-.1,t-e,PE,"xXyYz",GRIS),B.boite(SOL,x-.46,x+.46,y-.06,y+.06,t-e-.115,t-e-.1,LA_,"xXyYz"),B.lampes.append((x,y,t-e-.2,(1.6,1.35,1.),9.,True))) for x,y in((0,-8.),(-2.4,1.),(2.4,1.),(0,8.8))]
    if not B.loin: B.tuyau([(-4.7,y0+.4,t-e-.2),(-4.7,y1-.4,t-e-.2)],.09,PE,VERT);B.tuyau([(-4.4,y0+.4,t-e-.16),(-4.4,y1-.4,t-e-.16)],.05,PE,ROUGE)
def portique(B):
    """the yellow gantry over the containers"""
    X,H=10.6,9.4;t=JAUNE
    for x in(-X,X):
        for y in(-1.5,1.5): B.boite(R((x,y,0),(1,0,0),(0,1,0)),-.45,.45,-.4,.4,-.3,.5,MB,"xXyYZ",ch=.03);B.ipe((x,y,.5),(x,y*.55,H),(1,0,0),.36,.24,PE,t);B.bloc(SOL,x-.45,x+.45,y-.4,y+.4,-.3,.5);B.bute_barre((x,y,.5),(x,y*.55,H),.17);sg(B,R((x-.45 if x<0 else x+.45,y,0),(0,-1 if x<0 else 1,0),(0,0,1)),'raies',0,.3,.78,.26,.005)
        for a,b_ in((.12,.38),(.38,.62),(.62,.86)): B.loin or(B.corn((x,-1.5*(1-.45*a),H*a),(x,1.5*(1-.45*b_),H*b_),(1,0,0),.09,PE,t),B.corn((x,1.5*(1-.45*b_),H*b_),(x,-1.5*(1-.45*b_),H*b_),(1,0,0),.09,PE,t))
    for y in(-.8,.8):
        for z in(H,H+1.3): B.barre((-X-1.6,y,z),(X+1.6,y,z),(0,0,1),.16,.18,PE,t)
        n=12
        for i in range(n): a,b_=-X-1.6+(2*X+3.2)*i/n,-X-1.6+(2*X+3.2)*(i+1)/n;B.loin or B.corn((a,y,H if i%2 else H+1.3),(b_,y,H+1.3 if i%2 else H),(0,1,0),.10,PE,t)
    for x in np.linspace(-X-1.6,X+1.6,7): [B.barre((x,-.8,z),(x,.8,z),(1,0,0),.1,.1,PE,t) for z in(H,H+1.3)]
    B.boite(SOL,-4.2,-2.4,-1.,1.,H+1.4,H+2.1,PE,"xXyYzZ",ORANGE);B.loin or([B.tube([(-3.3+u,v,H+1.4),(-3.3+u*.4,v*.4,5.9)],.014,PE,4,NOIR) for u in(-.4,.4) for v in(-.3,.3)],B.boite(SOL,-3.7,-2.9,-.25,.25,5.3,5.9,PE,"xXyYzZ",ORANGE),B.tube([(-3.3,0,5.3),(-3.3,0,5.),(-3.15,0,4.85),(-3.3,0,4.7),(-3.45,0,4.85)],.05,PE,8,SOMBRE));[sg(B,R((0,s*.9,H+.65),(-s,0,0),(0,0,1)),'nom',0,0,8.,1.,.02) for s in(-1,1)];[B.boite(R((0,s*.9,H+.65),(-s,0,0),(0,0,1)),-4.1,4.1,-.55,.55,-.02,.012,PE,"xXyYzZ",CREME) for s in(-1,1)]
def loins(B,u0,v0,z0,test):
    """far away the things are drawn with the ground"""
    if not B.loin: return
    for n,u,v,z,a in PL.INST:
        if test(u,v) and n.startswith(('tf_conteneur','tf_planches','tf_benne','tf_citerne','tf_remorque','tf_mur_','tf_palissade')): pose(B,KIT[n],u-u0,v-v0,z-z0,a,False)
def marques(B,L_,z=.036):
    for k,x,y,w,l,a in L_: sg(B,R((x,y,z),(math.cos(math.radians(a)),math.sin(math.radians(a)),0),(-math.sin(math.radians(a)),math.cos(math.radians(a)),0)),'tache',0,0,w,l,.004) if k=='tache' else B.au_sol(k,x,y,w,l,a,z)
def rive(B,x0,y0,x1,y1,b,sauf=(),haut=.13):
    """the edge of a slab, walked with the slab on the LEFT hand: a kerb that goes down into the ground outside, whatever its height; earth and moss at its foot and on the slab. b: (u0, v0, z0) of the model"""
    r,lg=repere((x0,y0),(x1,y1));n=max(1,round(lg/2.));w=lg/n;f=[]
    for i in range(n+1): q=r.p(min(lg-.05,max(.05,i*w)),0,.45);f.append(sol_h(q[0]+b[0],q[1]+b[1])-b[2])
    for i in range(n):
        a,c=i*w,(i+1)*w
        if any(q0<(a+c)/2<q1 for q0,q1 in sauf): continue
        lo=min(f[i],f[i+1],0.)-.55;hi=max(haut,round((max(f[i],f[i+1])+.12)/.14)*.14);B.boite(r,a,c,lo,hi,-.24,.05,MB,"xXyYzZ" if i in(0,n-1) or B.pres else "yYzZ",ch=.018 if B.pres else 0);B.bloc(r,a,c,lo,hi,-.24,.05)
        g=int(x0*3+y0*7+i*11)%97;q=np.random.default_rng(g);ex=min(f[i],f[i+1])
        if hi-ex>.5: rouille(B,r,a+.1,c-.1,ex,hi,g+50,1,0,0,.055);sg(B,r,'bas',(a+c)/2,ex+.3,w,.6,.056)
        sr(B,r,'terre',(a+c)/2,max(ex,f[i])+.13,w*1.1,.36,.058,q.random()<.5,force=not B.loin)
        s=R(r.p(0,.034,-.26),-r.x,(0,0,1)).o;fl=R(s,r.x,r.z)            # flat on the slab, y towards the edge
        if not B.loin: sr(B,fl,'terre',(a+c)/2+q.uniform(-.3,.3),-q.uniform(.3,.55),w*q.uniform(1.,1.3),q.uniform(.7,1.3),.004+i%2*.0008,q.random()<.5,force=True);q.random()<.45 and sr(B,fl,'mousse',(a+c)/2+q.uniform(-.5,.5),-q.uniform(.3,1.2),q.uniform(.7,1.3),q.uniform(.6,1.),.006,q.random()<.5,force=True)
def soutenement(B,p0,p1,zh,g=0,garde=True,couvre=.5,bas=0.,dos=False):
    """a retaining wall: walk it with the LOW side on the right hand; the ground behind (left hand) is zh(a) high"""
    r,lg=repere(p0,p1);n=max(1,round(lg/4.));w=lg/n
    for i in range(n):
        h=max(zh((i+.2)*w),zh((i+.8)*w))-.05;a,b_=i*w,(i+1)*w
        if h<bas+.35: continue
        B.nappe(r,a,b_,bas-.6,h,MB,0,"plat",rangs=(bas-.6,bas+.3,bas+1.4,bas+3.),pas=1.,dec=(i*1.37,0));B.boite(r,a,b_,h-.02,h+.16,-couvre,.10,MB,"xXyYZz",ch=.02);B.bloc(r,a,b_,bas-.6,h+.16,-couvre,0)
        if dos: B.nappe(R(r.p(0,0,-couvre+.06),-r.x,r.y),-b_,-a,bas-.6,h,MB,0,"plat",rangs=(bas-.6,bas+1.4),pas=1.,dec=(i*.7,.4))
        B.loin or B.boite(r,a-.2,a+.2,bas-.4,h,0,.16,MB,"xXyYZ",ch=.03);rouille(B,r,a+.3,b_-.2,bas+.2,h,g*37+i*3+500,3,0,0,.006);sg(B,r,'bas',a+w*.5,bas+.45,w-.5,.9,.009);sr(B,r,'mousse',a+w*.3,bas+.5,1.3,.9,.0095)
        if B.pres: k=(i+g)%4;(B.boite(r,a+w*.5-.09,a+w*.5+.09,bas+.7,bas+.88,-.02,.004,"ind_noir","Z"),sr(B,r,'run2',a+w*.5,bas+.3,.5,.8,.0098)) if k==0 else grille_aer(B,r,a+w*.5,bas+.8,1.,.7) if k==1 and h-bas>1.6 else sg(B,r,('q3','q4','n12','danger')[(i+g)%3],a+w*.5,min(h-.5,bas+1.7),1.3 if h-bas>2 else .8,dz=.0105) if k==2 else (coffret(B,r,a+w*.5,1.4+bas) if h-bas>2.2 else None)
        if garde: B.garde([r.p(a+.05,h+.16,-.12),r.p(b_-.05,h+.16,-.12)],1.0,ROUGE,plinthe=False,bute=h-bas>1.5)
        if h-bas>3: B.loin or[B.tuyau([r.p(a,z,.28),r.p(b_,z,.28)],q,PE,c,9,bute=False) for z,q,c in((bas+2.75,.11,VERT),(bas+3.05,.07,GRIS))]
def sol_a(B):
    u0,v0=17.,26.;B.dalle(-30.,-17.,30.,17.9,.03,MS,1.05 if B.pres else 3.,trous=[(-17.05,11.05,-11.05,7.05)]);b0=(u0,v0,PL.ZA);rive(B,-30.,-17.,30.,-17.,b0);rive(B,30.,-17.,30.,17.9,b0);rive(B,30.,17.9,-30.,17.9,b0);rive(B,-30.,17.9,-30.,-9.4,b0);f=lambda a:1.72
    soutenement(B,(-32.5,-9.6),(-32.5,18.),f,2,couvre=2.1,dos=True);soutenement(B,(-32.5,-17.6),(-32.5,-15.4),f,0,couvre=2.1,dos=True)
    B.boite(SOL,-34.6,-32.5,-9.6,-15.4,-.4,1.7,MB,"");n=9
    for i in range(n): z=1.73*(n-i)/n;xx=-32.5+i*.32;B.boite(SOL,-34.6 if i==0 else xx-.32,xx,-13.1,-9.6,-.3,z,MB,"xXyYZ")
    B.bute([(-32.5,-13.1,1.76),(-32.5+n*.32,-13.1,-.02),(-32.5+n*.32,-9.6,-.02),(-32.5,-9.6,1.76)]);B.bloc(SOL,-34.6,-32.5,-13.1,-9.6,-.3,1.73)
    P=[(-34.6,1.73),(-32.5,1.73),(-26.6,.04)];[quad(B,[(P[i][0],-15.4,P[i][1]),(P[i+1][0],-15.4,P[i+1][1]),(P[i+1][0],-13.1,P[i+1][1]),(P[i][0],-13.1,P[i][1])],(0,0,1),MS,bute=True) for i in(0,1)];[quad(B,[(-32.5,y,-.3),(-26.6,y,-.3),(-26.6,y,.04),(-32.5,y,1.73)],(0,s,0),MB,bute=True) for y,s in((-15.4,-1),(-13.1,1))];B.garde([(-32.5,-13.1,1.73),(-26.6,-13.1,.04)],1.0,ROUGE,plinthe=False)
    marques(B,[("pneus",14.,-14.,9.,1.,8),("pneus",18.,-2.,10.,1.,84),("huile1",22.,2.,3.,2.4,20),("huile2",-22.,-6.,3.,2.2,60),("fissure",16.,8.,4.,3.,10),("fissure",-24.,6.,4.,3.,120),("tache",20.,-10.,5.,4.,0),("tache",-24.,-2.,5.,4.,40),("tache",14.,13.,6.,4.,10),("tache",-6.,-14.4,6.,3.,0),("huile2",-4.,12.,3.,2.,0),("tache",-24.,14.,5.,4.,80),("fleche",-9.8,-13.8,1.2,1.6,0)]);[B.ligne(*q,.036,.12,"jaune") for q in((-12.2,-16.6,-12.2,-11.3),(-7.4,-16.6,-7.4,-11.3),(13.5,-12.,13.5,8.),(13.5,8.,29.,8.))];loins(B,u0,v0,PL.ZA,lambda u,v:v>6 and u>-15)
def sol_b(B):
    u0,v0=-34.,21.;B.dalle(-18.,-15.,17.,16.,.03,MS,1.05 if B.pres else 3.,trous=[(-12.05,4.05,-9.55,1.55)]);b0=(u0,v0,PL.ZB);rive(B,-18.,-15.,17.,-15.,b0);rive(B,-18.,16.,-18.,-15.,b0);rive(B,17.,16.,-18.,16.,b0)
    marques(B,[("pneus",8.,-12.,8.,1.,10),("tache",-6.,-12.,6.,4.,0),("tache",8.,-4.,5.,4.,30),("huile1",6.,4.,3.,2.4,0),("fissure",-6.,8.,4.,3.,0),("tache",-2.,10.,6.,4.,0),("huile2",-15.,-4.,2.6,2.,0)]);B.ligne(4.,-10.,4.,-14.6,.036,.12,"jaune");B.ligne(8.,-10.,8.,-14.6,.036,.12,"jaune");loins(B,u0,v0,PL.ZB,lambda u,v:v>4 and u<-16)
def sol_c(B):
    u0,v0=15.,-29.;q=PL.ZQ-PL.ZC+.03;B.dalle(-30.,-16.,28.4,15.6,.03,MS,1.05 if B.pres else 3.);b0=(u0,v0,PL.ZC);b1=(u0,v0,PL.ZQ);rive(B,-30.,-16.,28.4,-16.,b0);rive(B,28.4,-16.,28.4,15.6,b0)
    qz=R((0,0,q-.03),(1,0,0),(0,1,0));sv=B.dep;cl=B.col;B.col=[];B.dep=lambda P:np.asarray(P,float)+V3(0,0,q-.03);rive(B,29.,15.6,29.,24.4,b1);rive(B,29.,24.4,-30.,24.4,b1);rive(B,-30.,24.4,-30.,22.1,b1);B.dep=sv;cl.extend([[p_+V3(0,0,q-.03) for p_ in t_] for t_ in B.col]);B.col=cl;B.boite(R((-30.,15.6,0),(0,1,0),(0,0,1)),0,6.4,q-.2,PL.ZD-PL.ZC+.04,-.3,.02,MB,"xXyYzZ")
    # the quay: its slab, its face with rubber, its stairs
    B.dalle(-30.,15.6,29.,24.4,q,MS,1.2 if B.pres else 3.);r=R((-30.,15.6,0),(1,0,0),(0,0,1));B.nappe(r,0,59.,-.5,q,MB,0,"plat",rangs=(-.5,.4,1.4),pas=1.1);B.boite(r,0,59.,q-.30,q+.02,0,.10,MB,"xXyYZ");B.bloc(r,0,59.,-.5,q,-1.6,.02,"xXZY")
    for i,x in enumerate(np.arange(1.6,58.,3.3)): sg(B,r,'raies',x+.8,q-.14,3.3,.22,.104);sg(B,r,'coule',x,q-1.15,1.8,1.6,.006);sg(B,r,'bas',x+.4,.45,3.,.9,.007);B.loin or[B.boite(r,x+u,x+u+.22,q-1.15,q-.4,0,.16,PE,"xXyYZ",NOIR) for u in(0,)];(i%3==1 and grille_aer(B,r,x+1.6,.8,1.1,.7),i%4==2 and sg(B,r,'q3' if i%8==2 else 'q4',x+1.6,1.35,1.5,dz=.009))
    def marches_(x0,x1,ya,yb,ax,n=13):
        for i in range(n):
            z=q*(n-i)/n
            if ax=='x': d=(x1-x0)/n;a=x0+i*d;B.boite(SOL,min(a,a+d),max(a,a+d),ya,yb,-.3,z,MB,"xXyYZ")
            else: d=(yb-ya)/n;a=yb-i*d;B.boite(SOL,x0,x1,a-d,a,-.3,z,MB,"xXyYZ")
        P=[(x0,ya,q),(x1,ya,0),(x1,yb,0),(x0,yb,q)] if ax=='x' else [(x0,ya,0),(x1,ya,0),(x1,yb,q),(x0,yb,q)];B.bute(P if np.cross(V3(*P[1])-V3(*P[0]),V3(*P[2])-V3(*P[0]))[2]>0 else P[::-1])
    B.boite(SOL,4.4,6.2,14.,15.6,-.3,q,MB,"xXyYZ");B.bloc(SOL,4.4,6.2,14.,15.6,-.3,q);marches_(6.2,11.2,14.,15.6,'x');B.bloc(SOL,6.2,8.6,14.02,15.6,-.3,1.2,"yx");B.garde([(4.5,14.08,q),(6.2,14.08,q),(11.2,14.08,.05)],1.,ROUGE,plinthe=False);marches_(25.,27.6,10.8,15.6,'y')
    # the ramp from the quay down to the yard, along the western wall
    a,b_=15.6,2.;k=6 if B.pres else 1
    for i in range(k): f,g=i/k,(i+1)/k;quad(B,[(-29.9,a+(b_-a)*f,q*(1-f)),(-26.2,a+(b_-a)*f,q*(1-f)),(-26.2,a+(b_-a)*g,q*(1-g)+.03*g),(-29.9,a+(b_-a)*g,q*(1-g)+.03*g)],(0,0,1),MS)
    B.bute([(-29.9,b_,0),(-26.2,b_,0),(-26.2,a,q),(-29.9,a,q)]);quad(B,[(-26.2,a,-.3),(-26.2,b_,-.3),(-26.2,b_,.03),(-26.2,a,q)],(1,0,0),MB,bute=True);w=[(-26.2,a,q),(-26.2,b_+1.,q*(1-(a-b_-1.)/(a-b_)))];quad(B,[w[0],w[1],(w[1][0],w[1][1],w[1][2]+.6),(w[0][0],w[0][1],w[0][2]+.6)],(-1,0,0),MB,bute=True);quad(B,[(p_[0]+.18,*p_[1:]) for p_ in(w[0],w[1],(w[1][0],w[1][1],w[1][2]+.6),(w[0][0],w[0][1],w[0][2]+.6))],(1,0,0),MB,bute=True);quad(B,[(w[0][0],w[0][1],w[0][2]+.6),(w[1][0],w[1][1],w[1][2]+.6),(w[1][0]+.18,w[1][1],w[1][2]+.6),(w[0][0]+.18,w[0][1],w[0][2]+.6)],(0,0,1),MB)
    soutenement(B,(-30.,-16.),(-30.,15.6),lambda a:PL.ZD-PL.ZC-.02,1,couvre=.5,dos=True)
    # the awning of the quay
    X0,X1,Y0,Y1=7.,23.,16.6,22.8;rt=R((X0,Y0-.6,q+3.5),(1,0,0),N3(V3(0,1,.13)));B.nappe(rt,-.3,X1-X0+.3,0,Y1-Y0+1.2,PT['orange'],0,"onde",rangs=(0,3.));B.nappe(rt,-.3,X1-X0+.3,0,Y1-Y0+1.2,MT,0,"plat",rangs=(0,3.),dz=-.02,envers=True);B.bute([rt.p(-.3,0),rt.p(X1-X0+.3,0),rt.p(X1-X0+.3,Y1-Y0+1.2),rt.p(-.3,Y1-Y0+1.2)]);B.bute([rt.p(-.3,0,-.1),rt.p(-.3,Y1-Y0+1.2,-.1),rt.p(X1-X0+.3,Y1-Y0+1.2,-.1),rt.p(X1-X0+.3,0,-.1)])
    for x in np.linspace(X0+.3,X1-.3,4): [B.poteau(x,y,q,q+3.4+(y-Y0+.6)*.13-.1,"y",.18,.16,VERT) for y in(Y0,Y1)];B.loin or(B.ipe((x,Y0-.5,q+3.4),(x,Y1+.5,q+3.4+(Y1-Y0+1.)*.13),(0,0,1),.2,.12,PE,VERT),B.corn((x,Y0,q+2.4),(x,Y0+1.1,q+3.4),(1,0,0),.06,PE,VERT),B.corn((x,Y1,q+3.1),(x,Y1-1.1,q+4.),(1,0,0),.06,PE,VERT))
    B.boite(R((X0,Y1+.12,q),(1,0,0),(0,0,1),(0,1,0)),0,X1-X0,0,1.1,-.1,.1,MC,"xXyYzZ");B.bloc(R((X0,Y1+.12,q),(1,0,0),(0,0,1),(0,1,0)),0,X1-X0,0,1.1,-.1,.1);sg(B,R((X0,Y0-.62,q),(1,0,0),(0,0,1)),'nom',8.,3.42,6.4,.62,.02);B.boite(R((X0,Y0-.62,q),(1,0,0),(0,0,1)),4.7,11.3,3.08,3.76,-.03,.012,PE,"xXyYzZ",CREME);[(B.boite(SOL,x-.5,x+.5,19.6,19.75,q+3.55,q+3.64,PE,"xXyYz",GRIS),B.boite(SOL,x-.46,x+.46,19.62,19.73,q+3.53,q+3.55,LA_,"xXyYz"),B.lampes.append((x,19.68,q+3.4,(1.5,1.25,.95),9.,True))) for x in(10.,15.,20.)]
    marques(B,[("tache",x,y,5.,4.,a) for x,y,a in((-20.,-8.,0),(-14.,8.,40),(0.,-2.,10),(8.,2.,90),(16.,-12.,0),(22.,8.,30),(-6.,-12.,60),(6.,-14.,0))]+[("pneus",x,y,9.,1.,a) for x,y,a in((-18.,4.,80),(0.,-6.,6),(14.,-8.,86),(20.,0.,88))]+[("huile1",-10.,2.,3.,2.4,0),("huile2",10.,-10.,3.,2.2,30),("fissure",-16.,-13.,5.,3.6,0),("fissure",20.,-14.,5.,3.6,60),("huile2",2.,8.,2.6,2.,0)]);marques(B,[("tache",-14.,20.,6.,4.,0),("tache",12.,19.,5.,4.,0),("pneus",-6.,20.,10.,1.,2),("fissure",24.,20.,4.,3.,0)],q+.006);loins(B,u0,v0,PL.ZC,lambda u,v:v<-3 and u>-15)
def sol_d(B):
    u0,v0=-33.,-21.;B.dalle(-17.5,-15.,18.,14.,.03,MS,1.05 if B.pres else 3.,trous=[(-13.05,13.05,-8.05,8.05)]);b0=(u0,v0,PL.ZD);rive(B,-17.5,-15.,18.,-15.,b0);rive(B,18.,14.,-17.5,14.,b0);rive(B,-17.5,14.,-17.5,-15.,b0)
    marques(B,[("pneus",0.,11.,9.,1.,4),("tache",-6.,11.,6.,4.,0),("tache",15.4,0.,4.,5.,0),("tache",6.,-11.6,6.,4.,0),("huile1",-15.,2.,2.6,2.,90),("fissure",9.,11.4,4.,3.,0),("huile2",-8.,-11.6,3.,2.2,0)]);loins(B,u0,v0,PL.ZD,lambda u,v:v<-3 and u<=-15)
F={'entrepot_tf_a':hangar_a,'entrepot_tf_b':hangar_b,'entrepot_tf_atelier':atelier,'cheminee_tf':cheminee_,'entrepot_tf_dalle':dalle_,'grue_tf_portique':portique,'entrepot_tf_sol_a':sol_a,'entrepot_tf_sol_b':sol_b,'entrepot_tf_sol_c':sol_c,'entrepot_tf_sol_d':sol_d}
def lit_tri(f,n,niv):
    j=json.load(open(PN+f+'.json'));b=open(PN+f+'.bin','rb').read();out=[]
    for p in j['assets'][n]['parts'][niv]:
        if p['m'] in base.SANS: continue
        q=np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);out.append(q[np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int)].reshape(-1,3,3))
    return np.concatenate(out) if out else np.zeros((0,3,3))
def occulteurs(nom):
    """what stands around, brought into the frame of a ground: its shadow is kept there"""
    _,u0,v0,z0,_=next(b for b in PL.BAT if b[0]==nom);O_=[];mem={}
    for n,u,v,z,a in [b for b in PL.BAT if '_sol_' not in b[0]]+PL.INST:
        if abs(u-u0)>48 or abs(v-v0)>36: continue
        k=('tf_kit' if n in KIT else n)
        if n not in mem: mem[n]=lit_tri(k,n,'moyen' if n in KIT else 'far')
        g=math.radians(a);c,s=math.cos(g),math.sin(g);O_.append(mem[n]@np.array([[c,s,0],[-s,c,0],[0,0,1]])+V3(u-u0,v-v0,z-z0))
    return np.concatenate(O_)
if __name__=='__main__':
    vite='vite' in sys.argv;N=[a for a in sys.argv[1:] if a!='vite'] or list(F)
    for n in N:
        try:
            P=Paquet();fab(P,n,F[n],5 if vite else 18,occulteurs(n) if '_sol_' in n else None,plus=dict(battants=BATT[n]) if n in BATT else None);n in BATT and fab(P,'tf_porte',KIT['tf_porte'],8);ecrit(P,n)   # le modele de la porte doit etre dans le meme paquet
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-700:],flush=True)
