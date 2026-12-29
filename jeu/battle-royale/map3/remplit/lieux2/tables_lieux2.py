"""Les six lieux, en donnees. Repere du lieu = plan.py (u a droite, v en haut). Une scene : (nom, u, v, cap, [(modele, du, dv, a, {s}?)], {g: glisse max en m, c: liens de bots coupes au plus, n: 1 si un point de bot peut etre dedans (tente ouverte)}).
a = ou regarde le DEVANT (rp_, ba_, cl_chaise, gf_camion_pizza) ; pour les autres, le tour du modele (son x)."""
T={}
# Un bataillon a fait de la vieille forteresse son camp : poste de commandement, parc a vehicules, batterie, infirmerie, cantine, et la porte est tenue.
T['FORT-SILENCE']=[
 ('pc',37,-3,0,[('rp_tente_a',0,0,-90),('gu_table_carte',.6,.8,10),('rp_lit_camp',-3,.6,-90)],{'g':8,'c':5,'n':1}),
 ('pc_radio',46,-9,0,[('gu_radio',0,0,0),('rp_generateur',2.4,.3,-90),('gu_caisse_v',.2,-2,15)],{'g':6}),
 ('parc',-33,-12,0,[('rp_jeep',-4,0,-90),('rp_camion_bache',-.6,.4,-90),('rp_jeep',2.8,-.2,-95)],{'g':8,'c':3}),
 ('citerne',-40,17,90,[('rp_camion_citerne',0,0,0),('rp_fut_noir',-1,2.2,0),('rp_fut_jaune',-.3,2.3,0)],{'g':12,'c':3,'ou':[0,45]}),
 ('batterie_a',14,-22,0,[('rp_canon_b',0,0,-90),('gu_caisse_m',2.8,3.4,20)],{'g':7,'c':2}),
 ('batterie_b',-2,-20,0,[('rp_canon_b',0,0,-90),('gu_caisse_f',-2.8,3.2,-15)],{'g':12,'c':3,'ou':[20,-20]}),
 ('munitions',21,-28,0,[('gu_caisses',0,0,5),('rp_palette_bache',2.9,.3,-90),('gu_sacs_l',.6,-2.7,90)],{'g':8,'c':1}),
 ('infirmerie',34,27,0,[('gu_tentemed',0,0,0),('gu_caisses_med',3.2,.6,90)],{'g':9,'c':2}),
 ('brancards',45,24,0,[('rp_lit_camp',0,0,-90),('rp_lit_camp',1.3,.1,-86),('rp_lit_camp',2.6,0,-92)],{'g':8,'c':1}),
 ('dortoir',-36,-24,0,[('rp_tente_b',0,0,-90)],{'g':14,'c':4,'ou':[90,45,-45]}),
 ('lits_dehors',-22,-26,0,[('rp_lit_camp',0,0,-90),('rp_lit_camp',1.4,0,-90),('rp_caisses',4,0,0)],{'g':8,'c':1}),
 ('cantine',-15,30,0,[('er_tablecantine',0,0,0),('er_banc',0,1.1,0),('er_banc',0,-1.1,180),('gu_groupe',3.4,.2,0),('pv_tonneau',4.5,.4,0)],{'g':8,'c':1}),
 ('cantine2',18,30,0,[('er_tablecantine',0,0,0),('er_banc',0,1.1,0),('er_banc',0,-1.1,180),('gu_brasero',-2.8,.2,0)],{'g':8,'c':1}),
 ('porte_dedans',8,-52,0,[('gu_sacs_l',0,0,90),('rp_caisses',2.6,1.4,-90)],{'g':6,'c':1}),
 ('herissons',-2,-68,0,[('rp_herisson',0,0,0),('rp_herisson',3.2,.8,35)],{'g':6,'c':1}),
 ('sacs_dehors',6,-66,0,[('gu_sacs_c',0,0,80)],{'g':7,'c':1}),
 ('char',12,-66,0,[('rp_char',0,0,-90)],{'g':14,'c':3,'ou':[45,-45,20,-20,90]}),
 ('reserve_bois',28,-14,0,[('rp_caisses',0,0,0),('rp_futs',2.6,.6,0)],{'g':7,'c':1}),
 ('abri_ouest',-46,12,0,[('gu_sacs_l',0,0,0),('tf_caisse_g',.6,2.6,10)],{'g':7,'c':1}),
 ('abri_nord',2,28,0,[('gu_sacs_l',0,0,90),('gu_caisse_v',2.2,.4,80)],{'g':7,'c':1})]
