"""kit_vd.py : avions, vehicules et objets de VENT-DEBOUT, tous inventes. x : l'avant, z = 0 : le sol.  py.sh kit_vd.py [vite] [noms] -> pret/vd_kit.json/.bin (vd_essai si des noms sont donnes)"""
from lib_vd import *
BLC_=CR['blanc'];BU=lambda r,*q:r
# ---------- le gros avion-cargo, casse en trois, ventre au sol : on y entre ----------
RC=2.15;ZC=1.95
def _coulc(i,j,n=24): return BL_ if n*.28<j<n*.72 else ORANGE if n*.22<j<n*.78 else CIELP
def plancher(B,x0,x1,w,z=.34): bx(B,SOL,x0,x1,-w,w,z-.12,z,LM if B.pres else PE,"xXyYZ",GRIS if not B.pres else 0,True)
def membrures(B,X,r_=RC-.1,z=ZC): B.pres and [B.tube([(x,math.sin(a)*r_,z-math.cos(a)*r_) for a in np.linspace(.75,5.53,15)],.045,PE,4,VTENDRE) for x in X]
def dechire(B,x,s=1,g=0):
    """torn metal round a broken end"""
    if not B.pres: return
    q=random.Random(g+5)
    for k in range(22): a=2*math.pi*k/22;l=q.uniform(.12,.6)*s;c=lambda a_,d_,r_:(x+d_,math.sin(a_)*r_,ZC-math.cos(a_)*r_);N=(0,math.sin(a),-math.cos(a));feuille(B,[c(a-.13,0,RC-.02),c(a+.15,0,RC-.02),c(a+.02+q.uniform(-.06,.06),l,RC-.02+q.uniform(-.25,.2))],N,PE,(BL_,CIELP,GRIS)[k%3],False,GRIS)
def cargo_nez(B):
    ST=[(-5.2,RC,RC,ZC),(-3.4,RC,RC,ZC),(-1.6,RC,RC,ZC),(.2,RC,RC,ZC),(1.8,2.05,2.05,ZC),(3.2,1.72,1.7,ZC-.12),(4.5,1.15,1.1,ZC-.32),(5.3,.55,.5,ZC-.5),(5.6,.05,.05,ZC-.55)];T={(1,j) for j in range(2,7)};coque(B,ST,24,_coulc,T,.09,CREME,True,None,(0,0));plancher(B,-5.2,3.,1.45);bx(B,SOL,-3.2,-1.8,2.0,2.75,-.3,.17,W_,'xXyYZ',0,True,'x');bx(B,SOL,-5.95,-5.2,-1.1,1.1,-.3,.17,W_,'xXyYZ',0,True);membrures(B,(-4.3,-.7,1.));dechire(B,-5.2,-1,1)
    for s in(-1,1):       # the windows of the cockpit
        for (x0,y0,z0),(x1,y1,z1) in(((2.2,1.93,2.55),(3.2,1.62,2.55)),((3.3,1.56,2.5),(4.,1.12,2.45))): Q=[(x0,s*y0,z0),(x1,s*y1,z1),(x1-.25,s*y1*.72,z1+.72),(x0-.1,s*y0*.74,z0+.86)];n=np.cross(V3(*Q[1])-V3(*Q[0]),V3(*Q[3])-V3(*Q[0]))*s;quad(B,[tuple(V3(*q)+n/np.linalg.norm(n)*.05) for q in Q],tuple(n),PE,NOIR);B.loin or quad(B,[tuple(V3(*q)+n/np.linalg.norm(n)*.07) for q in Q],tuple(n),VE)
        B.loin or sn(B,R((-.8,s*(RC+.02),2.2),(-s,0,0),(0,0,1)),'im0',0,0,2.7,None,.03)
    if B.pres: bureau(B,2.55,.0,.34,90,SOMBRE);[(bx(B,sols(1.2,y,.34,0),-.28,.28,-.26,.26,0,.46,'ind_toile',"xXyYZ",ROUGE,True),bx(B,sols(1.2,y,.34,0),-.3,-.2,-.26,.26,.46,1.15,'ind_toile',"xXyYZ",ROUGE)) for y in(-.75,.75)];cartons(B,-3.7,1.,.34,20,0);B.lampes.append((-2.,0,3.5,(1.9,1.7,1.3),6.,False))
def cargo_corps(B):
    ST=[(x,RC,RC,ZC) for x in(-6.4,-4.6,-2.8,-1.,.8,2.6,4.4,6.4)];coque(B,ST,24,_coulc,{(5,j) for j in range(2,7)}|{(1,j) for j in range(16,21)},.09,CREME,True,None,(0,0));plancher(B,-6.4,6.4,1.45);[bx(B,SOL,a,a+1.4,min(s_*2.0,s_*2.75),max(s_*2.0,s_*2.75),-.3,.17,W_,'xXyYZ',0,True,'x') for a,s_ in((2.8,1),(-4.4,-1))];membrures(B,(-5.5,-1.9,0.,1.8,5.4));dechire(B,-6.4,-1,2);dechire(B,6.4,1,3)
    for s in(-1,1):
        for x in(-5.6,-2.,-.1,1.8,5.3): B.loin or B.tube([(x,s*(RC-.02)*.985,ZC+.42),(x,s*(RC+.03)*.985,ZC+.42)],.2,PE,10 if B.pres else 6,SOMBRE,True)
        B.loin or sn(B,R((0,s*(RC+.02),1.7),(-s,0,0),(0,0,1)),'cocarde',-1.*s,0,1.5,None,.05)
    if B.pres: [cartons(B,x,y,.34,a,0) for x,y,a in((-3.3,.95,10),(2.1,-1.,80))];[bx(B,sols(x,y,.34,a),-.5,.5,-.42,.42,0,.8,WC,"xXyYZ",0,True) for x,y,a in((.2,1.,5),(4.9,.9,-8))];[B.barre((x,s*1.62,1.0),(x+1.5,s*1.62,1.0),(0,0,1),.36,.05,'ind_toile',ROUGE) for x,s in((-1.2,-1),(-4.8,-1))];B.lampes.append((0,0,3.6,(1.9,1.7,1.3),7.,False))
