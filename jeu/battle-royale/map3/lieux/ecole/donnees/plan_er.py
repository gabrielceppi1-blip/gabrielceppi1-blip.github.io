"""plan_er.py : DERNIER-RANG, l'ecole (29 dec.). Repere (u, v) du lieu : u vers la droite de l'entree, v vers le fond ; W = vers la carte. Soleil : il vient du bas (v negatif), donc la grande facade regarde v negatif.
Trois couleurs : brique, pierre creme, vert bouteille ; touches jaunes. Repere de loin : le clocheton (23 m)."""
import json,math
_p=next(q for q in json.load(open('/tmp/claude-0/s/676820219990/scratchpad/equipes/terrain3/donnees/plan3.json'))['lieux'] if q['nom']=='DERNIER-RANG')
O=(_p['x'],_p['y']);TOUR=_p['tour'];ZL=_p['z'];_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c);L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
CONTOUR=[L(*q) for q in _p['contour']]
rc=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
U_=[(-26,-24),(-14,-24),(-14,0),(14,0),(14,-24),(26,-24),(26,12),(-26,12)]        # toit du batiment principal ; l'avant-corps (11 x 4,4 m) avance dans la cour
BAT=dict(
 principal=dict(u=-26.,v=28.,a=0,P=U_),               # U autour de la cour d'honneur : hall, couloirs, classes, bibliotheque, combles
 internat=dict(u=-60.5,v=-19.,a=90,P=rc(-11,11,-5,5)),      # ferme la cour cote ouest, facade vers la cour
 cantine=dict(u=-6.,v=-12.5,a=0,P=rc(-8.6,6,-10,10)),       # cote est, verriere vers l'allee
 gardien=dict(u=-16.2,v=-31.,a=-90,P=rc(-4.2,4.2,-3.6,3.6)),   # a droite du portail
 gymnase=dict(u=54.,v=-15.,a=-90,P=rc(-14.6,10,-17,14)))     # pignon vers l'allee des cars, long cote vers le terrain de sport
ALLEE=(-29.,-23.,-41.1,21.4)                    # du portail au perron, axe u = -26
COUR=(-53.,1.,-3.,28.);BASKET=(-51.5,-36.5,-32.5,-4.5)      # cour dallee ; terrain de basket peint (15 x 28)
RUE=[(-74.,-38.5),(-62.,-44.),(24.,-44.),(24.,5.5)];RUE_L=2.9          # de la route ouest a la route est, devant la grille
CARS=(8.,32.,-61.,-46.5);SPORT=(40.,84.,-60.,-32.)       # parking a cars, 3 places ; terre battue 44 x 28
GRILLE=(-68.,15.8,-38.5,47.2);COIN_NE=((15.8,33.),(3.,47.2));COIN_NO=((-53.5,47.2),(-68.,29.));PORTES=dict(sud=-26.,nord=-26.,est=-.5)      # cloture : u0, u1, v0, v1 ; portail au sud (6 m), portillons au nord et a l'est (2 m)
# ---- pour l'equipe suivante : sorte, u, v, tour, raison (rien n'est pose)
PLACES=[('car scolaire',12.2,-54.,90,'place 1'),('car scolaire',16.8,-54.,90,'place 2'),('paniers de basket',-44.,-31.6,90,'bout sud'),('paniers de basket',-44.,-5.4,-90,'bout nord'),('buts de hand',42.,-46.,0,'terre battue'),('buts de hand',82.,-46.,180,'terre battue'),
 ('mat et drapeau uni',-34.,8.,0,'cour d honneur'),('bancs (4)',-30.6,-14.,90,'le long de l allee, dos a la pelouse'),('abri a velos',9.,-20.,90,'contre la grille est'),('poubelles',3.6,-3.6,0,'derriere la cantine'),
 ('9 tables de classe + bureau',-47.4,10.,0,'classe 1 ; tableau au mur sud de chaque classe'),('rayonnages + 4 tables',-4.4,28.,0,'bibliotheque, rez-de-chaussee est'),('porte-manteaux',-41.9,16.,90,'couloir ouest'),('casiers',-10.1,16.,90,'couloir est'),
 ('banque d accueil',-26.,37.,180,'fond du hall'),('8 tables longues',-6.,-16.,0,'refectoire'),('fourneaux, eviers',-6.,-5.,0,'cuisine'),('paniers + gradins + tapis',54.,-15.,0,'gymnase'),('lits, malles',-46.,20.,0,'combles, aile ouest')]