# La seance a ete coupee net : les voitures sont restees en rangs face a l'ecran, les bancs devant, la queue a la buvette, les jeux des petits sous l'ecran.
T['LE GRAND ÉCRAN']=[
 ('r1a',-9,17,0,[('pk_auto',0,0,0)],{'g':3,'c':2}),('r1b',-9,-3,0,[('tv_citadine',0,0,0)],{'g':3,'c':2}),('r1c',-9,-20,0,[('fourgon',0,0,0)],{'g':3,'c':2}),
 ('r2a',0,22,0,[('gm_taxi2',0,0,0)],{'g':3,'c':2}),('r2b',0,5,0,[('tv_citadine',0,0,0)],{'g':3,'c':2}),('r2c',0,-24,0,[('vt_camionnette2',0,0,0)],{'g':3,'c':2}),
 ('r3a',10,16,0,[('break_bleu',0,0,0)],{'g':3,'c':2}),('r3b',10,-1,0,[('pk_auto',0,0,0)],{'g':3,'c':2}),('r3c',10,-18,0,[('tv_citadine',0,0,0)],{'g':3,'c':2}),
 ('motos',-4,-29,0,[('rp_moto',0,0,0),('rp_scooter',0,1.5,5),('rp_moto',0,3,-4)],{'g':5}),
 ('bancs_g',21,8,0,[('er_banc',0,0,90),('er_banc',0,2,90),('er_banc',2,0,90),('er_banc',2,2,90)],{'g':4,'c':2}),
 ('bancs_d',21,-7,0,[('er_banc',0,0,90),('er_banc',0,2,90),('er_banc',2,0,90),('er_banc',2,2,90)],{'g':4,'c':2}),
 ('transats_a',20,17,0,[('rp_transats',0,0,0)],{'g':4,'c':1}),('transats_b',20,-15,0,[('rp_transats',0,0,0)],{'g':4}),
 ('jeux',30,20,0,[('rp_toboggan',0,0,-90),('rp_tourniquet',3.6,1,0)],{'g':6,'c':2}),('jeux_b',30,-19,0,[('rp_balancoire',0,0,0)],{'g':6,'c':2}),
 ('buvette',-13,25,0,[('rp_table_parasol',0,0,0),('rp_table_parasol',3.4,1,60)],{'g':6,'c':1}),
 ('hotdog',-13,14,0,[('rp_hotdog',0,0,0)],{'g':4}),('popcorn',-14,2,0,[('gf_popcorn',0,0,0)],{'g':4}),
 ('tri',-26,18,0,[('rp_bacs_rang',0,0,180),('rp_sacs_poubelle',2.6,.1,0)],{'g':5}),
 ('groupe',-26,-9,0,[('rp_generateur',0,0,180),('tf_bidons_uses',0,-1.5,0)],{'g':4}),
 ('velos',-25,-17,0,[('mo_velos',0,0,90),('er_velo',.2,-2.4,95)],{'g':6,'c':1}),
 ('entree_a',-30,-4,0,[('rp_barriere_rouge',0,0,0),('rp_cone_grand',2,-.2,0),('rp_cone_grand',4,-.4,0)],{'g':3}),
 ('entree_b',-30,8,0,[('rp_barriere_police',0,0,0),('rp_cone_grand',2,.2,0),('rp_cone_grand',4,.4,0)],{'g':4,'c':1}),
 ('caravane',-16,-27,0,[('rp_caravane',0,0,20)],{'g':6,'c':2}),
 ('police',-22,28,0,[('rp_police',0,0,-20)],{'g':6,'c':2})]
