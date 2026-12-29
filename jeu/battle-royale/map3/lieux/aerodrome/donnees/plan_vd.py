"""plan_vd.py : le plan cote de VENT-DEBOUT (aerodrome), repere local (u, v) centre sur le lieu, tour du plan3."""
import json,math,os,sys,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'equipes/aerodrome/'
_p=next(q for q in json.load(open(S+'equipes/terrain3/donnees/plan3.json'))['lieux'] if q['nom']=='VENT-DEBOUT')
O=(_p['x'],_p['y']);TOUR=_p['tour'];_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c);L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
rc=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
rond=lambda r,n,a0=0.:[(r*math.cos(math.radians(a0+360*i/n)),r*math.sin(math.radians(a0+360*i/n))) for i in range(n)]
# nom : u, v, tour, contour au sol, niveaux, hauteur du plancher au-dessus de la piste (z local 0)
BAT={
 'hangar':dict(u=-68.0,v=-5.5,a=90,P=rc(-19,19,-14,14),Z=[0.,4.6,12.],zf=.15),
 'ateliers':dict(u=77.0,v=0.0,a=0,P=rc(-17,17,-9,9),Z=[0.,3.8,7.],zf=.15),
 'tour':dict(u=-16.5,v=-5.0,a=0,P=rond(5.4,12,15.),Z=[0.,4.,7.3,10.6,13.9,17.2,21.],zf=.3),
 'vigie_bas':dict(u=-29.5,v=-10.0,a=0,P=rc(-7.5,7.5,-5,5),Z=[0.,3.8,7.],zf=.3),
 'aerogare':dict(u=22.0,v=-26.0,a=0,P=[(-20,-7),(13,-7),(17.9,-5),(20,0),(17.9,5),(13,7),(-20,7)],Z=[0.,4.4,8.2],zf=.35),
 'aeroclub':dict(u=48.0,v=53.0,a=0,P=rc(-9,9,-5.5,5.5),Z=[0.,3.6,6.8],zf=.5),
 'pompiers':dict(u=98.0,v=-27.0,a=0,P=rc(-11,11,-6.5,6.5),Z=[0.,4.6,7.8],zf=.15),
 'sechoir':dict(u=114.0,v=-26.0,a=0,P=rc(-2.1,2.1,-3.7,2.55),Z=[0.,3.6,7.2,10.8,14.4],zf=.15),
 'pilotes':dict(u=-103.0,v=-32.0,a=0,P=rc(-13,13,-5.5,5.5),Z=[0.,3.9,7.,10.1],zf=.4),
 'moteurs':dict(u=-105.0,v=52.0,a=0,P=rc(-8,8,-6.5,6.5),Z=[0.,4.4,7.8],zf=.15),
 'soufflerie':dict(u=-62.0,v=53.0,a=0,P=rc(-19,19,-4.6,4.6),Z=[0.,3.4,6.8],zf=.2),
 'radar':dict(u=129.5,v=-27.0,a=0,P=rc(-5,5,-4.5,4.5),Z=[0.,3.6,6.8],zf=.2),
 'meteo':dict(u=-66.0,v=-35.5,a=0,P=rc(-6.5,6.5,-4.5,4.5),Z=[0.,3.5,6.6],zf=.3),
 'ecole':dict(u=-28.0,v=-34.0,a=0,P=rc(-9.5,9.5,-5,5),Z=[0.,3.7,6.9,10.1],zf=.3),
 'magasin':dict(u=66.0,v=-31.0,a=0,P=rc(-8.5,8.5,-5,5),Z=[0.,3.8,7.],zf=.2),
 'fret':dict(u=100.0,v=53.0,a=0,P=rc(-13,13,-5.5,5.5),Z=[0.,4.4,7.8],zf=.9),
 'jetee':dict(u=21.0,v=-6.3,a=0,P=rc(-2.8,2.8,-12.6,12.6),Z=[0.,3.6],zf=.35),
 'pompes':dict(u=-112.0,v=-13.0,a=0,P=rc(-5,5,-4,4),Z=[0.,3.6],zf=.15)}
