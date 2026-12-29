"""table.py : les scenes de vie. (modele, u, v, angle, options). u le long de la route, v vers le champ, la route du cote -v.
Devant d'un rp_* : -v a 0, +u a 90, -u a -90 ; nez d'un tv_* : +u a 0. Cote droit de la route : on roule vers -u.
S(nom, ou, objets) ; ou='route' (au bord) | 'eau' | (L,P,sol,[acces]) cour plate centree sur 0,0 ; acces : ('f',u) par devant, ('g',v) par la gauche, ('d',v) par la droite.
options : bat=1 batiment (z = haut du sol) ; sur=1 pose sur le sol du batiment, sans controle de place ; dz"""
T=[]
def S(nom,ou,obj,**k): T.append(dict(nom=nom,ou=ou,obj=[(*o[:4],o[4] if len(o)>4 else {}) for o in obj],**k))
B=dict(bat=1);P=dict(sur=1);F_=90;C='rp_cone'
# ---------------- 1. stations : entree et sortie, auvent, pompes, gonflage, citerne en livraison, prix
S('station du port',(34,28,'asphalte',[('d',-10.6),('g',-10.6)]),[('entrepot_pp_station',0,4.3,0,B),*[('pp_pompe',u,-2.5,0,dict(sur=1,dz=.15)) for u in(-7.4,-4.7,-.8,1.9)],('cm_banc',-5.7,3.7,0,P),('tv_citadine',-6.1,.9,0,P),
 ('ca_gasoline',14.6,-5.6,0),('rp_gonfle',-13.6,-4.6,0),('rp_camion_citerne',12.6,4.2,0),('mo_benne',14.6,11.6,0),('rp_bacs_rang',-13.6,11.8,0),('rp_moto',-11.6,4.6,-90),('ca_huiles',-11.4,8.2,90),('mo_poubelle',10.2,-5.2,0),('break_bleu',-11.6,-4.2,90)],pente=.017,fort=1)
S('station des champs',(34,28,'asphalte',[('d',-10.6),('g',-10.6)]),[('entrepot_tv_station',0,4,-90,B),('break_bleu',1.2,-3.9,0,P),('ca_gasoline',-14.6,-5.6,0),('rp_gonfle',13.6,-5.2,0),('rp_camion_citerne',-13.6,3.4,180),('rp_charge',13.8,1.2,-90),
 ('rp_bacs_rang',13.6,11.8,0),('tf_palette',-14.6,11.4,8),('rp_scooter',12.6,6.6,-70),('tv_citadine',12.1,1.2,90)],pente=.024,fort=1)
S('station de la grande route',(34,28,'asphalte',[('d',-10.6),('g',-10.6)]),[('entrepot_tv_station',0,4,-90,B),('pk_auto',1.2,-3.9,180,P),('tv_depanneuse',7.4,9.2,-90,P),('ca_gasoline',14.6,-5.6,0),('rp_gonfle',-13.8,-5.2,0),('rp_camion_citerne',-12.8,4.8,0),('tv_citadine',-11.9,-4.8,90),('rp_futs',13.4,11.4,0),('rp_pompe',12.9,-1.2,0),('mo_poubelle',12.3,2.2,0)],pente=.024,fort=1)
# ---------------- 2. police
S('controle de police','route',[('tv_citadine',-4.6,1.1,180),('rp_police',2.2,1.1,-90),(C,-8.2,.3,0),(C,-9.8,.7,0),(C,5.8,.3,0),(C,7.4,.6,0),('rp_herisson',-11.8,1.5,15),('rp_barriere_police',-1.2,3.6,0),('rp_barriere_police',1.6,3.7,4)],fort=1,large=6.5)
S('barrage de police','route',[('rp_police',-5.2,2.6,20),('gu_guerite',.4,3.6,0),('rp_jersey_raye',-2.0,.6,0),('rp_jersey',.4,.6,0),('rp_jersey_raye',2.8,.6,0),('rp_barriere_police',5.6,1.2,-8),('rp_barriere_tordue',8.0,1.6,14),('rp_generateur',4.0,4.4,0),('rp_phare',6.2,3.8,20)],fort=1)
S('accident','route',[('auto2_berline_epave',-2.6,2.2,24),('break_bleu',2.9,2.0,165),('rp_pompier',-10.4,2.4,-90),('sf_ambulance',10.6,2.2,180),(C,-5.8,.4,0),(C,6.0,.4,0),('rp_cone_grand',.2,.4,0),('rp_lit_camp',6.4,3.4,80)],fort=1)
S('depanneuse au travail','route',[('tv_depanneuse',-4.0,1.2,180),('auto2_citadine_epave',2.6,1.3,176),('rp_cone_grand',6.4,.4,0),('rp_cone_grand',8.6,.7,0),('tf_caisse_p',.2,3.0,12)],fort=1)
S('voiture en feu, pompiers','route',[('rp_epave_a',-4.6,2.4,-75),('rp_pompier',4.2,2.2,-90),('rp_incendie',.4,.7,0),(C,-8.4,.6,0),(C,-1.6,.5,0),('rp_barriere_rouge',-10.0,1.6,60)])
# ---------------- 3. citernes
S('chateau d eau',(24,18,'gravier',[('f',6)]),[('rp_chateau_eau',-5.4,2,0,B),('ca_cabanon_ocre',7,5.4,0,B),('rp_cuve_rouille',1.9,-1.6,0),('ca_cloture_a',-9.5,-7.6,0),('ca_cloture_a',-4.6,-7.6,0),('tf_palette',10.2,.6,10)],fort=1)
G='vd_grille'
S('grosse citerne',(28,22,'gravier',[('f',6.5)]),[('rp_cuve_grande',-5.8,3.4,0,B),('ca_cabanon_bleu',9.1,6.3,0,B),('ht_tuyaux',3.0,4.8,90),('rp_camion_citerne',2.6,-2.6,180),('rp_cuve_gaz',-7.6,-6.4,0),('gu_edicule',11.5,-4.6,90),('rp_futs',11.4,.6,0),('pu_tuyaux',-1.4,-6.2,90),
 *[(G,u,10.3,0) for u in(-11.8,-7.8,-3.8,.2,8.2,12)],*[(G,-13.7,v,90) for v in(-8,-4,0,4,8)],*[(G,13.7,v,90) for v in(-8,-4,0,4,8)],*[(G,u,-10.4,0) for u in(-11.8,-7.8,-3.8,.2,11.6)]],fort=1)
