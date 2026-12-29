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
GRILLE=(-68.,15.8,-38.5,48.5);COIN_NE=((15.8,36.5),(6.5,48.5));COIN_NO=((-57.,48.5),(-68.,34.));PORTES=dict(sud=-26.,nord=-26.,est=-.5)      # cloture : u0, u1, v0, v1 ; portail au sud (6 m), portillons au nord et a l'est (2 m)
# ---- pour l'equipe suivante : sorte, u, v, tour, raison (rien n'est pose)
PLACES=[('car scolaire',12.2,-54.,90,'place 1'),('car scolaire',16.8,-54.,90,'place 2'),('paniers de basket',-44.,-31.6,90,'bout sud'),('paniers de basket',-44.,-5.4,-90,'bout nord'),('buts de hand',42.,-46.,0,'terre battue'),('buts de hand',82.,-46.,180,'terre battue'),
 ('mat et drapeau uni',-34.,8.,0,'cour d honneur'),('bancs (4)',-30.6,-14.,90,'le long de l allee, dos a la pelouse'),('abri a velos',9.,-20.,90,'contre la grille est'),('poubelles',3.6,-3.6,0,'derriere la cantine'),
 ('9 tables de classe + bureau',-47.4,10.,0,'classe 1 ; tableau au mur sud de chaque classe'),('rayonnages + 4 tables',-4.4,28.,0,'bibliotheque, rez-de-chaussee est'),('porte-manteaux',-41.9,16.,90,'couloir ouest'),('casiers',-10.1,16.,90,'couloir est'),
 ('banque d accueil',-26.,37.,180,'fond du hall'),('8 tables longues',-6.,-16.,0,'refectoire'),('fourneaux, eviers',-6.,-5.,0,'cuisine'),('paniers + gradins + tapis',54.,-15.,0,'gymnase'),('lits, malles',-46.,20.,0,'combles, aile ouest')]
ARBRES=[*[(-32.6,v,'tilleul') for v in(-28.,-19.,-10.)],*[(-19.6,v,'tilleul') for v in(-19.,-10.)],*[(9.,v,'platane') for v in(8.,18.,28.,38.)],*[(-60.,v,'platane') for v in(0.,12.,24.,36.)],*[(u,45.5,'peuplier') for u in(-46.,-38.,-14.,-6.)],*[(74.,v,'platane') for v in(-24.,-14.,-4.)]]
