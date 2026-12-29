"""plan_gf.py : plan cote du stade GRAND-FRISSON, repere local (u, v) centre sur le lieu, tourne comme plan3 (u vers l'est du lieu, v vers le nord). `python3 plan_gf.py [place]` : distances aux routes, lignes de tir a plat (place = recalcule les ecrans), dessin plan.png.
 Memes fonctions que vertige/donnees/plan_vt.py (contour_b, dpoly, drue, coeur, longues, pied, roule) : une equipe qui copie lieu_vt / verifie_vt / pose les retrouve."""
import json,math,sys,numpy as np
from scipy import ndimage as nd
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'equipes/fete29/';NOM='GRAND-FRISSON'
_p=next(q for q in json.load(open(S+'equipes/terrain3/donnees/plan3.json'))['lieux'] if q['nom']==NOM);O=(_p['x'],_p['y']);TOUR=_p['tour'];_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c);L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
rc=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
# ---- la fete : une terrasse haute a l'ouest (entree, 4,5 m plus haut), une cuvette au centre et a l'est (grand huit, manege, cirque)
PELOUSE=PISTE=rc(-990,-989,-990,-989);PLAT=[(3,-18),(29,-18),(29,17),(3,17)]      # PLAT : la place, niveau 0
ov=lambda a,b,n=12:[(a*math.cos(2*math.pi*(i+.5)/n),b*math.sin(2*math.pi*(i+.5)/n)) for i in range(n)]
BAT={
 'entree':dict(u=-60,v=-8,a=-90,g='B',Z=[0,3.4,6.8],P=rc(-15,15,-4,4),quoi="entree monumentale : deux tours a caisses, trois arches, galerie de l'orgue au-dessus, terrasse"),
 'direction':dict(u=-42,v=-22,a=180,g='B',Z=[0,3.8,7.0,10.2],P=[(-9,-6),(9,-6),(9,6),(-5,6),(-9,2.5)],quoi="maison de la direction : accueil, secours, bureaux, appartement, toit"),
 'glaces':dict(u=-35,v=29,a=90,g='B',Z=[0,3.6],P=rc(-9,9,-6,6),quoi="palais des glaces : labyrinthe, toit-terrasse"),
 'gaufre':dict(u=16,v=-28,a=180,g='B',Z=[0,3.8,7.0],P=rc(-9,9,-6,6),quoi="grande gaufrerie : salle, etage, toit"),
 'hante':dict(u=38,v=-36,a=180,g='B',Z=[0,3.4,6.8],P=rc(-8,8,-7,7),quoi="maison hantee pour rire : couloirs de travers, grenier, balcon, toit plat derriere la facade"),
 'autos':dict(u=-38,v=9,a=0,g='B',Z=[0],P=rc(-12,12,-8,8),quoi="autos tamponneuses sous leur grand toit"),
 'jeux':dict(u=43.4,v=27,a=0,g='B',Z=[0],P=rc(-9,9,-6,6),quoi="salle de jeux : bornes, billards, comptoir"),
 'hangar':dict(u=-55,v=38,a=0,g='B',Z=[0,2.9],P=rc(-11,11,-7,7),quoi="hangar de reparation des maneges, mezzanine, fosse"),
 'cirque':dict(u=16,v=36,a=0,g='B',Z=[0,2.1],P=ov(17,13),quoi="grand chapiteau raye : piste, gradins, coulisses"),
 'cantine':dict(u=-57,v=66,a=0,g='B',Z=[0,3.4,6.4],P=rc(-9,9,-6,6),quoi="cantine et dortoir des forains, toit"),
 'gare':dict(u=46.3,v=-7.94,a=-90,g='B',Z=[0,3.],P=rc(-9,9,-3.2,3.2),quoi="gare du grand huit : atelier dessous, quai a 2,4"),
 'manege':dict(u=38,v=8.6,a=0,g='M',Z=[.5],P=ov(7.6,7.6,16),quoi="carrousel a chevaux sous chapiteau"),
 'roue':dict(u=-10,v=10,a=0,g='M',Z=[0,2.6,5.2,7.8],P=rc(-8,8,-6,7),quoi="grande roue de 30 m : quai, passerelle de service a 5,2 puis palier de l'axe"),
 'chute':dict(u=-13,v=27,a=0,g='M',Z=[0,3.,6.],P=rc(-4.4,4,-4,4.4),quoi="tour de chute de 24 m, palier technique a 6"),
 'phare':dict(u=-13,v=42,a=0,g='M',Z=[0,6.6],P=ov(4.2,4.2,12),quoi="toboggan geant en phare raye, escalier dedans, galerie a 6,6")}
