"""plan_sf.py : plan cote de SANG-FROID (hopital), repere local (u, v) du plan3. `python3 plan_sf.py [place [plus]]`"""
import json,math,os,sys,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import noms
_t=noms.lire('plan_vt.py');exec(_t.split('def proue')[0])
Y0=(-8.,9.);AY=8.;AP=11.26;RH=13.;WL=24.
def bras(d): t=math.radians(AY+d);return dict(u=Y0[0]+AP*math.cos(t),v=Y0[1]+AP*math.sin(t),a=AY+d)
hexa=[(RH*math.cos(math.radians(t)),RH*math.sin(math.radians(t))) for t in range(240,600,60)]
pol=lambda r,n,d=0.:[(r*math.cos(math.radians(d+360*i/n)),r*math.sin(math.radians(d+360*i/n))) for i in range(n)]
ZH=[0.,4.2,7.5,10.8,14.1,17.4]
W1=rc(0,WL,-6.5,6.5)
BAT={'coeur':dict(u=Y0[0],v=Y0[1],a=AY,P=hexa,Z=ZH,g='haut'),
 'aile_a':dict(**bras(210),P=W1,Z=ZH[:4],g='haut'),'aile_b':dict(**bras(90),P=W1,Z=ZH,g='haut'),'aile_c':dict(**bras(330),P=W1,Z=ZH[:5],g='haut'),
 'urgences':dict(u=-51,v=-20,a=16,P=rc(-11,11,-7,7),Z=[0,4.4],g='haut'),
 'maternite':dict(u=44,v=-9,a=-14,P=[(-12,-6),(8,-6),(11,-4.6),(12.6,-2.),(12.6,2.),(11,4.6),(8,6),(-12,6)],Z=ZH[:4],g='haut'),
 'parking':dict(u=72,v=-41,a=-7,P=rc(-19,19,-12.5,12.5),Z=[0,3.,6.],g=None),
 'enfants':dict(u=-44,v=31,a=10,P=pol(10.4,12,15),Z=[0,3.9,7.2],g=None),
 'ancienne':dict(u=-9,v=62,a=5,P=rc(-17,17,-5.5,5.5),Z=[0,4.4,8.4],g=None),
 'centrale':dict(u=30,v=50,a=8,P=rc(-9,9,-6.5,6.5),Z=[0,7.],g='bas'),
 'labo':dict(u=34.04,v=21.28,a=8,P=rc(-10,10,-6,6),Z=[0,3.8,7.1],g='bas'),
 'cafeteria':dict(u=8,v=29,a=22,P=pol(7.8,8,22.5),Z=[0,4.2],g=None),
 'pharmacie':dict(u=13,v=-44,a=11,P=[(-6.5,-4.5),(6.5,-4.5),(6.5,1.5),(3.5,4.5),(-6.5,4.5)],Z=[0,4.],g=None),
 'admin':dict(u=-5,v=-45,a=-7,P=rc(-6,6,-5,5),Z=[0,3.8,7.1],g=None),
 'ecole':dict(u=-60,v=7,a=94,P=rc(-11,11,-5.2,5.2),Z=[0,3.8,7.1,10.4],g=None),
 'lingerie':dict(u=-43,v=58,a=-8,P=rc(-8,8,-5,5),Z=[0,4.8],g=None),
 'garage':dict(u=74,v=-3,a=-18,P=rc(-8,8,-5,5),Z=[0,4.4],g=None)}
# facades du rez-de-chaussee : d porte, D grande ouverture, le reste est ferme
RDCF={'coeur':['GDDG','','GdG','','GdG',''],'aile_a':['gdgdg','fDf','gdggg',''],'aile_b':['ggdgg','fdf','gdggg',''],'aile_c':['gggdg','fdf','ggdgg',''],
 'urgences':['gDgDg','gdf','fgdgf','fDg'],'maternite':['gdggg','v','v','D','v','v','ggdgg','fdf'],'enfants':['c','d','c','c','d','c','c','d','c','c','d','c'],
 'ancienne':['adaadaa','fdf','aadaada','fdf'],'centrale':['gDgg','mdg','ggDg','gdm'],'labo':['ggdgg','fdf','gdggg','fdf'],'cafeteria':['v','d','v','v','d','v','v','d'],
 'pharmacie':['vdv','fv','d','vdf','fdf'],'admin':['fdf','fdf','fdf','fmf'],'ecole':['gdggg','fdf','ggdgg','fdf'],'lingerie':['gDgg','fdf','gdgg','mdf'],'garage':['OOO','fdf','gdgg','fmf']}
def contour_b(n): b=BAT[n];return tourne(b['P'],b['u'],b['v'],b['a'])
exec(_t[_t.index('def portes'):_t.index('PLACE=[')])
SEC=dict(urgences=(2,14.),centrale=(2,9.5),cafeteria=(2,5.2),lingerie=(1,5.2))      # escaliers de secours : cote, milieu
_po=portes
def pieds():
    o=[]
    for n,(i,x) in SEC.items():
        P=contour_b(n);a,b=P[i],P[(i+1)%len(P)];L_=math.dist(a,b);e=((b[0]-a[0])/L_,(b[1]-a[1])/L_);o+=[(a[0]+e[0]*(x+t)+e[1]*w_,a[1]+e[1]*(x+t)-e[0]*w_) for t,w_ in((4.4,2.7),(3.2,1.5),(0,2.2),(-2.5,2.2))]
    return o
