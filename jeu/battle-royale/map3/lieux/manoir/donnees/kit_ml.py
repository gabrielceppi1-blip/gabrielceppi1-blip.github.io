"""kit_ml.py : haies, murs, grilles et objets de jardin de MORTE-LUNE.  py.sh kit_ml.py [vite] -> pret/ml_kit.json/.bin"""
from meubles_ml import *
_k=open(D+'donnees/kit_vt.py',encoding='utf8').read();exec('def masse'+_k.split('def masse')[1].split('\ndef rideau')[0])
TH_=(1.5,2.,2.5,3.,3.5,4.,4.5);TM_=(1.,1.5,2.,2.5,3.,3.5,4.,4.5,5.);nm=lambda p,l:'%s_%d'%(p,round(l*10))
def haie(L):
    """a clipped hornbeam hedge, one block from below the ground to 2.65 m"""
    def f(B): masse(B,0,L/2+.07,-.6,3.25+.05*(int(L*2)%2),.45,int(L*10));B.bloc(SOL,-L/2,L/2,-.42,.42,-.5,2.6,"xXyYZ")
    return f
def mur(L,k):
    """an old garden wall under its coping: rubble (0) or plaster over stone (1)"""
    def f(B):
        h=2.45;r,_=repere((-L/2,-.24),(L/2,-.24));r2,_=repere((L/2,.24),(-L/2,.24));m=VI if k==0 else PLA;zs=.7 if k else -.9
        for q in(r,r2): B.boite(q,0,L,zs,h,-.24,0,m,"Z");k and B.boite(q,0,L,-.9,.7,-.24,.05,VI,"ZY")
        bx(B,SOL,-L/2,L/2,-.24,.24,-.9,h,m,"xX");B.bloc(SOL,-L/2,L/2,-.24,.24,-.9,h+.25,"xXyYZ");B.boite(SOL,-L/2,L/2,-.36,.36,h,h+.1,PS if k else VI,"xXyYzZ");[quad(B,[(-L/2,s*.36,h+.1),(L/2,s*.36,h+.1),(L/2,0,h+.34),(-L/2,0,h+.34)],(0,s,1.4),SL if k else TL) for s in(-1,1)];[quad(B,[(s*L/2,-.36,h+.1),(s*L/2,.36,h+.1),(s*L/2,0,h+.34)],(s,0,0),PS) for s in(-1,1)]
        if L>=2.4: B.boite(SOL,-.3,.3,-.34,.34,-.9,h+.0,PS,"xXyY");B.bloc(SOL,-.3,.3,-.34,.34,-.9,h,"xXyY")
        if not B.loin:
            for q,g in((r,1),(r2,5)): FS_.sale(B,q,L,0.,h,int(L*7)+g);pied(B,q,L,0.,int(L*3)+g+k,1.1,.2)
            L>=2 and lierre(B,r if (int(L*2)+k)%2 else r2,L*(.3 if k else .68),h-.05,min(1.9,L*.5),1.9,int(L*4)+k)
    return f
def pilier_g(B,x,y=0.):
    B.boite(sols(x,y,0),-.42,.42,-.42,.42,-.9,3.,PS,"xXyY");B.bloc(SOL,x-.42,x+.42,y-.42,y+.42,-.9,3.5,"xXyYZ");[B.boite(sols(x,y,0),-.42-e,.42+e,-.42-e,.42+e,h0,h1,PS,"xXyYzZ") for e,h0,h1 in((.07,-.9,.45),(.06,2.72,2.86),(.12,3.,3.16))];boule(B,(x,y),3.16,.34)