ARBRES=[*[(-32.6,v,'tilleul') for v in(-28.,-19.,-10.)],*[(-19.6,v,'tilleul') for v in(-19.,-10.)],*[(9.,v,'platane') for v in(8.,18.,28.,38.)],*[(-60.,v,'platane') for v in(0.,12.,24.,36.)],*[(u,45.5,'peuplier') for u in(-46.,-38.,-14.,-6.)],*[(74.,v,'platane') for v in(-24.,-14.,-4.)]]
# ==== 2e morceau : sols communs au modele et au terrain, bouts de rue en pente, tout ce qui habite le lieu
import numpy as np
def pente(u,v):
    """the two ends of the street go down to the real road, then dive just under it"""
    u,v=np.asarray(u,float),np.asarray(v,float);c=lambda t:np.clip(t,0,1);return -.50*c((-60.-u)/13.)-.25*c((-73.-u)/3.)-np.where(u>20.95,.22*c((v-1.)/4.5)+.25*c((v-5.5)/2.5),0.)
def surfaces(sh,AF):
    bo=lambda q:sh.box(q[0],q[2],q[1],q[3]);bat=sh.union_all([AF.translate(AF.rotate(sh.Polygon(b['P']),b['a'],origin=(0,0)),b['u'],b['v']) for b in BAT.values()]+[sh.box(-31.5,23.6,-20.5,28)])
    ru=sh.union_all([sh.LineString(RUE).buffer(RUE_L,cap_style='round',join_style='round',quad_segs=6),bo(CARS)]).buffer(2.5).buffer(-2.5);bk,al,sp=bo(BASKET),bo(ALLEE),bo(SPORT)
    da=sh.union_all([sh.box(-53.2,-3,1.6,28),bat.buffer(1.3,join_style='mitre').intersection(sh.box(-53.6,2.5,1.6,41.6)),sh.box(-53.9,-33.8,-51.5,-3),sh.box(-51.6,-33.8,-29,-32.4),sh.box(-17.4,-24,-14,-3),sh.box(-23.1,-32.1,-19.7,-29.9),sh.box(1.5,-1.9,21.2,.9),sh.box(26.8,-17,37,-13),sh.box(-27.4,41,-24.6,52.),sh.box(40.,-27.,66.,-25.),sh.box(51,-32,57,-26)]).difference(bat.buffer(-.3,join_style='mitre')).difference(sh.union_all([al,bk,ru]))
    return dict(bat=bat,ru=ru,bk=bk,al=al,sp=sp,da=da,bouts=sh.union_all([sh.box(-80,-60,-59,-30),sh.box(20.9,.9,30,12)]),jonc=sh.union_all([sh.Point(RUE[0]).buffer(4.),sh.Point(RUE[-1]).buffer(3.4)]))
def _loc(n,x,y): b=BAT[n];g=math.radians(b['a']);return b['u']+x*math.cos(g)-y*math.sin(g),b['v']+x*math.sin(g)+y*math.cos(g)
DEDANS=[];DEHORS=[]          # DEDANS : batiment, nom, x, y, z, tour (repere du batiment) ; DEHORS : nom, u, v, z ou None (au sol), tour
def _a(n,L_): DEDANS.extend((n,*q) for q in L_)
R0,R1,R2=.45,4.65,8.65
def _classe(s,ya,z): X=20.4*s;_a('principal',[('er_rangee',X,ya+4.5+2.0*k,z,-90) for k in range(3)]+[('ml_mb_bureau',X,ya+2.35,z,0),('ml_mb_chaise',X,ya+1.5,z,180)])
for s_,y_,z_ in((-1,-23.76,R0),(-1,-12.,R0),(-1,0.,R0),(1,-23.76,R0),(-1,-23.76,R1),(-1,-12.,R1),(-1,0.,R1)): _classe(s_,y_,z_)
_a('principal',[('sf_m_casier',s*16.83,ya+4.2+.76*k,R0,0 if s<0 else 180) for s,ya in((-1,-23.76),(-1,-12.),(1,-23.76)) for k in range(4)])
_a('principal',[('er_banc',-5.08,5.7,R0,90),('er_banc',5.08,5.7,R0,90),('ml_mb_horloge',2.9,11.47,R0,0),('ml_mb_bureau',-2.9,10.25,R0,180),('ml_mb_chaise',-2.9,11.1,R0,0),('sf_m_plante',-4.85,11.25,R0,0),('sf_m_plante',4.85,11.25,R0,40),
 ('ml_mb_bureau',-8.6,10.2,R0,180),('ml_mb_chaisebureau',-8.6,11.1,R0,0),('ml_mb_biblio_h',-10.5,5.4,R0,90),('ml_mb_club',-6.35,4.4,R0,-90),
 ('sf_m_bureau',8.6,10.2,R0,90),('sf_m_chaise_b',8.6,11.05,R0,-90),('sf_m_pc',8.6,10.2,R0+.72,90),('ml_mb_armoire_b',10.35,5.4,R0,-90)])