GH=dict(u=60,v=-10.5,a=-90,P=rc(-33,33,-13,13))      # grand huit : ouvrage a claire-voie, on passe dessous
# clotures : a, b, portillon (0 a 1 ou None), largeur, genre (P palissade peinte, T toile rayee, H haie en bac)
_enc=lambda x0,x1,y0,y1,c,g:[((a),(b),(g if k==c else None),3.4,'B') for k,(a,b) in zip('SENO',(((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x1,y1),(x0,y1)),((x0,y1),(x0,y0))))]
TOUR_=[[(-60,7.1),(-60,30.9)],[(-65.9,45.1),(-69,51),(-69,74),(15,74),(35.4,46.4),(38.2,35.2),(58,35.2),(76,14),(76,-46),(69,-62),(62,-71),(33,-71),(31,-61),(24,-52),(22,-34.1)],[(6.9,-29.6),(-32.6,-29.6),(-36.9,-28.1)],[(-51.1,-24.2),(-60,-24.2),(-60,-23.1)]]
CLOS=[(-60,-23),(-60,-24.2),(-51,-24.2),(-51,-28),(-36.9,-28.1),(-32.6,-29.6),(7,-29.6),(7,-34),(22,-34),(24,-52),(31,-61),(33,-71),(62,-71),(69,-62),(76,-46),(76,14),(58,35.2),(38.2,35.2),(35.4,46.4),(15,74),(-69,74),(-69,51),(-65.9,45),(-66,31),(-60,31),(-60,7)]
OUVRE=[(-69.,55.2,3.9,'rue'),(32.05,-66.2,4.25,'arc')]
LOTS=[[(-46,56),(14.8,56),(14.8,65.4),(-46,65.4)],[(-64.6,46.6),(-45.4,46.6),(-45.4,54),(-64.6,54)]]      # cour des roulottes, places des camions de l'atelier : bitume
COURS=[[(-84,-15),(-67,-23.6),(-60,-23.6),(-60,8.6),(-67,8.6),(-84,2)],[(-34,-17.8),(-34,-10),(1,-10),(1,-17.8)],[(28,-17.8),(28,-10),(42,-10),(42,-17.8)],[(-20.8,.4),(.8,.4),(.8,20.4),(-20.8,20.4)],[(-22,20),(-6.8,20),(-6.8,48.2),(-22,48.2)],[(-42.8,39.6),(-24,39.6),(-24,51.8),(-42.8,51.8)],[(-69.4,27),(-44,27),(-44,32),(-60,32),(-60,46),(-69.4,46)],[(-47.6,-29.7),(-40.4,-29.7),(-40.4,-27),(-47.6,-27)],[(11,-35.9),(21.4,-35.9),(21.4,-33),(11,-33)],[(28,-5),(48,-5),(48,21),(28,21)]]      # tout ce qui est pave d'un seul tenant avec la place et les allees : parvis, rang des baraques, cours des maneges      # la palissade peinte ferme tout le terrain ; elle s'ouvre a la rue des forains et au parking
MURS=[(a,b,None,0,'P') for q in TOUR_ for a,b in zip(q,q[1:])]+_enc(-20,0,1.2,19.6,'S',.5)+_enc(-18.6,-7.6,21.4,32.4,'O',.5)+_enc(-18.6,-7.6,36.6,47.4,'O',.5)+_enc(-42,-31,40.4,51,'E',.5)+[((48.5,-22.6),(48.5,-44.4),None,0,'B'),((48.5,7),(48.5,17.2),None,0,'B')]      # chaque manege a sa barriere basse, ouverte du cote de la rue
def murs():
    o=[]
    for a,b,g,w,_ in MURS:
        a,b=np.array(a,float),np.array(b,float);n=np.hypot(*(b-a))
        if g is None: o.append((a,b));continue
        o+=[(a,a+(b-a)*max(0,g-w/2/n)),(a+(b-a)*min(1,g+w/2/n),b)]
    return o