RDCF={'vigie_bas':['vdv','ff','dfm','mf'],'aerogare':['vdvvvdvv','v','v','v','v','vvdvvdvv','fdf'],'aeroclub':['fvdvf','fd','vdvvd','mf'],'pilotes':['vvdvvfd','mdm','fvdfvvf','fd'],'moteurs':['GDG','Gd','GDG','dG'],'radar':['fd','fm','df','mf'],'meteo':['fdv','fm','fdf','d'],'ecole':['fvdvf','fd','fdfvf','df'],'magasin':['vdvv','dm','DfG','f'],'fret':['DGDGD','Gd','DGdGD','dG']}
HGR=[(-19,-3.),(-19,3.),(19,-3.),(19,3.),(-8.,-14),(8.,14),(0.,-14)]        # portes du grand hangar : deux bouts tout ouverts, cotes
def portes():
    o=[]
    for n,F in RDCF.items():
        P=contour_b(n)
        for i,f in enumerate(F):
            a,b=P[i],P[(i+1)%len(P)]
            for k,c in enumerate(f):
                if c in 'dDq': t=(k+.5)/len(f);o.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t))
    l=lambda n,Q:tourne(Q,BAT[n]['u'],BAT[n]['v'],BAT[n]['a'])
    return o+l('hangar',HGR)+l('ateliers',[(-17,2),(17,-3.5),(-9,-9),(0,-9),(0,9)])+l('tour',[(5.4,0),(-5.4,0)])+l('pompiers',[(-8,6.5),(-3.4,6.5),(1.2,6.5),(7.5,6.5),(-6.5,-6.5),(11,-2)])+l('sechoir',[(-2.1,-2.9),(0,-3.7)])+l('soufflerie',[(-19,0),(19,0),(-3.3,-4.6),(3.3,4.6)])+l('pompes',[(0,4),(0,-4)])+l('jetee',[(0,12.6),(-2.8,3.),(2.8,-3.),(-2.8,-8.)])
VP,LP=31.,10.;X0P,X1P=-122.,139.;TR=(53.,69.)      # la piste : axe, demi-largeur, bouts ; chantier au milieu
PISTE=[([(X0P+LP,VP),(X1P-LP,VP)],LP)]      # d'un seul trait, rien dessus (regle n 1 du joueur)
RUES=[ # l'allee du portail au terminal et son parvis, la voie de service, la voie ouest ; les bretelles vers la piste
 ([(22,-50),(22,-41)],3.6),([(4,-40.3),(40,-40.3)],4.2),([(51,-50),(51,-17)],3.),([(-130,-22.3),(-91.2,-22.3)],2.6),([(-91.2,-22.3),(-91.2,20)],2.6),
 ([(-68,20),(-68,19.6)],6.),([(-38,20),(-38,19)],4.),([(4,20),(4,19)],4.),([(39,20),(39,19)],5.),([(99,20),(99,-17)],3.6),([(-117.5,20),(-117.5,19)],4.2),([(-102.5,20),(-102.5,19)],4.2),([(112.5,20),(112.5,19)],4.2),([(127.5,20),(127.5,19)],4.2),([(-105,41),(-105,42)],3.4)]
PLACE=[(-50,3.4),(-8.4,3.4),(-8.4,-18),(56,-18),(56,18.6),(-50,18.6)]
SHOP=(43.,-17.5)
# relief : cretes de terre (polyligne, demi-largeur, hauteur) ; tranchee et tas du chantier dans lieu_vd.py
MERLONS=[]
# la cloture du terrain (panneaux de 4 m), ses trois portails et ses passages a pied
CLOTURE=[(-126.4,-34),(-118,-41.6),(-110,-45.2),(110,-45.2),(118,-43.8),(131,-40.6),(141.6,-37.4),(142,38),(133,55.6),(126,61),(-122,61),(-126.4,44)]
PORTAILS=[('vd_portail',22.,-45.2,None,0,4.6),('vd_portail2',51.,-45.2,None,0,3.9),('vd_portail2',-126.4,-22.3,None,90,3.9)]
TROUS=[(-50.,-45.2),(86.,-45.2),(-30.,61.),(70.,61.),(142.,-12.),(-126.4,12.)]
def cloture():
    o=[];Q=CLOTURE+CLOTURE[:1]
    for a,b in zip(Q,Q[1:]):
        L_=math.dist(a,b);n=max(1,round(L_/4.02));g=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
        for i in range(n):
            u,v=(a[k]+(b[k]-a[k])*(i+.5)/n for k in(0,1))
            if any(math.hypot(u-q[1],v-q[2])<q[5]+1.6 for q in PORTAILS) or any(math.hypot(u-x,v-y)<2.6 for x,y in TROUS): continue
            o.append(['tf_grillage',round(u,2),round(v,2),None,round(g,1)])
    return o