def grille_h(w,nom):
    """the gate of honour: two stone piers, high iron leaves standing open, the moon above"""
    def f(B):
        l=w/2-.05
        for s in(-1,1):
            pilier_g(B,s*(w/2+.4));e=sols(s*w/2,0,0,(90-10*s) if s>0 else 100);a,b_=0,l;H=lambda u:2.3+.7*(u/l);B.bloc(e,0,l,-.05,.05,0,2.6)
            if B.loin: continue
            [B.barre(e.p(0,0,h),e.p(l,0,h),(0,0,1),.05,.06,PE,SOMBRE) for h in(.15,1.1,2.1)];[B.tube([e.p(u,0,.1),e.p(u,0,H(u))],.017,PE,4,SOMBRE) for u in np.linspace(.05,l-.02,round(l/(.14 if B.pres else .4)))];B.pres and [B.tour(e.p(u,0,H(u)),[(.03,0),(0,.12)],PE,4,OCRE) for u in np.linspace(.05,l-.02,round(l/.28))]
        if nom:
            A=[(-w/2+w*i/12,3.1+1.*math.sin(math.pi*i/12)) for i in range(13)];B.loin or [B.tube([(x,0,z+d) for x,z in A],.035,PE,5,SOMBRE) for d in(0,.32)];B.pres and [B.tube([(x,0,z),(x,0,z+.32)],.014,PE,4,SOMBRE) for x,z in A];r=R((0,-.06,0),(1,0,0),(0,0,1));B.loin or B.boite(r,-1.3,1.3,3.66,4.2,-.09,0,PE,"xXyYzZ",CREME);si(B,r,'nom',0,3.93,2.56,.01);si(B,r,'lune',0,4.72,.95,0.);r=R((0,.09,0),(-1,0,0),(0,0,1));si(B,r,'nom',0,3.93,2.56,.01);si(B,r,'lune',0,4.72,.95,0.)
    return f
def porte_j(w):
    """a doorway in the garden wall: two dressed jambs, a flat arch"""
    def f(B): [(B.boite(SOL,*sorted((s*w/2,s*(w/2+.42))),-.32,.32,-.9,2.5,PS,"xXyY"),B.bloc(SOL,*sorted((s*w/2,s*(w/2+.42))),-.32,.32,-.9,2.9,"xXyYZ")) for s in(-1,1)];B.boite(SOL,-w/2-.42,w/2+.42,-.32,.32,2.5,2.86,PS,"xXyYz");B.bloc(SOL,-w/2-.42,w/2+.42,-.32,.32,2.5,2.9);B.boite(SOL,-w/2-.52,w/2+.52,-.42,.42,2.86,2.98,PS,"xXyYzZ");B.loin or [boule(B,(s*(w/2+.2),0),2.98,.18) for s in(-1,1)]
    return f
def breche(B): B.loin and B.boite(SOL,-1.6,1.6,-.8,.8,-.3,.35,VI,'xXyYZ');pierres(B,0,0,0,1.9,1.1,15,.5,4);FS_.touffe(B,1.2,.8,0.,1.,2);fleur(B,-1.3,.7,0.,.8,3)
def if_(k):
    """clipped yews: a cone, or three balls"""
    def f(B):
        n=12 if B.pres else 7;q=random.Random(k);D_=lambda P:B.tour((0,0,0),P,HF,n)
        D_([(.55,-.3),(.86,.12),(.84,.4),(.62,1.3),(.36,2.2),(.12,2.85),(0,2.95)] if k==0 else [(.5,-.3),(.8,.1),(.92,.55),(.78,.98),(.3,1.16),(.56,1.35),(.64,1.7),(.5,2.),(.2,2.14),(.34,2.28),(.38,2.5),(.24,2.74),(0,2.82)] if k==1 else [(.6,-.3),(.98,.1),(1.05,.7),(.9,1.3),(.5,1.75),(0,1.92)]);B.bloc(SOL,-.6,.6,-.6,.6,-.3,2.2 if k<2 else 1.7,"xXyYZ")
    return f
def parterre(k):
    """a low bed: box edging, roses or lavender inside, a yew ball in the middle"""
    def f(B):
        X,Y=(2.6,1.7) if k<2 else (1.7,1.7)
        for q in((-X,X,-Y,-Y+.4),(-X,X,Y-.4,Y),(-X,-X+.4,-Y+.4,Y-.4),(X-.4,X,-Y+.4,Y-.4)): B.boite(SOL,*q,-.3,.55,HF,"xXyYZ");B.bloc(SOL,*q,-.2,.55,"xXyYZ")
        B.boite(SOL,-X+.4,X-.4,-Y+.4,Y-.4,-.1,.12,'ind_bf_terre',"Z");B.tour((0,0,.1),[(.4,0),(.62,.3),(.55,.8),(.25,1.05),(0,1.1)],HF,10 if B.pres else 6);B.bloc(SOL,-.45,.45,-.45,.45,0,1.1,"xXyYZ");q=random.Random(k)
        for i in range(16 if B.pres else 6): a=q.uniform(-X+.6,X-.6);c=q.uniform(-Y+.6,Y-.6);abs(a)+abs(c)>.7 and (fleur if (i+k)%3 else FS_.touffe)(B,a,c,.12,q.uniform(.6,.95),i)
    return f