def cloture():
    """the fences as modules of 3 m, one kind per fence"""
    o=[];K={'B':('gf_lisse','gf_lisse'),'P':('gf_palis','gf_palis'),'T':('gf_toile','gf_toile2'),'H':('gf_haie','gf_haie')};i=0
    for a,b,g,w,k in MURS:
        if k=='P': continue
        a,b=np.array(a,float),np.array(b,float);n=np.hypot(*(b-a));S_=[(a,b)] if g is None else [(a,a+(b-a)*max(0,g-w/2/n)),(a+(b-a)*min(1,g+w/2/n),b)]
        for p,q in S_:
            l=np.hypot(*(q-p));m=max(1,round(l/(2. if k=='B' else 3.)))
            for j in range(m): c=p+(q-p)*(j+.5)/m;o.append([K[k][i%2],round(c[0],2),round(c[1],2),None,round(math.degrees(math.atan2(*(q-p)[::-1])),1)])
            i+=1
    return o
PASSAGES=[]
PLACE=[(2,-21),(30,-21),(30,18),(20,18),(20,22),(12,22),(12,18),(2,18)]    # la place, vide
ALLEES=[([(-75,-8),(42,-8)],5.),([(-24.5,-4),(-24.5,54)],2.4),([(27.6,-19),(27.6,-51),(34.2,-55.4),(34.2,-57.2)],2.),([(28,18.6),(46,18.6)],1.6)]      # la grande allee droite (10 m), la rue des maneges au nord, le passage du parking
RUES=[([(-84,46.5),(-75,54),(-66,56),(14,56)],2.8),([(25.5,-71),(32,-66),(62,-66)],2.8)]      # rue des forains, acces du parking
HAUTS=dict(gf_tir=(4.2,1.9),gf_peche=(2.5,2.5),gf_gaufre=(2.9,1.3),gf_barbe=(2.4,1.3),gf_loto=(3.6,1.6),gf_roulotte=(3.4,1.25),gf_camion=(4.8,1.25),gf_toile=(1.5,.3),gf_toile2=(1.5,.3),gf_palis=(1.5,.25),gf_palis2=(1.5,.25),gf_fresque=(3.6,.5),gf_fresque2=(3.6,.5),gf_haie=(1.5,.5),gf_caisse=(1.3,1.3),gf_groupe=(2.8,1.2),gf_malles=(1.9,.7),gf_nacelle=(1.4,1.2),gf_wagon=(1.7,.9),gf_arche=(4.,.5),gf_barriere=(3.5,.35),gf_force=(.9,.9),gf_canon=(1.9,1.),gf_tasses=(4.9,4.9),gf_avions=(4.3,4.3),gf_drapeaux=(4.8,.3),vt_etals=(3.4,1.1),vt_camionnette=(2.7,1.05),vt_camionnette2=(2.7,1.05),vt_haie2=(3.9,.6),vt_bac=(1.,.6),vt_velos=(2.4,1.3),vt_terrasse=(1.5,1.5))
HAUTS.update(gf_lisse=(1.,.12),gf_haie2=(3.,.5),gf_toile3=(3.,.3),gf_palis3=(3.,.25),gf_palis4=(3.,.25),gf_gaufre3=(2.9,1.3));HAUTS.update({k+q:HAUTS[k] for k in('gf_tir','gf_gaufre','gf_loto','gf_roulotte','gf_camion') for q in('2','3')})
PARKING=[(33.,-64.),(62.2,-64.),(62.2,-57.3),(33.,-57.3)];BAIE=lambda i:round(47.6+2.85*(i-4.5),2)      # parking des visiteurs, dix places, aplani
HAUTS.update(gf_billetterie=(.95,.7),gf_snack_r=(1.25,.85),gf_snack_c=(1.95,1.05),gf_popcorn=(1.,.8),gf_barbapapa=(.8,.48),gf_glaces_b=(.9,.55),gf_glaces_p=(.8,.58),gf_cafe=(1.75,.68),gf_roue_loterie=(.78,.45),gf_ballons=(.5,.5),gf_fusee=(1.,.72),gf_parasol=(1.35,1.35),
 gf_camion_glace=(3.1,1.4),gf_camion_pizza=(3.15,1.8),gf_caravane=(3.35,1.15),gf_caravane_n=(2.55,1.05),gf_caravane_snack=(1.05,2.62),gf_wagons=(4.55,1.55),gf_motorhome=(3.75,1.32),gf_wagon=(1.3,.85),vt_fontaine=(2.75,2.75),vt_banc=(1.,.5),
 br_camion=(3.8,1.55),br_camion_b=(3.8,1.55),ht_camion=(3.8,1.55),vt_camionnette=(2.55,1.22),vt_camionnette2=(2.4,1.15),gm_taxi=(2.3,.95),gm_taxi2=(2.3,.95),break_bleu=(2.2,.97),tv_citadine=(2.25,.9))