_a('principal',[('ml_mb_grandbiblio',17.5,-6.5+2.6*k,R0,90) for k in range(5)]+[('ml_mb_grandbiblio',24.35,y+d,R0,a) for y in(-6.,0.,6.) for d,a in((-.23,0),(.23,180))]+[('ml_mb_table',20.4,y,R0,0) for y in(-6.,0.,6.)]+[('ml_mb_chaise',20.4+dx,y+d,R0,a) for y,dx,d,a in((-6.,-.55,-.95,180),(-6.,.55,-.95,180),(-6.,0.,.95,0),(0.,.5,-.95,180),(0.,-.5,.95,0),(0.,.55,.95,0),(6.,0.,-.95,180),(6.,-.4,.95,0))]+[('ml_mb_globe',20.4,9.1,R0,0)])
_a('principal',[('ml_mb_piano',3.6,5.5,R1,-90),('er_banc',-2.6,5.6,R1,90),('er_banc',-3.9,5.6,R1,90),('ml_mb_chester',25.05,-17.5,R1,-90),('ml_mb_club',21.4,-16.5,R1,90),('ml_mb_club',21.4,-18.5,R1,90),('ml_mb_table',23.3,-17.5,R1,90)]+[('sf_m_lit_vieux',24.6,-9.4+2.2*k,R1,180) for k in range(4)]+[('ml_mb_armoire',17.75,-6.,R1,90),('ml_mb_table',21.2,6.,R1,90),('ml_mb_chaise',20.15,6.,R1,90),('ml_mb_chaise',22.25,6.,R1,-90)])
_a('principal',[('ml_mb_lit_fer',-23.75,y,R2,90) for y in(-16.5,-10.5,-4.5,1.5)]+[('ml_mb_malle',-22.3,y,R2,90) for y in(-16.5,-10.5,-4.5)]+[('ml_mb_armoire',23.9,-10.5,R2,-90),('ml_mb_malle',23.9,-4.5,R2,90),('ml_mb_malle',23.9,1.5,R2,90)])
_a('cantine',[('er_tablecantine',x,y,.13,0) for y in(-7.6,-4.8,-2.) for x in(-2.75,2.75)]+[('er_banc',-8.02,y,.10,90) for y in(-4.4,4.4)]+[('er_four',-3.5,9.25,.13,-90),('er_four',-2.05,9.25,.13,-90),('sf_m_lavabo',2.6,9.5,.13,-90),('sf_m_lavabo',3.5,9.5,.13,-90),('ml_mb_table',-2.6,6.2,.13,0)])
_a('gymnase',[('er_panier_mur',0.,-13.72,.13,90),('er_panier_mur',0.,10.56,.13,-90)]+[('er_tapis',8.1,2.6+1.3*k,.14,0) for k in range(4)]+[('er_barre',8.1,-3.4,.13,90),('er_barre',8.1,-5.2,.13,90),('er_banc',9.2,-8.4,.13,90),('er_banc',9.2,-10.8,.13,90),('er_banc',-9.2,-4.6,.13,90),('sf_m_casier',-13.7,3.2,.13,-90),('sf_m_casier',-13.7,-4.0,.13,90),('sf_m_casier',-13.7,-4.82,.13,-90)])
DEHORS+=[('cf_car',12.2,-53.9,0.,90),('cf_car2',16.8,-53.9,0.,90),('break_bleu',21.4,-50.6,0.,90),('er_panier',-44.,-31.9,.03,90),('er_panier',-44.,-5.1,.03,-90),('er_but',42.,-46.,.02,0),('er_but',82.,-46.,.02,180)]
DEHORS+=[('vt_banc',u,v,None,a) for u,a in((-29.9,90),(-22.1,-90)) for v in(-24.,-14.5,-5.5)]+[('vt_poubelles',.8,-16.5,None,90),('vt_poubelles',38.6,-20.5,None,90),('er_velos',10.9,-20.,None,90)]+[('er_velo',10.35,-20.9+.6*k,None,0) for k in range(4)]
ARBRE=dict(tilleul='arbre_erable',platane='arbre_hetre',peuplier='arbre_peuplier')
def objets():
    """everything in place coordinates: name, u, v, z (or None), turn"""
    return [(n,*[round(k,3) for k in _loc(b,x,y)],z,(a+BAT[b]['a'])%360) for b,n,x,y,z,a in DEDANS]+[tuple(q) for q in DEHORS]
TOTAL=len(DEDANS)+len(DEHORS)+len(ARBRES);assert TOTAL<=180,TOTAL