def portes(): return _po()+pieds()
PLACE=[(-25,-20),(-16,-7.5),(-6,-5),(5,-6.5),(15,-13),(12,-25),(-4,-22.5),(-17,-26)]
# rues : axe, demi-largeur de chaussee
TUN=(30.,50.,8.,29.)      # le sous-sol : du centre de la centrale, 29 m vers le labo
EST=[];SORTIE_E=[]
RUES=[([(-73,-30),(-62,-35),(-50,-37),(-34,-37),(-22,-44),(-17,-58)],3.),([(25,-55),(26,-46),(20,-34),(8,-27.5),(-6,-25.5),(-16,-30),(-22,-44)],2.8),
 ([(26,-46),(38,-40),(46,-28),(57,-20.3),(74,-17.5),(84.5,-19.3)],2.8),([(84.5,-19.3),(84.8,-19.3)],5.4),([(-66,55),(-56,47),(-40,46),(-26,49.5),(-12,50.5),(4,51),(13,44),(19.1,34),(19.1,12.8),(27.5,7),(44,5),(54.6,3.6),(59.4,.2),(60.8,-5.),(61.2,-10.),(62.4,-19.)],2.6)]
ZFIX=dict(cafeteria=-.6,garage=-1.45,ancienne=-1.45,lingerie=-1.5,labo=-1.6,centrale=-1.6)      # heights chosen by hand: no more slope of 50 % between two neighbours
SHOP_R=5.;JARDIN=(-31.,16.,7.)
exec(_t[_t.index('def tourne'):_t.index('def contour_b')].replace('def tourne','def tourne',1));exec(_t[_t.index('def dedans'):_t.index('# obstacles hauts')].replace('equipes/terrain3/pret/','equipes/final/pret3/'))
MAIN=[['sf_bus',-9,-31.,176],['sf_camionnette',-55,-36.5,8],['sf_camionnette2',-44.5,-32.,20],['sf_mur3',-66,-10,8],['sf_mur3b',-61,24,14],['vt_haie3',-47,14,8],['vt_haie3',-27,27,105],['vt_haie2',-26,5.5,50],
 ['sf_mur3',-28,41,100],['sf_camion_glace',-30,48.6,8],['sf_mur2',-26.5,57,85],['sf_mur3b',12,58,95],['vt_haie3',18,64,20],['sf_mur2b',22,33,100],['vt_haie2',-1,22,10],['sf_mur3',28,8.5,85],['sf_bus2',38,-46.5,165],['vt_haie3',37,-54,4],
 ['sf_mur3',28,-25,100],['vt_haie3',58,-12,80],['sf_mur2',62,2,70],['sf_mur3b',-33,-48,60],['vt_haie3',-46,-46,5],['vt_kiosque',-9,-14,30],['vt_haie2',6,-19,75],['vt_haie2',-15,-20,110],['vt_abribus',32,-32,60],['sf_etals',-51,50,175],['sf_mur2b',4,-34.5,5],['sf_claustra',-19,-51,80]]
import re as _re
exec(_re.search(r'^HAUTS=.*$',_t,_re.M).group(0));HAUTS.update(sf_ambulance=(2.55,1.05),fourgon=(2.6,1.2),vt_bus=(6.,1.4),vt_bus2=(6.,1.6),sf_clos0=(2.,.25),sf_clos1=(1.8,.25),sf_clos2=(1.6,.25),sf_clos3=(1.4,.25),sf_portail=(4.8,.4),sf_portail_u=(4.8,.4),sf_portail_e=(3.4,.4),sf_places=(6.1,3.),sf_bassin=(4.9,2.7),auto2_citadine_epave=(2.2,.95),auto2_berline_epave=(2.4,.95),sf_camionnette=(2.8,1.05),sf_camionnette2=(2.8,1.05))
def coeur(G,U,V):
    """the hospital grounds: inside the outline, 4 m off the axis of every road, not on the far side of the road that goes round"""
    C=contour_l(G);q=dedans(C,U,V)&(dpoly(U,V,C)<-3.);T=[(-72,-52),(-60,-57),(84,-57),(92,-45),(92,-8),(78,9),(47,12),(45,50),(38,64),(28,71),(-54,71),(-56,62),(-72,40)];q&=dedans(T,U,V)
    return q&(np.minimum.reduce([dseg(U,V,a,b) for P in routes(G) for a,b in zip(P,P[1:]) if min(math.hypot(*a),math.hypot(*b))<170])>4)
_q=_t[_t.index('def grille'):].replace("if n=='halle': continue","").replace('zone if zone','zone if zone')
_q=_q.replace('np.hypot(U+40,V+1)','np.minimum(np.hypot(U-2,V+15.5),np.hypot(U+31,V-16)-1.5)')
_q=_re.sub(r'for u,v in\(\(-60,-30\).*?\)\)$','for u,v in((-60,-35),(-36,-37),(-18,-52),(25,-52),(8,-27),(-10,-26),(40,-38),(58,-21),(74,-18),(-56,47),(-26,49),(4,51),(18,30),(18,16),(40,6)))',_q,flags=_re.M)
if __name__!='__main__': _q=_q[:_q.index("if __name__=='__main__'")]
_q=_q.replace('ORD=GRANDS or','ORD=GRANDS+["sf_claustra","sf_mur2b","sf_chantier","vt_haie2","sf_haut","sf_mur3b","sf_claustra2","sf_colonne2","sf_chantier2","sf_totem"] or').replace('(16 if hx<3 else 9)','(11 if hx<3 else 7.5)')
if 'place' in sys.argv:
    try: _DEB=json.load(open(D+'donnees/hauts.json')) if 'plus' in sys.argv else [list(q) for q in MAIN]
    except Exception: _DEB=[list(q) for q in MAIN]
    _q=_q.replace('place(G,[])','place(G,_DEB,nmax=int(os.environ.get("NMAX",120)))')
exec(_q)