FIXES=[('gf_roue_loterie',-26.,-15.4,180),('gf_tir',-19.4,-15.6,180),('gf_loto',-9.4,-15.6,180),('gf_snack_r',-3.3,-15.4,180),('gf_popcorn',-.6,-15.4,180),   # baraques en rang, face a l'allee
 ('gf_force',30.6,-15.4,180),('gf_barbapapa',32.9,-15.4,180),('gf_glaces_b',35.2,-15.4,180),('vt_fontaine',16,1.5,0),('gf_cafe',38.3,-15.4,180),
 ('gf_camion_glace',2.7,4.3,90),('gf_camion_pizza',2.5,11.3,90),   # deux camions-cuisine au bord ouest de la place, le dos a la grande roue
 ('gf_tasses',-36.5,45.7,0),('gf_billetterie',-29.2,42.2,90),('gf_billetterie',-20.4,23.2,-90),('gf_billetterie',-20.4,38.4,-90),('gf_billetterie',31.8,-1.4,0),('gf_glaces_p',34.4,-1.4,0),('gf_billetterie',10,20.2,0),('gf_canon',22,20.2,0),   # une caisse par manege
 ('gf_snack_c',31.4,21.8,0),('gf_fusee',46.4,20.0,180),('gf_fusee',49.6,20.0,180),('gf_ballons',-53.6,-13.6,0),('gf_ballons',-53.6,-2.4,0),
 ('gf_caravane',-42,63,0),('gf_wagons',-32.4,63,0),('gf_caravane_n',-23.6,63,0),('gf_motorhome',-15.6,63,0),('gf_caravane',-6.4,63,0),('gf_groupe',1.6,63,0),('ht_camion',9.6,63.2,0),   # coin des forains : roulottes en ligne, groupe electrogene
 ('br_camion',-60,48.6,0),('br_camion_b',-49.8,48.6,0),('gf_nacelle',-57.4,28.6,0),('gf_nacelle',-53.8,28.6,0),('gf_wagon',-50.2,28.6,0),('gf_wagon',-46.8,28.6,0),   # camions derriere l'atelier, pieces a reparer devant
 ('gf_arche',31.9,-66,101.3),('gf_caravane_snack',BAIE(0),-60.2,0),('gm_taxi',BAIE(1),-60.4,90),('break_bleu',BAIE(2),-60.4,-90),('tv_citadine',BAIE(4),-60.4,90),('vt_camionnette',BAIE(6),-60.1,90),('gm_taxi2',BAIE(7),-60.4,-90),('vt_camionnette2',BAIE(9),-60.4,90),   # parking des visiteurs, portique a l'entree
 ('gf_drapeaux',-69.6,-18,90),('gf_drapeaux',-69.6,2,90),('gf_barriere',-38,-1.2,0),('gf_barriere',41.4,-11.6,90)]
FIXES=[list(q) for q in FIXES]
RDCF={'direction':['vdv','ff','fdf','f','f'],'gaufre':['vdv','fdf','fdf','ff'],'cantine':['fdf','fd','fdf','ff']}
def portes():
    o=[]
    for n,F in RDCF.items():
        P=contour_b(n)
        for (p,q),c in zip(zip(P,P[1:]+P[:1]),F):
            for j,k in enumerate(c):
                if k in 'dD': t=(j+.5)/len(c);o.append((p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t))
    for n,Q in dict(entree=[(-5,-4),(0,-4),(5,-4),(-5,4),(0,4),(5,4),(-11.5,4),(9.7,4),(10,-4)],glaces=[(-6.75,-6),(6.75,-6),(0,6),(9,0)],hante=[(0,-7),(-8,4.67),(0,7)],autos=[(-12,0),(12,0),(0,-8),(0,8),(6,-8),(-6,8)],jeux=[(-3,-6),(9,2),(-4.5,6)],hangar=[(-5,-7),(5,-7),(11,0),(-11,0),(0,7)],cirque=[(0,-13),(0,13),(-17,0),(17,0)],gare=[(-9,0),(9,0),(0,-3.2)]).items(): o+=[_w1(n,*q) for q in Q]
    return o
