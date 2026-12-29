"""plan29.py : VENT-DEBOUT refait le 29 dec. : 8 batiments ranges face a UNE piste droite. Repere (u, v) de plan_vd.py (memes O, TOUR, W, L), z = 0 au niveau de la piste.
Couleurs : tole vert bouteille, brique, creme ; touches rouges et blanches de balisage. Soleil du jeu : il vient du sud du lieu, donc les facades regardent le sud."""
rc=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
# nom : place u, v, tour a (degres), contour au sol local
BAT=dict(
 pompiers=dict(u=-108.,v=20.5,a=180,P=rc(-15.2,11,-6.5,6.5)),
 hangar2=dict(u=-76.,v=24.,a=-90,P=rc(-10,10,-12,15.6)),
 hangar=dict(u=-35.,v=30.,a=180,P=rc(-25.6,20.4,-15,16)),
 hangar3=dict(u=8.5,v=24.,a=180,P=rc(-12,12,-10,10)),
 tour=dict(u=31.,v=21.5,a=0,P=rc(-6.6,6.6,-6.6,6.6)),
 aerogare=dict(u=64.,v=24.5,a=0,P=rc(-21,23,-11,8.5)),
 atelier=dict(u=104.,v=22.,a=0,P=rc(-12,12,-7.5,10.5)),
 aeroclub=dict(u=130.,v=24.,a=0,P=rc(-9.2,8,-9.3,4.5)))
PISTE=(-112.,122.,-38.,-18.)          # u0, u1, v0, v1 ; bitume, axe v = -28
TAXI=(-104.,100.,-10.,-2.);BRETELLES=(-98.,0.,94.)      # voie des avions, trois bretelles droites
AIRE=(-121.,117.,-3.,15.)             # parking avions en beton, devant toutes les facades
RUE=[(-133.,31.),(-122.,50.),(118.,50.)];RUE_L=3.2       # rue de service derriere les batiments, depuis la route de l'ouest
PARVIS=(41.,88.,32.,47.);PORTAIL=(-9.2,-3.8,12.,50.)     # place devant l'aerogare (cote ville) ; passage entre le grand hangar et le hangar 3
HELICO=(121.,-8.)                     # deja dans le jeu : 10 m libres
# ---- places reservees a l'equipe suivante (vrais modeles gratuits) : sorte, u, v, tour, raison
POSTES=[(-57.,5.),(24.,5.),(38.,5.),(64.,2.5),(100.,5.)]   # croix peintes : un avion par poste, nez au sud
PLACES=[('petit avion a helice',-57,5,180,'poste 1'),('petit avion',24,5,180,'poste 2'),('petit avion',38,5,180,'poste 3'),('avion de ligne court (28 m au plus)',64,3,90,'devant l aerogare, entre les postes 4 et 5'),
 ('gros avion ancien',-35,30,180,'dans le grand hangar, nez vers la porte'),('avion en reparation',-76,25,180,'dans le hangar 2'),('avion de voltige',8.5,25,180,'dans le hangar 3'),
 ('camion de pompiers',-100.4,20,180,'garage, travee est'),('camion de pompiers',-111.2,20,180,'garage, travee ouest'),('citerne d essence',-84,-6,90,'bord de la voie, pres des pompiers'),
 ('tracteur d avion',-62.3,24,0,'sous l appentis du hangar 2'),('escalier d avion',50,11,0,'contre l aerogare'),('chariots a bagages (3 en file)',80,12.5,90,'contre l aerogare'),
 ('manche a air',-116,-43,0,'bout ouest de la piste'),('manche a air',126,-43,0,'bout est'),('voitures (6)',48,42,90,'places peintes du parvis'),('bus',70,35.5,90,'arret du parvis, le long du trottoir'),
 ('cloture grillagee et portail','route sud v=-45',0,0,'tout le long de la route, ouverte au portail u=-6')]

# ---- 29 dec., 2e morceau : ce qui est pose pour de bon (nom, u, v, z ou None = au sol, tour ; avant du modele vers +x, donc -90 = nez au sud)
OBJ=[('vd_ligne',64.,2.,0,-90),('vd_biplan',24.,5.,0,-90),('vd_avion1',38.,5.,0,-90),('vd_avion2',-57.,5.,0,-90),('vd_helico',100.,4.,0,-90),('vd_ancien',-35.,31.,.02,-90),
 ('vd_pompier',-100.4,20.,.02,-90),('vd_citerne',-79.,-1.,0,0),('vd_bagages',82.5,11.,0,180),('vd_tracteur',-62.3,24.,.02,-90),
 *[(n,43.+2+1.35+2.7*i-2.,42.3,0,a) for i,(n,a) in enumerate((('gm_taxi',90),('break_bleu',90),('tv_citadine',-90),('fourgon',90),('gm_taxi2',90),('vt_camionnette',-90)))],('vt_bus',72.,36.2,0,180),
 *[('vt_banc',u,16.9,0,0) for u in(49.,55.,79.)],('vt_banc',56.,23.7,.13,90),('vt_banc',76.6,20.6,.13,-90),
 ('tf_bidons_bleus',-52.,41.5,.02,0),('tf_bidons_bleus',17.6,30.6,.02,0),('tf_bidons_bleus',113.6,29.6,.02,0),('tf_palette',-50.6,38.6,.02,90),('tf_palette',95.,28.,.02,0),('pr_fenwick',-19.,40.,.02,180),('vt_poubelles',90.6,30.8,0,180),
 ("vd_manche",-118.,-40.2,0,0),("vd_manche",127.,-40.2,0,0)]
GRILLE_V=-43.;PORTE_U=0.           # cloture sud, le long de la route ; portail en face de la bretelle du milieu
def cloture():
    o=[('vd_portail',PORTE_U,GRILLE_V,None,0)];n=lambda a,b:[a+4.*(i+.5) for i in range(int(round((b-a)/4.)))]
    o+=[('vd_grille',u,GRILLE_V,None,0) for u in n(PORTE_U+6.,PORTE_U+130.)+n(PORTE_U-126.,PORTE_U-6.)]
    return o+[('vd_grille',PORTE_U+130.,v,None,90) for v in n(GRILLE_V,GRILLE_V+32.)]+[('vd_grille',PORTE_U-126.,v,None,90) for v in n(GRILLE_V,GRILLE_V+28.)]
HAUTS=dict(vd_ligne=(10.6,12.),vd_biplan=(3.6,4.4),vd_avion1=(3.7,5.4),vd_avion2=(3.5,5.5),vd_ancien=(5.3,7.4),vd_helico=(5.7,3.9),vd_pompier=(3.5,1.3),vd_citerne=(8.8,1.3),vd_bagages=(4.5,.8),vd_tracteur=(2.,1.),gm_taxi=(2.3,1.),gm_taxi2=(2.3,1.),break_bleu=(2.4,1.),tv_citadine=(2.2,.9),fourgon=(2.6,1.1),vt_camionnette=(2.6,1.1),vt_bus=(6.,1.3),vt_banc=(1.,.35),tf_bidons_bleus=(1.,.8),tf_palette=(.6,.5),pr_fenwick=(1.6,.7),vt_poubelles=(1.,.5),vd_manche=(.3,.3),vd_grille=(2.,.1),vd_portail=(6.,.5))
