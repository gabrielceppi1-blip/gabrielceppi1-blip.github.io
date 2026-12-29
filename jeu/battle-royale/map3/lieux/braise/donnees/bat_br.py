"""Les batiments de BRAISE-NOIRE, d'apres plan_br.py.  py.sh bat_br.py [vite] [noms] -> pret/<nom>.json/.bin"""
from kit_br import *
import plan_br as PB
from base26 import plancher
from objets import rack,etabli,armoire_elec,etagere,pupitre,bureau_vitre,pont_roulant,extincteur
_t=open(D+'../beton/donnees/bat31.py',encoding='utf8').read();MT=NT;exec(_t[_t.index('def vitres'):_t.index('def battant')])
BATT={}
def batt(n,x,y,z,a):
    "a door hung at (x, y), turned by a. d: its middle, where the player is offered to open it; v: the side it faces"
    g=math.radians(a);v={0:'s',90:'e',180:'n',270:'w'}[int(a)%360];BATT.setdefault(n,[]).append(dict(x=round(x,3),y=round(y,3),z=z,a=a,w=1.0,h=2.1,s=1,o=95,m='tf_porte',t='metal',d=[round(x+math.cos(g)*.5,3),round(y+math.sin(g)*.5,3)],v=v))
kt=lambda B,n,x,y,z=0.,a=0:pose(B,(KBR.get(n) or KIT[n]),x,y,z,a)
def env(B,X,Y,bandes,T,z0=.1,sauf=(),g=0,tj=JAUNE,soc=.7,hab=True):
    """four walls in stacked bands (z0,z1,outside,inside,prof,thickness). T[side]: openings (a0,a1,z0,z1), a along the wall, outside on the right hand"""
    o={}
    for i,(c,p,q) in enumerate((("s",(-X,-Y),(X,-Y)),("e",(X,-Y),(X,Y)),("n",(X,Y),(-X,Y)),("w",(-X,Y),(-X,-Y)))):
        t=T.get(c,[]);lg=2*X if c in"sn" else 2*Y;ep0=bandes[0][5]
        for a,b_,me,mi,prof,ep in bandes: r=mur6(B,p,q,a,b_,ep,me,mi,0,0,trous=[(w[0],w[1],max(a,w[2]),min(b_,w[3])) for w in t if w[2]<b_-.01 and w[3]>a+.01],prof=prof);len(bandes)>1 and a>z0+.1 and B.boite(r,-.04,lg+.04,a-.12,a+.08,-.02,.08,MB,"xXyYZ",ch=.015)
        r,_=repere(p,q);o[c]=r;B.bloc(r,0,lg,-1.4,z0,-ep0,.02);soc and socle(B,r,lg,t,soc,-1.4);vitres(B,r,[w for w in t if w[2]>z0+.5],SOMBRE,ep0,sauf);[linteau(B,r,w,tj) for w in t if w[1]-w[0]>2.2 and w[2]<z0+.3];he=bandes[-1][1];hb=bandes[0][1]
        if hab: habille(B,r,lg,t,g+i*2,min(hb,5.)-.3);B.loin or habille(B,R(r.p(lg,0,-ep0-.01),-r.x,r.y,-r.z),lg,[(lg-w[1],lg-w[0],w[2],w[3]) for w in t],g+i*2+1,min(hb-.3,4.),True)
        if B.pres and he>hb+1: [sg(B,r,'coule',x,he-1.1,1.6,2.1,.03) for x in np.arange(1.5+i*.4,lg-1,4.3) if not any(w[0]-.3<x<w[1]+.3 and w[3]>he-1.5 for w in t)]
        B.pres and [B.boite(r,a,b_,z0-.02,z0+.0,-ep0,.1,MB,"xXYZ") for a,b_,c_,d in t if c_<z0+.1]
    return o
def seuil(B,r,a,b_,z,l=1.6,bas=-.25): Q=[r.p(a,z,.02),r.p(b_,z,.02),r.p(b_,bas,l),r.p(a,bas,l)];quad(B,Q,(0,0,1),MB,bute=True)
# ---------- machines ----------
def presse(B):
    B.boite(SOL,-1.9,1.9,-1.4,1.4,-.2,.45,MB,"xXyYZ",ch=.03);[B.boite(SOL,x-.24,x+.24,y-.24,y+.24,.45,3.3,YL,"xXyY") for x in(-1.4,1.4) for y in(-.9,.9)];B.boite(SOL,-1.75,1.75,-1.2,1.2,3.3,4.3,YL,"xXyYzZ",ch=.04);B.boite(SOL,-1.3,1.3,-1.,1.,.45,1.15,CT,"xXyYZ",ch=.03);B.boite(SOL,-1.1,1.1,-.8,.8,1.75,2.15,PE,"xXyYzZ",GRIS);B.bloc(SOL,-1.75,1.75,-1.2,1.2,0,4.3)
    if B.loin: return
    B.tube([(0,0,2.15),(0,0,3.3)],.32,PE,14,GRIS);[B.tube([(x,0,2.15),(x,0,3.3)],.1,PE,8,ROUGE) for x in(-.75,.75)];r=R((0,-1.2,0),(1,0,0),(0,0,1));sg(B,r,'raies',0,3.5,3.4,.3,.045);sg(B,r,'q3',0,3.95,.9,dz=.045);B.tube([(1.82,-.2,3.8),(1.95,-.2,3.8)],.62,RG,20,0,True);B.boite(SOL,-2.35,-1.95,-.5,.1,0,1.3,PE,"xXyYZ",ORANGE,ch=.02)
def laminoir(B,L=13.):
    for x in np.arange(-L/2+1.,L/2,3.6): [B.boite(SOL,x-.45,x+.45,s*1.1-.28,s*1.1+.28,0,2.5,CI,"xXyYZ",ch=.04) for s in(-1,1)];B.boite(SOL,x-.5,x+.5,-1.45,1.45,2.5,2.95,CI,"xXyYzZ",ch=.03);[B.tube([(x,-.85,z),(x,.85,z)],.3,PE,16 if B.pres else 8,GRIS) for z in(.78,1.62)];B.bloc(SOL,x-.5,x+.5,-1.4,1.4,0,2.95);B.loin or(sg(B,R((x,-1.38,0),(1,0,0),(0,0,1)),'danger',0,1.7,.4,dz=.01),B.tube([(x,-1.4,1.2),(x,-2.,1.2)],.11,PE,8,SOMBRE),B.boite(SOL,x-.4,x+.4,-2.6,-1.9,0,1.5,RG,"xXyYZ",ch=.03),B.bloc(SOL,x-.4,x+.4,-2.6,-1.9,0,1.5))
    B.boite(SOL,-L/2,L/2,-.7,.7,1.08,1.14,PE,"xXyYzZ",ORANGE);B.bloc(SOL,-L/2,L/2,-.7,.7,0,1.14)
    if B.pres: [B.tube([(x,-.75,.95),(x,.75,.95)],.1,PE,8,GRIS) for x in np.arange(-L/2+.2,L/2,.45)];[B.boite(SOL,x-.06,x+.06,s*.7-.05,s*.7+.05,0,1.,PE,"xXyY",SOMBRE) for x in np.arange(-L/2+.2,L/2,1.8) for s in(-1,1)]
def four(B):
    B.boite(SOL,-2.6,2.6,-2.,2.,-.2,3.2,MQ,"xXyYZ");B.boite(SOL,-2.75,2.75,-2.15,2.15,3.2,3.5,MB,"xXyYzZ",ch=.03);B.bloc(SOL,-2.6,2.6,-2.,2.,0,3.5);r=R((0,-2.,0),(1,0,0),(0,0,1));B.boite(r,-1.1,1.1,.7,2.1,0,.12,PE,"xXyYZ",SOMBRE);B.boite(r,-.9,.9,.85,1.9,.1,.13,LA_,"Z");B.tube([(0,0,3.5),(0,0,4.4),(0,0,5.4),(0,0,10.6)],[1.5,.7,.55,.55],MT,16,0)
    B.pres and B.lampes.append((0,-2.6,1.6,(3.2,1.5,.55),9.,False));B.loin or([B.boite(SOL,x-.1,x+.1,-2.1,2.1,.0,3.2,PE,"xXyYZ",SOMBRE) for x in(-2.55,-1.3,1.3,2.55)],sg(B,r,'f4',1.9,1.6,.5,dz=.12))