def cargo_queue(B):
    ST=[(-7.6,.16,.45,3.6),(-6.,.75,.9,3.15),(-4.2,1.35,1.42,2.6),(-2.2,1.85,1.88,2.16),(-.4,2.1,2.1,2.),(1.4,RC,RC,ZC),(3.2,RC,RC,ZC),(5.2,RC,RC,ZC)];ST=ST;coque(B,ST,24,_coulc,{(3,j) for j in(23,0,1,22)}|{(5,j) for j in range(2,7)}|{(2,j) for j in(23,0,1,22)},.09,CREME,True,None,(1,0));plancher(B,-.4,5.2,1.45);bx(B,SOL,3.5,4.9,2.0,2.75,-.3,.17,W_,'xXyYZ',0,True,'x');membrures(B,(.5,2.4,4.2));dechire(B,5.2,1,4)
    quad(B,[(-3.9,-.8,.02),(-.4,-.8,.34),(-.4,.8,.34),(-3.9,.8,.02)],(-.1,0,1),PE,GRIS,bute=True)      # the ramp of the hold
    voilure(B,(-3.4,0,4.0),(-6.6,0,8.4),3.6,1.8,.3,.16,ORANGE,(0,1,0),BL_);[voilure(B,(-4.6,s*.9,3.5),(-6.4,s*5.,3.9),2.4,1.3,.24,.12,BL_,(0,0,1),ORANGE) for s in(-1,1)];B.loin or [sn(B,R((-5.9,s*.1,6.3),(-s,0,0),(0,0,1)),'cocarde',0,0,1.4,None,.06) for s in(-1,1)]
    if B.pres: [bx(B,sols(x,y,.34,a),-.45,.45,-.4,.4,0,.7,WC,"xXyYZ",0,True) for x,y,a in((3.6,1.,12),(3.4,-1.05,-6))];sacs(B,1.9,-1.,.34) if 0 else None;B.lampes.append((2.,0,3.6,(1.9,1.7,1.3),6.,False))
def aile_cassee(B):
    voilure(B,(1.8,-8.4,.45),(.5,8.4,1.75),3.7,2.,.62,.3,BL_,(0,0,1),ORANGE)
    for y in(-3.2,2.2):
        z=1.+y*.07;coque(B,[(-1.4,.2,.2,z),(.4,.62,.62,z),(2.,.66,.66,z),(2.9,.52,.52,z),(3.1,.3,.3,z)],16,lambda i,j:GRIS if i==3 else ORANGE if i<1 else BL_);helice(B,3.1,y,z,1.5,4,SOMBRE,.3+y);bx(B,SOL,.3,1.,y-.3,y+.3,-.3,z-.4,PE,"xXyY",GRIS)
    [bx(B,SOL,-.6,.1,y-.12,y+.12,-.3,.8,WC,"xXyYZ",0,True) for y in(-6.4,5.6)]
# ---------- les petits avions ----------
def patins(B,x,y,r_=.36,zj=1.,xj=None): [roue(B,x,s*y,r_,.2,(xj if xj is not None else x,s*y*.8,zj)) for s in(-1,1)]
def bimoteur(B,c=ROUGE,im='im1'):
    f=lambda i,j:BL_ if 8<=j<=16 and i<8 or 7<j<17 else c;coque(B,[(-5.5,.07,.2,1.95),(-4.2,.28,.34,1.8),(-2.2,.55,.6,1.62),(-.4,.68,.74,1.52),(1.4,.68,.72,1.5),(3.,.55,.55,1.42),(4.4,.32,.32,1.32),(5.1,.1,.1,1.27)],24,f)
    for s in(-1,1):
        voilure(B,(1.6,s*.45,1.2),(.9,s*7.,1.7),2.2,1.2,.3,.14,BL_,(0,0,1),c);y=s*2.5;coque(B,[(-1.4,.1,.12,1.36),(0,.4,.42,1.36),(1.6,.46,.48,1.36),(2.4,.36,.38,1.36)],16,lambda i,j:SOMBRE if i==2 else c);helice(B,2.5,y,1.36,1.,3,SOMBRE,.5+s*.3,JAUNE);voilure(B,(-4.1,s*.15,1.95),(-4.6,s*2.3,2.05),1.3,.8,.14,.08,BL_,(0,0,1),c)
        for q in B.T.values(): pass
        B.loin or [quad(B,[(x,s*.70,1.62),(x+.5,s*.70,1.62),(x+.45,s*.60,1.98),(x+.05,s*.60,1.98)],(0,s,.25),PE,SOMBRE) for x in(-1.2,-.5,.2,.9)];B.loin or quad(B,[(1.9,s*.66,1.62),(2.9,s*.5,1.6),(2.2,s*.3,2.06),(1.75,s*.5,2.1)],(.5,s,.7),VE)
        B.loin or sn(B,R((-2.6,s*.56,1.68),(-s,0,0),(0,0,1)),im,0,0,1.7,None,.03)
    voilure(B,(-3.7,0,2.1),(-5.,0,3.7),1.9,.9,.16,.08,c,(0,1,0),BL_);patins(B,-.1,2.5,.38,1.1);roue(B,3.5,0,.3,.16,(3.4,0,1.2))
def moteur_bi(B,c): pass
def chasseur(B,c=VTENDRE,c2=ORANGE,im='im2'):
    coque(B,[(-4.5,.05,.16,1.7),(-3.2,.24,.34,1.62),(-1.6,.42,.56,1.52),(0,.5,.68,1.48),(1.6,.5,.62,1.46),(3.,.46,.5,1.46),(3.7,.36,.38,1.46)],20 if 0 else 24,lambda i,j:c2 if i>=5 or i==1 else CREME if j<6 or j>18 else c);cockpit(B,-1.2,1.,2.02,.4,.52,c2);helice(B,3.8,0,1.46,1.25,3,SOMBRE,.2,c2)
    for s in(-1,1):
        voilure(B,(1.5,s*.35,1.1),(.7,s*5.,1.5),2.3,1.1,.28,.1,c,(0,0,1),c2);voilure(B,(-3.1,s*.1,1.72),(-3.5,s*1.8,1.76),1.1,.6,.12,.06,c,(0,0,1),c2);B.loin or (sn(B,R((-.5,s*3.2,1.62),(0,s,0),(1,0,0)),'cocarde',0,.3,1.1,None,.05),sn(B,R((-2.1,s*.40,1.6),(-s,0,0),(0,0,1)),im,0,0,1.2,None,.03));B.pres and [B.tube([(3.0-.28*k,s*.46,1.66),(2.9-.28*k,s*.6,1.62)],.045,PE,5,SOMBRE) for k in range(5)]
    voilure(B,(-3.,0,1.85),(-3.9,0,3.0),1.5,.8,.13,.06,c,(0,1,0),c2);patins(B,1.15,1.25,.4,1.2,.95);roue(B,-4.05,0,.16,.1,(-4.,0,1.5))