def tourne(P,u,v,a): g=math.radians(a);c,s=math.cos(g),math.sin(g);return [(u+x*c-y*s,v+x*s+y*c) for x,y in P]
def contour_b(n): b=BAT[n];return tourne(b['P'],b['u'],b['v'],b['a'])
def dedans(C,u,v):
    r=np.zeros(np.shape(u),bool)
    for a,b in zip(C,C[1:]+C[:1]): r^=((a[1]>v)!=(b[1]>v))&(u<(b[0]-a[0])*(v-a[1])/(b[1]-a[1]+1e-12)+a[0])
    return r
def dseg(U,V,a,b): t=np.clip(((U-a[0])*(b[0]-a[0])+(V-a[1])*(b[1]-a[1]))/((b[0]-a[0])**2+(b[1]-a[1])**2+1e-9),0,1);return np.hypot(U-a[0]-t*(b[0]-a[0]),V-a[1]-t*(b[1]-a[1]))
def dpoly(U,V,C): d=np.minimum.reduce([dseg(U,V,a,b) for a,b in zip(C,C[1:]+C[:1])]);return np.where(dedans(C,U,V),-d,d)
def drue(U,V,avec=RUES): return np.minimum.reduce([np.minimum.reduce([dseg(U,V,a,b) for a,b in zip(P,P[1:])])-w for P,w in avec])
def donnees(f=S+'equipes/terrain3/pret/'): return json.load(open(f+'m2_jeu.json'))
def routes(G,r=190):
    o=[]
    for q in G['routes']:
        P=[tuple(p[:2]) for p in (q['pts'] if isinstance(q,dict) else q)];P=[L(*p) for p in P]
        if min(math.hypot(*p) for p in P)<r: o.append(P)
    return o
def contour_l(G): return [L(*p[:2]) for p in next(q for q in G['quartiers'] if q['nom']=='VENT-DEBOUT')['contour']]
HAUTS=dict(vd_portail=(4.6,.4),vd_portail2=(3.9,.4),vd_tuyaux=(2.4,.5),tf_grillage=(2.,.05),gm_taxi=(2.3,1.),gm_taxi2=(2.3,1.),vt_abribus=(2.2,.9),bf_palis=(2.,.6),bf_tole=(2.,.35),gm_guerite=(1.7,2.1),vd_cargo_nez=(5.6,2.3),vd_cargo_corps=(6.6,2.3),vd_cargo_queue=(7.6,2.3),vd_aile=(8.4,2.),vd_abri=(6.,6.9),vd_abri2=(6.,6.9),vd_abri3=(6.,6.9),vd_ligne=(11.,1.7),vd_bimoteur=(5.6,1.2),vd_bimoteur2=(5.6,1.2),vd_chasseur=(4.4,.9),vd_chasseur2=(4.4,.9),vd_biplan=(3.4,.9),vd_citerne=(4.,1.3),vd_pompier=(4.2,1.35),vd_tribune=(5.,2.2),vd_tente=(3.2,2.7),vd_tente2=(3.2,2.7),vd_antibruit=(2.9,.25),vd_antibruit2=(2.9,.25),vd_souffle=(3.6,1.),vd_fret=(2.6,1.2),vd_fret2=(2.6,1.2),vd_escalier=(2.7,.9),vd_bagages=(4.,.8),vd_helices=(2.2,.7),vd_groupe=(1.8,1.),vd_cuve=(3.6,1.7),vd_radome=(2.2,2.2),
 bf_pelle=(4.4,1.4),bf_bull=(2.8,1.7),bf_rouleau=(2.6,1.2),bf_benne_jaune=(4.,1.4),bf_cabine_verte=(3.,1.2),bf_buses_pile=(1.5,2.7),bf_banche=(2.5,.9),tf_conteneur_vert_traversant=(3.1,1.3),tf_conteneur_orange_ouvert=(3.1,1.3),tf_conteneur_creme_traversant=(3.1,1.3),tf_conteneur_bleu_b=(3.1,1.3),tf_conteneur_creme_b=(3.1,1.3),vt_haie3=(6.,.6),vt_haie2=(4.,.6),vt_claustra=(2.4,.2),vt_claustra2=(2.4,.2),vt_kiosque=(1.4,1.4),bf_palis_vert=(2.,.6),bf_mur_dalle=(2.,.4),tf_palissade_creme=(2.,.15),tf_palissade_bleue=(2.,.15),pr_fenwick=(1.4,.6),vt_bus2=(5.8,1.4))