# ---------- 1. la halle ----------
def halle(B):
    X,Y,z0,he,hr,m=23.,13.,.1,10.4,14.2,4.6;hi=lambda L_:[(a,a+4.6,6.9,9.3) for a in L_]
    T=dict(s=[(5,10,z0,4.2),(35,40.5,z0,4.2),(21,22.4,z0,2.4),(13.4,16.6,1.05,2.3),(27,30.2,1.05,2.3)]+hi((1.6,8.6,15.6,24.,31.,38.4)),n=[(8,13,z0,4.2),(29.,30.4,z0,2.4),(37.6,39.,m,m+2.3),(19,22.2,1.05,2.3)]+hi((3.,10.5,18.,25.5,40.)),e=[(9.5,15.5,z0,4.2),(20.,23.,1.05,2.3)]+hi((2.4,16.6)),w=[(10,15,z0,4.2),(3,4.4,m,m+2.3),(18.4,21.6,1.05,2.3)]+hi((6.4,14.6)))
    ou=[w for l in T.values() for w in l if w[2]<1.2 or abs(w[2]-m)<.01];h=Halle(B,x0=-X,y0=-Y,x1=X,y1=Y,he=he,hr=hr,mur='tole',lignes=[-22.4,-13.4,-4.5,4.5,13.4,22.4],tc=JAUNE,jours=[(c,x-2.7,x+2.7,2.6,10.6) for x in(-17.9,-9.,0.,9.,17.9) for c in"sn"],acier=BLEU);h.toit(MT,0);h.portiques(poteaux=True)
    r=env(B,X,Y,[(z0,5.4,MQ,MC,'plat',.3),(5.4,he,CI,BW,'tole',.3)],T,z0,ou,1);[pignon(B,(s*X,-s*Y),(s*X,s*Y),he,hr-he-.12,.16,CI,BW) for s in(1,-1)];B.dalle(-X+.02,-Y+.02,X-.02,Y-.02,z0,MB,1.5)
    for c,l in(('s',[(5,10),(35,40.5),(21,22.4)]),('n',[(8,13),(29.,30.4)]),('e',[(9.5,15.5)]),('w',[(10,15)])):
        for a,b_ in l: seuil(B,r[c],a,b_,z0)
    for c,a,b_ in(('s',5,10),('n',8,13),('e',9.5,15.5),('w',10,15)): w=(b_-a)/2+.1;B.vantail(r[c],a-w-.1,a-.1,.15,4.2,TO,ORANGE if c in'sn' else JAUNE,SOMBRE,z=.14);B.rail_porte(r[c],a-w-.2,b_+w*.9,4.32,z=.18)
    sg(B,r['s'],'nom',30.,6.1,10.,1.1,.12);sg(B,r['n'],'marnac',26,6.1,7.,1.1,.12);sg(B,r['e'],'n07',5.6,4.5,2.6,dz=.05);sg(B,r['w'],'n12',7.,4.5,2.4,dz=.05)
    # mezzanine et tour de coursives
    plate(B,m,[(-22.6,2.,3.4,12.6),(-22.6,22.6,-12.6,-11.),(20.9,22.6,-12.6,12.6),(-22.6,-20.9,-11.,3.4),(18.6,20.9,-11.,-9.6)],(),[(1.9,2.1,7.3,8.7),(18.5,18.7,-11,-9.6),(-16.,-14.6,12.5,12.8),(-22.8,-22.5,8.6,10.)]);B.escalier((8.4,8.,z0),(-1,0),6.4,m-z0,1.3,JAUNE,SOMBRE);B.escalier((12.2,-10.3,z0),(1,0),6.4,m-z0,1.3,JAUNE,SOMBRE)
    [B.poteau(x,y,z0,m-.14,"x",.18,.15,BLEU) for x,y in((-20.8,3.6),(-14.,3.6),(-7.,3.6),(-.4,3.6),(1.8,12.3),(-20.9,-4.),(20.9,8.),(20.9,12.4),(18.7,-9.7),(-12,-11.1),(-4,-11.1),(4,-11.1),(11.6,-11.1))]
    # dehors : galerie ouest, escalier du toit, palier nord
    plate(B,m,[(-25.,-23.02,-3.2,10.6)],(),[(-23.2,-22.9,8.6,10.),(-25.,-23.2,-3.3,-3.1),(-25.,-23.2,10.5,10.7)]);B.escalier((-24.2,17.,-.05),(0,-1),6.4,m+.05,1.3,JAUNE,SOMBRE);B.escalier((-24.2,-3.2,m),(0,-1),7.6,he+.25-m,1.3,JAUNE,SOMBRE,dessous=False);plate(B,he+.25,[(-25.,-23.1,-13.6,-10.8)],(),[(-25.,-23.2,-10.9,-10.7),(-23.4,-22.9,-13.5,-11.)]);[B.poteau(x,y,-1.2,z-.14,"x",.14,.12,SOMBRE) for x,y,z in((-24.9,10.4,m),(-24.9,3.6,m),(-24.9,-3.,m),(-24.9,-11.,he+.25),(-24.9,-13.4,he+.25))]
    plate(B,m,[(-17.2,-14.,13.02,14.6)],(),[(-16.,-14.6,12.9,13.2),(-14.1,-13.9,13.2,14.6)]);B.escalier((-7.6,13.9,-.05),(-1,0),6.4,m+.05,1.3,JAUNE,SOMBRE);[B.poteau(x,14.5,-1.2,m-.14,"x",.12,.1,SOMBRE) for x in(-17.1,-14.1)]
    pont_roulant(B,-X+.8,X-.8,-Y+1.1,Y-1.1,8.7,5.);pose(B,lambda q:laminoir(q),4.,-5.,z0,0);pose(B,presse,-9.,-6.6,z0,8);pose(B,presse,-15.6,-4.2,z0,-10);pose(B,four,14.6,8.6,z0,0);rack(B,-12.,10.9,z0,180,5.4,1.05,haut=3.6,niv=(.12,1.75),tl=ORANGE);kt(B,'tf_conteneur_orange_traversant',-15.4,6.2,z0,0);bureau_vitre(B,-6.4,8.4,-1.4,12.6,z0,2.7,'s')
    for n,x,y,z,a in(('br_palettes',9.6,1.6,z0,12),('tf_caisse_g',-19.6,-9.,z0,10),('tf_caisse_p',-18.4,-9.6,z0,40),('tf_planches',-3.,1.,z0,4),('br_pompe',18.6,1.6,z0,80),('tf_bidons_bleus',-20.6,1.4,z0,0),('tf_caisse_g',11.,11.,z0,-14),('tf_bobine',-19.,9.4,z0,60),('tf_bobine',4.6,11.2,z0,15),('tf_palette',6.,3.,z0,20),
        ('tf_caisse_g',-19.6,10.6,m,6),('tf_planches',-12.6,6.4,m,88),('tf_caisse_g',-7.,11.2,m,-8),('tf_caisse_p',-5.8,11.,m,20),('tf_bobine',-3.6,5.6,m,10),('tf_bidons_uses',.6,11.4,m,0),('tf_caisse_p',-9.,-12.1,m,5),('tf_caisse_g',21.9,3.,m,2),('tf_caisse_p',7.4,-12.1,m,30)): kt(B,n,x,y,z,a)
    [B.lampe(x,y,9.6,7.2,VERT,7.5,port=20.) for x in(-16.,-5.5,5.,15.5) for y in(-4.,4.5)];[B.lampes.append((x,y,8.6,(4.6,3.5,2.2),24.,False)) for x in(-18.,-6.,6.,18.) for y in(-8.,0.,8.)];[B.lampe(x,8.,m-.2,3.3,VERT,2.,.24,9.) for x in(-18.,-10.)];z=z0+.006;[B.ligne(*q,z,.12,"jaune") for q in((-22,-8.6,22,-8.6),(-1.2,-8.6,-1.2,12),(10.8,2.6,22,2.6))];[sg(B,R((x,y,z),(1,0,0),(0,1,0)),'tache',0,0,s,s*.8,.002) for x,y,s in((-9,-2.,3.4),(5,1.,2.8),(15,-7,3.6),(-18,-1.5,2.6),(8,9.6,3.))];[sg(B,R((x,y,z),(1,0,0),(0,1,0)),'pneus',0,0,7.,1.7,.003) for x,y in((-15.5,-10.4),(17,-1.))]
# ---------- 2. les bureaux ----------
def poste_(B,t=BLEU,g=0):
    "a desk that somebody has just left"
    B.boite(SOL,-.8,.8,-.38,.38,.70,.75,W_,"xXyYzZ",ch=.01);[B.boite(SOL,x-.02,x+.02,-.34,.34,0,.70,PE,"xXyY",GRIS) for x in(-.76,.76)];B.boite(SOL,.34,.74,-.33,.33,.06,.66,PE,"xXyYzZ",t);B.bloc(SOL,-.8,.8,-.38,.38,0,.75)
    if B.loin: return
    B.boite(SOL,-.34,.22,.17,.21,.90,1.26,PE,"xXyYzZ",NOIR);B.boite(SOL,-.31,.19,.166,.17,.93,1.23,LA_ if g%3==0 else PE,"y",BLEU);B.boite(SOL,-.10,-.02,.16,.2,.75,.92,PE,"xXyY",NOIR);B.boite(SOL,-.2,.08,.08,.26,.75,.765,PE,"xXyYZ",NOIR);B.boite(SOL,-.3,.16,-.2,-.05,.75,.772,PE,"xXyYZ",SOMBRE);[B.boite(sols(x,y,.75,a),-.105,.105,-.15,.15,0,h,PE,"xXyYZ",CREME) for x,y,a,h in((.46,-.08,12,.05),(-.58,.1,-20,.02),(-.56,-.14,30,.008))]
    B.pres and (B.tube([(.66,.2,.75),(.66,.2,.76)],.08,PE,10,ROUGE,True),B.tube([(.66,.2,.76),(.7,.16,1.08),(.56,.08,1.16)],.012,PE,5,ROUGE),B.tour((.54,.07,1.10),[(.075,0),(.03,.08),(0,.09)],PE,10,ROUGE),[B.boite(SOL,.735,.745,-.12,.12,z,z+.02,PE,"X",GRIS) for z in(.2,.4,.58)]);chaise(B,-.05,-.75,0,8)
def canape_(B,t=OT):
    B.boite(SOL,-1.,1.,-.42,.42,.1,.42,t,"xXyYzZ",ch=.05);B.boite(SOL,-1.,1.,.22,.46,.42,.85,t,"xXyYZ",ch=.05);[B.boite(SOL,x-.1,x+.1,-.42,.44,.1,.62,t,"xXyYZ",ch=.04) for x in(-1.,1.)];B.bloc(SOL,-1.1,1.1,-.42,.46,0,.8)
def distri_(B,t=ROUGE):
    B.boite(SOL,-.45,.45,-.4,.4,0,1.95,PE,"xXyYZ",t,ch=.02);B.boite(SOL,-.36,.2,-.41,-.4,.75,1.75,LA_,"y");B.bloc(SOL,-.45,.45,-.4,.4,0,1.95);B.pres and [B.boite(SOL,-.32+.18*i,-.2+.18*i,-.425,-.41,z,z+.2,PE,"xXyzZ",(ROUGE,JAUNE,VERT,BLEU)[(i+j)%4]) for i in range(3) for j,z in enumerate((.8,1.12,1.44))]
def plante_(B): B.tour((0,0,0),[(.16,0),(.22,.4),(.17,.4)],PE,10,ORANGE);B.loin or [B.barre((0,0,.38),(.42*math.cos(a),.42*math.sin(a),.95+.25*(i%3)),(-math.sin(a),math.cos(a),0),.11,.012,PE,VERT) for i,a in enumerate(np.arange(0,6.2,.7))]
def soub_(B,p,q,z,t,m,h=.92):
    "painted lower part of a wall, cut at the doors; the wall is on the right hand"
    r,l=repere(p,q);E_=sorted([w for w in t]);c=.0
    for a,b_ in E_+[(l,l)]: a-c>.1 and (B.boite(r,c,min(a,l),z,z+h,0,.03,m,"xXyYZ"),B.boite(r,c,min(a,l),z+h,z+h+.05,0,.045,PE,"xXyYzZ",SOMBRE));c=b_
