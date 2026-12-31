"""Le plan cote de TOLE-FROIDE : repere du quartier (u vers le sud-est le long de la route, v vers le nord-est), niveaux, poses."""
import math
O=(283.,-41.);K=math.sqrt(.5)
def W(u,v): return O[0]+(u+v)*K,O[1]+(v-u)*K
def L(x,y): x-=O[0];y-=O[1];return (x-y)*K,(x+y)*K
TOUR=-45.
# niveaux (m du jeu)
ZA,ZB,ZC,ZD,ZQ,ZT=7.2,8.9,4.6,7.3,7.1,11.3   # cour nord, terrasse, cour des conteneurs, cour ouest, quai, dalle
# plateformes : (u0,u1,v0,v1,z)
PADS=[(-17,48,8,45.4,ZA),(-53,-17,5.5,37.5,ZB),(-51,-16.5,-36.5,-6.5,ZD),(-16.5,45,-11.9,-3,ZQ),(-16.5,45,-46.5,-11.9,ZC)]
ROUTE=[(-50,3.5),(-43.9,2.3),(-38.2,.4),(-32.4,-1),(-26.4,-1.5),(-20.4,-.9),(-14.5,.2),(-8.7,1.8),(-2.9,3.2),(3,4),(9,4.2),(15,3.7),(20.9,2.8),(26.8,1.8),(32.7,.9),(38.8,.1),(44.4,-.1),(50,0)]
def vr(u):
    for a,b in zip(ROUTE,ROUTE[1:]):
        if a[0]<=u<=b[0]: return a[1]+(b[1]-a[1])*(u-a[0])/(b[0]-a[0])
    return ROUTE[0][1] if u<0 else ROUTE[-1][1]
BAT=[ # nom, u, v, z, tour local
 ('entrepot_tf_a',14,24,ZA,0),('entrepot_tf_b',-33,-21,ZD,0),('entrepot_tf_atelier',-38,17,ZB,0),('cheminee_tf',-23.5,28.5,ZB,0),('entrepot_tf_eau',-34.6,30.6,ZB,0),('entrepot_tf_dalle',11,3,ZA,0),('grue_tf_portique',31.6,-30,ZC,0),
 ('entrepot_tf_sol_a',17,26,ZA,0),('entrepot_tf_sol_b',-34,21,ZB,0),('entrepot_tf_sol_c',15,-29,ZC,0),('entrepot_tf_sol_d',-33,-21,ZD,0)]
h=2.59;C='tf_conteneur_'
# conteneurs : couleur, u, v, z (niveau de pose + etages), tour, genre (f ferme, o ouvert d'un bout, t traversant)
CONT=[('bleu',-3,-14.8,ZC,0,'f'),('orange',4.2,-14.8,ZC,0,'f'),('vert',31,-14.8,ZC,0,'f'),
 ('creme',7,-23.4,ZC,90,'f'),('bleu',9.6,-23.4,ZC,90,'f'),('orange',7,-23.4,ZC+h,90,'f'),
 ('vert',17.6,-21.6,ZC,0,'t'),('bleu',17.6,-21.6,ZC+h,0,'p'),('orange',17.4,-27.6,ZC,0,'f'),
 ('bleu',26.4,-23.6,ZC,90,'f'),('vert',29,-23.6,ZC,90,'f'),('vert',26.6,-29.4,ZC,0,'f'),('creme',26.6,-29.4,ZC+h,0,'f'),('orange',26.6,-29.4,ZC+2*h,0,'f'),('creme',31.6,-23.6,ZC,90,'f'),
 ('orange',-5.4,-24.2,ZC,90,'o'),('vert',-1.2,-29.4,ZC,0,'f'),
 ('bleu',1.2,-38.6,ZC,0,'t'),('orange',9.4,-35.4,ZC,90,'f'),('vert',16.4,-37.6,ZC,0,'f'),('creme',16.4,-37.6,ZC+h,0,'p'),('bleu',24.6,-34.4,ZC,0,'f'),('orange',33.4,-33.4,ZC,90,'f'),('vert',36,-33.4,ZC,90,'f'),('bleu',36,-33.4,ZC+h,90,'f'),('creme',41,-24,ZC,90,'t'),
 # cour nord et cour ouest
 ('vert',37.2,30.6,ZA,90,'f'),('orange',39.8,30.6,ZA,90,'t'),('bleu',37.2,30.6,ZA+h,90,'f'),('creme',34.4,38.6,ZA,0,'f'),('orange',-21.4,-32.2,ZD,0,'f'),('bleu',-47,-32.2,ZD,0,'o'),('vert',-6.6,34.6,ZA,90,'f'),('creme',-49.4,28.6,ZB,90,'f'),('bleu',-9.2,34.6,ZA,90,'f')]