def biplan(B,c=JAUNE,c2=BLEU):
    coque(B,[(-3.5,.05,.12,1.45),(-2.2,.26,.3,1.36),(-.6,.42,.46,1.3),(.9,.44,.48,1.3),(1.9,.4,.42,1.3),(2.3,.3,.32,1.3)],24,lambda i,j:c2 if i>=3 else c);helice(B,2.45,0,1.3,1.05,2,W_ if 0 else BRUN,.6,ROUGE)
    for s in(-1,1): voilure(B,(1.2,s*.3,1.02),(1.,s*4.2,1.16),1.3,1.2,.14,.1,c,(0,0,1),c2);voilure(B,(1.65,s*.0,2.5),(1.5,s*4.4,2.56),1.35,1.25,.14,.1,c,(0,0,1),c2);B.loin or [B.barre((x,s*y,1.1),(x+.35,s*y,2.5),(0,1,0),.05,.07,PE,c2) for y in(1.5,3.4) for x in(.2,.9)];B.pres and [B.tube([(.6,s*1.5,z0),(.6,s*3.4,z1)],.012,PE,3,GRIS) for z0,z1 in((1.1,2.5),(2.5,1.12))];voilure(B,(-2.3,s*.1,1.5),(-2.5,s*1.5,1.52),.95,.6,.08,.05,c,(0,0,1),c2);B.loin or [B.barre((x,s*.35,1.7),(x+.3,s*.5,2.5),(0,1,0),.05,.06,PE,c2) for x in(.3,1.)]
    voilure(B,(-2.4,0,1.6),(-3.1,0,2.5),1.1,.7,.08,.05,c2,(0,1,0));[B.pres and B.tour((x,0,1.68),[(.26,0),(.3,.08),(.24,.1)],PE,12,BRUN) for x in(-.9,.1)];patins(B,1.05,.8,.36,1.05,.9);roue(B,-3.,0,.14,.1,(-3.,0,1.3))
def ligne(B):
    """a small airliner, its door open at the top of the stairs: a real cabin"""
    r_,z=1.62,2.35;ST=[(-11.,.12,.35,3.1),(-9.2,.75,.85,2.85),(-7.2,1.35,1.38,2.52),(-5.,r_,r_,z),(-3.2,r_,r_,z),(-1.2,r_,r_,z),(1.2,r_,r_,z),(3.4,r_,r_,z),(5.4,r_,r_,z),(6.6,r_,r_,z),(8.4,1.4,1.38,z-.08),(9.9,.85,.8,z-.3),(10.8,.35,.3,z-.45),(11.,.05,.05,z-.5)];f=lambda i,j:VERT if j in(8,9,14,15) else BL_ if 8<=j<=15 else (VERT if i>10 else GRIS)
    coque(B,ST,24,f,{(8,j) for j in range(3,9)}|{(3,j) for j in range(14,20)},.07,CREME,True,None,(1,1));bx(B,SOL,-6.4,8.2,-1.18,1.18,1.25,1.37,PE,"xXyYZz",BLEU,True)
    for s in(-1,1):
        voilure(B,(2.2,s*1.1,1.35),(-1.6,s*11.,2.05),4.,1.6,.42,.18,BL_,(0,0,1),VERT);x=1.9;y=s*4.1;coque(B,[(-2.2,.3,.3,1.35),(-1.,.62,.62,1.3),(1.4,.72,.72,1.3),(2.6,.66,.66,1.3),(2.9,.5,.5,1.3)],16,lambda i,j:GRIS if i==3 else VERT if i else BL_) if 0 else None
        N=Kit(7,B.loin,B.moyen);coque(N,[(-2.2,.25,.25,1.3),(-.8,.55,.55,1.27),(1.6,.62,.62,1.25),(2.6,.5,.52,1.25)],16,lambda i,j:GRIS if i==2 else VERT);helice(N,2.75,0,1.25,1.15,4,SOMBRE,.4,BL_);[B.T.setdefault(k,[]).extend([np.concatenate([A[...,:3]+V3(.6,y,.0),A[...,3:]],-1) for A in v]) for k,v in N.T.items()];B.col.extend([[V3(*(np.asarray(p)+V3(.6,y,0))) for p in t] for t in N.col])
        voilure(B,(-8.6,s*.6,3.2),(-10.2,s*4.,3.35),2.,1.1,.2,.1,BL_,(0,0,1),VERT);B.loin or [B.tube([(q,s*(r_-.03)*.97,2.86),(q,s*(r_+.04)*.97,2.86)],.17,PE,10 if B.pres else 6,SOMBRE,True) for q in np.arange(-6.3 if s>0 else -2.4,(4.8 if s<0 else 8.),1.05)];B.loin or quad(B,[(8.5,s*1.36,2.55),(9.6,s*.95,2.45),(9.2,s*.55,2.98),(8.3,s*.85,3.28)],(.5,s,.6),PE,NOIR);roue(B,-.6,s*3.9,.48,.3,(-.4,s*3.9,1.2));roue(B,-.6,s*4.3,.48,.3);B.loin or sn(B,R((-7.4,s*1.36,2.9),(-s,0,0),(0,0,1)),'im0',0,0,2.2,None,.06)
    voilure(B,(-7.9,0,3.6),(-10.6,0,6.9),3.1,1.5,.24,.12,VERT,(0,1,0),BL_);B.loin or [sn(B,R((-10.,s*.1,5.2),(-s,0,0),(0,0,1)),'cocarde',0,0,1.2,None,.06) for s in(-1,1)];roue(B,8.2,-.18,.36,.18,(8.2,-.05,1.4));roue(B,8.2,.18,.36,.18)
    if B.pres:
        for x in(-3.4,-2.2,-1.,.2,1.4,2.6): [(bx(B,sols(x,s*.88,1.37,0),-.24,.24,-.24,.24,.12,.44,'ind_toile',"xXyYZ",(BLEU,CIELP)[int(x*5)%2],True),bx(B,sols(x,s*.88,1.37,0),-.3,-.2,-.24,.24,.3,1.1,'ind_toile',"xXyYZ",(BLEU,CIELP)[int(x*5)%2])) for s in(-1,1)]
        bx(B,SOL,7.,7.1,-1.1,-.35,1.37,3.4,PE,"xXyY",CREME,True);bx(B,SOL,7.,7.1,.35,1.1,1.37,3.4,PE,"xXyY",CREME,True);B.lampes+=[(x,0,3.6,(2.,1.9,1.6),6.,False) for x in(-2.,4.)]