_w1=lambda n,x,y:tourne([(x,y)],*[BAT[n][k] for k in 'uva'])[0]
def passages(): return []
def tourne(P,u,v,a): g=math.radians(a);c,s=math.cos(g),math.sin(g);return [(u+x*c-y*s,v+x*s+y*c) for x,y in P]
def contour_b(n): b=BAT[n];return tourne(b['P'],b['u'],b['v'],b['a'])
def dedans(C,u,v):
    r=np.zeros(np.shape(u),bool)
    for a,b in zip(C,C[1:]+C[:1]): r^=((a[1]>v)!=(b[1]>v))&(u<(b[0]-a[0])*(v-a[1])/(b[1]-a[1]+1e-12)+a[0])
    return r
def mini(it):
    "running minimum: never keeps more than two grids in memory (the list version took 7.9 GB)"
    r=None
    for a in it: r=a if r is None else np.minimum(r,a)
    return r
def dseg(U,V,a,b): t=np.clip(((U-a[0])*(b[0]-a[0])+(V-a[1])*(b[1]-a[1]))/((b[0]-a[0])**2+(b[1]-a[1])**2+1e-9),0,1);return np.hypot(U-a[0]-t*(b[0]-a[0]),V-a[1]-t*(b[1]-a[1]))
def dpoly(U,V,C): d=mini(dseg(U,V,a,b) for a,b in zip(C,C[1:]+C[:1]));return np.where(dedans(C,U,V),-d,d)
def drue(U,V,avec=RUES): return mini(mini(dseg(U,V,a,b) for a,b in zip(P,P[1:]))-w for P,w in avec)
def donnees(f=S+'equipes/final/pret3/'): return json.load(open(f+'m2_jeu.json'))
def routes(G,r=190):
    o=[]
    for q in G['routes']:
        P=[L(*p[:2]) for p in (q['pts'] if isinstance(q,dict) else q)]
        if min(math.hypot(*p) for p in P)<r: o.append(P)
    return o
def contour_l(G): return [L(*p[:2]) for p in next(q for q in G['quartiers'] if q['nom']==NOM)['contour']]
def grille(pas=1.): return np.meshgrid(np.arange(-132,132,pas),np.arange(-108,108,pas))
def occupe(U,V,OBJ=(),m=0.,passe=True):
    o=np.zeros(U.shape,bool)
    for n in BAT: o|=dpoly(U,V,contour_b(n))<m
    if passe:
        for (a,b),w in passages(): o&=~(dseg(U,V,a,b)<w/2-m)
    if passe: ru=drue(U,V);o|=(np.minimum.reduce([dseg(U,V,a,b) for a,b in murs()])<.72+m)&(ru>.4)
    for q in OBJ: a,b=HAUTS[q[0]];g=math.radians(q[-1]);x,y=(U-q[1])*math.cos(g)+(V-q[2])*math.sin(g),-(U-q[1])*math.sin(g)+(V-q[2])*math.cos(g);o|=(abs(x)<max(a,.5)+m)&(abs(y)<max(b,.5)+m)
    return o
def longues(o,libre,portee=45,nd_=48,zone=None):
    """for each free cell: how many directions stay open beyond `portee`, to another place of the zone"""
    N0,N1=o.shape;ii,jj=np.nonzero(libre);LG=[];z=libre if zone is None else zone
    for k in range(nd_):
        t=2*math.pi*k/nd_;c,s=math.cos(t),math.sin(t);viv=np.ones(len(ii),bool);lo=np.zeros(len(ii))
        for r in np.arange(1.,150.):
            i=np.round(ii+s*r).astype(int);j=np.round(jj+c*r).astype(int);ok=(i>=0)&(j>=0)&(i<N0)&(j<N1);b=np.ones(len(ii),bool);b[ok]=o[i[ok],j[ok]];viv&=~b;w=viv.copy();w[ok]&=z[i[ok],j[ok]];lo[w]=r
            if not viv.any(): break
        LG.append(lo)
    return np.array(LG),(ii,jj)