def meuble_etage(B,k,z,zt,T,r):
    M=(CT,BT,VT)[k];D1=((1.2,2.6),(4.4,5.8),(2.6,4.))[k];e=.062
    soub_(B,(-4.2+e,-5.7),(-4.2+e,1.6),z,[D1],M);soub_(B,(-4.2-e,1.6),(-4.2-e,-5.7),z,[(7.3-D1[1],7.3-D1[0])],M)
    soub_(B,(10.7,1.6-e),(-4.2,1.6-e),z,[(14.9-11.,14.9-9.6),(14.9-3.4,14.9-2.)],M);soub_(B,(-4.2,1.6+e),(10.7,1.6+e),z,[(2.,3.4),(9.6,11.)],M)
    for c in'snew':       # the outer walls, from the inside
        lg=22. if c in'sn' else 12.;soub_(B,tuple(r[c].p(lg,0,-.29))[:2],tuple(r[c].p(0,0,-.29))[:2],z,[(lg-w[1],lg-w[0]) for w in T[c] if abs(w[2]-z)<.15 or(z-.1<w[2]<z+.9 and c=='e')],M)
    if not B.loin:
        for x,y in((-1.8,-3.6),(1.6,-3.6),(-.2,-.6),(6.,-3.8),(8.8,-1.6),(-8.6,-4.),(-6.4,-.8),(-1.,3.6),(4.,3.6),(8.6,3.6)): B.boite(SOL,x-.62,x+.62,y-.14,y+.14,zt-.09,zt-.02,PE,"xXyYz",GRIS);B.boite(SOL,x-.58,x+.58,y-.1,y+.1,zt-.095,zt-.09,LA_,"z");B.lampes.append((x,y,zt-.25,(2.9,2.6,2.1),8.,False))
    p_=lambda f,x,y,a: pose(B,f,x,y,z,a);C_=(BLEU,ORANGE,VERT,ROUGE)
    if k!=1:      # the open office
        for i,(x,y,a) in enumerate(((-2.6,-3.4,0),(-.6,-3.4,0),(-2.6,-2.5,180),(-.6,-2.5,180),(2.4,-4.,90))): p_(lambda q,i=i:poste_(q,C_[(i+k)%4],i+k),x,y,a)
        B.boite(SOL,-3.5,.3,-2.98,-2.92,z+.3,z+1.35,M,"xXyYzZ");B.bloc(SOL,-3.5,.3,-2.98,-2.92,z,z+1.35);etagere(B,1.2,1.2,z,0,1.6);p_(plante_,3.3,1.1,0)
    else:         # the meeting room
        table(B,-.3,-2.6,z,0,4.2,1.3);[chaise(B,x,y,z,a) for x,y,a in((-1.8,-1.6,180),(-.5,-1.55,175),(.9,-1.6,186),(-1.6,-3.6,0),(0.,-3.65,8),(1.2,-3.6,-6),(2.2,-2.6,90))];q=R((-4.1,-1.0,z),(0,-1,0),(0,0,1));B.boite(q,-1.,1.3 if 0 else .4,1.05,2.15,-.0,.03,BW,"xXyYzZ");p_(plante_,3.3,-5.2,0)
    if k==0: p_(canape_,7.4,1.,0);p_(canape_,10.2,-2.6,-90);table(B,7.6,-1.,z,0,1.1,.7);p_(distri_,4.4,-4.9,90);p_(lambda q:distri_(q,BLEU),4.4,-3.8,90);p_(plante_,10.3,1.1,0);p_(lambda q:poste_(q,VERT,1),7.4,-4.3,180)
    if k==1: [p_(lambda q,i=i:poste_(q,C_[i],i),x,y,a) for i,(x,y,a) in enumerate(((5.6,-4.4,180),(7.8,-4.4,180),(7.8,-1.4,0)))];etagere(B,4.3,-3.4,z,90,1.6);p_(plante_,10.3,-5.2,0)
    if k==2: p_(lambda q:poste_(q,ROUGE,0),7.4,-2.4,180);p_(canape_,7.2,-5.2,180);etagere(B,10.3,-1.4,z,90,2.);p_(plante_,4.4,-5.3,0);B.boite(SOL,5.4,9.4,-4.2,-1.2,z,z+.012,(OT,BT,RG)[k],"xXyYZ")
    if k==0: rack(B,-7.8,-5.1,z,0,4.4,.9,haut=2.4,niv=(.12,1.2),tl=ORANGE);etabli(B,-10.3,-2.2,z,90,2.4)
    else: [etagere(B,x,y,z,a,2.) for x,y,a in((-10.3,-4.2,90),(-7.,-5.4,0),(-7.6,-2.8,0))];kt(B,'tf_caisse_p',-5.2,-4.6,z,14)
    casiers(B,6.6,5.2,z,0,5,(BLEU,VERT,ORANGE)[k]);armoire_elec(B,1.+k*1.4,5.3,z,0);k!=1 and p_(distri_,4.4,5.3,0) if k else None;kt(B,('tf_caisse_p','tf_bidons_bleus','tf_caisse_p')[k],-10.2,1.4 if k else 3.4,z,8);p_(plante_,10.3,5.3 if k==0 else 2.4,0);extincteur(B,R((-4.32,0,z),(0,-1,0),(0,0,1)),-.6,1.)
    if not B.loin:
        for n,(x,y,s) in zip(('n12','atelier','iso','q4','n07','haut'),((-1.4,1.54,1),(1.,1.66,-1),(5.6,1.54,1),(7.2,1.66,-1),(8.4,1.54,1),(-2.8,1.66,-1))): g=R((x,y-s*.01 if s>0 else y+.01,z),(s,0,0),(0,0,1));B.boite(g,-.52,.52,1.3,2.0,0,.02,BW,"xXyYzZ");sg(B,g,n,0,1.65,.92,dz=.024)
def bureaux(B):
    X,Y=11.,6.;F=[.2,3.6,7.,10.4];n='entrepot_br_bureaux';fe=lambda L_,z,l=1.9:[(a,a+l,z+.95,z+2.45) for a in L_];T={c:[] for c in'snew'}
    T['s']=[(9.6,12.,.2,2.7)]+fe((1.,3.9,6.7,13.2,16.1,19.),F[0])+fe((1.,3.9,6.7,10.,13.2,16.1,19.),F[1])+fe((1.,3.9,6.7,10.,13.2,16.1,19.),F[2]);T['n']=[(3.,4.2,.2,2.45)]+fe((6.6,9.6,12.6),F[0])+fe((1.,4.,7.2,10.4,17.6),F[1])+fe((1.,4.,7.2,10.4,17.6),F[2]);T['e']=[(9.,11.,1.15,2.65),(5.3,7.,F[1],F[1]+2.3),(1.,3.,F[1]+.95,F[1]+2.45),(.5,2.2,F[2],F[2]+2.3),(7.5,9.2,10.45,11.4),(6.4,9.6,F[2]+.95,F[2]+2.45)];T['w']=[(5.,6.2,.2,2.45)]+fe((1.6,8.2),F[0])+fe((1.6,5.,8.4),F[1])+fe((1.6,5.,8.4),F[2])
    ou=[w for l in T.values() for w in l if w[2] in(F[1],F[2],10.45)]+[T['s'][3],T['s'][9],T['s'][16],T['n'][2],T['n'][6],T['w'][4],T['w'][8],T['s'][12]]
    r=env(B,X,Y,[(.2,3.5,MC,MC,'plat',.28),(3.5,6.9,BW,MC,'plat',.28),(6.9,10.45,CI,MC,'plat',.28),(10.45,11.4,CI,MC,'plat',.28)],T,.2,ou,3,ORANGE);B.dedans.append((-X,-Y,X,Y,-.2,10.2))
    for c in'snew':
        lg=22. if c in'sn' else 12.;[B.boite(r[c],w[0]-.1,w[1]+.1,w[2]-.1,w[2],-.02,.12,MB,"xXyYZ") for w in T[c] if w[2]>1];[B.boite(r[c],a,b_,11.35,11.5,-.34,.08,MB,"xXyYzZ",ch=.02) for a,b_ in(((-.06,7.5),(9.2,lg+.06)) if c=='e' else ((-.06,lg+.06),))]
        if B.pres: [B.boite(r[c],a-.14,a+.14,.2,11.35,0,.10,RG if c in'sn' else MB,"xXyYZ") for a in np.linspace(.14,lg-.14,5) if not any(w[0]-.15<a<w[1]+.15 for w in T[c])]
    TR=[(-9.2,-4.8,4.1,5.7),(-9.2,-4.8,2.5,4.05),(-9.2,-4.8,4.1,5.7)];B.dalle(-X+.02,-Y+.02,X-.02,Y-.02,.2,MB,1.4)
    for k in(1,2,3): plancher(B,-X+.26,X-.26,-Y+.26,Y-.26,F[k],.24,(MB,MB,MB)[k-1],0,CT,0,trous=[TR[k-1]],bords="");y=4.88 if k!=2 else 3.3;B.escalier((-4.8 if k!=2 else -9.2,y,F[k-1]),(-1 if k!=2 else 1,0),4.4,F[k]-F[k-1],1.45,JAUNE,SOMBRE);a,b_,c,d=TR[k-1];garde(B,[(a,c,F[k]),(b_,c,F[k])],1.05,JAUNE);k!=2 and garde(B,[(b_,c,F[k]),(b_,d,F[k])],1.05,JAUNE);k==2 and (garde(B,[(a,c,F[k]),(a,d,F[k])],1.05,JAUNE),garde(B,[(a,d,F[k]),(b_,d,F[k])],1.05,JAUNE))
    for k in range(3):
        z=F[k];zt=F[k+1]-.24;mur6(B,(-4.2,-5.7),(-4.2,1.6),z,zt,.12,MC,MC,trous=[((1.2,2.6,z,z+2.3),(4.4,5.8,z,z+2.3),(2.6,4.,z,z+2.3))[k]]);mur6(B,(-4.2,1.6),(10.7,1.6),z,zt,.12,(MC,CT,MC)[k],MC,trous=[(2.,3.4,z,z+2.3),(9.6,11.,z,z+2.3)]);mur6(B,(3.8,1.6),(3.8,-5.7) if k!=1 else (3.8,-2.2),z,zt,.12,MC,MC,trous=[(1.4,2.8,z,z+2.3)])
        meuble_etage(B,k,z,zt,T,r)
    seuil(B,r['s'],9.6,12.,.2,1.5);seuil(B,r['n'],3.,4.2,.2);seuil(B,r['w'],5.,6.2,.2);batt(n,7.9,6.,.2,180);batt(n,-11.,.9,.2,-90)
    B.boite(r['s'],9.,12.6,3.1,3.3,0,1.7,OT,"xXyYzZ",ch=.03);sg(B,r['s'],'nom',10.8,3.95,4.2,.55,.13);sg(B,r['e'],'nordal',8.6,3.55,3.,.7,.13);sg(B,r['n'],'atelier',14.4,1.7,1.5,dz=.02)
    plate(B,F[1],[(11.02,12.5,-.6,1.4),(12.5,14.25,-.6,1.4)],(),[(10.9,11.1,-.7,1.),(11.1,12.5,-.7,-.5),(12.5,14.25,-.7,-.5)]);plate(B,F[2],[(11.02,14.25,-7.1,-5.6),(11.02,12.5,-5.6,-3.6)],(),[(10.9,11.1,-5.5,-3.8),(12.5,14.25,-5.7,-5.5),(11.1,12.5,-3.7,-3.5)]);plate(B,F[3],[(11.02,12.5,1.4,3.4)],(),[(11.1,12.5,1.3,1.5),(10.9,11.1,1.5,3.2)])
    B.escalier((11.78,-5.6,-.05),(0,1),5.,F[1]+.05,1.4,JAUNE,SOMBRE);B.escalier((13.42,-.6,F[1]),(0,-1),5.,3.4,1.65,JAUNE,SOMBRE,dessous=False);B.escalier((11.78,-3.6,F[2]),(0,1),5.,3.4,1.4,JAUNE,SOMBRE,dessous=False);[B.poteau(x,y,-1.2,z,"x",.12,.1,SOMBRE) for x,y,z in((14.1,1.3,F[1]),(14.1,-7.,F[2]),(11.1,-6.9,F[2]),(12.4,3.3,F[3]),(11.1,-3.65,F[2]))]
    B.boite(SOL,3.,5.4,-2.,.2,10.4,11.9,CT,"xXyYZ",ch=.03);B.bloc(SOL,3.,5.4,-2.,.2,10.4,11.9);grille_aer(B,R((3.,-2.,10.4),(1,0,0),(0,0,1)),1.2,.75,1.8,.9);kt(B,'tf_caisse_g',-2.6,-3.6,10.4,12);kt(B,'tf_bloc',7.6,2.8,10.4,70);kt(B,'tf_planches',-7.4,-1.,10.4,15);B.loin or(B.tube([(-10,-5,10.4),(-10,-5,16.4)],.05,PE,6,ROUGE),[B.tube([(-10.7,-5,z),(-9.3,-5,z)],.02,PE,4,GRIS) for z in(14.,14.8,15.6)])