INST=[]
def p(n,*Q):
    for q in Q: INST.append((n,*(tuple(q)+(0,))[:4]))
_vu={}
for c,u,v,z,t,g in CONT:
    if g=='f': _vu[c]=_vu.get(c,0)+1;g='fb'[_vu[c]%2]          # un sur deux porte l'autre nom et l'autre rouille
    p(C+c+{'f':'','o':'_ouvert','t':'_traversant','p':'_plie','b':'_b'}[g],(u,v,z,t))
S=ZC;A=ZA;B_=ZB;D_=ZD;Q_=ZQ
p('tf_planches',(12.8,-31.4,S,20),(-9.6,-19.6,S,90),(21.8,-24.6,S,95),(35.2,-27.2,S,5),(3.2,-32.4,S,0),(29.6,-40.6,S,12),(-9.2,-36.6,S,85),(32.6,18.6,A,88),(3.4,12.4,A,3),(-22.6,10.4,B_,15),(-17.8,-13.2,D_,90),(-33.2,-33.6,D_,2),(24.4,40.2,A,0),(-3.8,20.2,A,92))
p('tf_caisse_g',(2.2,-19.9,S,8),(3.7,-20.3,S,-14),(19.6,-31.4,S,30),(12.6,-40.6,S,4),(13.9,-18.4,S,5),(38.2,-38.6,S,12),(-8.6,-31.6,S,40),(35.6,12.6,A,10),(37.2,13.2,A,-18),(35.62,12.62,A+1.1,16),(-8.4,14.2,A,12),(-26.8,8.4,B_,8),(-43.6,8.2,B_,-5),(-21.2,-9.4,D_,20),(-48,-12.2,D_,3),(26.2,-6.4,Q_,6),(27.8,-6.8,Q_,-9),(26.22,-6.42,Q_+1.1,12),(41.2,20.4,A,15),(8.4,-3.2,ZT,8),(13.6,6.8,ZT,-12),(-14.6,-26,S,0))
p('tf_caisse_p',(3.1,-19.1,S,25),(18.6,-32.3,S,-8),(12.9,-39.2,S,16),(-7.6,-30.8,S,5),(36.4,14.4,A,40),(-8.1,15.6,A,-20),(-25.4,8.9,B_,33),(-20,-9.9,D_,-10),(28.9,-5.7,Q_,20),(9.8,-2.8,ZT,31),(13.4,8.1,ZT,5),(41.9,21.6,A,-9),(-42.2,8.6,B_,17),(-3.4,-6.2,Q_,12),(30.9,-18.4,S,8))
p('tf_bidons_bleus',(20.4,-18.8,S,0),(6.2,-28.4,S,60),(32.2,-18.4,S,130),(-10.2,-27.2,S,20),(14.6,-9.2,Q_,10),(-12,24.4,A,0),(33.6,24.2,A,70),(-46.6,12.4,B_,40),(-18.4,-24.8,D_,15),(27.2,-41.4,S,45),(7,2.2,ZT,0),(31.6,12.2,A,30))
p('tf_bidons_uses',(-6.4,-20.2,S,0),(13.4,-24.6,S,80),(40.8,-28.2,S,10),(20.8,-41.8,S,35),(-11,13.2,A,30),(43.4,14.2,A,100),(-28.2,27.6,B_,0),(-48.6,-20.4,D_,60),(37.6,-8.2,Q_,0),(29.8,36.4,A,20),(-24.2,-9.6,D_,45))
p('tf_muret',(-24,3.6,8.1,4),(-15.8,5.4,7.5,14),(-2,8.2,7.15,10),(21.4,8.2,7.1,-8),(33.6,6.2,A-.1,-6),(-36.4,-5.6,8.3,-3),(-27.8,-6.3,7.9,0),(-10.2,-3.4,Q_,16),(24.2,-2.6,Q_,-12),(36.4,-4.6,Q_,-6),(9.2,10.6,ZT,0),(43.6,8,A,86),(2,-41.8,S,0),(22,-38.6,S,75),(43.4,-6.2,Q_-.2,-80))
p('tf_bloc',(16.2,-15.2,S,4),(24.2,-17.6,S,90),(22.4,-17.2,S,12),(1.2,-25.8,S,30),(38.4,-26.8,S,0),(-12.6,-34.6,S,90),(30.4,-37.2,S,80),(-12.2,9.6,A,20),(17,12.2,A,2),(30.4,27.6,A,90),(-19.4,16.2,B_,45),(-31.6,7.8,B_,5),(-16.9,-19.4,D_,85),(-39,-8.8,D_,0),(4.8,-5.6,Q_,70),(14.8,-1.4,ZT,90),(40.6,37.4,A,30),(-41,30.4,B_,12),(-28,33.6,B_,80),(12,-20.2,S,85),(-12.6,18.6,A,88))
p('tf_benne',(24.6,11.4,A,2),(39.8,-31.8,S,88),(-19.6,21.4,B_,88),(-37.6,-32.6,D_,4),(-4.6,-34.2,S,86))
p('tf_bobine',(-6.8,-38.8,S,30),(40.8,-36.6,S,0),(12.6,-16.6,S,70),(33.4,32.4,A,20),(-24.6,17.6,B_,60),(-47.6,-26.6,D_,0),(-6.8,10.4,A,45),(8.6,40.2,A,10),(32.4,-9.4,Q_,80),(42.2,27.6,A,40))
p('tf_chariot',(7.4,-8.6,Q_,25),(19.2,12.6,A,80),(-29.6,-10.6,D_,15),(-33.6,8.8,B_,-30),(-1.4,-20,S,60),(28.8,-10.8,Q_,95))
p('tf_citerne',(-3.4,39.6,A,0),(36.6,-17.9,S,0))
p('tf_escalier',(35.4,-23.6,S,180),(-6.8,-29.4,S,0),(5.7,-34.6,S,0))
p('tf_rampe',(-9.2,-40.4,S,90),(32.6,22.4,A,270))
p('tf_passerelle',(22.9,-21.6,ZC+h,0),(12.65,-21.6,ZC+h,0),(11.4,-37.6,ZC+h,0))
p('tf_caisse_g',(29,-25.4,ZC+h,5),(-1.8,-29.2,ZC+h,12));p('tf_caisse_p',(26.2,-21.6,ZC+h,20),(9.8,-25.6,ZC+h,-12),(-.6,-29.8,ZC+h,30));p('tf_palette',(-2.6,-14.9,ZC+h,8),(18.8,-9.4,Q_,4),(18.8,-9.4,Q_+.144,9),(-41.6,-8.6,D_,20),(28.2,9.9,A,-6),(-20.6,9.2,B_,12),(13.8,-41.8,S,70))
# grillage sur muret : tous les 4 m, avec des passages
def ligne(u0,v0,u1,v1,z,sauf=(),n='tf_grillage'):
    d=math.hypot(u1-u0,v1-v0);k=max(1,round(d/4));a=math.degrees(math.atan2(v1-v0,u1-u0))
    for i in range(k):
        if i not in sauf: f=(i+.5)/k;p(n,(u0+(u1-u0)*f,v0+(v1-v0)*f,z(f) if callable(z) else z,a))