def fontaine(B):
    """a three-tier stone fountain in its round pool, the gilded moon on top"""
    n=28 if B.pres else 14;B.tour((0,0,0),[(3.1,-.6),(3.1,.45),(3.22,.48),(3.22,.62),(2.75,.62),(2.75,.25),(0,.25)],PS,n);B.tour((0,0,0),[(2.74,.46),(0,.46)],PE,n,CIELP);[B.bloc(R((2.97*C_(a),2.97*S__(a),0),(-S__(a),C_(a),0),(C_(a),S__(a),0)),-.8,.8,-.5,.62,-.22,.22) for a in np.linspace(0,2*math.pi,13)[:-1]]
    B.tour((0,0,.25),[(.55,0),(.4,.3),(.28,.9),(.4,1.05),(1.35,1.3),(1.42,1.42),(1.3,1.42),(.3,1.25),(.2,1.9),(.3,2.02),(.8,2.2),(.84,2.3),(.72,2.3),(.12,2.15),(.1,2.7),(0,2.75)],PS,16 if B.pres else 8);B.tour((0,0,.25),[(1.3,1.38),(.2,1.38)],PE,14,CIELP);B.bloc(SOL,-.5,.5,-.5,.5,.2,2.4,"xXyYZ");B.bloc(SOL,-1.,1.,-1.,1.,1.4,1.7,"xXyYzZ");A=[rd(a) for a in range(60,301,20)];B.loin or [quad(B,[(.42*C_(a0),y,3.4+.42*S__(a0)),(.42*C_(a1),y,3.4+.42*S__(a1)),(.13+.3*C_(a1),y,3.4+.34*S__(a1)),(.13+.3*C_(a0),y,3.4+.34*S__(a0))][::s],(0,s,0),PE,OCRE) for a0,a1 in zip(A,A[1:]) for y,s in((-.05,-1),(.05,1))]
    if B.pres: [B.tube([(1.38*C_(a),1.38*S__(a),1.66),(1.6*C_(a),1.6*S__(a),1.45),(1.72*C_(a),1.72*S__(a),.5)],.022,PE,4,BL_) for a in np.linspace(0,2*math.pi,11)[:-1]]
def statue(B):
    """a tall plinth, a robed figure without a face holding a gilded disc"""
    B.boite(SOL,-1.,1.,-1.,1.,-.5,.2,PS,"xXyYZ");B.boite(SOL,-.62,.62,-.62,.62,.2,1.5,PS,"xXyY");B.boite(SOL,-.74,.74,-.74,.74,1.5,1.66,PS,"xXyYzZ");B.bloc(SOL,-1.,1.,-1.,1.,-.5,.2,"xXyYZ");B.bloc(SOL,-.7,.7,-.7,.7,.2,3.4,"xXyYZ");rev(B,(0,0,1.66),[(.42,0),(.34,.5),(.24,1.),(.3,1.3),(.27,1.5),(.1,1.6),(.09,1.66),(.15,1.74),(.16,1.9),(.1,2.02),(0,2.05)],PS,14,0,1.,.8);B.loin or [B.tube([(s*.25,0,3.1),(s*.42,-.1,3.4),(s*.24,-.12,3.95)],.065,PS,6) for s in(-1,1)];B.loin or B.tube([(0,-.17,4.1),(0,-.09,4.1)],.34,PE,16 if B.pres else 8,OCRE,bouts=True);si(B,R((0,-.62,0),(1,0,0),(0,0,1)),'lune',0,.85,.7,.02)
def tonnelle(B):
    """an iron arbour covered with roses, a bench inside"""
    for i in range(6): a=rd(60*i+30);x,y=1.5*C_(a),1.5*S__(a);B.tube([(x,y,-.3),(x,y,2.3),(x*.6,y*.6,2.95),(0,0,3.2)],.03,PE,5,BL_);B.bloc(SOL,x-.06,x+.06,y-.06,y+.06,0,2.4,"xXyY")
    if B.loin: return
    P=[(1.5*C_(rd(60*i+30)),1.5*S__(rd(60*i+30)),2.3) for i in range(7)];B.tube(P,.03,PE,5,BL_);[lierre(B,repere(P[i][:2],P[(i+1)%6][:2])[0],.75,2.5,1.4,1.5 if i%2 else .8,i+3) for i in range(6)];B.tour((0,0,3.15),[(.1,0),(.14,.12),(0,.3)],PE,8,OCRE);banc(B,0,.9,0,0,1.5)