HZ=dict(vd_cargo_nez=4.3,vd_cargo_corps=4.4,vd_cargo_queue=4.4,vd_abri=5.8,vd_abri2=5.8,vd_abri3=5.8,vd_ligne=4.4,vd_tribune=3.6,vd_tente=3.2,vd_tente2=3.2,vd_aile=2.6,vd_cuve=3.4,vd_radome=4.6,vd_biplan=2.8)
CREUX=dict(vd_abri=(1,),vd_abri2=(1,),vd_abri3=(0,))      # abri : fond ferme (1) ou traversant (0)
ENTRE=dict(vd_cargo_nez=(5.,1.5,.2,1.2),vd_cargo_corps=(6.4,1.6,.2,1.2),vd_cargo_queue=(6.,1.5,.2,1.2),vd_ligne=(8.5,1.1,1.6,2.6),vd_abri=(5.,5.,-.2,1.),vd_abri2=(5.,5.,-.2,1.),vd_abri3=(5.,5.,-.2,1.))      # ou l'on entre : demi-longueur, demi-largeur, bas, haut
SOL_OBJ=[ # chaque objet a un metier et une place ; tout est sur l'axe de la piste
 # au nord : les essais (banc, soufflerie), l'avion d'exercice des pompiers, le meeting, l'aeroclub, le fret
 ('vd_cargo_queue',-15.,50.5,None,0),('vd_cargo_corps',-.4,50.5,None,0),('vd_cargo_nez',13.4,50.5,None,0),
 ('vd_tribune',66.5,50.,None,0),('vd_tribune',78.,50.,None,0),('vd_tente',26.,49.,None,0),('vd_tente2',33.2,49.,None,0),
 ('vd_fret',118.4,53.,None,90),('vd_fret2',121.8,53.,None,90),('vd_fret',125.2,53.,None,90),
 # la rangee des hangars, tous ouverts vers la piste, un avion dans chaque abri
 ('vd_abri',-117.5,8.8,None,90),('vd_chasseur2',-117.5,9.4,None,90),('vd_abri2',-102.5,8.8,None,90),('vd_biplan',-102.5,9.4,None,90),('vd_abri3',112.5,8.8,None,90),('vd_chasseur',112.5,9.4,None,90),('vd_abri',127.5,8.8,None,90),('vd_biplan',127.5,9.4,None,90),
 # les avions en epi, meme angle, meme ecart ; l'avion de ligne a sa porte, avec ses escaliers, ses bagages et son plein
 ('vd_biplan',-44.6,10.4,None,60),('vd_bimoteur2',-30.4,10.4,None,60),('vd_chasseur',-15.6,10.4,None,60),('vd_bimoteur',-.8,10.4,None,60),('vd_chasseur2',14.,10.4,None,60),
 ('vd_ligne',39.,3.,None,90),('vd_escalier',35.25,9.,None,0),('vd_escalier',42.75,-1.1,None,180),('vd_bagages',30.6,-3.,None,90),('vd_citerne',53.4,2.,None,90),
 # le depot de carburant : deux cuves, leur tuyau jusqu'aux pompes, le camion a son poste
 ('vd_cuve',-122.4,-13.,None,90),('vd_cuve',-122.4,-4.4,None,90),('vd_tuyaux',-119.,-9.2,None,0),('vd_citerne',-102.,-13.,None,90),
 # pompiers, ateliers
 ('vd_pompier',84.2,-26.,None,90),('vd_helices',66.4,11.8,None,0),('vd_helices',71.8,11.8,None,0),('vd_groupe',86.2,11.6,None,0),
 # le parvis : les taxis dans leurs places, la navette a son arret, la guerite du portail de service
 ('gm_taxi',3.,-41.6,None,90),('gm_taxi2',6.4,-41.6,None,90),('gm_taxi',9.8,-41.6,None,90),('gm_taxi2',13.2,-41.6,None,90),('vt_bus2',34.6,-42.6,None,0),('gm_guerite',57.4,-41.8,None,0),('vd_radome',131.9,-27.,7.,0)]