# Fin de moisson : la machine rentre, la cour sert d'atelier, les betes ont leur eau, et on vend devant le portail.
T["BOTTE-D'OR"]=[
 ('moisson',9,-22,0,[('rp_moissonneuse',0,0,180)],{'g':8,'c':4}),
 ('grain',15,-9,0,[('bo_remorque',0,0,0),('pt_sacs',4.5,.2,0)],{'g':6,'c':2}),
 ('atelier',36,4,0,[('rp_tracteur',0,0,90),('ca_etabli',-3.6,1,0),('gu_outils',2.8,.4,80),('rp_groupe',2.6,-1.6,0)],{'g':7,'c':3}),
 ('roues',45,5,0,[('rp_pneus',0,0,0),('rp_futs',4,0,0)],{'g':7,'c':2}),
 ('betes',22,13,0,[('ca_abreuvoir',0,0,0),('dt_seau',1.8,.2,0)],{'g':7,'c':1}),('auges',28,13,0,[('pt_auge',0,0,0),('pt_auge',4,0,3)],{'g':8,'c':2,'ou':[90]}),('foin',34,13,0,[('botte_ronde',0,0,10)],{'g':7,'c':1}),
 ('puits',20,-19,0,[('rp_puits',0,0,-90),('dt_seau',1.4,-.2,0)],{'g':6,'c':1}),
 ('laitiers',22,-8,0,[('ca_laitiers',0,0,0)],{'g':5}),
 ('marche',50,-9,0,[('rp_melons',0,0,0),('ba_etal_fruit',0,-5,0),('ca_cageots',1.9,-2.4,85)],{'g':8,'c':3}),
 ('panier',47,-21,0,[('ca_brouette',0,0,30),('pt_sacs_b',1.8,.3,0)],{'g':5}),
 ('gaz',33,-46,0,[('rp_cuve_gaz',0,0,-90)],{'g':8,'c':3}),
 ('potager',-14,-49,0,[('ca_choux',0,0,0),('ca_epouvantail',4.4,0,0)],{'g':12,'c':3,'ou':[90]}),('salades',0,-49,0,[('ca_salades',0,0,0)],{'g':12,'c':3,'ou':[90]}),
 ('ruches',-20,8,0,[('ca_ruche_a',0,0,0),('ca_ruche_b',1.7,.1,0),('ca_ruche_c',3.4,0,0)],{'g':6,'c':1}),
 ('linge',2,-46,0,[('ca_linge',0,0,0)],{'g':7,'c':2}),
 ('chien',28,-22,0,[('ca_niche',0,0,-90),('ca_gamelle',1.3,.9,0)],{'g':6}),
 ('camion',48,-40,0,[('rp_camion_fret',0,0,90)],{'g':10,'c':3}),
 ('mur_bottes',-9,11,0,[('bo_ballots',0,0,0),('bo_botte',2.8,.2,12)],{'g':7,'c':2,'ou':[90]})]+[
 ('pre_%d_%d'%(i,j),u+4*(j%2),v,0,[('botte_ronde',0,0,(20*i+35*j)%60)],{'g':3,'c':1}) for j,v in enumerate((17,25)) for i,u in enumerate((-40,-29,-18,-4,8))]+[
 ('herse',-33,21,0,[('bo_tracteur',0,0,0),('bo_remorque',-5.6,0,0)],{'g':6,'c':3})]