def carre(k):
    """a raised bed of the kitchen garden, its rows of vegetables"""
    def f(B):
        X,Y=1.8,.9;[(B.boite(SOL,*q,-.3,.36,W_,"xXyYZ"),B.bloc(SOL,*q,-.2,.36,"xXyYZ")) for q in((-X,X,-Y,-Y+.08),(-X,X,Y-.08,Y),(-X,-X+.08,-Y,Y),(X-.08,X,-Y,Y))];B.boite(SOL,-X+.08,X-.08,-Y+.08,Y-.08,.1,.28,'ind_bf_terre',"Z");B.bloc(SOL,-X,X,-Y,Y,.0,.3,"Z")
        if B.loin: return
        q=random.Random(k)
        for i in range(8 if B.pres else 4):
            for y in(-.5,0.,.5): x=-1.5+i*(.43 if B.pres else .86);(B.tour((x+q.uniform(-.05,.05),y,.27),[(.05,0),(.17,.07),(.19,.16),(.1,.24),(0,.26)],HF if k!=1 else PE,7 if B.pres else 5,0 if k!=1 else ORANGE) if k<2 else FS_.touffe(B,x,y,.26,q.uniform(.5,.8),i))
    return f
def serre(B):
    """a small greenhouse on a brick base"""
    X,Y=2.6,1.5
    for p,q,t in(((-X,-Y),(X,-Y),0),((X,-Y),(X,Y),1),((X,Y),(-X,Y),0),((-X,Y),(-X,-Y),0)):
        r,L=repere(p,q)
        for a,b_ in(((0,L),) if not t else ((0,L/2-.6),(L/2+.6,L))): B.boite(r,a,b_,-.4,.7,-.2,0,MQ,"xXYzZ");B.bloc(r,a,b_,-.4,2.1,-.16,-.04);B.face(r.a(0,0,-.1),[(a,.7),(b_,.7),(b_,2.1),(a,2.1)],VE)
        B.loin or [B.boite(r,x-.025,x+.025,.7,2.1,-.13,-.07,PE,"xXzZ",BL_) for x in np.linspace(.03,L-.03,round(L/.75)+1)];B.boite(r,0,L,2.06,2.14,-.14,-.06,PE,"yYzZ",BL_)
    for s in(-1,1): Q=[(-X,s*Y,2.12),(X,s*Y,2.12),(X,0,3.),(-X,0,3.)];quad(B,Q,(0,s*.9,1.5),VE,bute=True);B.loin or [B.barre((x,s*Y,2.13),(x,0,3.),(0,0,1),.05,.05,PE,BL_) for x in np.linspace(-X,X,8)]
    B.barre((-X,0,3.02),(X,0,3.02),(0,0,1),.08,.08,PE,BL_);[quad(B,[(x,-Y,2.12),(x,Y,2.12),(x,0,3.)],(x,0,0),VE) for x in(-X,X)]
    if B.pres: B.boite(SOL,-X+.3,X-1.2,.6,1.25,.72,.78,W_,"xXyYzZ");[bx(B,SOL,x-.04,x+.04,.65,1.2,-.2,.72,W_,"xXyY") for x in(-2.2,1.3)];[V_.touffe(B,-2.1+.55*i,.92,.86,.2,.2,.45,i) for i in range(6)];[B.tour((-2.1+.55*i,.92,.78),[(.1,0),(.14,.18),(0,.16)],PE,8,ORANGE) for i in range(6)]