# ---------- 3. la chaufferie et son tapis ----------
def chaufferie(B):
    X,Y,z0,m,ht=8.,6.,.1,4.4,8.7;T=dict(s=[(2.4,5.8,z0,3.4),(8.,10.,1.05,2.5),(12.,14.4,1.05,2.5),(2.6,5.4,5.4,7.5),(7.,9.6,5.4,7.5),(11.4,14.,5.4,7.5)],n=[(9.6,11.,z0,2.4),(2.,4.4,1.05,2.5),(2.,4.6,5.4,7.5),(6.6,9.2,5.4,7.5),(11.2,13.8,5.4,7.5),(10.3,11.9,ht,ht+.92)],e=[(4.6,7.2,m,m+2.6),(1.4,3.,1.05,2.5)],w=[(4.,8.,z0,3.4),(1.6,4.2,5.4,7.5),(7.8,10.4,5.4,7.5)])
    r=env(B,X,Y,[(z0,m,MQ,MC,'plat',.32),(m,ht+.9,MQ,MQ,'plat',.32)],T,z0,[T['s'][1],T['s'][4],T['n'][1],T['n'][3],T['e'][0],T['e'][1],T['w'][1],T['n'][5]],2,JAUNE);B.dalle(-X+.02,-Y+.02,X-.02,Y-.02,z0,MS,1.4);B.dedans.append((-X,-Y,X,Y,-.2,ht))
    [B.boite(r[c],a,b_,ht+.88,ht+1.05,-.4,.08,MB,"xXyYzZ",ch=.02) for c in'snew' for a,b_ in(((-.06,10.3),(11.9,2*X+.06)) if c=='n' else ((-.06,2*(X if c=='s' else Y)+.06),))]
    B.escalier((9.2,6.95,-.05),(-1,0),5.9,m+.05,1.35,ORANGE,SOMBRE);plate(B,m,[(1.7,3.3,6.24,7.65)],(),[(3.2,3.4,6.3,7.6),(1.6,1.8,6.3,7.6)]);B.escalier((1.7,6.95,m),(-1,0),5.6,ht-m,1.35,ORANGE,SOMBRE,dessous=False);plate(B,ht,[(-5.6,-3.9,6.02,7.65),(-3.95,-2.3,6.02,6.2)],(),[(-4.,-3.8,6.2,7.6),(-4.,-2.2,5.9,6.3)]);[B.poteau(x,7.5,-1.2,z-.14,"x",.13,.11,SOMBRE) for x,z in((1.8,m),(3.2,m),(-3.98,ht),(-5.5,ht))]
    plate(B,m,[(-7.66,7.66,1.6,5.66),(3.6,7.66,-5.66,1.6)],(),[(3.5,3.7,.2,1.6),(7.5,7.8,-1.4,1.2)]);B.escalier((2.2,-5.0 if 0 else 0.9,z0),(-1,0),0.01,.01,.02) if 0 else None
    B.escalier((-2.6,.86,z0),(1,0),6.2,m-z0,1.45,JAUNE,SOMBRE);plancher(B,-X+.3,X-.3,-Y+.3,Y-.3,ht,.26,MB,0,MB,0,trous=[(-5.7,-1.1,4.05,5.65)],bords="");B.escalier((-1.1,4.85,m),(-1,0),4.6,ht-m,1.45,JAUNE,SOMBRE);garde(B,[(-5.7,4.05,ht),(-1.1,4.05,ht),(-1.1,5.65,ht)],1.05,JAUNE)
    pose(B,lambda q:cale(q,4.6,1.15,OT,1.6),-3.6,-2.4,z0,0);B.bloc(SOL,-6.2,-1.,-3.5,-1.3,0,2.9);pose(B,lambda q:cale(q,3.6,.95,YL,1.4),1.4,-3.6,z0,90);B.bloc(SOL,.5,2.3,-5.6,-1.6,0,2.4);B.loin or(B.tuyau([(-4.6,-2.4,2.7),(-4.6,-2.4,5.4),(-4.6,.6,5.4),(7.,.6,5.4),(7.,.6,7.6)],.22,PE,ROUGE,10),B.tuyau([(-2.4,-2.4,2.7),(-2.4,-2.4,6.2),(6.6,-2.4,6.2)],.16,PE,JAUNE,10))
    pupitre(B,5.8,-4.6,z0,180);etabli(B,5.6,4.9,z0,0,2.4);kt(B,'tf_caisse_g',6.,-3.6,m,10);kt(B,'tf_caisse_p',5.,2.4,m,40);kt(B,'tf_planches',2.6,-1.4,ht,30);kt(B,'tf_bloc',-4.4,-2.6,ht,80);kt(B,'br_pompe',-5.6,3.4,z0,0);[B.lampe(x,y,ht-.3,z,VERT,2.6,port=11.) for x,y,z in((-3.,-2.,6.),(5.,-1.,7.2),(2.,3.6,7.2))];B.lampe(4.,3.6,m-.2,3.3,VERT,2.,.24,8.)
    [seuil(B,r[c],a,b_,z0) for c,a,b_ in(('s',2.4,5.8),('n',9.6,11.),('w',4.,8.))];sg(B,r['s'],'n07',12.8,4.,2.2,dz=.05);sg(B,r['w'],'marnac',6.,4.3,4.6,dz=.05)
    # le tapis roulant : une rampe couverte jusqu'a l'etage
    L_,h=11.6,m+.3;q=R((8.15,-.1,m),N3(V3(L_,0,-h)),(0,1,0));l=math.hypot(L_,h);B.boite(q,0,l,-1.,1.,-.16,0,LM,"xXyYzZ");B.bute([q.p(0,-1,0),q.p(l,-1,0),q.p(l,1,0),q.p(0,1,0)][::1 if np.cross(q.x,q.y)[2]>0 else -1]);B.bloc(q,0,l,-1.,1.,-.3,-.02,"xXyYz")
    for s in(-1,1): garde(B,[q.p(.1,s*.97,0),q.p(l-.6,s*.97,0)],1.05,JAUNE,plinthe=False);B.loin or [B.boite(R(q.p(a,s*1.,-.16),(1,0,0),(0,1,0)),-.08,.08,-.06,.06,-(m-(a/l)*h)-1.4,0,PE,"xXyY",SOMBRE) for a in(3.4,7.4)]
    if B.pres: B.boite(q,.2,l-.3,-.42,.42,.0,.05,PE,"xXyYZ",NOIR);[B.boite(q,a,a+.06,-.5,.5,.05,.09,PE,"xXyYZ",GRIS) for a in np.arange(.6,l-.4,.9)]
    B.boite(SOL,8.2,11.4,-1.25,1.25,m+2.75,m+2.83,MT,"xXyYzZ");B.bloc(SOL,8.2,11.4,-1.25,1.25,m+2.7,m+2.83)
    B.loin or [B.boite(SOL,x-.05,x+.05,y-.05,y+.05,m-(x-8.15)*h/L_-.1,m+2.75,PE,"xXyY",JAUNE) for x in(8.4,11.2) for y in(-1.15,1.15)]