# Livraison interrompue : la citerne est au bord des cuves, la depanneuse ramene une epave, le garage deborde de pneus, un voyageur campe derriere le motel.
T['PLEIN-PHARE']=[
 ('livraison',12,14,0,[('rp_camion_citerne',0,0,90),('rp_cone_grand',2.4,3.4,0),('rp_cone_grand',2.5,-3.2,0),('rp_cone_grand',-2.4,3.6,0),('rp_futs',-2.6,-1.6,90)],{'g':6,'c':4}),
 ('depannage',-31,18,0,[('tv_depanneuse',0,0,-90),('rp_epave_a',0,6,-90)],{'g':6,'c':4}),
 ('pneus',-19,-5,0,[('rp_pneus',0,0,0),('pk_pneus',-3.9,.2,20)],{'g':6,'c':1}),
 ('gonflage',-14,30,0,[('rp_gonfle',0,0,-90),('rp_incendie',1.4,0,-90),('mo_corbeille',2.7,0,0)],{'g':5}),
 ('recharge',17,26,0,[('rp_charge',2.9,0,180),('pk_auto',-.6,0,0),('rp_charge',2.9,3,180)],{'g':6,'c':3}),
 ('gaz',-40,22,90,[('rp_cuve_gaz',0,0,90),('rp_jersey_raye',-1.6,-2.6,-90),('rp_jersey_raye',1.4,-2.6,-90)],{'g':6,'c':3}),
 ('chicane_a',-22,27,0,[('rp_jersey_raye',0,0,20),('rp_jersey',.5,2.1,8),('rp_fut_route',-.6,-1.8,0)],{'g':6,'c':2}),
 ('chicane_b',7,27,0,[('rp_jersey',0,0,160),('rp_jersey_raye',-.4,2.1,172),('rp_fut_route',.5,-1.8,0)],{'g':5}),
 ('police',-7,24,0,[('rp_police',0,0,160)],{'g':6,'c':3}),
 ('deux_roues',-15,13,0,[('rp_moto',0,0,70),('rp_scooter',1.5,0,75)],{'g':5}),
 ('garage_futs',-20,10,0,[('rp_fut_rouge',0,0,0),('rp_fut_noir',.7,.1,0),('tf_bidons_uses',.2,-1.2,0)],{'g':5}),
 ('etabli',-32,-8,0,[('gu_outils',0,0,0),('rp_groupe',2.4,.2,-90),('rp_palette_bache',5,-.2,-90)],{'g':6,'c':1}),
 ('tri',14,-7,0,[('rp_tri_rang',0,0,-90),('rp_sacs_poubelle',4,-.2,0)],{'g':6,'c':1}),
 ('camping',24,-14,0,[('rp_caravane',0,0,90)],{'g':12,'c':3,'ou':[90,45]}),('camp_dehors',19,-15,0,[('rp_transats',0,0,0),('rp_barbecue',2.6,-.4,0)],{'g':8,'c':1}),
 ('pause',12,1,0,[('rp_table_parasol',0,0,0)],{'g':6,'c':1}),
 ('palettes',4,-5,0,[('rp_palette_bache',0,0,90),('tf_caisse_g',2.4,.2,8)],{'g':5,'c':1})]
# Un pipeline en cours de soudure : la ligne avance le long du chantier, les engins sont restes moteur chaud.
T['LES TUYAUX']=[
 ('ligne',-6,21,0,[('br_tubes',-6.4,0,0),('br_tubes',0,0,0)],{'g':9,'c':4,'ou':[10,-10]}),
 ('ligne_b',9,21,0,[('ht_tuyaux',0,0,0)],{'g':8,'c':3,'ou':[10,-10]}),('ligne_c',22,21,0,[('br_tubes',0,0,0)],{'g':8,'c':2,'ou':[-15,-30]}),
 ('soudure',14,19,0,[('rp_groupe',0,0,-90),('ev_bombonnes',1.4,.3,0),('rp_phare',2.4,-.6,160),('rp_cone',-1.3,-.9,0)],{'g':7,'c':1}),('outils',4,17,0,[('gu_outils',0,0,0),('rp_cone',2,.3,0)],{'g':7,'c':1}),
 ('fourreau',27,8,0,[('bf_buse',0,0,90)],{'g':9,'c':2,'ou':[90]}),('fourreau_b',25,-10,0,[('bf_buse',0,0,90)],{'g':9,'c':2,'ou':[90]}),
 ('pelle2',-27,6,0,[('rp_pelle',0,0,90),('rp_fut_route',2.2,2.4,0),('rp_fut_route',2.2,-2.6,0)],{'g':6,'c':2}),
 ('bull',-26,-8,0,[('bf_bull',0,0,0)],{'g':6,'c':3}),
 ('camion',6,-19,0,[('rp_camion_fret',0,0,0)],{'g':6,'c':3}),
 ('fourgon',-14,-21,0,[('vt_camionnette',0,0,0),('rp_cone_grand',3.4,.8,0)],{'g':10,'c':3,'ou':[90,45]}),
 ('entree_a',-10,-17,0,[('rp_barriere_rouge',0,0,-90)],{'g':5,'c':1}),
 ('entree_b',-1,-18,0,[('rp_barriere_rouge',0,0,-90),('rp_cone_grand',1.3,.1,0)],{'g':4}),
 ('stock',-22,17,0,[('rp_palette_bache',0,0,-90),('rp_ciment',2.9,0,0)],{'g':8,'c':2,'ou':[90]}),('sacs',-9,17,0,[('bf_gros_sacs',0,0,0)],{'g':8,'c':1}),
 ('bobines',26,-6,0,[('tf_bobine',0,0,0),('tf_bobine',.2,1.4,8),('tf_palette',2.2,.4,0)],{'g':6,'c':1}),
 ('vie',2,5,0,[('ca_tablepique',0,0,0),('gu_brasero',2.2,.2,0)],{'g':6,'c':1}),
 ('wc',22,14,0,[('bf_wc',0,0,0)],{'g':5,'c':1}),
 ('generateur',3,13,0,[('rp_generateur',0,0,-90),('rp_fut_rouge',1.4,.1,0),('rp_fut_bleu',2.1,.1,0)],{'g':5}),
 ('benne',28,-15,0,[('tf_benne',0,0,90)],{'g':6,'c':2}),
 ('abri',-2,-9,0,[('rp_jersey_raye',0,0,-90),('rp_jersey',2.1,0,-90)],{'g':5,'c':1})]