# ---------- abris a avions en arrondi : tole coloree, terre et herbe au pied ----------
def abri(B,t=VTENDRE,fond=1):
    X,Y,H=6.,6.4,5.4;n=16 if B.pres else 10 if B.moyen else 7;P=[(-math.cos(math.pi*i/n)*Y,math.sin(math.pi*i/n)**.85*H) for i in range(n+1)]
    for i,((a,h),(b_,k)) in enumerate(zip(P,P[1:])):
        N=(0,-(k-h),b_-a);N=(0,(a+b_)/2,(h+k)/2*1.3);q=[(-X,a,h),(X,a,h),(X,b_,k),(-X,b_,k)];feuille(B,q,N,'ind_tole',t if i%4 else BL_,True,CREME,.12)
        for x in(-X,X): quad(B,[(x,a,h),(x,b_,k),(x,b_*.975,k*.975),(x,a*.975,h*.975)],(math.copysign(1,x),0,0),PE,t)
    if not B.loin: [B.tube([(x,a*.985,h*.985) for a,h in P],.07,PE,5,BL_) for x in((-X+.1,-3.,0,3.,X-.1) if B.pres else (-X+.1,X-.1))]
    for s in(-1,1): bx(B,SOL,-X-.1,X+.1,min(s*(Y-.25),s*(Y+.35)),max(s*(Y-.25),s*(Y+.35)),-.5,1.1,BB,"xXyYZ",0,True);B.loin or [sg(B,R((0,s*(Y+.36),0),(-s,0,0),(0,0,1)),'coule',x,.65,.9,.8,.012) for x in(-4.,1.3)]
    if fond:
        O=[(4.4,5.6,0,2.3)];q=[(a,h) for a,h in P];r=R((-X+.05,0,0),(0,-1,0),(0,0,1));m=[(-Y,0),(-2.6,0)]
        for i,((a,h),(b_,k)) in enumerate(zip(P,P[1:])):
            c=(a+b_)/2;z0=2.35 if 2.<c<3.4 else 0
            if min(h,k)<z0 and max(h,k)<z0: continue
            for s in(-1,1): quad(B,[(-X+.05+s*.05,a,min(z0,h)),(-X+.05+s*.05,b_,min(z0,k)),(-X+.05+s*.05,b_,k),(-X+.05+s*.05,a,h)],(s,0,0),'ind_tole',(CREME if s>0 else t),bute=True)
        plaque(B,R((-X-.02,0,0),(0,-1,0),(0,0,1)),'danger',.6,2.,1.1,JAUNE)
    if B.pres: tabl=[(cartons(B,-4.6,-4.4,0,15,0)),bx(B,sols(-3.,4.9,0,0),-1.2,1.2,-.35,.35,.0,.9,PE,"xXyYZ",ROUGE,True),bidon(B,-1.2,5.2),bidon(B,-.5,5.3,0.,'orange')];B.lampes.append((0,0,4.8,(2.,1.9,1.5),10.,False))
    B.dedans.append((-X,-Y+.4,X,Y-.4,-.1,H))
# ---------- vehicules et materiel ----------
def cabine(B,x0,x1,w,z0,z1,t):
    S1=[(-w,z0),(w,z0),(w,z0+(z1-z0)*.45),(w-.12,z1),(-w+.12,z1),(-w,z0+(z1-z0)*.45)];B.profil((x0,0,0),(x1,0,0),(0,0,1),S1,PE,t,True);h0,h1=z0+(z1-z0)*.48,z1-.12;quad(B,[(x1+.015,-w+.1,h0),(x1+.015,w-.1,h0),(x1+.015,w-.2,h1),(x1+.015,-w+.2,h1)],(1,0,0),PE,NOIR);[quad(B,[(x0+.35,s*(w+.012),h0),(x1-.15,s*(w+.012),h0),(x1-.2,s*(w-.09),h1),(x0+.35,s*(w-.09),h1)],(0,s,.1),PE,NOIR) for s in(-1,1)];B.bloc(SOL,x0,x1,-w,w,z0,z1)
    if not B.loin: [B.tube([(x1,s*w*.7,z0+.35),(x1+.05,s*w*.7,z0+.35)],.12,PE,8,JPALE,True) for s in(-1,1)];bx(B,SOL,x1,x1+.14,-w,w,z0-.05,z0+.16,PE,"XyYZz",SOMBRE);bx(B,SOL,x0+.3,x0+.6,-.4,.4,z1,z1+.14,PE,"xXyYZ",ORANGE)
def chassis_c(B,x0,x1,X,r_=.48,w=1.25): bx(B,SOL,x0,x1,-w+.3,w-.3,.45,.85,PE,"xXyYzZ",SOMBRE);[(roue(B,x,s*(w-.14),r_,.28),B.loin or bx(B,SOL,x-r_-.14,x+r_+.14,min(s*(w-.3),s*(w+.02)),max(s*(w-.3),s*(w+.02)),r_*2+.06,r_*2+.12,PE,"xXyYzZ",SOMBRE)) for x in X for s in(-1,1)];B.bloc(SOL,x0,x1,-w,w,.1,.9)
def citerne(B,t=BL_):
    chassis_c(B,-3.9,3.6,(-2.7,-1.5,2.5));cabine(B,2.,3.75,1.2,.75,2.35,ORANGE);A=[(1.1*math.sin(a),1.85-.78*math.cos(a)) for a in np.linspace(0,2*math.pi,17 if B.pres else 9)[:-1]];B.profil((-3.8,0,0),(1.7,0,0),(0,0,1),A,PE,t,True);B.bloc(SOL,-3.8,1.7,-1.05,1.05,.9,2.6);bx(B,SOL,-3.5,1.4,-.32,.32,2.6,2.68,PE,"xXyYZ",SOMBRE);bx(B,SOL,-3.84,1.74,-1.13,1.13,1.72,1.96,PE,"yYxX",ORANGE)
    if not B.loin: [plaque(B,R((0,s*1.11,0),(-s,0,0),(0,0,1)),'carburant',1.*s,2.2,1.9,CREME,.02,.03) for s in(-1,1)];[B.tour((x,0,2.68),[(.26,0),(.26,.1),(.05,.16)],PE,10,GRIS) for x in(-2.6,-.9,.7)];bx(B,SOL,-3.3,-1.9,-1.28,-.98,1.05,1.5,PE,"xXyYzZ",ROUGE)
def pompier(B):
    chassis_c(B,-4.1,3.9,(-2.8,-1.4,2.4),.58,1.32);cabine(B,2.2,4.1,1.28,.8,2.75,ROUGE);bx(B,SOL,-4.1,2.1,-1.3,1.3,.85,2.7,PE,"xXyYZ",ROUGE,True);bx(B,SOL,-4.13,2.13,-1.33,1.33,1.3,1.5,PE,"xXyYzZ",JAUNE);bx(B,SOL,-4.13,2.13,-1.33,1.33,1.56,1.64,PE,"xXyYzZ",BL_)
    if not B.loin: [[bx(B,SOL,x,x+1.2,s*1.32-.02,s*1.32+.02,1.72,2.55,PE,"yYxXZz",GRIS) for x in(-3.8,-2.4,-1.,.5)] for s in(-1,1)];[plaque(B,R((3.1,s*1.3,0),(-s,0,0),(0,0,1)),'pompiers',0,1.12,1.2,ROUGE,.0,.02) for s in(-1,1)];B.tube([(1.4,0,2.7),(1.4,0,3.05)],.14,PE,8,SOMBRE);B.tube([(1.2,0,3.05),(3.,0,3.25)],.09,PE,8,JAUNE,True);[B.barre((-3.8,s*.3+.4,2.86),(.8,s*.3+.4,2.86),(0,0,1),.05,.08,PE,GRIS) for s in(-1,1)];B.pres and [B.tube([(x,.1,2.86),(x,.7,2.86)],.02,PE,4,GRIS) for x in np.arange(-3.6,.8,.4)]