# ---------- 4. le quai de chargement ----------
def quai(B):
    X,m=13.,4.1;B.boite(SOL,-X,X,-1.6,1.6,-1.4,1.15,MB,"xXyYZ",ch=.03);B.bloc(SOL,-X,X,-1.6,1.6,-1.4,1.15);[(sg(B,R((0,s*1.6,0),(-s,0,0),(0,0,1)),'raies',x,.95,6.,.28,.012),sg(B,R((0,s*1.6,0),(-s,0,0),(0,0,1)),'bas',x+1.,.3,3.,.7,.014)) for s in(-1,1) for x in(-9,-3,3,9)]
    for s in(-1,1): marches(B,(s*(X-1.2),-s*3.6,-.1),(0,s),2.,1.25,2.,MB,MB)
    plate(B,m,[(-X+1.,X-1.,-.9,.9)]+[(x,x+1.4,s*.9 if s>0 else -2.6,2.6 if s>0 else -.9) for x,s in((-8.,1),(-1.,-1),(5.6,1),(2.,-1),(-9.,-1))],(),[(X-1.1,X-.9,-.7,.7),(-X+.9,-X+1.1,-.7,.7)]);B.escalier((X+3.4,0,-.05),(-1,0),4.4,m+.05,1.3,JAUNE,SOMBRE) if 0 else None
    B.escalier((X-1.+4.3,0,-.05),(-1,0),4.3,m+.05,1.3,JAUNE,SOMBRE,dessous=False);B.escalier((-X+1.-4.3,0,-.05),(1,0),4.3,m+.05,1.3,JAUNE,SOMBRE,dessous=False)
    for x in(-10.6,-3.6,3.6,10.6):
        for s in(-1,1): B.poteau(x,s*.75,1.15,m-.14,"x",.18,.14,ROUGE);B.poteau(x,s*.75,m,7.2,"x",.18,.14,ROUGE);B.loin or B.corn((x,s*.75,5.8),(x,s*4.6,7.3),(1,0,0),.12,PE,ROUGE)
        B.ipe((x,-5.6,7.3),(x,5.6,7.3),(0,0,1),.26,.16,PE,ROUGE)
    for s in(-1,1): r=R((0,0,7.44),(s,0,0),N3(V3(0,s*1.,.16)));B.nappe(r,-X,X,-.1,6.1,(BT,YL)[s>0],0,"onde",rangs=(-.1,3.));B.nappe(r,-X,X,-.1,6.1,MT,0,"plat",rangs=(-.1,),dz=-.03,envers=True);B.bloc(r,-X,X,-.1,6.1,-.06,0)
    if not B.loin:
        for x,s,t in((-7.3,1,ROUGE),(-.3,-1,VERT),(6.3,1,ORANGE),(2.7,-1,BLEU),(-8.3,-1,JAUNE)): B.tuyau([(x,s*.5,m+1.6),(x,s*2.2,m+1.6),(x,s*3.2,m+.4),(x,s*3.2,3.35)],.09,PE,t,8);B.tuyau([(x,s*.5,1.15),(x,s*.5,m+1.6)],.12,PE,t,8);cercle(B,.18,2.4,.02,ROUGE,x=x,y=s*.72)
        [B.tuyau([(-X+.5,y,z),(X-.5,y,z)],q,PE,c,10) for y,z,q,c in((-.5,6.6,.14,VERT),(0,6.7,.18,GRIS),(.5,6.6,.12,ORANGE))]
        for s in(-1,1): e=R((0,s*6.05,6.62),(-s,0,0),(0,0,1));B.boite(e,-6.,6.,-.45,.45,-.06,.0,PE,"xXyYzZ",BLEU);sg(B,e,'nom' if s<0 else 'marnac',0,0,8.,.8,.012);[sg(B,e,'n12',x,0,1.3,dz=.012) for x in(-5.2,5.2)]
    for n,x,y,z,a in(('br_pompe',-11.,0,1.15,5),('tf_caisse_g',-5.6,.3,1.15,12),('tf_bidons_bleus',1.,-.5,1.15,0),('br_palettes',7.8,.2,1.15,6),('tf_caisse_p',-1.8,.7,1.15,40),('tf_caisse_p',4.,.4,m,10)): kt(B,n,x,y,z,a)
    [B.lampe(x,y,7.2,6.4,ROUGE,2.6,port=12.) for x in(-7.,7.) for y in(-3.2,3.2)]
# ---------- 5. les citernes ----------
def cuve(B,i):
    u,v,r_,h=PB.CUVES[i];e=PB.EST;m,mb=((CT,RG),(YL,BW),(CI,BW),(BW,OT),(VT,YL))[i-1];n=36 if B.pres else 20 if B.moyen else 12;z0=.12;ga=[];nx=PB.CUVES.get(i+1);pv=PB.CUVES.get(i-1);az=lambda q:math.degrees(math.atan2(q[1]-v,q[0]-u))%360
    lien=[(az(q),k) for q,k in((nx,1),(pv,0)) if q];a0,sens={1:(-150,1),2:(150,1),3:(200,1),4:(-150,1),5:(-60,1)}[i];lg=h*.30/.19;da=math.degrees(lg/(r_+.65));a1=a0+da;ga=[(a1+math.degrees(.75/r_),.8)]+[(a,.8) for a,_ in lien]
    B.tour((0,0,-1.4),[(0,0),(r_+.55,0),(r_+.55,1.52),(r_,1.52)],MB,n);B.bloc(SOL,-r_*.7,r_*.7,-r_*.7,r_*.7,-1.4,.1);creux_=i==3;T=[(248,262,z0,3.),(60,74,z0,3.),(150,158,1.2,2.6)] if creux_ else [];virole(B,r_,z0,h,m,n,T,MT if creux_ else None);virole(B,r_+.012,h*.70,h*.86,mb,n,bute=False,rangs=1)
    tr=[(-2.2,2.2,-.8,.8)] if creux_ else [];dalle_poly(B,pol(r_+.06,n if n<30 else 24),h+.02,.14,tr,m if i!=4 else CT,MT);op=[(g,w) for g,w in ga]
    N_=48 if B.pres else 24;P_=[]
    for k in range(N_+1):
        a=360*k/N_;p=(r_*.985*math.cos(rad(a)),r_*.985*math.sin(rad(a)),h+.02)
        if any(abs((a-g+180)%360-180)*rad(1)*r_<w for g,w in op):
            if len(P_)>1: garde(B,P_,1.05,JAUNE)
            P_=[]
        else: P_.append(p)
    len(P_)>1 and garde(B,P_,1.05,JAUNE)
    spirale(B,r_+.04,r_+1.3,a0,-.05,a1,h+.02);q=[(r_-.1,a1),(r_+1.3,a1),(r_+1.3,a1+math.degrees(1.5/r_)),(r_-.1,a1+math.degrees(1.5/r_))];Q=[(c*math.cos(rad(a)),c*math.sin(rad(a))) for c,a in q];dalle_poly(B,Q,h+.02,.12,(),LM,LM);garde(B,[(*p,h+.02) for p in(Q[1],Q[2],Q[3])],1.05,JAUNE)
    if creux_: B.escalier((-2.2-0.01+4.4+8.2-4.3,0,z0),(-1,0),8.1 if 0 else 8.1,h-z0,1.3,JAUNE,SOMBRE) if 0 else None
    if creux_:
        B.escalier((-r_+1.7,0,z0),(1,0),r_-1.7+2.2,h+.02-z0,1.3,JAUNE,SOMBRE);garde(B,[(2.2,.8,h+.02),(-2.2,.8,h+.02),(-2.2,-.8,h+.02),(2.2,-.8,h+.02)],1.05,JAUNE);B.dalle(-r_*.7,-r_*.7,r_*.7,r_*.7,z0,MS,1.6);[quad(B,[(c*math.cos(rad(a)),c*math.sin(rad(a)),z0-.012) for c,a in((.1,a),(r_,a),(r_,a+15),(.1,a+15))],(0,0,1),MS,bute=True) for a in range(0,360,15)]
        for n_,x,y,a in(('tf_caisse_g',4.,-5.,20),('tf_bidons_uses',5.6,3.6,0),('br_palettes',-1.,5.4,30),('br_pompe',-3.6,-5.6,60),('tf_bobine',7.,-1.4,0)): kt(B,n_,x,y,z0,a)
        B.lampes+=[(5.,2.,6.,(2.6,2.1,1.5),13.,False),(-5.,-3.,5.,(2.6,2.1,1.5),13.,False)];[seuil(B,R(tg(r_,a,0).o,tg(r_,a,0).x,(0,0,1)),-1.1,1.1,z0,1.6) for a in(255,67)]
    if not B.loin:
        [cercle(B,r_+.05,z,.05,SOMBRE) for z in np.arange(2.2,h-.4,2.2) if not(creux_ and z<3)];q=B.loc((i,2,3));[sg(B,tg(r_,a,0),'coule',0,h-1.3-q.random()*.6,q.uniform(1.6,2.6),q.uniform(2.,2.8),.05) for a in range(0,360,int(max(18,190/r_)))];[sg(B,tg(r_,a,0),'bas',0,.62,min(3.,r_*.42),1.,.045) for a in range(5,365,int(max(24,170/r_))) if not(creux_ and any(t[0]-9<a<t[1]+9 for t in T))]
        for a in(az((60,-10)),az((60,40)) if i!=2 else 80,20): sg(B,tg(r_,a,0),('brumal','nordal','iso')[int(a)%3],0,h*.78,min(4.,r_*.55),min(1.,r_*.14),.06)
        a=a0-40;f=lambda c,z,a=a:(c*math.cos(rad(a)),c*math.sin(rad(a)),z);B.tuyau([f(r_-.1,.9),f(r_+1.2,.9),f(r_+1.2,.35),f(r_+3.4,.35)],.16,PE,ROUGE,10);B.tuyau([f(r_+.25,.4,a-14),f(r_+.25,h+.7,a-14),f(r_-1.6,h+.7,a-14),f(r_-1.6,h,a-14)],.11,PE,JAUNE,9);cercle(B,.24,1.4,.025,ROUGE,x=f(r_+.8,0)[0],y=f(r_+.8,0)[1]);B.tour((*f(r_*.55,0,a0+100)[:2],h),[(.4,0),(.4,.35),(.48,.35),(.48,.42),(0,.48)],PE,14,GRIS)
    kt(B,('tf_caisse_g','tf_caisse_p','tf_planches','tf_caisse_p','tf_caisse_g')[i-1],-r_*.42,r_*.45,h+.02,20*i)
    if r_>6: kt(B,'tf_bidons_uses',r_*.3,-r_*.62,h+.02,0)
    if nx:
        d=math.dist((u,v),nx[:2]);g=rad(az(nx));dh=(nx[3]+e['cuve_%d'%(i+1)])-(h+e['cuve_%d'%i]);l=d-r_-nx[2]+.3;c,s=math.cos(g),math.sin(g);p=(c*(r_-.12),s*(r_-.12),h+.02);t,o=((r_-.12)+l*.5,'')
        if dh>0: B.escalier(p,(c,s),l,dh,1.4,JAUNE,SOMBRE,dessous=False)
        else: p2=(c*(r_-.12+l),s*(r_-.12+l),h+.02+dh);B.escalier(p2,(-c,-s),l,-dh,1.4,JAUNE,SOMBRE,dessous=False)
        x,y=c*t,s*t;B.boite(sols(x,y,0,math.degrees(g)),-.14,.14,-.6,.6,-1.6-e['cuve_%d'%i],h+dh*.5-.2,PE,"xXyY",JAUNE);B.bloc(sols(x,y,0,math.degrees(g)),-.14,.14,-.6,.6,-3.,h+dh*.5-.2,"xXyY")