def brouette(B):
    r=SOL;roue(B,.62,0.,.24,.1);B.pres and [B.tube([(.62,s*.12,.24),(-.3,s*.3,.42),(-.95,s*.3,.62)],.025,W_,5) for s in(-1,1)];[quad(B,[(-.35,-.3,.36),(.35,-.22,.36),(.5,-.34,.68),(-.45,-.4,.68)][::1],(0,-1,.3),PE,VERT),quad(B,[(-.35,.3,.36),(.35,.22,.36),(.5,.34,.68),(-.45,.4,.68)],(0,1,.3),PE,VERT),quad(B,[(.35,-.22,.36),(.35,.22,.36),(.5,.34,.68),(.5,-.34,.68)],(1,0,-.3),PE,VERT),quad(B,[(-.35,-.3,.36),(-.35,.3,.36),(-.45,.4,.68),(-.45,-.4,.68)],(-1,0,-.3),PE,VERT)];quad(B,[(-.42,-.36,.62),(.46,-.3,.62),(.46,.3,.62),(-.42,.36,.62)],(0,0,1),'ind_bf_terre');[B.tube([(-.3,s*.28,.4),(-.35,s*.3,-.02)],.022,PE,5,SOMBRE) for s in(-1,1)];B.bloc(SOL,-.5,.8,-.35,.35,0,.68,"xXyYZ")
def lampe_j(B): B.tour((0,0,-.2),[(.16,0),(.15,.5),(.07,.62),(.05,2.6),(.09,2.66)],PE,8,SOMBRE);B.boite(SOL,-.11,.11,-.11,.11,2.5,2.8,LA_,"xXyY");B.tour((0,0,2.8),[(.2,0),(.12,.12),(.03,.18),(0,.28)],PE,8,SOMBRE);B.bloc(SOL,-.1,.1,-.1,.1,0,2.8,"xXyY");B.lampes.append((0,0,2.65,(1.4,1.2,.8),8.,False))
def banc_p(B): B.boite(SOL,-.95,.95,-.24,.24,.4,.5,PS,"xXyYzZ");[B.boite(SOL,u-.12,u+.12,-.19,.19,-.3,.4,PS,"xXyY") for u in(-.62,.62)];B.bloc(SOL,-.95,.95,-.24,.24,0,.5,"xXyYZ")
def salon_j(B): B.pres and (rev(B,(0,0,0),[(.26,0),(.05,.05),(.05,.68),(.5,.7),(.5,.73),(0,.73)],PE,14,BL_),[fauteuil_j(B,.85*C_(rd(a)),.85*S__(rd(a)),0,a-90) for a in(20,140,265)]);B.moyen and rev(B,(0,0,0),[(.05,0),(.05,.68),(.5,.7),(0,.73)],PE,8,BL_);B.loin and B.boite(SOL,-.45,.45,-.45,.45,.66,.73,PE,'xXyYZ',BL_);B.bloc(SOL,-.4,.4,-.4,.4,0,.73,"xXyYZ")
def urne(B): B.boite(SOL,-.34,.34,-.34,.34,-.4,.5,PS,"xXyYZ");vase_j(B,0,0,.5,3,.5)
exec('def roue'+_k.split('def roue')[1].split('\ndef ')[0])
KM={**{nm('ml_haie',l):haie(l) for l in TH_},**{nm('ml_mur%s'%'ab'[k],l):mur(l,k) for l in TM_ for k in(0,1)},'ml_grille':grille_h(5.2,True),'ml_grille2':grille_h(4.2,False),'ml_porte_a':porte_j(1.8),'ml_porte_b':porte_j(2.2),'ml_breche':breche,'ml_if':if_(0),'ml_if2':if_(1),'ml_if3':if_(2),'ml_parterre':parterre(0),'ml_parterre2':parterre(1),'ml_parterre3':parterre(2),'ml_fontaine':fontaine,'ml_statue_lune':statue,'ml_tonnelle':tonnelle,'ml_carre':carre(0),'ml_carre2':carre(1),'ml_carre3':carre(2),'ml_serre':serre,'ml_brouette':brouette,'ml_lampe':lampe_j,'ml_banc':banc_p,'ml_salon':salon_j,'ml_urne':urne,'ml_citronnier':lambda B:citronnier(B,0,0,0,1.15,4)}
exec('def citronnier'+open(D+'donnees/autres_ml.py',encoding='utf8').read().split('def citronnier')[1].split('\ndef ')[0])
if __name__=='__main__':
    P=Paquet();v='vite' in sys.argv
    for n in KM:
        try: fab(P,n,KM[n],5 if v else 12)
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-500:],flush=True)
    [q.pop('vieux',None) for q in P.assets.values()];ecrit(P,'ml_kit');print('ECRIT',len(P.assets))
