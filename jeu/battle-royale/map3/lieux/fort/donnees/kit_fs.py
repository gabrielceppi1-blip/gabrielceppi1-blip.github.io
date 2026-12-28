"""kit_fs.py [vite] : les objets de FORT-SILENCE (pans de mur, canon, pierres, puits, tente, mat radio...) -> pret/fs_kit"""
from lib_fs import *
def pan(B,g,L=4.4,h=2.9,m=PI_,trou=None): ruine(B,(-L/2,-.32),(L/2,-.32),0.,h,.65,m,g,trou,prof=((1.,.9,.96,.84),(.86,1.,.92,.88),(.94,.82,1.,.9))[g%3]);pierres(B,L*.3,-1.1,0.,1.2,.5,5,.5,g);pierres(B,-L*.3,1.,0.,1.2,.5,4,.5,g+3)
def coin(B): ruine(B,(-1.6,-1.6),(1.7,-1.6),0.,2.8,.6,PI_,4);ruine(B,(1.7,-1.6),(1.7,1.7),0.,2.5,.6,VI,8);pierres(B,-.2,.6,0.,1.1,1.1,7,.5,2)
def canon(B):
    for s in(-1,1): B.boite(SOL,-.95,.75,s*.36-.07,s*.36+.07,.18,.62,W_,"xXyYzZ",fil='x');B.boite(SOL,-.1,.75,s*.36-.07,s*.36+.07,.62,.86,W_,"xXyYZ",fil='x')
    for x in(-.7,.5):
        B.tube([(x,-.62,.2),(x,.62,.2)],.05,W_,6)
        for s in(-1,1): B.tube([(x,s*.5,.2),(x,s*.6,.2)],.2,W_,12 if B.pres else 7,0,True)
    B.tour((0,0,0),[(.0,0)],PE,3) if 0 else None;r=N3(V3(1,0,.09));o=V3(-1.05,0,.86);P=[o+r*k for k in(0.,.1,.12,.7,.72,1.5,2.35,2.4,2.6)];B.tube(P,[.05,.2,.25,.245,.22,.19,.15,.2,.19],PE,14 if B.pres else 8,SOMBRE,True);B.tube([o-r*.02,o-r*.16],[.09,.05],PE,8,SOMBRE,True);B.bloc(SOL,-1.1,1.5,-.6,.6,0,1.1)
    for i in range(9 if not B.loin else 0): B.tour((-1.7+.19*(i%3)+.09*(i//3%2),.5+.17*(i//3)-(.0),.0+.0),[(.0,0.),(.085,.05),(.09,.1),(.05,.16),(.0,.18)],PE,8,SOMBRE)
def tas(B,g,n=26,r=1.7): butte(B,r,r*.75,.75,VI,g,raide_=1.6);pierres(B,0,0,lambda u,v:max(0.,.62*(1-(u/r)**2-(v/(r*.8))**2)),r*.95,r*.7,n,.72,g)
def blocs_(B,g):
    q=random.Random(g)
    for i,(x,y,z,l) in enumerate(((-.95,0,0,1.5),(.85,.1,0,1.4),(-.1,-.05,.62,1.5),(.1,1.05,0,1.2),(-1.2,.95,0,1.),(.75,.2,.62,.9) if g%2 else (-.8,.8,.6,.9))): r=sols(x,y,z,q.uniform(-9,9));B.boite(r,-l/2,l/2,-.42,.42,0,.61,(PI_,VI)[i%3==2],"xXyYZz",ch=.03 if B.pres else 0);B.bloc(r,-l/2,l/2,-.42,.42,0,.61)
    [touffe(B,x,y,0,.8,g) for x,y in((-1.9,.3),(1.8,.4),(.2,-.7),(.9,1.7))]
def puits(B):
    P=[(1.15*C_(i*math.pi/6),1.15*S__(i*math.pi/6)) for i in range(12)]
    for i in range(12): mur_bas(B,P[(i+1)%12],P[i],0.,.85,.32,PI_) if 0 else mur_bas(B,P[i],P[(i+1)%12],0.,.85+.014*(i%2),.34,PI_)
    dalle_poly(B,[(p[0]*.7,p[1]*.7) for p in P],.12,0.,(),VI);[(B.boite(SOL,s*1.-.09,s*1.+.09,-.09,.09,.8,2.5,W_,"xXyY",fil='y'),B.bloc(SOL,s*1.-.09,s*1.+.09,-.09,.09,.8,2.5)) for s in(-1,1)];B.tube([(-1.15,0,1.75),(1.15,0,1.75)],.09,W_,8);base27.toit2(B,-1.2,1.2,-.8,.8,2.45,3.2,'x',.2,.15,TL,W_,bute=False);B.pres and B.tour((.2,0,1.05),[(.12,0),(.17,.3)],W_,9)
def tente(B,t=OLIVE):
    X,Y,h,H=2.6,1.7,1.35,2.35;TT='ind_toile'
    for s in(-1,1):
        for e in(1,-1): quad(B,[(-X,s*Y,h),(X,s*Y,h),(X,0,H),(-X,0,H)],(0,s*e,1.*e),TT,t,bute=e>0);quad(B,[(-X,s*(Y+.12),0),(X,s*(Y+.12),0),(X,s*Y,h),(-X,s*Y,h)],(0,s*e,0),TT,t,bute=True)
        if s<0: quad(B,[(-X,-Y,0),(-X,Y,0),(-X,Y,h),(-X,0,H),(-X,-Y,h)],(-1,0,0),TT,t,bute=True);quad(B,[(-X,-Y,0),(-X,Y,0),(-X,Y,h),(-X,0,H),(-X,-Y,h)],(1,0,0),TT,t)
        quad(B,[(X,s*Y,0),(X,s*.62,0),(X,s*.3,H-.4),(X,s*Y,h)],(1,0,0),TT,t,bute=True);quad(B,[(X,s*Y,0),(X,s*.62,0),(X,s*.3,H-.4),(X,s*Y,h)],(-1,0,0),TT,t)
    if not B.loin: [B.tube([(x,0,0),(x,0,H)],.035,W_,6) for x in(-X+.1,X-.1)];B.pres and [B.tube([(x,s*Y,h),(x*1.08,s*(Y+1.),0)],.01,PE,4,CREME) for x in(-X,0,X) for s in(-1,1)];pose(B,KIT['tf_caisse_p'],-1.6,.7,0,20);[B.boite(SOL,-1.9,.1,-1.35,-.6,.0,.32,TT,"xXyYZ",SOMBRE)]
def radio(B):
    H=9.;[B.tube([(.45*C_(a),.45*S__(a),0),(.16*C_(a),.16*S__(a),H)],.035,PE,5,(ROUGE,CREME,ROUGE)[0]) for a in(0,2.09,4.19)]
    if not B.loin: [B.tube([((.45-.29*z/H)*C_(a),(.45-.29*z/H)*S__(a),z),((.45-.29*(z+.9)/H)*C_(a+2.09),(.45-.29*(z+.9)/H)*S__(a+2.09),z+.9)],.018,PE,4,CREME) for z in np.arange(.2,H-1,.9) for a in(0,2.09,4.19)]
    B.tube([(0,0,H-.4),(0,0,H+2.2)],.025,PE,5,GRIS);[B.boite(sols(0,0,0,a),.2,.34,-.14,.14,z,z+1.3,PE,"xXyYzZ",CREME) for a,z in((20,7.2),(200,6.6))];pose(B,KIT['tf_caisse_p'],.2,-1.1,0,8);B.bloc(SOL,-.4,.4,-.4,.4,0,4.)
def colonne(B): [(B.tube([(x,.06*i,.42),(x+l,.06*i+.05,.42)],.42,PI_,14 if B.pres else 7,0,True),B.bloc(SOL,x,x+l,-.4+.06*i,.42+.06*i,0,.84)) for i,(x,l) in enumerate(((-2.4,1.5),(-.7,1.7),(1.35,1.1)))];B.boite(sols(2.9,.5,0,24),-.5,.5,-.5,.5,0,.7,PI_,"xXyYZ");B.bloc(sols(2.9,.5,0,24),-.5,.5,-.5,.5,0,.7);[touffe(B,x,y,0,.8,1) for x,y in((-2.6,-.6),(-.2,.7),(1.,-.6),(2.4,-.4))]
def herbes(B,g=0,n=7,R0=1.3): quad(B,[(0,0,0),(.05,0,0),(0,0,.05)],(0,-1,0),VI);q=random.Random(g);[touffe(B,R0*q.gauss(0,.5),R0*q.gauss(0,.5),0,q.uniform(.8,1.4),g) for _ in range(n)]
def roue(B,o,a,R0=.62,l=.09):
    n=14 if B.pres else 8;c,s=C_(a),S__(a);p=lambda t,q:(o[0]+q*C_(t)*c,o[1]+q*C_(t)*s,o[2]+q*S__(t));P=[p(2*math.pi*i/n,R0) for i in range(n+1)];B.tube(P,l*.55,W_,6 if B.pres else 4)
    if B.loin: return
    B.tube([(o[0]-s*.13,o[1]+c*.13,o[2]),(o[0]+s*.13,o[1]-c*.13,o[2])],.09,W_,8,0,True);[B.tube([p(t,.07),p(t,R0-.03)],.026,W_,4) for t in np.arange(0,6.2,2*math.pi/(8 if B.pres else 5))]
def charrette(B):
    '''a farm cart that carries straw, barrels and sacks, one shaft on the ground'''
    from base26 import tas as tas_
    k=.09;z=lambda x:.72+k*x;r=R((0,0,.72),N3(V3(1,0,k)),(0,1,0));B.boite(r,-1.5,1.35,-.72,.72,-.05,.03,W_,"xXyYzZ",fil='x');B.bloc(SOL,-1.5,1.35,-.8,.8,.45,1.25)
    for s in(-1,1):
        roue(B,(-.1,s*.92,.62),0.);B.barre((-1.45,s*.72,z(-1.5)+.05),(1.3,s*.72,z(1.3)+.05),(0,1,0),.07,.1,W_);B.barre((-1.45,s*.76,z(-1.5)+.55),(1.3,s*.76,z(1.3)+.55),(0,1,0),.05,.08,W_);B.barre((1.3,s*.5,z(1.3)),(3.15,s*.42,.12 if s<0 else .95),(0,1,0),.07,.09,W_)
        B.loin or [B.barre((x,s*.73,z(x)),(x,s*.77,z(x)+.58),(0,1,0),.05,.06,W_) for x in np.linspace(-1.4,1.25,6 if B.pres else 3)]
    B.barre((-.1,-1.,.62),(-.1,1.,.62),(1,0,0),.09,.09,W_);B.barre((3.1,.44,.95),(3.1,.6,.0),(1,0,0),.05,.05,W_)
    base27.tonneau(B,.75,.25,z(.75)+.03,0,False,10);base27.tonneau(B,.6,-.42,z(.6)+.03,0,False,50);[touffe(B,x,y,0,.9,2) for x,y in((-1.6,.9),(.8,-1.1),(-.4,1.1))]
    for x,y,a,h in((-.75,.2,12,.42),(-.95,-.32,-20,.36),(-.35,-.1,40,.3)): q=sols(x,y,z(x)+.02,a);B.boite(q,-.42,.42,-.24,.24,0,h,'ind_toile',"xXyYZz",CREME if h>.35 else OCRE,ch=.05 if B.pres else 0)
def bois(B):
    '''logs piled between stakes, and the block with its split wood'''
    q=random.Random(4);n=9 if B.pres else 6
    for l,(m,z) in enumerate(((8,.15),(7,.4),(6,.65),(4,.9))):
        for i in range(m): x=(i-(m-1)/2)*.3+q.uniform(-.02,.02);d=q.uniform(-.1,.1);B.tube([(x,-.85+d,z),(x+q.uniform(-.03,.03),.85+d,z+q.uniform(-.01,.02))],q.uniform(.12,.152),W_,n,0,True)
    [B.tube([(s*1.33,y,0),(s*1.38,y,1.25)],.05,W_,6) for s in(-1,1) for y in(-.55,.55)];B.bloc(SOL,-1.3,1.3,-.9,.9,0,1.05);B.tube([(2.2,.2,0),(2.2,.2,.52)],.3,W_,12 if B.pres else 7,0,True);B.bloc(SOL,1.95,2.45,-.05,.45,0,.5)
    if not B.loin: [B.boite(sols(2.2+.75*C_(a),.2+.7*S__(a),.0,a*70),-.2,.2,-.07,.07,.0,.13,W_,"xXyYzZ",fil='x') for a in(.4,1.5,2.7,3.8,5.2)];B.barre((2.2,.2,.5),(2.62,.26,1.05),(0,1,0),.035,.05,W_);B.boite(sols(2.24,.2,.5,8),-.03,.17,-.02,.02,-.02,.12,PE,"xXyYzZ",GRIS)
    [touffe(B,x,y,0,.8,5) for x,y in((-1.6,.4),(1.55,-.8),(.2,1.05))]
def camp(B):
    '''where the soldiers ate: a ring of stones, a tripod and its pot, two benches, a table'''
    for i in range(9): a=i*.698;r=sols(.62*C_(a),.62*S__(a),0,a*57+20*(i%3));B.boite(r,-.14,.14,-.17,.17,0,.17+.05*(i%2),(PI_,VI)[i%2],"xXyYZ",ch=.03 if B.pres else 0)
    if not B.loin: [B.tube([(.4*C_(a),.4*S__(a),.06),(-.1*C_(a),-.1*S__(a),.2)],.055,W_,6,0,True) for a in(.3,2.2,4.1)];[B.tube([(.95*C_(a),.95*S__(a),0),(0,0,1.75)],.025,PE,5,SOMBRE) for a in(.9,3.,5.1)];B.tube([(0,0,1.7),(0,0,.86)],.008,PE,4,GRIS);B.tour((0,0,.55),[(.0,0),(.15,.02),(.2,.12),(.19,.28),(.2,.3)],PE,10,SOMBRE)
    base27.banc(B,1.7,.3,0,80,1.8);base27.banc(B,-.5,-1.7,0,8,1.8);r=sols(-2.1,.9,0,24);B.boite(r,-.95,.95,-.42,.42,.7,.76,W_,"xXyYzZ",fil='x');[B.boite(r,*sorted((s*.8,s*.72)),-.36,.36,0,.7,W_,"xXyY",fil='y') for s in(-1,1)];B.bloc(r,-.95,.95,-.42,.42,0,.76);pose(B,KIT['tf_caisse_p'],-2.2,-.6,0,35)
def tente_mil(B):
    '''the large tent of the army, open at both ends, one goes through'''
    X,Y,h,H=3.6,2.2,1.75,2.75;TT='ind_toile';t=11
    for s in(-1,1):
        for e in(1,-1): quad(B,[(-X,s*(Y+.25),h-.12),(X,s*(Y+.25),h-.12),(X,0,H),(-X,0,H)],(0,s*e,1.*e),TT,t,bute=e>0);quad(B,[(-X,s*(Y+.1),0),(X,s*(Y+.1),0),(X,s*Y,h),(-X,s*Y,h)],(0,s*e,0),TT,t,bute=e>0)
        for x in(-X,X):
            for e in(1,-1): quad(B,[(x,s*(Y+.1),0),(x,s*1.05,0),(x,s*.95,h+.35),(x,s*Y,h)],(e,0,0),TT,t,bute=e>0);quad(B,[(x,s*Y,h),(x,s*.95,h+.35),(x,0,H-.02)],(e,0,0),TT,t)
            if not B.loin: B.boite(R((x,s*1.05,0),(0,s,0),(0,0,1)),-.02,.2,.05,2.0,-.07,.07,TT,"xXyYzZ",SOMBRE)
        if B.pres: [quad(B,[(x-.32,s*(Y+.108),.75),(x+.32,s*(Y+.108),.75),(x+.32,s*(Y+.06),1.3),(x-.32,s*(Y+.06),1.3)],(0,s,0),TT,CREME) for x in(-1.9,0,1.9)]
    if not B.loin:
        [B.tube([(x,0,0),(x,0,H)],.04,PE,6,GRIS) for x in(-X+.15,0,X-.15)];[B.tube([(x,s*(Y+.25),h-.12),(x*1.04,s*(Y+1.25),0)],.011,PE,4,CREME) for x in(-X,-1.2,1.2,X) for s in(-1,1)] if B.pres else 0
        for x,s,c in((-2.3,-1,BLEU),(1.9,1,OLIVE),(-2.2,1,OLIVE)): r=sols(x,s*1.55,0,0);B.boite(r,-.95,.95,-.36,.36,.38,.46,TT,"xXyYzZ",c);B.boite(r,.6,.92,-.3,.3,.46,.56,TT,"xXyYZ",CREME);[B.boite(r,a-.03,a+.03,-.34,.34,0,.38,PE,"xXyY",SOMBRE) for a in(-.8,.8)]
    pose(B,KIT['tf_caisse_g'],2.3,-1.35,0,6);pose(B,KIT['tf_caisse_p'],1.1,-1.55,0,25)
def mur_haut(B,g,L=7.6,h=5.2,m=PI_):
    '''a tall piece of wall that stops the long views: a blind window high up, buttresses, ivy, fallen stones'''
    ruine(B,(-L/2,-.42),(L/2,-.42),0.,h,.85,m,g,None,prof=((1.,.92,.97,.9),(.9,1.,.95,.88))[g%2]);r=R((0,-.42,0),(1,0,0),(0,0,1))
    if not B.loin: [(base27.arc(B,f,-.7,.7,3.1,3.75,.02,m,jamb=2.1,dos=False),B.boite(f,-.7,.7,2.1,3.75,-.02,.015,VI,"Z"),B.boite(f,-.95,.95,1.95,2.1,0,.12,PI_,"xXyYzZ")) for f in(r,R((0,.43,0),(-1,0,0),(0,0,1)))]
    pierres(B,L*.3,-1.4,0.,1.6,.6,8,.6,g);pierres(B,-L*.28,1.3,0.,1.6,.6,7,.6,g+3)
def massif(B,g,n=7,R0=1.2): quad(B,[(0,0,0),(.05,0,0),(0,0,.05)],(0,-1,0),VI);q=random.Random(g);[(fleur if i%2 else touffe)(B,R0*q.gauss(0,.5),R0*q.gauss(0,.45),0,q.uniform(.75,1.25),g) for i in range(n)]
K=dict(fs_charrette=charrette,fs_bois=bois,fs_camp=camp,fs_tente_mil=tente_mil,fs_mur_haut=lambda B:mur_haut(B,2),fs_mur_haut_b=lambda B:mur_haut(B,5,6.4,4.8,VI),fs_fleurs_a=lambda B:massif(B,3),fs_fleurs_b=lambda B:massif(B,8,10,1.7),fs_pan_a=lambda B:pan(B,0),fs_pan_b=lambda B:pan(B,1,4.8,2.8,VI),fs_pan_c=lambda B:pan(B,5,5.4,3.1,PI_,(2.,4.,2.35)),fs_coin=coin,fs_canon=canon,fs_tas_a=lambda B:tas(B,1),fs_tas_b=lambda B:tas(B,4,18,1.4),fs_blocs_a=lambda B:blocs_(B,1),fs_blocs_b=lambda B:blocs_(B,2),fs_puits=puits,fs_tente=tente,fs_tente_b=lambda B:tente(B,CREME),fs_radio=radio,fs_colonne=colonne,fs_herbes_a=lambda B:herbes(B,1),fs_herbes_b=lambda B:herbes(B,2,9,1.8))
if __name__=='__main__':
    P=Paquet()
    for n,f in K.items():
        try: fab(P,n,f,6 if 'vite' in sys.argv else 14)
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-500:],flush=True)
    ecrit(P,'fs_kit')