# ---------- 6. la tour de distillation ----------
def long_(B,x,y,z1,z0,q,t):
    n=max(1,round((z1-z0)/1.4)) if B.pres else 1;B.tube([(x,y,z1+(z0-z1)*i/n) for i in range(n+1)],q,PE,10 if B.pres else 6,t);B.loin or [B.tube([(x,y,z),(x,y,z+.07)],q*1.4,PE,10,SOMBRE,True) for z in np.arange(z0+1.2,z1,3.1)]
def tour_(B):
    E,p,K=5.2,4.2,6;C=[(x*4.9,y*3.85) for x in(-1,1) for y in(-1,1)];z=lambda k:.1+p*k
    B.boite(SOL,-5.8,5.8,-6.1,6.1,-1.4,.1,MB,"xXyYZ",ch=.03);B.bloc(SOL,-5.8,5.8,-6.1,6.1,-1.4,.1);[B.boite(SOL,x-.17,x+.17,y-.17,y+.17,.1,z(K)+(.9 if x*y>0 else 0),PE,"xXyYZ",ROUGE) for x,y in C];[B.bloc(SOL,x-.17,x+.17,y-.17,y+.17,.1,z(K),"xXyY") for x,y in C];r_=1.45;virole(B,r_,.4,31.,BW,24,rangs=10);dome(B,r_,31.,.9,BW,24);[virole(B,r_+.02,a,b_,OT,24,bute=False,rangs=1) for a,b_ in((6.,8.),(15.,16.2),(24.,26.))];B.tour((0,0,.1),[(1.9,0),(1.9,.3),(r_,.5)],MB,20 if B.pres else 10)
    for k in range(1,K+1):
        R_=[(-5.2,5.2,-4.,4.),(1.9,5.2,-5.6,-4.),(-5.2,-1.9,4.,5.6)]+([(-5.2,-3.2,-5.6,-4.),(3.2,5.2,4.,5.6)] if k<K else []);ou=[(1.8,2.,-5.6,-4.),(-2.,-1.8,4.,5.6),(-3.3,-3.1,-5.6,-4.),(3.1,3.3,4.,5.6)]
        plate(B,z(k),R_,[(-1.7,1.7,-1.7,1.7)],ou+([(5.0,5.4,-.8,.8),(-5.4,-5.0,-.8,.8)] if k==1 else []),LM if k%2 else GR)
    for k in range(K):
        for s in(1,-1): B.escalier((s*(-4.2 if k==0 else -3.2),-4.8*s,z(k)),(s,0),(6.1 if k==0 else 5.1),p,1.45,JAUNE if s>0 else ORANGE,SOMBRE,dessous=k==0)
    if not B.loin:
        for k in range(K):
            for s in(-1,1): B.corn((s*4.9,-3.85,z(k)+.1),(s*4.9,3.85,z(k+1)-.2),(1,0,0),.11,PE,ROUGE);k%2 and B.corn((s*4.9,3.85,z(k)+.1),(s*4.9,-3.85,z(k+1)-.2),(1,0,0),.11,PE,ROUGE)
        [cercle(B,r_+.06,a,.05,SOMBRE) for a in np.arange(3.,31.,3.4)];B.tuyau([(0,-1.4,30.),(0,-2.6,30.),(0,-2.6,28.6)],.22,PE,JAUNE,10);long_(B,0,-2.6,28.6,.4,.22,JAUNE);B.tuyau([(1.4,.4,20.),(2.7,.4,20.),(2.7,.4,18.8)],.17,PE,BLEU,10);long_(B,2.7,.4,18.8,3.8,.17,BLEU);B.tuyau([(2.7,.4,3.8),(2.7,.4,3.),(4.6,.4,3.),(4.6,.4,.3)],.17,PE,BLEU,10);B.tuyau([(-1.4,.6,26.),(-2.5,.6,26.),(-2.5,.6,25.)],.15,PE,VERT,10);long_(B,-2.5,.6,25.,10.2,.15,VERT);B.tuyau([(-2.5,.6,10.2),(-2.5,.6,9.2),(-2.5,3.2,9.2),(-2.5,3.2,8.4)],.15,PE,VERT,10);long_(B,-2.5,3.2,8.4,.3,.15,VERT);B.tuyau([(0,0,31.8),(0,0,33.4),(1.2,0,33.4)],.18,PE,GRIS,9);[sg(B,tg(r_,a,0),'coule',0,h,1.5,2.4,.05) for a,h in((-90,28.),(-20,22.),(80,28.),(200,18.),(140,11.),(-60,4.),(40,5.))];sg(B,tg(r_,-45,0),'f4',0,7.,.9,dz=.05);e=R((0,-5.66,z(3)+.55),(1,0,0),(0,0,1));B.boite(e,2.1,5.1,-.4,.4,-.03,0,PE,"xXyYzZ",BLEU);sg(B,e,'n12',3.6,0,1.3,dz=.01)
    for n,x,y,k,a in(('br_echangeur',2.6 if 0 else 0,3.1,0,0),('tf_caisse_g',3.6,-2.8,1,10),('br_pompe',-3.2,2.6,1,90),('tf_caisse_p',-4.,-2.6,2,30),('tf_bidons_bleus',3.4,2.4,2,0),('tf_caisse_g',-3.6,2.6,3,8),('tf_caisse_p',3.8,-2.4,4,0),('tf_bidons_uses',-3.4,-2.8,4,0),('tf_caisse_g',3.9,-.6,5,85),('tf_caisse_p',-3.6,.2,6,0),('tf_caisse_g',3.4,-2.6,6,60)): kt(B,n,x,y,z(k),a)
    [B.lampe(x,0,z(k)-.15,z(k)-.8,ROUGE,1.8,.2,8.) for k,x in((1,-3.),(2,3.4),(3,-3.),(4,3.4))]
# ---------- 7. la station de pompage ----------
def pompes(B):
    X,Y,z0,ht=7.,5.,.15,4.1;n='entrepot_br_pompes';T=dict(s=[(1.6,3.8,1.1,2.6),(5.6,8.8,z0,3.1),(10.4,12.6,1.1,2.6)],n=[(2.2,3.4,z0,2.4),(5.,7.2,1.1,2.6),(9.6,11.8,1.1,2.6)],e=[(1.4,3.6,1.1,2.6),(6.4,8.6,1.1,2.6)],w=[(2.,4.2,1.1,2.6),(6.,7.2,z0,2.4)]);r=env(B,X,Y,[(z0,1.05,MQ,MC,'plat',.28),(1.05,ht+.95,YL,MC,'plat',.28)],T,z0,[T['s'][0],T['n'][1],T['e'][1],T['w'][0]],5,BLEU);B.dalle(-X+.02,-Y+.02,X-.02,Y-.02,z0,MS,1.4);B.dedans.append((-X,-Y,X,Y,-.2,ht))
    plancher(B,-X+.28,X-.28,-Y+.28,Y-.28,ht,.26,MB,0,MB,0,trous=[(.2,4.8,3.05,4.68)],bords="");B.escalier((4.8,3.86,z0),(-1,0),4.6,ht-z0,1.45,JAUNE,SOMBRE);garde(B,[(1.2,4.6,ht),(1.2,3.2,ht)][::-1],1.05,JAUNE) if 0 else None;garde(B,[(.2,3.05,ht),(4.8,3.05,ht),(4.8,4.65,ht)],1.05,JAUNE);[B.boite(r[c],-.06,2*(X if c in'sn' else Y)+.06,ht+.92,ht+1.08,-.36,.08,MB,"xXyYzZ",ch=.02) for c in'snew'];[B.boite(r[c],w[0]-.1,w[1]+.1,w[2]-.1,w[2],-.02,.12,MB,"xXyYZ") for c in'snew' for w in T[c] if w[2]>1]
    for x,y,a in((-4.6,-2.4,90),(-4.6,1.4,90),(4.6,-2.6,-90)): kt(B,'br_pompe',x,y,z0,a)
    B.loin or [B.tuyau([(-6.6,-3.6+i*.4,3.4-i*.02),(6.6,-3.6+i*.4,3.4-i*.02)],.12,PE,c,8) for i,c in enumerate((ROUGE,JAUNE,BLEU))];pupitre(B,.4,.4,z0,0);casiers(B,-3.6,4.5,z0,0,3,VERT);kt(B,'tf_caisse_g',-1.4,-1.4,z0,20);kt(B,'tf_caisse_g',-3.6,1.6,ht,15);kt(B,'br_cuve_v',4.,-1.6,ht,0);kt(B,'tf_planches',-3.4,-2.8,ht,70);[B.lampe(x,-1.,ht-.2,3.2,BLEU,2.2,.24,9.) for x in(-3.4,3.4)]
    [seuil(B,r[c],a,b_,z0) for c,a,b_ in(('s',5.6,8.8),('n',2.2,3.4),('w',6.,7.2))];batt(n,4.8,5.,z0,180);batt(n,-7.,-1.,z0,-90);sg(B,r['s'],'atelier',7.2,3.75,2.8,.6,.02);sg(B,r['e'],'danger',5.,3.4,.8,dz=.02);B.escalier((-8.05,-7.4,-.05),(0,1),5.4,ht+1.0,1.45,JAUNE,SOMBRE);plate(B,ht+.95,[(-8.8,-7.02,-2.,.2)],(),[(-8.8,-7.3,-2.1,-1.9),(-7.1,-6.9,-1.8,0.)]);B.boite(SOL,-6.7,-6.1,-1.7,-.1,ht,ht+.5,MB,"xXyYZ");B.bloc(SOL,-6.7,-6.1,-1.7,-.1,ht,ht+.5);[B.poteau(-8.5,y,-1.2,ht+.8,"x",.12,.1,SOMBRE) for y in(-1.9,.1)]