# La fete du village s'est arretee d'un coup : le banquet est mis, le camion a pizzas ouvert, les etals pleins, les velos poses.
T['LE KIOSQUE']=[
 ('banquet',28,11,0,[('er_tablecantine',0,0,0),('er_banc',0,1.1,0),('er_banc',0,-1.1,180),('er_tablecantine',3.5,0,0),('er_banc',3.5,1.1,0),('er_banc',3.5,-1.1,180),('er_tablecantine',7,0,0),('er_banc',7,1.1,0),('er_banc',7,-1.1,180)],{'g':8,'c':3}),
 ('pizza',27,-13,0,[('gf_camion_pizza',0,0,90),('rp_table_parasol',-1.6,5,0),('rp_table_parasol',2.2,5.2,50)],{'g':7,'c':3}),
 ('groupe',33,-17,0,[('rp_generateur',0,0,-90)],{'g':5}),
 ('etal_a',-20,-3,90,[('ba_etal_fruit',0,0,-90)],{'g':7,'c':2}),('etal_b',-20,3,90,[('ba_etal_pain',0,0,-90)],{'g':7,'c':2}),('etal_c',-19,9,90,[('ba_etal_fleur',0,0,-90)],{'g':7,'c':2}),
 ('melons',-17,10,0,[('rp_melons',0,0,-60)],{'g':5,'c':1}),
 ('hotdog',15,-6,0,[('rp_hotdog',0,0,120)],{'g':5}),('glaces',16,11,0,[('gf_glaces_p',0,0,0)],{'g':5}),
 ('barbecue',24,17,0,[('rp_barbecue',0,0,-90),('ca_tonneau',1.5,.2,0),('ca_tonneau',2.3,.3,0)],{'g':6}),
 ('ping',-4,23,0,[('rp_ping',0,0,0)],{'g':6,'c':1}),('force',6,21,0,[('gf_force',0,0,0)],{'g':6}),
 ('ballons',-6,-14,0,[('gf_ballons',0,0,0)],{'g':5}),('barbapapa',4,-14,0,[('gf_barbapapa',0,0,180)],{'g':5}),
 ('jeux',8,-23,0,[('rp_tourniquet',0,0,0),('rp_portique',4.2,.4,-90)],{'g':7,'c':2}),('jeux_b',-4,-24,0,[('rp_toboggan',0,0,0)],{'g':7,'c':2}),
 ('velos',-13,-9,0,[('mo_velos',0,0,45),('er_velo',-2.2,1,40)],{'g':5}),
 ('scooters',-15,-14,0,[('rp_scooter',0,0,90),('rp_moto',1.4,0,85)],{'g':5}),
 ('garee_a',-27,-17,55,[('fourgon',0,0,0)],{'g':9,'c':3,'ou':[0,90]}),('garee_b',-22,-22,55,[('tv_citadine',0,0,0)],{'g':9,'c':3,'ou':[0,90]}),('garee_c',-17,-25,55,[('break_bleu',0,0,0)],{'g':9,'c':3,'ou':[0,90]}),
 ('tri',22,-6,0,[('rp_bacs_rang',0,0,90)],{'g':5}),
 ('bancs_fete',-15,-2,0,[('er_banc',0,0,90),('er_banc',0,2.2,90)],{'g':5}),
 ('transats',12,19,0,[('rp_transats',0,0,-90)],{'g':6})]