S('depot de carburant',(30,20,'asphalte',[('f',9)]),[('rp_cuves_rondes',-5.6,3.8,0,B),('rp_cuve_gaz',8.6,7.4,0),('rp_camion_citerne',12.2,-1.4,0),('rp_jersey',-10,-4.6,0),('rp_jersey_raye',-6.4,-4.6,0),('rp_jersey',-2.8,-4.6,0),('rp_fut_rouge',4.2,3.6,0),('rp_fut_noir',5.1,3.9,0),('gu_edicule',-10.8,-8.2,0)])
# ---------------- 4. l'armee est venue, elle a tout laisse
S('le camp de toile',(34,26,'terre',[('f',0)]),[('rp_tente_a',-9,6.6,0,B),('rp_tente_b',3.6,7.4,0,B),('fs_tente_mil',13,8,0,B),('rp_camion_bache',-14,-5.4,8),('rp_jeep',5.4,-5.2,-60),('gu_table_carte',-1.6,.6,10),('gu_radio',-4.4,.2,0),('rp_generateur',-1.9,9.6,90),('gu_brasero',1.4,-1.4,0),('rp_caisses',14.4,-.6,0),
 ('gu_sacs_c',-8.4,-10.6,90),('gu_sacs_l',-4.6,-11,90),('gu_sacs_c',8.2,-10.8,90),('bf_projecteur',14,-9.6,0),('rp_lit_camp',-10.6,-1.4,85),('rp_lit_camp',-7.8,-1.8,70),('rp_palette_bache',10.2,-1.6,6)],acl=4,fort=1)