# ---------- 8. le bassin ----------
def bassin(B):
    r_,zb,ze=10.,-2.2,-1.45;n=40 if B.pres else 20;virole(B,r_,zb-.2,.95,BB,n,[(80,100,.05,1.),(260,280,.05,1.)],None,bute=True);virole(B,r_-.35,zb-.2,.95,BB,n,(),None,bute=False,rangs=1) if 0 else None;ang=np.linspace(0,360,n+1);op=[(-90,1.),(90,1.),(0,1.1),(180,1.1)];lib=lambda a:not any(abs((a-g+180)%360-180)*rad(1)*r_<w+.2 for g,w in op)
    for a,b_ in zip(ang,ang[1:]):
        P=lambda c,g,z:V3(c*math.cos(rad(g)),c*math.sin(rad(g)),z);ii=r_-.38;h=.95 if lib((a+b_)/2) else .06;quad(B,[P(ii,b_,zb-.1),P(ii,a,zb-.1),P(ii,a,h),P(ii,b_,h)],P(-1,(a+b_)/2,0),BB,bute=True);quad(B,[P(ii,a,h),P(r_+.06,a,h),P(r_+.06,b_,h),P(ii,b_,h)],(0,0,1),MB,bute=True);h<.5 and None
        quad(B,[P(0.4,a,zb),P(ii,a,zb),P(ii,b_,zb),P(.4,b_,zb)],(0,0,1),MS,bute=True);quad(B,[P(1.3,a,ze),P(ii,a,ze),P(ii,b_,ze),P(1.3,b_,ze)],(0,0,1),EA)
    B.tube([(0,0,zb-.2),(0,0,1.0)],1.3,BB,20 if B.pres else 10);B.bloc(SOL,-1.05,1.05,-1.05,1.05,zb,1.0);plate(B,1.1,[(-11.2,11.2,-.75,.75),(-1.6,1.6,-1.6,1.6)],(),[(-11.3,-11.1,-.75,.75),(11.1,11.3,-.75,.75)]);[B.escalier((s*13.,0,-.15),(-s,0),1.8,1.25,1.4,JAUNE,SOMBRE,dessous=False) for s in(-1,1)];[marches(B,(0,s*(r_-.4-3.4),zb),(0,s),3.4,-zb+.06,1.8,MB,MB) for s in(-1,1)];[seuil(B,R((0,s*r_,0),(-s,0,0),(0,0,1)),-1.,1.,.06,1.2) for s in(-1,1)]
    if not B.loin: [sg(B,tg(r_,a,0),'coule',0,.45,1.6,.9,.02) for a in range(20,360,24) if lib(a)];B.tuyau([(3.,-1.,1.5),(3.,-3.,1.5),(3.,-3.,ze+.3)],.13,PE,BLEU,9);B.tuyau([(-4.,1.,1.4),(-4.,3.4,1.4),(-4.,3.4,ze+.3)],.13,PE,ORANGE,9);cercle(B,r_-.6,ze+.05,.05,ORANGE);B.boite(SOL,-1.,1.,-.5 if 0 else .85,1.5,1.1,2.3,PE,"xXyYzZ",VERT,ch=.03)
    B.bloc(SOL,-1.,1.,.85,1.5,1.1,2.3);sg(B,R((-7,-.82,.9),(1,0,0),(0,0,1)),'raies',0,0,5.,.18,.01)
def cheminee(B,H,ra0,nb,g):
    ra=lambda z:ra0-(ra0*.42)*z/H;n=28;c=ra0+.7;B.boite(SOL,-c,c,-c,c,-1.4,1.6,MQ,"xXyYZ");B.boite(SOL,-c-.12,c+.12,-c-.12,c+.12,1.6,1.85,MB,"xXyYzZ",ch=.03);B.bloc(SOL,-c,c,-c,c,-1.4,1.85);Z=np.linspace(1.85,H,nb*2+2);k0=nb*2+1-nb-1
    for i,(a,b_) in enumerate(zip(Z,Z[1:])): B.tube([(0,0,a),(0,0,(a+b_)/2),(0,0,b_)],[ra(a),ra((a+b_)/2),ra(b_)],(MQ if g!=1 else BB) if i<k0 else (RG if (i-k0)%2==0 else BW),n if B.pres else 14,0);B.loin or B.tube([(0,0,b_-.1),(0,0,b_+.1)],ra(b_)+.06,MB,n if B.pres else 12)
    B.tube([(0,0,H-.4),(0,0,H+.25)],ra(H)+.14,MB,n if B.pres else 12);B.tri("ind_noir",[(ra(H)*math.cos(a),ra(H)*math.sin(a),H+.2) for a in np.linspace(0,6.283,13)[:-1]],(0,0,1),np.zeros((12,2)));[B.bute([(ra0*math.cos(a),ra0*math.sin(a),1.8),(ra0*math.cos(b_),ra0*math.sin(b_),1.8),(ra(H)*math.cos(b_),ra(H)*math.sin(b_),H),(ra(H)*math.cos(a),ra(H)*math.sin(a),H)]) for a,b_ in[(i*math.pi/4,(i+1)*math.pi/4) for i in range(8)]]
    if B.loin: return
    for z in(H*.45,H*.8): cercle(B,ra(z)+.75,z,.04,JAUNE);cercle(B,ra(z)+.75,z+1.05,.03,JAUNE);cercle(B,ra(z)+.75,z+.55,.025,JAUNE);[B.tri(LM,[(q*math.cos(a),q*math.sin(a),z) for q,a in((ra(z),a0),(ra(z)+.8,a0),(ra(z)+.8,a0+.2618),(ra(z),a0+.2618))],(0,0,1),[(0,0),(1,0),(1,1),(0,1)],0,[(0,1,2),(0,2,3)]) for a0 in np.arange(0,6.2,.2618)]
    a=-math.pi/2;[B.tube([(x,-ra(2)-.16,1.9),(x,-ra(H-1)-.16,H-1.)],.03,PE,5,SOMBRE) for x in(-.2,.2)];B.pres and [B.tube([(-.2,-ra(z)-.16,z),(.2,-ra(z)-.16,z)],.016,PE,4,SOMBRE) for z in np.arange(2.2,H-1,.42)];[sg(B,tg(ra(z),a,0),'coule',0,z,1.6,2.8,.06) for z,a in((H*.3,-70),(H*.5,20),(H*.66,140),(H*.88,-120))];[habille(B,R(q.p(0,0,0),q.x,q.y,q.z) if 0 else R((q.p(-c,0,0)),q.x,q.y,q.z),2*c,(),g*3+i,1.4) for i,q in enumerate(fr4(2*c,2*c))]
    q=ra(3.);B.tube([(q-.2,0,3.4),(q+2.,0,3.4),(q+2.6,0,2.8),(q+2.6,0,-.4)],.55,MT,14);B.bloc(SOL,q+2.1,q+3.1,-.5,.5,-.5,4.)
# ---------- 9. les tuyaux geants, le pont, les portiques ----------
def tuyau_a(B): gros(B,[(u,v,z+1.72) for u,v,z in PB.TA],1.75,OT,MT,((9.,12.2,-35,70),(22.,25.2,128,218),(33.2,36.,-35,60)))
def tuyau_b(B): gros(B,[(u,v,z+1.72) for u,v,z in PB.TB],1.75,CI,MT,((11.,14.,128,218),(26.4,29.6,-35,70),(41.,43.6,120,218)))
LIGN=((-.62,.0,.2,ROUGE),(-1.25,.05,.28,BLEU),(-1.95,.0,.24,JAUNE),(-2.65,.1,.34,CREME),(-3.35,0.,.18,VERT))
def pont(B):
    L_,z=17.,5.7;r=SOL;x0,x1=-L_/2,L_/2
    plate(B,z,[(x0-1.6,x1+1.6,.3,2.)],(),[(x0-1.6,x0-.2,1.9,2.1),(x1+.2,x1+1.6,.2,.4)]);B.escalier((x0-.9,2.+8.,-.2),(0,-1),8.,z+.2,1.35,JAUNE,SOMBRE);B.escalier((x1+.9,.3-8.,-.2) if 0 else (x1+.9,.3-7.8,-.2),(0,1),7.8,z+.2,1.35,JAUNE,SOMBRE)
    for x in(x0,x1):
        for y in(-3.7,.1,2.1): B.boite(SOL,x-.16,x+.16,y-.16,y+.16,-1.6,z+(1.5 if y<1 else -.14),PE,"xXyYZ",ORANGE);B.bloc(SOL,x-.16,x+.16,y-.16,y+.16,-1.6,z);B.boite(SOL,x-.5,x+.5,y-.5,y+.5,-1.6,.25,MB,"xXyYZ",ch=.03);B.bloc(SOL,x-.5,x+.5,y-.5,y+.5,-1.6,.25)
        B.boite(SOL,x-.14,x+.14,-3.9,2.2,z-.42,z-.14,PE,"xXyYzZ",ORANGE)
    for y in(-3.9,.12): B.barre((x0,y,z-.1),(x1,y,z-.1),(0,0,1),.16,.24,PE,ORANGE);B.barre((x0,y,z+1.4),(x1,y,z+1.4),(0,0,1),.12,.16,PE,ORANGE);B.loin or [B.corn((x0+L_*i/8,y,z if i%2 else z+1.4),(x0+L_*(i+1)/8,y,z+1.4 if i%2 else z),(0,1,0),.10,PE,ORANGE) for i in range(8)]
    for y,dz,q,t in LIGN: B.tuyau([(x0-2.6,y,-.3),(x0-2.6,y,z+.45+dz),(x1+1.2+y*.0,y,z+.45+dz),(x1+1.2,y,-.3)],q,PE,t,12 if B.pres else 6,bute=False)
    [B.bloc(SOL,x-.35,x+.35,-3.7,-.4,-.5,z+.4) for x in(x0-2.6,x1+1.2)];B.loin or [(lambda e:(B.boite(e,-2.6,2.6,-.42,.42,-.05,0,PE,"xXyYzZ",BLEU),sg(B,e,'nom',0,0,5.,.6,.01),))(R((0,y,z+.7),(s,0,0),(0,0,1))) for y,s in((-4.05,1),(2.12,-1))]