def tribune(B):
    L=5.
    for k in range(5): bx(B,SOL,-L,L,-2.1+k*.8,-1.3+k*.8,.36+k*.42-.07,.36+k*.42,W_,"xXyYzZ",0,True,'x');bx(B,SOL,-L,L,-1.7+k*.8,-1.4+k*.8,.36+k*.42+.34,.36+k*.42+.4,PE,"xXyYzZ",(BLEU,BL_,ORANGE)[k%3]) if not B.loin else None
    bx(B,SOL,-L,L,2.0,2.1,0,3.5,'ind_toile',"xXyYZ",BLEU,True);bx(B,SOL,-L-.05,L+.05,-2.12,1.95,0,.3,PE,"y",BLEU);bx(B,SOL,-L-.3,L+.3,-1.9,2.3,3.55,3.65,PE,"xXyYzZ",BL_,True);[B.poteau(x,y,0,3.55,"x",.1,.1,GRIS) for x in(-L+.1,0,L-.1) for y in(-1.7,2.)]
    for s in(-1,1): Q=[(s*L,-2.1,0),(s*L,2.,0),(s*L,2.,2.0),(s*L,-2.1,.36)];feuille(B,Q,(s,0,0),PE,BL_)
    B.loin or [sn(B,R((0,2.12,0),(-1,0,0),(0,0,1)),k,x,1.9,1.3,None,.012) for k,x in(('p0',-3.4),('p5',0.),('p4',3.4))];B.loin or plaque(B,R((0,-1.92,0),(1,0,0),(0,0,1)),'nom',0,3.72,4.,BLEU,0,.05);B.pres and marches(B,(-L-.6,-1.9,0),(0,1),3.2,2.04,1.,PE if 0 else W_,BB,True) if 0 else None
def tente(B,t=JAUNE,t2=BL_,g=0):
    X,Y,H=3.1,2.6,2.3;n=6
    for s in(-1,1):
        for i in range(n): x0,x1=-X-.15+i*(2*X+.3)/n,-X-.15+(i+1)*(2*X+.3)/n;feuille(B,[(x0,s*(Y+.15),H-.05),(x1,s*(Y+.15),H-.05),(x1,0,H+.9),(x0,0,H+.9)],(0,s*.35,1),'ind_toile',t if i%2 else t2,True);B.loin or feuille(B,[(x0,s*(Y+.15),H-.32),(x1,s*(Y+.15),H-.32),(x1,s*(Y+.15),H-.05),(x0,s*(Y+.15),H-.05)],(0,s,0),'ind_toile',t2 if i%2 else t,False)
        feuille(B,[(s*(X+.1),-Y,H),(s*(X+.1),Y,H),(s*(X+.1),0,H+.86)],(s,0,0),'ind_toile',t2);[B.tube([(s*X,e*Y,0),(s*X,e*Y,H)],.04,PE,6 if B.pres else 4,BL_) for e in(-1,1)]
    bx(B,SOL,-X,X,Y-.04,Y,.02,H,'ind_toile',"xXyY",t2,True);bx(B,SOL,-X-.04,-X,-Y*.2,Y,.02,H,'ind_toile',"xXyY",t,True)
    if not B.loin: sn(B,R((0,Y+.01,0),(-1,0,0),(0,0,1)),'aeroclub' if g==0 else 'bar',0,1.5,3.2,None,.015);bx(B,sols(0.3,-1.6,0,0),-1.9,1.9,-.35,.35,0,1.,W_,"xXyYZ",0,True,'x');bx(B,sols(.3,-1.98,0,0),-1.9,1.9,-.02,.02,.15,.9,PE,"xXyY",t)
    if B.pres: q=random.Random(g);[bx(B,sols(.3+u,-1.6,1.,u*20),-.16,.16,-.12,.12,0,q.uniform(.12,.34),(WC,PE)[i%2],"xXyYZ",(ROUGE,VERT,CIELP)[i%3]) for i,u in enumerate((-1.5,-.9,-.3,.5,1.2))];tab(B,1.2,.9,0,15,t,1.4,3)
def antibruit(B,g=0):
    """a panel of the noise barrier: timber and coloured absorbers on a concrete foot, or glass with bird shapes"""
    L=2.9;[B.poteau(x,0,-.6,2.75,"x",.2,.16,GRIS if g else VERT) for x in(-L,0,L)];bx(B,SOL,-L,L,-.12,.12,-.6,.5,BB,"xXyYZ",0,True);B.bloc(SOL,-L,L,-.1,.1,.5,2.65)
    for s in(-1,1):
        a,b_=sorted((s*L,0))
        if g==0:
            if B.loin: bx(B,SOL,a,b_,-.08,.08,.5,2.65,W_,"yYZ");continue
            for k in range(5): z=.52+k*.425;c=(s>0)==(k in(1,2,3));bx(B,SOL,a+.1,b_-.1,-.085,.085,z,z+.40,PE if c else W_,"yYZz",(VTENDRE,VERT,VTENDRE)[k%3] if c else 0,False,None if c else 'x')
        else:
            bx(B,SOL,a+.1,b_-.1,-.07,.07,.5,1.15,PE,"yYZ",(CIELP,BL_)[s>0]);bx(B,SOL,a+.1,b_-.1,-.07,.07,1.2,1.85,PE,"yYZz",(BL_,CIELP)[s>0]);bx(B,SOL,a+.1,b_-.1,-.07,.07,1.9,2.62,PE,"yYZz",(CIELP,BLEU)[s>0]);B.loin or [sn(B,R((0,e*.075,0),(-e,0,0),(0,0,1)),'cocarde',-e*(a+b_)/2,1.52,.8,None,.012) for e in(-1,1)] if s>0 else None
    bx(B,SOL,-L-.1,L+.1,-.13,.13,2.65,2.74,PE,"xXyYzZ",GRIS if g else VERT);B.pres and [sg(B,R((0,e*.125,0),(-e,0,0),(0,0,1)),'bas',x,.2,2.4,.5,.012) for e in(-1,1) for x in(-1.5,1.4)]