_CO=[]
def coeur(G,U,V):
    """the place itself: less than 13 m from a wall or on the pitch, inside the road that goes round (4 m off its axis)"""
    if np.ndim(U)==0:      # one point: read in the grid of one metre, worked out once
        if not _CO: _CO.append(coeur(G,*grille()))
        i,j=int(round(float(V)+108)),int(round(float(U)+132));return np.array(0<=i<216 and 0<=j<264 and bool(_CO[0][i,j]))
    d=np.minimum(mini(dpoly(U,V,contour_b(n)) for n in BAT),dpoly(U,V,PISTE));dr=mini(dseg(U,V,a,b) for P in routes(G) for a,b in zip(P,P[1:]) if min(math.hypot(*a),math.hypot(*b))<190);q=dedans(contour_l(G),U,V)&(dr>4);l,_=nd.label(q);g=q&(l==l[np.unravel_index(np.argmin(np.hypot(U-16,V+8)),l.shape)]);return g&(nd.binary_closing(d<13,iterations=6))
def zones(G):
    U,V=grille();De=coeur(G,U,V);dr=np.minimum.reduce([dseg(U,V,a,b) for P in routes(G) for a,b in zip(P,P[1:]) if min(math.hypot(*a),math.hypot(*b))<190]);return U,V,De,dr
def pied(U,V,OBJ,De): f=~occupe(U,V,OBJ,.3)&De;q,_=nd.label(f);c=np.bincount(q[q>0]);return f.sum()-c.max()
def roule(U,V,OBJ,ru):
    """a car (3.2 m free) from the end of each street to the other end"""
    li=nd.distance_transform_edt(~occupe(U,V,OBJ,0.,False))>1.6;li&=ru<2.6;q,_=nd.label(li,np.ones((3,3)));r=[]
    for P,w in RUES:
        t=[set(q[(np.hypot(U-u,V-v)<4)])-{0} for u,v in(P[0],P[-1])];r.append(bool(t[0]&t[1]))
    return r