# cloture pleine (tole, brique) : on ne voit plus la campagne a travers ; deux ou trois grillages la ou un mur est derriere
def mele(u0,v0,u1,v1,z,noms,sauf=()):
    d=math.hypot(u1-u0,v1-v0);k=max(1,round(d/4));a=math.degrees(math.atan2(v1-v0,u1-u0))
    for i in range(k):
        if i not in sauf: f=(i+.5)/k;INST.append((noms[i%len(noms)],round(u0+(u1-u0)*f,3),round(v0+(v1-v0)*f,3),z,round(a,2)))
PT_,PB_,PC_,PV_=('tf_palissade_'+k for k in('tole','bleue','creme','verte'));M1,M2,M3,M4=('tf_mur_%d'%k for k in(1,2,3,4))
mele(-14.6,-45,43,-45,S,(PT_,PT_,PC_,PT_,PV_,PT_,PT_),(4,10));mele(43.2,-44.6,43.2,-14,S,(PB_,PT_,PT_,PC_),(3,))
mele(46.8,9.6,46.8,43.6,A,(M1,M4,M4,M3),(4,));mele(46.6,43.7,-13.,43.7,A,(M4,M4,M1,PT_,PT_,PB_,PT_,M4,M3,M4),(4,11))
mele(-15.4,-35.8,-50.2,-35.8,D_,(PT_,PC_,PT_,PT_,PV_),(4,));mele(-50.3,-35.4,-50.3,-7.4,D_,(M2,M2,M4,M2),(3,));mele(-51.8,8,-51.8,36.6,B_,(M4,M1,M4,M3),(2,));mele(-51.6,36.8,-17.4,36.8,B_,(PT_,PT_,PV_,PT_),(5,))
# chicanes : des conteneurs et des sacs poses PAR TERRE en travers d'une moitie de la chaussee, l'autre reste libre (3,6 m ou plus). Pas de remorque : la route penche, le jeu ne sait pas pencher un objet
REM=[('tf_sacs',-34.6,.95,92),('tf_sacs',-34.45,3.75,88),('tf_sacs',-19.4,-2.2,-86),('tf_sacs',-19.6,-4.98,-92),('tf_conteneur_vert_b',-4.6,5.75,84),('tf_conteneur_creme_b',23.2,-1.2,-94),('tf_conteneur_orange_b',38.4,4.6,88)]      # la route monte a l'ouest : des sacs en deux morceaux suivent la pente, un conteneur s'y enfoncerait d'un demi-metre
PLATS=[(u,v,6.1 if 'cont' in n else 2.7,2.5 if 'cont' in n else 1.3,t,None) for n,u,v,t in REM]
for n,u,v,t in REM: INST.append((n,u,v,None,t))
import json as _j,os as _o
_f=_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'ajouts31.json')   # ce que vues31.py a ajoute pour couper les longues lignes de tir
if _o.path.exists(_f):
    for q in _j.load(open(_f)): INST.append(tuple(q))