def souffle(B):
    """a blast fence: curved blades on struts"""
    L=3.6;C=[(-.9,.05),(-.45,.55),(-.12,1.2),(.08,1.9),(.16,2.55)];n=6 if B.pres else 2
    for i in range(n):
        x0,x1=-L+2*L*i/n+.04,-L+2*L*(i+1)/n-.04
        for (a,h),(b_,k) in zip(C,C[1:]): feuille(B,[(x0,a,h),(x1,a,h),(x1,b_,k),(x0,b_,k)],(0,-(k-h),b_-a),PE,(BL_,ORANGE)[i%2] if h>1.8 else CREME,True,GRIS)
        B.loin or [B.barre((x,.95,.02),(x,.1,2.),(1,0,0),.08,.1,PE,GRIS) for x in(x0+.1,x1-.1)];B.pres and B.barre((x0,.55,1.),(x1,.55,1.),(0,0,1),.06,.06,PE,GRIS)
    bx(B,SOL,-L,L,-1.,1.,-.4,.06,BB,"xXyYZ",0,True);B.bloc(SOL,-L,L,.1,.6,0,1.1)
def fret(B,t=BL_,t2=BLEU,g=0):
    """air freight boxes with a cut corner, on a low trolley"""
    for x in(-1.35,1.35):
        S1=[(-1.05,.42),(1.05,.42),(1.05,1.5 if g else 2.2),(.6,2.2),(-1.05,2.2)];B.profil((x-1.2,0,0),(x+1.2,0,0),(0,0,1),S1,PE,t if x<0 else (CIELP if g else t),True);B.bloc(SOL,x-1.2,x+1.2,-1.05,1.05,.42,2.2)
        if not B.loin: [bx(B,SOL,u-.03,u+.03,-1.08,1.08,.42,2.22,PE,"xXyYZ",GRIS) for u in(x-1.17,x+1.17)];[bx(B,SOL,x-1.17,x+1.17,min(s*1.05,s*1.07),max(s*1.05,s*1.07),.95,1.25,PE,"yYzZ",t2) for s in((-1,1) if not g else (-1,))];sn(B,R((x,-1.09,0),(1,0,0),(0,0,1)),'fret',0,1.75,1.4,None,.012)
        [roue(B,x+u,s*.8,.17,.12) for u in(-.8,.8) for s in(-1,1)]
    bx(B,SOL,-2.62,2.62,-1.06,1.06,.33,.42,PE,"xXyYzZ",SOMBRE,True);B.loin or B.tube([(2.6,0,.36),(3.3,0,.25)],.04,PE,5,JAUNE);B.bloc(SOL,-2.5,2.5,-1.,1.,0,.35)
def escalier(B):
    """mobile stairs, their top at 1,35 m, on small wheels"""
    H=1.37;[bx(B,SOL,-2.2+k*.42,-2.2+k*.42+.44,-.62,.62,(k+1)*H/8-.05,(k+1)*H/8,PE,"xXyYzZ",GRIS) for k in range(7)] if not B.loin else None;B.bute([(-2.2,-.62,0),(-2.2,.62,0),(.75,.62,H),(.75,-.62,H)][::-1]);bx(B,SOL,.72,2.1,-.7,.7,H-.1,H,PE,"xXyYzZ",GRIS,True)
    for s in(-1,1): B.barre((-2.2,s*.66,.1),(.75,s*.66,H-.05),(0,0,1),.06,.22,PE,BLEU);garde(B,[(-2.1,s*.66,.1),(.75,s*.66,H),(2.05,s*.66,H)],1.,BL_,plinthe=False);[B.barre((x,s*.62,.3),(x,s*.62,H-.1),(1,0,0),.08,.08,PE,BLEU) for x in(.8,2.)];[roue(B,x,s*.72,.24,.16) for x in(-1.2,1.7)];B.barre((-1.5,s*.62,.3),(2.05,s*.62,.3),(0,0,1),.08,.12,PE,BLEU)
    B.loin or plaque(B,R((1.4,-.7,0),(1,0,0),(0,0,1)),'ta',0,.8,.5,JAUNE,0,.03);B.bloc(SOL,.7,2.1,-.6,.6,.2,H-.1)