def rack_(B):
    P=PB.RK;H=PB.HR
    for k,(a,b_) in enumerate(zip(P,P[1:])):
        d=math.dist(a,b_);g=math.degrees(math.atan2(b_[1]-a[1],b_[0]-a[0]));n=max(2,round(d/8.5));r=sols(a[0],a[1],0,g)
        for i in range(n+1):
            if k and i==0: continue
            s=d*i/n
            for y in(-1.9,1.9): B.boite(r,s-.13,s+.13,y-.13,y+.13,-3.4,H+.9,PE,"xXyYZ",(ROUGE,JAUNE)[k%2]);B.bloc(r,s-.13,s+.13,y-.13,y+.13,-3.4,H-.1);B.boite(r,s-.42,s+.42,y-.42,y+.42,-3.4,.35,MB,"xXyYZ",ch=.03);B.bloc(r,s-.42,s+.42,y-.42,y+.42,-3.4,.35)
            for z in(H-.35,H+.7): B.boite(r,s-.1,s+.1,-2.05,2.05,z,z+.22,PE,"xXyYzZ",(ROUGE,JAUNE)[k%2])
            B.loin or(B.corn(r.p(s,-1.9,.6),r.p(s,1.9,H-.5),r.x,.09,PE,SOMBRE),B.corn(r.p(s,1.9,.6),r.p(s,-1.9,H-.5),r.x,.09,PE,SOMBRE))
        # chemin de service au milieu, coude aux noeuds
        B.boite(r,0 if k else -.6,d+(.6 if k==len(P)-2 else 0),-.65,.65,H-.12,H,LM,"xXyYzZ");B.bloc(r,0 if k else -.6,d+(.6 if k==len(P)-2 else 0),-.65,.65,H-.14,H);tr=(5.,6.6) if k==2 else None
        for s in(-1,1):
            seg=[(.9 if k else -.6,d-.9 if k<len(P)-2 else d+.6)]
            if k==0 and s<0: seg=[(.75,d-.9)]
            if k==2 and s<0: seg=[(.9,8.),(9.5,d-.9)]
            if k==len(P)-2 and s>0: seg=[(.9,d-1.0)]
            [garde(B,[r.p(x0,s*.62,H),r.p(x1,s*.62,H)],1.05,JAUNE) for x0,x1 in seg]
        for y,q,t in((-1.65,.17,ROUGE),(-1.05,.22,BLEU),(1.05,.26,CREME),(1.68,.18,VERT)): B.tube([r.p(-.3 if k else 0,y,H+.12+q),r.p(d+.3,y,H+.12+q)],q,PE,12 if B.pres else 6,t);B.pres and [B.tube([r.p(x,y,H+.12+q),r.p(x+.09,y,H+.12+q)],q*1.4,PE,10,SOMBRE,True) for x in np.arange(3.,d,6.)]
        B.tube([r.p(0,.3,H-.75),r.p(d,.3,H-.75)],.3,MT,14 if B.pres else 6);B.tube([r.p(0,-.6,H-.62),r.p(d,-.6,H-.62)],.16,PE,10 if B.pres else 5,ORANGE)
        if k and not B.loin: B.tour((a[0],a[1],H-.12),[(0,0),(1.5,0),(1.5,.125),(0,.125)],LM,16)
        if k: B.bloc(SOL,a[0]-1.,a[0]+1.,a[1]-1.,a[1]+1.,H-.14,H)
    # acces : bout ouest, milieu (3e travee), bout est vers la tour de distillation
    a,b_=P[0],P[1];g=math.atan2(b_[1]-a[1],b_[0]-a[0]);c,s=math.cos(g),math.sin(g);B.escalier((a[0]+s*10.05,a[1]-c*10.05,-2.35),(-s,c),9.4,H+2.35,1.3,JAUNE,SOMBRE);garde(B,[(a[0]-c*.6+s*.6,a[1]-s*.6-c*.6,H),(a[0]-c*.6-s*.6,a[1]-s*.6+c*.6,H)],1.05,JAUNE);a,b_=P[2],P[3];g=math.atan2(b_[1]-a[1],b_[0]-a[0]);c,s=math.cos(g),math.sin(g);q=(a[0]+c*8.75+s*.65,a[1]+s*8.75-c*.65);B.escalier((q[0]+s*7.4,q[1]-c*7.4,-.1),(-s,c),7.4,H+.1,1.35,JAUNE,SOMBRE)
_DA=np.load(D+'donnees/dalles_br.npz')
def dalle_(k):
    """the real slabs: triangles laid along the ground by sols_br.py, worn edges, stains"""
    T=_DA['T_'+k];E_=_DA['B_'+k]
    def f(B):
        if B.loin: quad(B,[(0,0,-1.6),(.5,0,-1.6),(.5,.5,-1.6),(0,.5,-1.6)],(0,0,1),MB);return
        P,X=np.unique(np.round(T.reshape(-1,3),3),axis=0,return_inverse=True);X=X.reshape(-1,3);N=np.zeros_like(P);w=np.cross(P[X[:,1]]-P[X[:,0]],P[X[:,2]]-P[X[:,0]]);[np.add.at(N,X[:,i],w) for i in range(3)];N/=np.linalg.norm(N,axis=1)[:,None]+1e-12;a=.14 if k in'ad' else 0.;c,s=math.cos(a),math.sin(a);U_=np.stack([P[:,0]*c+P[:,1]*s,-P[:,0]*s+P[:,1]*c],1)/COTE[MB];B.tri(MB,P,N,U_,0,[tuple(x) for x in X])
        for a_,b_ in E_: d=b_-a_;l=math.hypot(d[0],d[1])+1e-9;n=(d[1]/l,-d[0]/l,0);g=V3(*n)*.05;quad(B,[a_,b_,b_+g-V3(0,0,.22),a_+g-V3(0,0,.22)],n,MB)
        if B.pres:
            q=random.Random(5+ord(k));G_=T.mean(1);ar=np.linalg.norm(w,axis=1)
            for i in range(int(len(T)/26)):
                j=q.randrange(len(T))
                if abs(np.cross(T[j][1]-T[j][0],T[j][2]-T[j][0])[2])<.9: continue
                n=N3(np.cross(T[j][1]-T[j][0],T[j][2]-T[j][0]));n=n if n[2]>0 else -n;an=q.uniform(0,6.28);d=N3(np.cross(n,V3(-math.sin(an),math.cos(an),0)));m,w_,h_=(('tache',2.2,1.9),('tache',1.3,1.1),('bas',2.6,1.2),('pneus',3.4,1.1))[i%4]
                p=np.array([G_[j]+d*x+N3(np.cross(n,d))*y for x in(-w_/2,w_/2) for y in(-h_/2,h_/2)])
                if min(np.hypot(*(G_[:,:2]-v[:2]).T).min() for v in p)>.75: continue
                sg(B,R(G_[j],tuple(d),tuple(N3(np.cross(n,d)))),m,0,0,w_,h_,.022)
    return f
def rails_(B):
    Q=_DA['rail'];d=N3(V3(*(Q[1]-Q[0])));g=V3(-d[1],d[0],0);g=N3(g)
    if B.loin: quad(B,[tuple(Q[0]+g*s-V3(0,0,1.)) for s in(-.1,.1)]+[tuple(Q[1]+g*s-V3(0,0,1.)) for s in(.1,-.1)],(0,0,1),MB);return
    L_=len(Q)-1;z=lambda s:np.array([np.interp(s,range(L_+1),Q[:,i]) for i in range(3)])
    if B.pres:
        for s in np.arange(.3,L_,.66): B.boite(R(z(s),tuple(g),(0,0,1)),-1.2,1.2,-.12,.09,-.12,.12,W_ if int(s*3)%7 else MB,"xXYzZ")
    for s in(-1,1): 
        for a,b_ in zip(np.arange(0,L_-1,3.),np.append(np.arange(3.,L_-1,3.),L_)): p,q=z(a)+g*s*.72+V3(0,0,.14),z(b_)+g*s*.72+V3(0,0,.14);B.barre(p,q,(0,0,1),.07,.14,PE,GRIS);B.bute([tuple(p+g*.08+V3(0,0,.06)),tuple(p-g*.08+V3(0,0,.06)),tuple(q-g*.08+V3(0,0,.06)),tuple(q+g*.08+V3(0,0,.06))]);B.bute([tuple(q+g*.08+V3(0,0,.06)),tuple(q-g*.08+V3(0,0,.06)),tuple(p-g*.08+V3(0,0,.06)),tuple(p+g*.08+V3(0,0,.06))])
    for s in(0,L_): r=R(z(s),tuple(g),(0,0,1));B.boite(r,-1.3,1.3,.7,1.25,-.25,.25,PE,"xXyYzZ",ROUGE);[B.boite(r,x-.12,x+.12,-.4,1.25,-.14,.14,PE,"xXyYzZ",SOMBRE) for x in(-.8,.8)];B.bloc(r,-1.3,1.3,0,1.25,-.25,.25);sg(B,R(z(s)+(d if s else -d)*0,tuple(g),(0,0,1)),'raies',0,.97,2.5,.4,.26);sg(B,R(z(s),tuple(-g),(0,0,1)),'raies',0,.97,2.5,.4,.26)
F.update({'entrepot_br_dalle_'+k:dalle_(k) for k in'abcdef'},entrepot_br_rails=rails_) if 0 else None
F={'entrepot_br_halle':halle,'entrepot_br_bureaux':bureaux,'entrepot_br_chaufferie':chaufferie,'entrepot_br_quai':quai,**{'entrepot_br_cuve_%d'%i:(lambda B,i=i:cuve(B,i)) for i in range(1,6)},'entrepot_br_tour':tour_,'entrepot_br_pompes':pompes,'entrepot_br_bassin':bassin,'cheminee_br_a':lambda B:cheminee(B,46.,2.2,4,0),'cheminee_br_b':lambda B:cheminee(B,37.,1.9,3,1),'cheminee_br_c':lambda B:cheminee(B,30.,1.7,3,2),'entrepot_br_tuyau_a':tuyau_a,'entrepot_br_tuyau_b':tuyau_b,'entrepot_br_pont':pont,'entrepot_br_rack':rack_}
F.update({'entrepot_br_dalle_'+k:dalle_(k) for k in'abcdef'},entrepot_br_rails=rails_)
if __name__=='__main__':
    vite='vite' in sys.argv;N=[a for a in sys.argv[1:] if a!='vite'] or list(F)
    for n in N:
        try:
            BATT.pop(n,None);P=Paquet();fab(P,n,F[n],5 if vite else 14);n in BATT and P.assets[n].update(battants=BATT[n][:len(BATT[n])//3 or 1]);n in BATT and fab(P,'tf_porte',KIT['tf_porte'],8);ecrit(P,n)
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-700:],flush=True)