_f=_f.replace('ajouts31','ajouts_tf')
if _o.path.exists(_f):
    for q in _j.load(open(_f)): INST.append(tuple(q))
_f=_f.replace('ajouts_tf','ajouts31')
EXT=[]   # vehicules et arbres deja dans l'ile
_f=_f.replace('ajouts31','remplit31')
if _o.path.exists(_f):
    for q in _j.load(open(_f)): (INST if q[0].startswith('tf_') else EXT).append(tuple(q))
DIM=dict(camionnette=(5.2,2.1,2.2),fourgon=(5.6,2.2,2.4),auto2_citadine_epave=(4.2,1.8,1.5),auto2_berline_epave=(4.7,1.9,1.5),break_bleu=(4.6,1.9,1.5),camion_armee=(7.,2.6,3.),arbre=(.5,.5,6.),sapin=(.5,.5,6.),buisson=(.1,.1,.3),lampadaire=(.3,.3,5.))
EMP=dict(tf_remorque=(6.6,2.5,3.75),tf_palissade=(4.,.3,2.6),tf_mur_=(4.4,.44,3.2),tf_palette=(1.2,.8,.15),tf_porte=(1.,.05,2.1),tf_conteneur=(6.06,2.44,2.59),tf_planches=(3.3,1.25,1.7),tf_caisse_g=(1.4,1.1,1.1),tf_caisse_p=(.8,.7,.7),tf_bidons_bleus=(1.6,1.3,.95),tf_bidons_uses=(1.6,1.3,.9),tf_muret=(3.,.62,1.05),tf_bloc=(1.6,.8,.8),tf_benne=(3.6,1.8,1.45),tf_bobine=(1.7,1.,1.7),tf_chariot=(1.7,.8,1.),tf_citerne=(7.2,2.6,3.),tf_escalier=(5.,1.3,2.6),tf_rampe=(4.2,1.6,1.3),tf_passerelle=(4.4,1.3,.2),tf_grillage=(4.,.3,.6),tf_sacs=(2.7,1.25,1.7),tf_mat=(1.,1.,9.))
def emprise(n): return next(EMP[k] for k in sorted(EMP,key=len,reverse=True) if n.startswith(k))
if __name__=='__main__': print(len(INST),'objets',len(BAT),'batiments')
# coffres : u, v, z, tour
COFFRES=[(2.2,31.6,ZA+4.1,0),(26.2,16.4,ZA+.1,180),(-44.6,12.6,ZB+3.5,90),(-31.4,20.8,ZB+.1,0),(-45,-27.8,ZD+.1,180),(-29,-13.7,ZD+2.76,0),(-5.4,-25.6,ZC+.17,90),(17.2,-37.6,ZC+2.59+.17,90),(8.2,12.6,ZT,180),(41.6,40.6,ZA,0)]