# marques peintes au sol (modeles tres plats) et petits objets
MARQ=[('vd_m_seuil',X0P+8.5,VP,0),('vd_m_seuil',X1P-8.5,VP,180),('vd_m_09',X0P+20.,VP,0),('vd_m_27',X1P-20.,VP,180)]+[('vd_m_tirets',u,VP,0) for u in range(-86,108,16)]+[('vd_m_zone',u,VP,0) for u in(-78,90)]
PETITS=[('vd_manche',-40.,46.,0),('vd_manche',134.,46.,0),('vt_abribus',34.6,-35.1,0),('vt_banc',16.,-34.6,0),('vt_banc',29.6,-34.6,0),
 ('vt_terrasse',42.6,45.4,0),('vt_terrasse',46.6,45.4,0),('vt_terrasse',50.6,45.4,0),('vt_poubelles',58.4,-37.,0),('vt_poubelles',-76.,-36.,90),
 ('vd_panneau',-59.6,19.6,0),('vd_panneau',10.4,19.6,0),('vd_panneau',46.4,19.6,0),('vd_panneau',104.4,19.6,0),('tf_bobine',77.,-29.,90),('tf_bobine',77.,-31.6,90),('tf_palette',77.,-34.,90),
 *[('vt_lampadaire',u,v,a) for u,v,a in((-1.4,-42.,0),(45.4,-42.,180),(46.9,-34.,0),(46.9,-21.,0),(-86.,-19.,180),(-49.,-19.,0))]]
MAIN=[list(q) for q in SOL_OBJ]
def coeur(G,U,V):
    """the place itself: inside its outline, 4 m off the road that runs along its south side"""
    d=np.full(np.shape(U),1e6)       # segment by segment: never the whole list of segments in memory (2 Go au plus)
    for P in routes(G):
        for a,b in zip(P,P[1:]):
            if min(math.hypot(*a),math.hypot(*b))<175: d=np.minimum(d,dseg(U,V,a,b))
    return dedans(contour_l(G),U,V)&(V>-46.)&(U>-126.)&(d>4)
def dpiste(U,V): return np.maximum(np.maximum(X0P-U,U-X1P),abs(V-VP)-LP)
_G=None
def grille(pas=1.): return np.meshgrid(np.arange(-150,150,pas),np.arange(-70,70,pas))
def pire():
    """controle du rangement : rien ne se touche, rien sur la piste, les voies ou devant une porte, part de sol libre"""
    G=donnees();O=[(q[0],q[1],q[2],q[4]) for q in SOL_OBJ]+[tuple(q) for q in PETITS];A={n for n in CREUX};F=lambda q,m=0.:tourne(rc(*(lambda h:(-h[0]-m,h[0]+m,-h[1]-m,h[1]+m))(HAUTS.get(q[0],(.7,.5)))),q[1],q[2],q[3]);ech=lambda P:[(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t) for a,b in zip(P,P[1:]+P[:1]) for t in(0,.25,.5,.75)];n=0;aire=0.
    for i,q in enumerate(O):
        E=ech(F(q))+[(q[1],q[2])];u,v=np.array([e[0] for e in E]),np.array([e[1] for e in E]);aire+=4*np.prod(HAUTS.get(q[0],(.7,.5)));m=[]
        if q[0]!='vd_radome': m+=['batiment '+b for b in BAT if float(dpoly(u,v,contour_b(b)).min())<.5]
        m+=[o[0] for o in O[:i] if not(o[0] in A or q[0] in A) and float(dpoly(u,v,F(o)).min())<.35];q[0]!='vd_panneau' and float(dpiste(u,v).min())<1. and m.append('PISTE');float(drue(u,v).min())<.2 and not(q[0] in A or q[0].startswith(('gm_taxi','vt_bus'))) and m.append('VOIE');any(math.hypot(a-q[1],b-q[2])<1.6+min(HAUTS.get(q[0],(.7,.5))) for a,b in portes()) and q[0]!='vd_radome' and m.append('PORTE');all(dedans(contour_l(G),u,v)) or m.append('HORS')
        if m: n+=1;print('  A VOIR',q,m)
    for b in BAT:
        Q=contour_b(b);r=min(float(dseg(np.array(u),np.array(v),c,d)) for P in routes(G,175) for c,d in zip(P,P[1:]) for u,v in Q);k=float(drue(np.array([z[0] for z in ech(Q)]),np.array([z[1] for z in ech(Q)])).min())
        if r<8 or k<0: print('  batiment',b,'route %.1f voie %.1f'%(r,k))
    U,V=grille();C=dedans(contour_l(G),U,V);B_=np.zeros(U.shape,bool)
    for b in BAT: B_|=dpoly(U,V,contour_b(b))<0
    print('objets poses a la main',len(O),'; a revoir',n,'; sol hors batiments %d m2, objets %d m2, libre %.0f %%'%((C&~B_).sum(),aire,100-100*aire/(C&~B_).sum()))
if __name__=='__main__': pire()