def bagages_t(B,g=0):
    """a little tractor and two trolleys of luggage"""
    bx(B,SOL,2.2,4.,-.62,.62,.28,.85,PE,"xXyYZ",JAUNE,True);bx(B,SOL,2.2,2.5,-.6,.6,.85,1.2,PE,"xXyYZ",JAUNE,True);[roue(B,x,s*.6,.26,.2) for x in(2.6,3.6) for s in(-1,1)];B.loin or (bx(B,SOL,2.55,2.95,-.3,.3,.85,1.05,'ind_toile',"xXyYZ",SOMBRE),B.tube([(3.35,0,.85),(3.15,0,1.25)],.03,PE,5,NOIR),sn(B,R((3.1,-.63,0),(1,0,0),(0,0,1)),'tb',0,.58,.4));q=random.Random(4)
    for x in(-2.9,-.2):
        bx(B,SOL,x-1.05,x+1.05,-.7,.7,.36,.46,PE,"xXyYzZ",GRIS,True);[roue(B,x+u,s*.62,.19,.13) for u in(-.7,.7) for s in(-1,1)];B.tube([(x+1.05,0,.38),(x+1.7,0,.38)],.035,PE,5,SOMBRE);B.loin or [B.tube([(x-1.02,s*.66,.46),(x-1.02,s*.66,1.35)],.025,PE,5,GRIS) for s in(-1,1)];B.loin or bx(B,SOL,x-1.04,x-1.,-.66,.66,.8,1.35,PE,"xXyYZ",BLEU);B.bloc(SOL,x-1.,x+1.,-.65,.65,.46,1.3)
        for k in range(6 if not B.loin else 1): u,v=(-.6+k%3*.6,-.3+k//3*.62) if not B.loin else (0,0);a=q.uniform(-9,9);w=(.27,.24) if not B.loin else (.85,.55);h=q.uniform(.3,.72);bx(B,sols(x+u,v,.46,a),-w[0],w[0],-w[1],w[1],0,h,PE,"xXyYZ",(ROUGE,BLEU,VERT,BRUN,OCRE,ROSE)[(k+int(x))%6]);B.pres and bx(B,sols(x+u,v,.46+h,a),-.09,.09,-.02,.02,0,.05,PE,"xXyYZ",SOMBRE)
def helices(B):
    [bx(B,SOL,x-.05,x+.05,-.6,.6,0,.1,PE,"xXyYZ",GRIS) for x in(-1.9,0,1.9)];[B.barre((x,0,.05),(x,0,2.2),(0,1,0),.08,.08,PE,GRIS) for x in(-1.9,0,1.9)];bx(B,SOL,-2.,2.,-.04,.04,2.12,2.22,PE,"xXyYzZ",GRIS);bx(B,SOL,-1.9,1.9,-.03,.03,.1,2.12,'ind_tole',"yY",CIELP,True)
    for i,x in enumerate((-1.45,-.5,.5,1.45)):
        for s in(-1,1): N=Kit(3,B.loin,B.moyen);helice(N,0,0,0,.95,(2,3)[(i+(s>0))%2],(SOMBRE,BRUN,GRIS,JAUNE)[(i+(s>0))%4],.8+i,(ROUGE,BL_)[i%2]);[B.T.setdefault(k,[]).extend([np.concatenate([np.stack([x-s*A[...,1],s*(A[...,0]+.16),A[...,2]+1.08],-1),np.stack([-s*A[...,4],s*A[...,3],A[...,5]],-1),A[...,6:]],-1) for A in v]) for k,v in N.T.items()]
    B.bloc(SOL,-1.9,1.9,-.25,.25,0,1.9)
def groupe(B):
    bx(B,SOL,-1.7,1.4,-.8,.8,.5,1.9,PE,"xXyYzZ",VERT,True);bx(B,SOL,-1.75,1.45,-.85,.85,1.9,1.98,PE,"xXyYzZ",SOMBRE);[roue(B,x,s*.86,.32,.2) for x in(-.9,.8) for s in(-1,1)];bx(B,SOL,-1.6,1.3,-.5,.5,.34,.5,PE,"xXyYz",SOMBRE);B.bloc(SOL,-1.6,1.4,-.8,.8,0,.5);B.tube([(1.4,0,.42),(2.4,0,.34)],.05,PE,5,JAUNE)
    if not B.loin: [grille_aer(B,R((0,s*.8,0),(-s,0,0),(0,0,1)),u,1.3,1.,.8) for s in(-1,1) for u in(-.6,.75)];sn(B,R((1.4,0,0),(0,1,0),(0,0,1)),'danger',0,1.35,.6);B.tube([(-1.1,.4,1.98),(-1.1,.4,2.35),(-1.3,.4,2.45)],.07,PE,7,SOMBRE);B.tube([(-1.7,-.3,.9),(-2.1,-.35,.5),(-2.3,-.1,.05),(-3.2,.5,.05),(-3.9,.3,.05)],.045,PE,6,NOIR)
def cuve(B,t=BL_):
    n=20 if B.pres else 10;A=[(1.45*math.sin(a),1.95-1.45*math.cos(a)) for a in np.linspace(0,2*math.pi,n+1)[:-1]];B.profil((-3.5,0,0),(3.5,0,0),(0,0,1),A,PE,t,True);B.bloc(SOL,-3.5,3.5,-1.25,1.25,.5,3.3);[bx(B,SOL,x-.22,x+.22,-1.3,1.3,-.3,1.2,BB,"xXyYZ",0,True) for x in(-2.2,2.2)]
    if not B.loin: [B.tube([(x,1.47*math.sin(a),1.95-1.47*math.cos(a)) for a in np.linspace(0,6.283,21)],.04,PE,4,ORANGE) for x in(-2.2,2.2)];[sn(B,R((0,s*1.46,0),(-s,0,0),(0,0,1)),'carburant',0,1.95,2.6,None,.02) for s in(-1,1)];garde(B,[(-3.2,-.5,3.38),(3.2,-.5,3.38)],.9,JAUNE,bute=False,plinthe=False);B.tube([(3.5,0,1.),(4.,0,1.),(4.,0,.0)],.08,PE,7,ROUGE)
def radome(B):
    r_=2.15;n=16 if B.pres else 10;k_=8 if B.pres else 5;B.tube([(0,0,0),(0,0,.6)],1.7,PE,n,GRIS,True);p=lambda i,j:(r_*math.sin(math.pi*(.12+.88*(1-i/k_)))*math.cos(2*math.pi*j/n),r_*math.sin(math.pi*(.12+.88*(1-i/k_)))*math.sin(2*math.pi*j/n),2.35-r_*math.cos(math.pi*(.0+(i+.6)/(k_+.6))))
    P=[[(r_*math.sin(a)*math.cos(2*math.pi*j/n),r_*math.sin(a)*math.sin(2*math.pi*j/n),2.35+r_*math.cos(a)) for j in range(n)] for a in np.linspace(math.pi*.84,.0,k_+1)]
    for i in range(k_): [quad(B,[P[i][j],P[i][(j+1)%n],P[i+1][(j+1)%n],P[i+1][j]] if i<k_-1 else [P[i][j],P[i][(j+1)%n],P[i+1][0]],tuple(np.mean([P[i][j],P[i][(j+1)%n],P[i+1][j]],0)-V3(0,0,2.35)),PE,ORANGE if (i*2+j)%7==0 and i==k_//2 else BL_,bute=True) for j in range(n)]
def manche(B):
    B.tube([(0,0,-.3),(0,0,7.4)],.07,PE,8 if B.pres else 5,BL_);bx(B,SOL,-.4,.4,-.4,.4,-.4,.15,BB,"xXyYZ",0,True);B.bute_barre((0,0,0),(0,0,2.5),.1);X=[0,.6,1.2,1.8,2.4,3.]
    for i in range(5):
        r0,r1=.42-.045*i,.42-.045*(i+1);z0,z1=7.2-.05*i*i,7.2-.05*(i+1)**2;n=10 if B.pres else 6;c=lambda x,r_,z,j:(x,math.sin(2*math.pi*j/n)*r_,z-math.cos(2*math.pi*j/n)*r_)
        for j in range(n): Q=[c(X[i]+.1,r0,z0,j),c(X[i+1]+.1,r1,z1,j),c(X[i+1]+.1,r1,z1,j+1),c(X[i]+.1,r0,z0,j+1)];a=2*math.pi*(j+.5)/n;feuille(B,Q,(0,math.sin(a),-math.cos(a)),'ind_toile',ROUGE if i%2==0 else BL_,False,None,.01)
def feu(B): bx(B,SOL,-.18,.18,-.18,.18,-.1,.07,PE,"xXyYZ",JAUNE);B.tour((0,0,.07),[(.09,0),(.11,.14),(.05,.2),(.0,.21)],PE,10 if B.pres else 5,CIELP)
def cones(B):
    for x,y in((-1.8,.1),(-.6,-.15),(.7,.12),(1.9,-.05)): B.tour((x,y,0),[(.19,0),(.19,.04),(.13,.05),(.09,.3)],PE,10 if B.pres else 5,ORANGE);B.tour((x,y,.3),[(.09,0),(.065,.16)],PE,10 if B.pres else 5,BL_);B.tour((x,y,.46),[(.065,0),(.03,.22),(0,.23)],PE,10 if B.pres else 5,ORANGE)
    bx(B,SOL,-1.9,1.9,.35,.39,.75,.95,PE,"xXyYzZ",BL_);sn(B,R((0,.34,0),(1,0,0),(0,0,1)),'raies',0,.85,3.7,.2,.02);sn(B,R((0,.40,0),(-1,0,0),(0,0,1)),'raies',0,.85,3.7,.2,.02);[B.barre((x,.37-.3,0),(x,.37,.9),(1,0,0),.05,.05,PE,GRIS) for x in(-1.7,1.7)];[B.barre((x,.37+.3,0),(x,.37,.9),(1,0,0),.05,.05,PE,GRIS) for x in(-1.7,1.7)];B.bloc(SOL,-1.9,1.9,.2,.5,0,.95)
def panneau(B): bx(B,SOL,-1.1,1.1,-.14,.14,.25,1.05,PE,"xXyYzZ",JAUNE,True);[bx(B,SOL,x-.05,x+.05,-.05,.05,-.2,.25,PE,"xXyY",GRIS) for x in(-.8,.8)];[(sn(B,R((0,s*.14,0),(-s,0,0),(0,0,1)),'ta',-.55,.65,.72,None,.012),sn(B,R((0,s*.14,0),(-s,0,0),(0,0,1)),'tb',.55,.65,.72,None,.012)) for s in(-1,1)]
def portail(B,w=4.,arche=1):
    """an open gate: two pillars, its two leaves turned inwards, the name of the place on a beam"""
    H=4.6 if arche else 2.5
    for s in(-1,1):
        x=s*(w+.25);bx(B,SOL,x-.25,x+.25,-.25,.25,-.6,H,BLC_,"xXyY",0,True);bx(B,SOL,x-.32,x+.32,-.32,.32,-.6,.5,BB,"xXyYZ");bx(B,SOL,x-.33,x+.33,-.33,.33,H,H+.12,BB,"xXyYzZ",0,True);X=s*(w-.05);[B.barre((X,.3,z),(X,.3+w*.92,z),(1,0,0),.06,.07,PE,BLEU) for z in(.18,1.1,2.05)];B.bute_barre((X,.3,1.1),(X,.3+w*.92,1.1),.05);B.loin or [B.barre((X,.32+w*.92*i/(12 if B.pres else 4),.18),(X,.32+w*.92*i/(12 if B.pres else 4),2.05),(1,0,0),.035,.035,PE,BLEU) for i in range((12 if B.pres else 4)+1)]
    if arche: bx(B,SOL,-w-.5,w+.5,-.14,.14,H-1.,H-.05,PE,"xXyYzZ",BLEU,True);[sn(B,R((0,s*.14,0),(-s,0,0),(0,0,1)),'nom',0,H-.52,6.6,None,.014) for s in(-1,1)]
def tuyaux(B):
    """two pipes on low feet from the tanks to the pumps, with their valves"""
    for y,c in((-.22,ROUGE),(.22,JAUNE)): B.tube([(-2.4,y,.55),(2.4,y,.55)],.1,PE,10 if B.pres else 6,c,True);B.loin or [B.tube([(x-.05,y,.55),(x+.05,y,.55)],.15,PE,10,GRIS,True) for x in(-1.6,.9)];B.loin or (B.tube([(.0,y,.55),(.0,y,.92)],.035,PE,6,GRIS),B.tour((0,y,.92),[(.2,0),(.2,.04),(.0,.05)],PE,12 if B.pres else 6,c))
    [bx(B,SOL,x-.1,x+.1,-.42,.42,-.3,.43,BB,"xXyYZ",0,True) for x in(-1.9,1.9)];B.bloc(SOL,-2.4,2.4,-.34,.34,.4,.68)
# ---------- la peinture de la piste ----------
def peint(B,k,x0,x1,y0,y1,tour=0):
    a,b_,cw,ch=CG[k];u0,v0,u1,v1=(a+1)/1024,(b_+1)/1024,(a+cw-1)/1024,(b_+ch-1)/1024;U=[(u0,v1),(u1,v1),(u1,v0),(u0,v0)];U=U[tour:]+U[:tour];B.face(R((0,0,0),(1,0,0),(0,1,0)),[(x0,y0,.012),(x1,y0,.012),(x1,y1,.012),(x0,y1,.012)],SM,0,uv=np.array(U))
_g=lambda B:bx(B,SOL,-.1,.1,-.1,.1,-.06,-.02,PE,'Z',GRIS)
def m_seuil(B): _g(B);[peint(B,'usure',-4.,4.,s*(1.1+i*2.1),s*(1.1+i*2.1)+1.15*s) if s>0 else peint(B,'usure',-4.,4.,-(1.1+i*2.1)-1.15,-(1.1+i*2.1)) for i in range(4) for s in(-1,1)]
def m_num(B,k): _g(B);peint(B,k,-4.4,4.4,-3.5,3.5,3)
def m_tirets(B): _g(B);[peint(B,'usure',x,x+4.6,-.28,.28) for x in(-5.4,.8)]
def m_zone(B): _g(B);[peint(B,'usure',-4.5,4.5,min(s*a,s*(a+1.5)),max(s*a,s*(a+1.5))) for a in(3.6,) for s in(-1,1)]
KG=dict(vd_cargo_nez=cargo_nez,vd_cargo_corps=cargo_corps,vd_cargo_queue=cargo_queue,vd_aile=aile_cassee,vd_abri=abri,vd_abri2=lambda B:abri(B,CIELP,1),vd_abri3=lambda B:abri(B,ORANGE,0),vd_ligne=ligne,vd_bimoteur=bimoteur,vd_bimoteur2=lambda B:bimoteur(B,BLEU,'im3'),vd_chasseur=chasseur,vd_chasseur2=lambda B:chasseur(B,ROUGE,BL_,'im3'),vd_biplan=biplan,vd_citerne=citerne,vd_pompier=pompier,vd_tribune=tribune,vd_tente=tente,vd_tente2=lambda B:tente(B,ROUGE,CREME,1),vd_antibruit=antibruit,vd_antibruit2=lambda B:antibruit(B,1),vd_souffle=souffle,vd_fret=fret,vd_fret2=lambda B:fret(B,CREME,ORANGE,1),vd_escalier=escalier,vd_bagages=bagages_t,vd_helices=helices,vd_groupe=groupe,vd_cuve=cuve,vd_radome=radome,vd_manche=manche,vd_feu=feu,vd_cones=cones,vd_panneau=panneau,vd_portail=portail,vd_portail2=lambda B:portail(B,3.4,0),vd_tuyaux=tuyaux,vd_m_seuil=m_seuil,vd_m_09=lambda B:m_num(B,'n09'),vd_m_27=lambda B:m_num(B,'n27'),vd_m_tirets=m_tirets,vd_m_zone=m_zone)
if __name__=='__main__':
    P=Paquet();v='vite' in sys.argv;N=[a for a in sys.argv[1:] if a in KG] or list(KG)
    for n in N:
        try: fab(P,n,KG[n],5 if v else 12);P.assets[n].pop('vieux',None)
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-700:],flush=True)
    ecrit(P,'vd_kit' if len(N)==len(KG) else 'vd_essai');print('ECRIT',len(P.assets))