def place(G,cible=.07,nmax=170):
    U,V,De,dr=zones(G);ru=drue(U,V);db=np.minimum.reduce([dpoly(U,V,contour_b(n)) for n in BAT]);dv=mini(np.hypot(U-a,V-b) for a,b in portes());OBJ=[list(q) for q in FIXES];ORD=['gf_fresque','gf_haie','gf_camion','gf_loto','gf_toile','gf_roulotte','gf_tir','gf_palis','gf_malles','gf_fresque2','vt_haie2'];JEU=ORD;rg=np.random.default_rng(3);k0=0;pel=dpoly(U,V,PISTE)<0
    for it in range(nmax):
        o=occupe(U,V,OBJ);lib=~o&De&(dr>3);st=np.zeros_like(lib);st[it%3::3,(it//3)%3::3]=True;LG,(ii,jj)=longues(o,lib&st,45,48,lib);part=(LG>=45).any(0).mean()
        if it%10==0: print('ecrans',len(OBJ),'places avec vue longue %.3f'%part,flush=True)
        if part<cible: break
        P=np.zeros(U.shape);X=P.copy();Y=P.copy()
        for k in range(48):
            t=2*math.pi*k/48;w=LG[k]>=45
            if w.any():
                for f in np.linspace(.15,.85,16): i=np.round(ii[w]+math.sin(t)*LG[k][w]*f).astype(int);j=np.round(jj[w]+math.cos(t)*LG[k][w]*f).astype(int);np.add.at(P,(i,j),1);np.add.at(X,(i,j),math.cos(2*t));np.add.at(Y,(i,j),math.sin(2*t))
        P,X,Y=[nd.uniform_filter(q,5) for q in(P,X,Y)];P=P*(.35+.65*np.hypot(X,Y)/(P+1e-9))*(lib&(dr>5)&(db>.8)&(dv>2.8))*rg.uniform(.9,1.1,P.shape);ok=False
        for _ in range(600):
            i,j=np.unravel_index(np.argmax(P),P.shape)
            if P[i,j]<=0: break
            u,v=float(U[i,j]),float(V[i,j]);a=math.degrees(.5*math.atan2(Y[i,j],X[i,j]))+90+float(rg.uniform(-12,12));Q_=JEU if pel[i,j] else ORD
            for e in range(len(Q_)):
                m=Q_[(k0+e)%len(Q_)];hx,hy=HAUTS[m];q=[(u+x*math.cos(math.radians(a))-y*math.sin(math.radians(a)),v+x*math.sin(math.radians(a))+y*math.cos(math.radians(a))) for x in np.linspace(-hx,hx,9) for y in(-hy,0,hy)];I=[(int(np.clip(round(b+108),0,215)),int(np.clip(round(c+132),0,263))) for c,b in q]
                if any(db[z]<.3 or dv[z]<2.6 or dr[z]<4.4 or ru[z]<.4 or o[z] for z in I) or any(c[0]==m and math.hypot(c[1]-u,c[2]-v)<((12 if m not in('gf_rideau','gf_allee') else 8) if 'plus' not in sys.argv else 6) for c in OBJ): continue
                T_=OBJ+[[m,round(u,1),round(v,1),round(a%360,1)]]
                if pied(U,V,T_,De)>60: continue
                OBJ=T_;k0+=e+1;ok=True;break
            if ok: break
            P[max(0,i-2):i+3,max(0,j-2):j+3]=0
        if not ok: print('plus de place');break
    return OBJ
if __name__=='__main__':
    from PIL import Image,ImageDraw,ImageFont
    G=donnees();U,V,De,dr=zones(G);R_=routes(G);ru=drue(U,V)
    for n in BAT:
        Q=contour_b(n);d=min(float(dseg(np.array(u),np.array(v),a,b)) for P in R_ for a,b in zip(P,P[1:]) for u,v in Q);vo=sorted((round(float(np.min(dpoly(np.array([p[0] for p in Q]),np.array([p[1] for p in Q]),contour_b(m)))),1),m) for m in BAT if m!=n)[0];print('%-10s'%n,'route %.1f m'%d,'rue %.1f'%min(float(drue(np.array(u),np.array(v))) for u,v in Q),'voisin',vo,'' if all(dedans(contour_l(G),np.array(u),np.array(v)) for u,v in Q) else 'DEHORS')
    if 'place' in sys.argv: json.dump(place(G),open(D+'donnees/hauts_gf.json','w'))
    try: OBJ=json.load(open(D+'donnees/hauts_gf.json'))
    except Exception: OBJ=[list(q) for q in FIXES]
    n=np.zeros(U.shape,int);OBJ=OBJ+cloture()
    k=5;ab=0;im=Image.new('RGB',(264*k,216*k),(120,140,92));d=ImageDraw.Draw(im);p=lambda q:((q[0]+132)*k,(108-q[1])*k);F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15)
    d.polygon([p(q) for q in contour_l(G)],fill=(160,166,128));d.polygon([p(q) for q in PLACE],fill=(222,205,172));[d.line([p(q) for q in P],fill=(222,205,172),width=int(2*w*k),joint='curve') for P,w in ALLEES];d.polygon([p(q) for q in tourne(GH['P'],GH['u'],GH['v'],GH['a'])],outline=(200,60,40),width=3)
    for P,w in RUES: d.line([p(q) for q in P],fill=(118,118,122),width=int(2*w*k),joint='curve')
    for P in R_: d.line([p(q) for q in P],fill=(70,70,80),width=28)
    A=np.asarray(im).copy();A=np.where(np.kron((n>0)[::-1],np.ones((k,k),bool))[...,None],(A*.55+np.array([255,60,40])*.45).astype('u1'),A);im=Image.fromarray(A);d=ImageDraw.Draw(im)
    for m in BAT: d.polygon([p(q) for q in contour_b(m)],fill={'T':(222,160,92),'B':(236,196,120),'M':(150,150,170)}[BAT[m]['g']],outline=(40,30,20))
    for a,b in murs(): d.line([p(a),p(b)],fill=(150,70,50),width=4)
    for (a,b),w in passages(): d.line([p(a),p(b)],fill=(250,240,220),width=int(w*k))
    for q in OBJ: a,b=HAUTS[q[0]];d.polygon([p(z) for z in tourne(rc(-a,a,-b,b),q[1],q[2],q[-1])],fill=(40,90,200))
    for m in BAT: x,y=p((BAT[m]['u'],BAT[m]['v']));d.text((x,y),m,fill=(20,20,20),font=F,anchor='mm')
    im.save(D+'plan.png')