S('l helico pose',(32,28,'terre',[('f',0)]),[('rp_helico',0,2.2,18,B),('rp_camion_citerne',-13,3,0),('rp_futs',-13,9,20),('rp_caisses',13,4,0),('bf_projecteur',12.6,-9.6,0),('gu_sacs_l',12.4,10.6,0),('gu_sacs_c',-10.4,-10.6,90),('rp_phare',-6.6,-11,30),('rp_phare',6.6,-11,-30),('gu_caisses',-12.6,-4.6,80)],acl=4,fort=1)
S('le radar',(30,22,'terre',[('f',-3)]),[('rp_radar',5,2.6,0,B),('rp_camion_fret',-11.4,3.6,0),('rp_groupe',-5.4,6.4,0),('gu_radio',-5.6,3.2,0),('gu_table_carte',-7.6,-.6,-20),('rp_herisson',-11.6,-8.4,20),('rp_herisson',-8.4,-8.8,70),('rp_herisson',9.6,-8.6,40),('gu_sacs_c',4.6,-7.4,90),('bf_projecteur',13.4,7.6,90),('bf_projecteur',-13,8.8,0),('rp_generateur',-9.0,8.6,0),('gu_caisses',11.4,-5.6,10)],acl=4,fort=1)
S('la batterie',(28,20,'terre',[('f',-.6)]),[('rp_canon_b',-7.6,2.6,0),('rp_char',9.6,1.4,-12),('rp_camion_bache',2.4,4,0),('gu_caisse_m',-3.4,4.4,80),('gu_caisse_m',-3.2,.4,20),('gu_caisse_f',-3.6,2.2,60),('rp_caisses',-12.4,5.2,0),('gu_sacs_c',-10.4,-3.6,90),('gu_sacs_c',-5.8,-3.8,86),('rp_herisson',5,-7.6,30),('rp_herisson',12,-7.4,75),('fs_radio',5.6,8,0)],acl=4,fort=1)
S('poste militaire','route',[('gu_guerite',-3.4,3.2,0),('gu_levante',.2,1.0,0),('rp_jersey',-6.6,.7,0),('rp_jersey',4.6,.7,0),('rp_jeep',4.6,4.4,-65),('gu_sacs_c',-7.6,3.7,0),('gu_brasero',.4,4.6,0),('rp_herisson',7.8,1.2,30)])
S('le char abandonne','route',[('rp_char',-1.8,3.0,-78),('rp_caisses',6.2,3.0,0),('gu_caisse_m',-7.6,2.0,30),('rp_fut_noir',3.9,1.0,0),('rp_fut_jaune',2.6,6.2,0)])
S('hopital de campagne',(24,16,'terre',[('f',4)]),[('gu_tentemed',-7.6,3.4,0,B),('rp_tente_b',1.4,3,0,B),('sf_ambulance',9.4,1.4,90),('rp_lit_camp',-9.6,-3.4,90),('rp_lit_camp',-6.6,-3.6,90),('gu_caisses_med',-4.4,-2.4,8),('rp_groupe',-3.9,5,90)],acl=4)
S('le convoi detruit','route',[('gu_camion',-6.6,2.4,170),('rp_epave_a',.6,2.6,-62),('gu_auto_e',7.0,2.4,14),('rp_herisson',-11.6,1.6,20),('rp_fut_rouge',-2.4,1.0,0),('gu_sacs_l',3.8,5.2,0)])
S('le largage','route',[('gu_bache_toit',-2.4,4,15),('gu_caisses',2.8,3.2,-20),('gu_caisses_med',4.6,1.4,35),('rp_palette_bache',6.2,4.2,12),('rp_phare',.8,.9,0)])
# ---------------- 5. la vie
S('la petite dechetterie',(26,18,'asphalte',[('f',0)]),[('bf_benne_jaune',-7.6,5.6,0),('bf_benne_verte',2.2,5.6,0),('rp_tri_rang',-8.6,-3.4,0),('rp_igloo',-3.9,-3.4,0),('rp_pneus',9.8,5.4,0),('br_palettes',9.6,.4,90),('ca_cabanon_vert',7.6,-5.0,180,B),('rp_sacs_poubelle',-11.9,-1.0,0)])
S('aire de camping car',(26,18,'gravier',[('f',0)]),[('gf_motorhome',-9.4,3,90),('rp_caravane',-2.2,3.6,0),('gf_caravane_n',6.4,4.6,0),('rp_table_parasol',-5.4,1.6,0),('rp_barbecue',-5.6,5.2,20),('rp_transats',2.2,5.6,0),('rp_bacs_rang',10.4,-6.4,0),('ca_tablepique',7.2,.4,10),('rp_scooter',-11.6,-5.0,30)])
S('le camion pizza',(20,14,'gravier',[('g',-3.6)]),[('gf_camion_pizza',3.6,4,0),('ca_tablepique',-2.4,3.8,8),('ca_tablepique',-5.6,4.4,-12),('gf_parasol',7.8,-3.8,0),('rp_table_parasol',4.2,-3.8,0),('mo_corbeille',-.2,5.4,0),('rp_moto',-8.4,4.6,0)])
S('aire de jeux',(22,16,'terre',[]),[('rp_aire_jeux',-5.6,2.6,0),('rp_balancoire',2.6,3.6,90),('rp_toboggan',8,2.4,20),('ca_banc',-6,-4.8,180),('gm_banc',-1.6,-4.9,180),('mo_corbeille',1.2,-4.8,0),('rp_transats',5.4,-4.4,0)])
S('le tourniquet','route',[('rp_portique',-3.4,3.4,0),('rp_tourniquet',.6,2.6,0),('rp_arche_jeux',4.2,3.2,70),('ca_banc',-.4,5.6,0),('ca_cloture_a',-3,.3,0),('ca_cloture_a',2.8,.3,0)])
S('terrain de basket',(18,12,'asphalte',[]),[('rp_basket',-7.6,0,90),('rp_basket',7.6,0,-90),('ca_banc',-2.2,5.1,0),('dt_sacpoub',2.6,5.2,0),('er_velo',4.6,5.2,8)])
S('ping pong au soleil','route',[('rp_ping',0,3,0),('ca_banc',-3.6,3.6,70),('rp_transats',4.0,3.4,0),('er_velos',-5.6,1.4,0)])
S('la ferme au travail',(30,20,'terre',[('f',4)]),[('rp_moissonneuse',-10.4,3,0),('rp_tracteur',-2.6,2.6,-20),('bo_remorque',4.4,6.4,0),('rp_reservoir',11.6,6.4,0),('ca_cabanon_rouge',11.6,-1.2,-90,B),('botte_ronde',-4.4,7.4,20),('botte_ronde',-1.6,7.8,60),('bo_ballots',-6.4,-7.2,0),('ca_abreuvoir',-11.6,-7.4,0)])
S('marche de bord de route',(26,12,'gravier',[('g',-3)]),[('ba_etal_fruit',-4.6,3.2,0),('rp_melons',-.8,3,0),('ba_etal_fleur',3.4,3.2,0),('pr_etal',7.3,3.4,0),('rp_hotdog',10.8,3,0),('ca_cageots',.9,5.0,90),('fourgon',8.4,-3.4,0),('ca_banc',2.4,-3.8,0)])
S('chantier de voirie','route',[('rp_pelle',-3.4,3,-80),('rp_fut_route',-6.4,.5,0),('rp_fut_route',-.6,.5,0),('rp_fut_route',5.2,.5,0),('rp_ciment',2.2,2.6,0),('rp_barriere_rouge',7.4,1.4,20),('ca_brouette',4.4,3.4,30),('bf_wc',-8.8,3.6,0)])
S('la statue',(14,12,'gravier',[]),[('rp_statue',0,1.6,0),('ca_banc',-3.8,-.4,70),('gm_banc',3.8,-.4,-70),('ml_if',-3.4,4.2,0),('ml_if2',3.4,4.2,0),('ml_urne',-1.9,-3.4,0),('ml_urne',1.9,-3.4,0)])
S('etang de peche','eau',[('lc_barque',-3.2,2.8,20),('ca_banc',1.2,3.4,0),('rp_transats',4.2,3.6,0),('pr_casiers',-.8,1.4,10),('rp_scooter',7.0,1.6,60),('rp_barbecue',-6.6,3.4,0)])
S('la barque sur remorque','eau',[('ev_remorque',-2.6,2,0),('mr_barque',3,2.4,8),('ca_tonneau',6.4,1.6,0),('ca_etabli',.2,5.0,0)])
S('la grande ruine',(30,14,'terre',[]),[('rp_ruine_mur',0,1.4,0),('ca_banc',-8.4,-5.2,180),('ca_tablepique',9.6,-5,0)],sans=1)
S('les colonnes','route',[('rp_ruine',-1.4,4.6,0),('ca_muret_3',4,3,75),('ca_muret_2',3.4,6,10),('ca_banc',5.6,1,0)])
S('l eolienne',(16,14,'gravier',[('f',4)]),[('rp_eolienne',-3,2,0,B),('ca_cabanon_bois',5,4,0,B),('ca_cloture_b',-6.4,-4.6,0)])
S('la seconde eolienne',(16,14,'gravier',[('f',-4)]),[('rp_eolienne',3,2,0,B),('gu_edicule',-4.6,4,0),('rp_plot',5.6,-4.6,0)],loin=('l eolienne',250))
S('le puits','route',[('rp_puits',-1,3,0),('dt_seau',.8,1.8,0),('ca_banc',3,3.4,-10),('ca_muret_3',-4.4,4.4,8),('ca_tonneau',-2.8,2.0,0)])
S('la halte des motards','route',[('rp_moto',-4.4,1.6,-70),('rp_scooter',-1.6,1.6,-65),('ca_tablepique',1.8,3.2,0),('rp_hotdog',5.4,2.8,0),('mo_corbeille',3.6,1.2,0)])
S('le ferrailleur',(26,18,'terre',[('f',0)]),[('pk_pile_1',-9,5.6,0),('pk_pile_3',-3.4,5.8,4),('gu_auto_b',3,5.4,10),('rp_pneus',9.4,5.4,0),('pk_pont',9.2,-.6,0),('ca_cabane_planches',-9.6,-3.4,90,B),('rp_epave_a',5.6,-5.4,70),('rp_futs',-5.0,1.4,0)])
S('les bornes electriques',(18,10,'asphalte',[('g',-1.6)]),[('rp_charge',-1.8,3.8,0),('rp_charge',2,3.8,0),('tv_citadine',2.4,1.2,0),('rp_charge',6,3.8,0),('mo_corbeille',8,3.4,0)])
S('le demenagement','route',[('fourgon',-4,2,0),('ml_mb_canape',.8,2.6,15),('ml_mb_armoire',3.6,3.6,0),('ml_mb_table',3.8,1.2,8),('gu_bagages',6.4,2,0),('ml_mb_horloge',6.2,3.8,0)])
S('camion en panne','route',[('br_camion',-2,2.4,0),('rp_cone_grand',4.4,.5,0),('rp_cone_grand',7.6,.8,0),('rp_palette_bache',-7.6,2.8,0),('rp_ciment',4.4,3.8,80)])
S('le bivouac',(16,14,'terre',[]),[('ev_tente_a',-4.4,3,0),('ev_tente_d',3.6,3.6,0),('ev_feu',0,-1.6,0),('ca_billot',-2.8,-3.6,0),('er_velo',6.2,-1.4,40),('gu_bagages',-6.4,-2,0)],sans=1)
S('le relais radio',(20,16,'gravier',[('f',5)]),[('gu_antenne',-4,2.6,0,B),('gu_edicule',5.4,4.4,0),('rp_generateur',2,6,0),('vd_grille',-7.2,-6.4,0),('vd_grille',-2.6,-6.4,0)])
S('le lavoir','route',[('cm_lavoir',-1.4,4,0),('ca_linge',5.6,4,10),('dt_seau',2.4,1.4,0),('ca_banc',-6.8,3.4,30)])
S('les glaces','route',[('vt_camion_glace',-2,3,180),('gf_parasol',3,3.2,0),('rp_table_parasol',6.2,3,0),('mo_corbeille',4.6,1.2,0)])
S('la diseuse de bonne aventure','route',[('gf_caravane',-1.8,3.2,0),('cl_table',3.2,2.4,10),('cl_chaise',3.0,3.4,0),('gf_roue_loterie',5.4,3.4,0),('ca_cloture_a',-1.8,.5,0)])
S('le reservoir du champ','route',[('rp_reservoir',-2.6,3.6,0),('ca_abreuvoir',2,3.2,0),('bo_botte',4.6,3.6,20),('ca_barriere',8.4,2.4,0),('rp_cuve_rouille',1.6,6.4,0)])
S('la maison en chantier',(26,18,'terre',[('f',0)]),[('bf_toupie',-6.4,4.8,0),('bf_parpaings',2.2,4.4,0),('bf_bois',7,5.2,0),('bf_briques29',7,2.4,5),('rp_ciment',2.4,.6,0),('bf_wc',-10.6,-3.6,90),('bf_gros_sacs',-6.6,-3.4,0),('bf_benne_beton',5.4,-4.6,0),('rp_barriere_tordue',9.6,-6.8,0)])
S('la peche aux melons','route',[('rp_melons',-1.6,2.6,20),('rp_tracteur',3.4,3,-75),('ca_cageots',-4.6,1.6,0),('ca_lettres',6.8,.8,0)])
S('la sieste du routier',(24,12,'asphalte',[('g',-2)]),[('pr_remorque',2.4,3.2,0),('rp_transats',-6.8,3.4,0),('mo_corbeille',-9.6,4.2,0),('ca_tablepique',9.6,-3.4,0)])
S('le panneau et la caravane','route',[('gf_caravane_snack',-3.6,3.2,90),('ca_tablepique',1.4,3,0),('ca_tonneau',3.6,2,0),('rp_bac_jaune',5,2.4,0),('rp_bac_vert',5.9,2.4,0)])
# scenes de bord de route refusees par le talus : une bande de terre aplanie, a 5 m au moins de la route (L, P, du, dv)
for _n,(_L,_P,_u,_v) in {'accident':(29,9,-.2,2.6),'voiture en feu, pompiers':(21,9,-1.2,2.8),'le char abandonne':(18,12,-.4,3.4),'le largage':(15,9,1.6,3)}.items():
    _t=next(t for t in T if t['nom']==_n);_t['ou']=(_L,_P,'terre',[]);_t['obj']=[(n,u-_u,v-_v,r,k) for n,u,v,r,k in _t['obj']]
next(t for t in T if t['nom']=='hopital de campagne')['ou']=(24,16,'terre',[])
