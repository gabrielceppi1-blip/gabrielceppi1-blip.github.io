"""Les lieux, en donnees. Repere du lieu = plan_lieux3.py (u a droite, v en haut). Une scene : (nom,u,v,cap,[(modele,du,dv,a,{s})],{g: glisse max en m, c: liens de bots coupes au plus, f: 1 = ligne, chaque piece qui gene est sautee}).
a = ou regarde le DEVANT (modeles de DEV, pose_lieux3.py) ; pour les autres, le tour du modele (son x ; le nez d'une voiture)."""
import math
def L(nom,ms,u0,v0,u1,v1,pas,a=0,c=0):
    d=math.hypot(u1-u0,v1-v0);n=int(d/pas)+1;return(nom,(u0+u1)/2,(v0+v1)/2,round(math.degrees(math.atan2(v1-v0,u1-u0)),2),[(ms[i%len(ms)],(i-(n-1)/2)*pas,0,a) for i in range(n)],{'f':1,'g':0,'c':c})
def F(nom,ms,u0,v0,u1,v1,a=0,g=2.5,c=1):
    """une file dont chaque piece glisse un peu pour trouver sa place"""
    n=len(ms);return[(nom+str(i),u0+(u1-u0)*i/max(1,n-1),v0+(v1-v0)*i/max(1,n-1),0,[(m,0,0,a+(-9,4,12,-3,7)[i%5])],{'g':g,'c':c}) for i,m in enumerate(ms)]
T={}
# Le depot qui ravitaille toute la guerre : les camions attendent leur tour a la pesee, la douane ouvre les conteneurs, et les dockers font greve devant la grille.
T['TÔLE-FROIDE']=[
 ('file_a',52,22,90,[('pp_camion',0,0,0)],{'g':7,'c':3}),('file_b',52,3,90,[('gu_camion',0,0,0),('rp_cone_grand',4.6,0,0)],{'g':6,'c':2}),('file_c',51,-9,90,[('rp_camion_fret',0,0,0)],{'g':6,'c':2}),
 ('pesee',46,40,0,[('nu_algeco_b',0,0,-90),('nu_ardoise',3.9,-1,-90),('rp_fut_route',-4,-1.6,0),('rp_fut_route',-4,-3.8,0)],{'g':8,'c':2}),
 ('chauffeurs',57,36,0,[('ca_tablepique',0,0,0),('nu_chaise_plast',1.8,.4,180),('gu_brasero',2.6,-1.4,0),('ev_glaciere',-1.6,.8,20)],{'g':7}),
 ('ferraille',55,-28,0,[('br_ferraille_b',0,0,0)],{'g':7,'c':2}),('grappin',46,-36,0,[('nu_pelle',0,0,-60)],{'g':7,'c':2,'ou':[40,-40]}),
 ('bennes',56,-42,0,[('tf_benne',0,0,90),('nu_tubes',4.6,0,0)],{'g':7,'c':1}),('epaves',46,-52,0,[('ch_voiture_toit',0,0,10),('gu_auto_b',4.2,.6,75)],{'g':8,'c':2}),
 ('quai_a',45,-18,0,[('rp_palette_bache',0,0,-90),('nu_transpal',2.4,0,-90),('tf_caisse_g',4,.4,5),('tf_palette',4.1,-1.4,8)],{'g':7,'c':1}),
 ('greve',14,52,0,[('gu_brasero',0,0,0),('ca_banc',0,1.8,-90),('ca_banc',-2,0,0),('rp_fut_rouge',2,.4,0),('nu_ardoise',2.2,-1.2,-90),('tf_palette',.6,-2,20)],{'g':8,'c':1}),
 ('piquet',6,-57,0,[('rp_barriere_tordue',0,0,-90),('rp_barriere_tordue',2.6,.3,-100),('gu_panneau',1.4,1.4,0)],{'g':6,'c':1}),
 ('controle',-12,-58,0,[('gu_guerite',0,0,0)],{'g':12,'c':2}),('patrouille',-14,-56,0,[('rp_jeep',0,0,-90),('gu_sacs_l',2.8,0,90)],{'g':12,'c':2,'ou':[90]}),
 ('parking_a',-22,52,0,[('pk_auto',0,0,90),('tv_citadine',2.9,.2,90),('nu_vespa',5.2,-1,-90)],{'g':8,'c':2}),('parking_b',-36,50,0,[('break_bleu',0,0,-90),('rp_moto',2.6,.4,-90),('rp_scooter',4,.3,-85)],{'g':8,'c':2}),
 ('douane',-56,-18,90,[('tf_conteneur_vert_ouvert',0,0,0),('gu_table_carte',1,-3.4,0),('tf_caisse_g',4.6,-2,20),('tf_caisse_p',4.4,-.5,40),('rp_generateur',-4.8,.6,-90)],{'g':8,'c':2,'ou':[0]}),
 ('cuve',-56,16,90,[('rp_cuve_gaz',0,0,-90),('rp_poteau',-5,-1,-90),('rp_poteau',5,-1,-90)],{'g':8,'c':2,'ou':[60,120]}),('futs',-52,4,0,[('rp_futs',0,0,0),('rp_fut_bleu',-1.4,0,0),('rp_fut_noir',-1.2,1,0)],{'g':7}),
 ('dockers',-57,-42,90,[('rp_caravane',0,0,0),('mr_transat',1,2.6,0),('rp_barbecue',-1.4,2.8,0),('ca_linge',-6.6,.6,0)],{'g':8,'c':2,'ou':[70,110]}),
 L('grille_est',['vd_grille'],61,-54,61,46,4.05),L('grille_sud',['vd_grille'],20,-60,56,-60,4.05),L('lampes',['ht_lampe'],47,-44,47,46,18),
 ('attente',30,-58,0,[('br_camion',0,0,0),('tf_caisse_g',5.2,.6,0),('br_palettes',5.6,-1.2,90)],{'g':8,'c':2}),
 ('jersey',44,28,90,[('rp_jersey',0,0,-90),('rp_jersey_raye',2.1,0,-90),('rp_jersey',4.2,0,-90)],{'g':6,'c':1}),
 ('abri_no',-48,38,0,[('br_palettes',0,0,0),('tf_bobine',2.6,.2,90)],{'g':7,'c':1}),('abri_ne',36,52,0,[('tf_sacs',0,0,0),('nu_ibc',3,.4,-90)],{'g':7,'c':1})]
# Jour de marche a la ferme : tout le canton vient acheter au bord de la route pendant que la moisson continue, et l'armee charge les sacs qu'elle a requisitionnes.
T["BOTTE-D'OR"]=[
 *F('tournesols_a',['ca_tournesols']*3,-56,-19,-38,-19,3,4),*F('tournesols_b',['ca_tournesols']*3,-56,-25,-38,-25,3,4),L('tournesols_c',['ca_tournesols'],-56,-30.8,-36,-30.8,7.4,0,1),
 L('haricots_a',['ca_haricots'],-56,-4,-38,-4,4.1),L('haricots_b',['ca_haricots'],-56,-6.6,-38,-6.6,4.1),L('haricots_c',['ca_haricots'],-56,-9.2,-38,-9.2,4.1),
 ('epouvantail',-47,-14,0,[('ca_epouvantail',0,0,0),('ca_brouette',2.2,-.3,30),('ca_arrosoir',3.4,.4,0),('ca_cageots',-2.4,.2,0)],{'g':6}),
 *F('verger_a',['ml_citronnier']*5,-56,8,-36,8,0,4),*F('verger_b',['ml_citronnier']*4,-53.5,13,-38.5,13,0,4),('cueillette',-46,10.5,0,[('ca_cageots',0,0,0),('ca_brouette',2,0,0),('ev_panier_a',-1,.3,0)],{'g':6}),
 ('moisson2',-44,-46,0,[('bo_tracteur',5.4,0,0),('bo_remorque',0,0,0)],{'g':8,'c':3}),L('bottes',['botte_ronde'],-56,-39,-34,-39,5.2,15),*F('bottes_b',['botte_ronde','bo_ballots','botte_ronde','bo_botte'],-54,-54,-30,-54,70,4),
 ('marche_a',2,27,0,[('ba_etal_fruit',0,0,90),('ba_etal_pain',5.2,0,90)],{'g':7,'c':3}),('marche_b',16,28,0,[('ba_etal_fleur',0,0,90),('ba_caisses',3.4,-.4,90),('ca_vendre',3.2,1.4,0)],{'g':7,'c':2}),
 ('marche_c',26,28,0,[('rp_melons',0,0,90),('pt_sacs',2.6,0,0),('pt_tonneau',4,.3,0),('ca_laitiers',5,.2,0)],{'g':7,'c':2}),
 ('velos',-6,28,0,[('er_velos',0,0,0),('ca_banc',3.4,0,90)],{'g':7,'c':1}),
 ('requisition',-16,4,0,[('gu_camion',0,0,180),('pt_sacs',4.8,.8,0),('pt_sacs_b',4.8,-.9,10),('dt_diable',6.4,0,0)],{'g':7,'c':2}),('escorte',-24,-2,0,[('rp_jeep',0,0,150),('gu_sacs_l',3.4,0,90)],{'g':7,'c':1}),
 L('cloture_o',['ca_cloture_a'],-30,20,-30,-52,4.02),*F('clients',['break_bleu','vt_camionnette','tv_citadine'],34,26,52,26,90,11),('vespa',30,31,0,[('nu_vespa',0,0,-90),('er_velo',1.3,0,80)],{'g':6,'c':1}),
 ('pause',14,4,0,[('rp_table_parasol',0,0,0),('ev_glaciere',1.8,.6,0),('ca_banc',-2.4,0,0)],{'g':7,'c':1}),
 ('abri_a',-4,-6,20,[('bo_ballots',0,0,0),('bo_botte',2.4,.2,15)],{'g':6,'c':1}),('abri_b',4,5,-15,[('bo_ballots',0,0,0)],{'g':6,'c':1}),
 ('betes',-37,17,0,[('ca_abreuvoir',0,0,0),('pt_auge',3.2,0,0)],{'g':7,'c':1}),('barriere',-30,22,0,[('ca_barriere',0,0,0)],{'g':6,'c':1}),*F('bottes_v',['bo_botte','botte_ronde','bo_ballots','bo_botte'],-12,-8,10,10,20,4),
 ('atelier',-12,-54,0,[('ca_etabli',0,0,-90),('tf_bidons_uses',2.8,0,0),('ca_buches',-3.8,0,0)],{'g':7,'c':1})]
# Une casse auto qui travaille encore : la depanneuse rentre une epave, le bureau vend au comptoir, la presse ecrase, le chien garde les files.
T['LA CASSE']=[
 *F('file_n1',['gu_auto_a','auto2_berline_epave','gu_auto_e','auto2_citadine_epave','gu_auto_b'],-8,21,20,21,90),*F('file_n2',['auto2_citadine_epave','gu_auto_c','auto2_berline_epave','gu_auto_d','rp_epave_a'],-8,31,20,31,90),
 L('file_s1',['pk_pile_2','pk_pile_4','pk_pile_1','pk_pile_5'],-14,-28,18,-28,5.8),*F('file_s2',['auto2_berline_epave','gu_auto_e','ch_voiture_toit','gu_auto_a'],-14,-35,14,-35,20),
 ('presse',29,24,90,[('ht_groupe',0,0,0),('pk_pile_3',0,3.4,0),('tf_bidons_uses',4.4,0,0)],{'g':8,'c':3,'ou':[0]}),('cubes',37,20,0,[('gu_auto_c',0,0,90),('tf_benne',0,-4.4,0)],{'g':7,'c':2}),
 L('tole_n',['tf_palissade_tole'],-14,38,34,38,4.02),L('tole_e',['tf_palissade_tole'],43,34,43,-30,4.02),L('tole_s',['tf_palissade_tole'],-18,-40,38,-40,4.02),
 ('ferraille',30,-14,0,[('br_ferraille',0,0,90)],{'g':8,'c':3,'ou':[90]}),('grappin',37,-3,0,[('nu_pelle',0,0,-90)],{'g':8,'c':2,'ou':[60,-60]}),('camions',28,-28,0,[('br_carcasses',0,0,0),('br_carcasses_b',6.4,.4,180)],{'g':8,'c':3}),
 ('pneus',26,5,0,[('rp_pneus',0,0,-90),('pk_pneus',0,-3.6,0)],{'g':7,'c':1}),('pneus_b',-25,-24,0,[('rp_pneus',0,0,0),('pk_pneus',3.6,0,0)],{'g':7,'c':1}),
 ('depanneuse',-30,3,0,[('tv_depanneuse',0,0,0)],{'g':12,'c':2,'ou':[90,30]}),('remorquee',-36,4,0,[('rp_epave_a',0,0,0)],{'g':12,'c':1,'ou':[45]}),('bureau',-30,-9,0,[('ca_cabanon_ocre',0,0,90),('nu_ardoise',4.8,2.6,90),('ca_vendre',-5.2,2.6,0)],{'g':8,'c':3}),
 ('chien',-13,3,0,[('ca_niche',0,0,0),('ca_gamelle',.9,-.8,0)],{'g':5}),('clients',-36,21,0,[('pk_auto',0,0,-80),('nu_vespa',2.4,.6,-90)],{'g':8,'c':2}),('attente',-22,22,0,[('nu_canape_use',0,0,-90),('mo_corbeille',1.8,0,0)],{'g':7,'c':1}),
 ('benne',-28,-16,0,[('bf_benne_verte',0,0,0)],{'g':8,'c':2,'ou':[90]}),('pieces',-32,-32,0,[('gu_appentis',0,0,0)],{'g':8,'c':1}),('pieces_b',-24,-32,0,[('nu_etag_fer',0,0,-90),('nu_etag_fer',1.4,0,-90),('nu_laveuse',2.8,0,-90),('nu_frigo',3.9,.1,-100)],{'g':7,'c':1}),
 ('huiles',-22,-3,0,[('tf_bidons_uses',0,0,0),('rp_futs',2.2,0,0),('rp_fut_rouge',2,-1.4,0)],{'g':6,'c':1}),('soudure',-12,-3,0,[('ca_etabli',0,0,-90),('ev_bombonnes',2.6,0,0)],{'g':5}),L('lampes',['cm_lampe'],-22,17,-22,-36,17)]
# Les gamins du quartier ont fait leur royaume autour de l'usine morte : terrain de basket, piste de planche, cabane, feu et match de foot entre les carcasses.
T['LE TERRAIN VAGUE']=[
 ('rampes',8,-20,0,[('tf_rampe',-4.6,0,0),('tf_passerelle',0,0,0),('tf_rampe',4.6,0,180)],{'g':7,'c':3}),('murets',6,-27,0,[('tf_muret',0,0,0),('rp_fut_route',2.6,.4,0),('tf_muret',5.4,.8,25)],{'g':6,'c':1}),
 ('gradins',-10,-15,0,[('er_banc',0,0,0),('er_banc',2,0,0),('er_banc',0,-1,0),('er_banc',2,-1,0),('ev_glaciere',3.6,-.4,0),('nu_radio_mil',-1.4,-.4,-90)],{'g':6}),
 ('cabane',-30,-3,0,[('ca_cabane_planches',0,0,0),('tf_planches',4.6,1,90)],{'g':8,'c':2}),('repaire',-28,-12,0,[('nu_canape_use',0,0,0),('tf_palette',2.2,0,0),('pk_pneus',2.6,-2.2,0),('gu_brasero',2.4,1.6,0)],{'g':7,'c':1}),
 ('feu',-14,-27,0,[('ev_feu',0,0,0),('ev_rondin_a',0,2.4,0),('ev_rondin_b',2.4,0,90),('nu_canape_use',0,-2.8,90),('nu_chaise_plast',-2.4,.6,0),('nu_chaise_plast',-2.2,-1,20)],{'g':7,'c':1}),
 ('but_a',-22,-38,0,[('cf_but',0,0,0)],{'g':8,'c':2}),('but_b',2,-38,0,[('cf_but',0,0,180)],{'g':8,'c':2}),('touche',-10,-44,0,[('er_banc',0,0,0),('er_banc',2.1,0,0),('ev_bagages',4,0,0),('er_velo',-2.4,0,80)],{'g':6}),
 *F('carcasses',['gu_auto_a','rp_epave_a','gu_auto_c','ch_voiture_toit'],28,14,28,-18,15,10),('bus_a',26,4,0,[('gu_auto_e',0,0,60)],{'g':7,'c':1}),
 ('decharge',30,24,0,[('tf_benne',0,0,0),('rp_sacs_poubelle',2.8,0,-90),('nu_frigo',2.8,1.4,-60),('nu_laveuse',4,.3,-120)],{'g':7,'c':1}),('gravats',20,26,0,[('ch_eboulis_b',0,0,0),('nu_briques',3.8,0,-90)],{'g':7,'c':1}),
 L('mur_s',['br_mur_brique','br_mur_c'],-40,-31,-22,-31,6.4),L('mur_e',['br_mur_c','br_mur_brique'],38,-24,38,24,6.6),L('mur_o',['br_mur_brique','br_mur'],-40,-26,-40,12,6.6),
 ('piste',16,-34,0,[('rp_plot',0,0,0),('rp_plot',2.4,.8,0),('rp_plot',4.8,0,0),('rp_plot',7.2,.8,0),('er_velo',-2.6,0,20)],{'g':6,'c':1}),
 ('velos',14,-12,0,[('er_velo',0,0,85),('er_velo',.9,.1,95),('nu_vespa',2.4,0,-90)],{'g':6}),('banc',-2,-3,0,[('nu_canape_use',0,0,-90),('rp_fut_jaune',1.8,0,0)],{'g':5}),
 ('fusee',-26,8,0,[('tf_caisse_g',0,0,0),('tf_bobine',2.2,.2,0),('tf_palette',3.8,0,10)],{'g':6,'c':1}),('trou',18,14,0,[('ch_trou_b',0,0,0)],{'g':7,'c':2,'ou':[90,45]}),('panier',-6,22,0,[('er_panier',0,0,180)],{'g':5,'c':1})]
# Le chantier du grand egout s'est arrete en pleine journee : les buses attendent le long de la tranchee, la toupie n'a pas fini de couler, la cantine est encore mise.
T['LES TUYAUX']=[
 L('buses',['bf_buse'],-34,-22,-34,26,5.4,90,1),('buses_pile',-26,24,0,[('bf_buses_pile',0,0,90)],{'g':8,'c':2,'ou':[90]}),*F('longs',['nu_tubes','br_tubes'],-14,28,12,29,0,5),
 ('beton',26,-24,0,[('bf_toupie',0,0,180),('bf_benne_beton',-6,.6,0)],{'g':8,'c':3}),('ciment',18,-30,0,[('rp_ciment',0,0,-90),('bf_parpaings',3.2,.4,0),('ca_brouette',-2,0,40)],{'g':7,'c':1}),
 ('base_a',34,14,0,[('nu_algeco',0,0,180),('nu_algeco_b',.4,6,180)],{'g':8,'c':3}),('cantine',27,3,0,[('nu_table_ext',0,0,0),('nu_chaise_plast',1.2,.4,180),('nu_chaise_plast',1.2,-.5,170),('ev_glaciere',-1,.8,90),('er_banc',-1.2,-.6,90)],{'g':7,'c':1}),
 ('vestiaire',34,4,0,[('bf_wc',0,0,-90),('nu_ardoise',2.4,0,-90)],{'g':7,'c':1}),('treillis',14,-24,0,[('bf_treillis',0,0,0),('bf_bois',4.4,0,0)],{'g':7,'c':1}),('coffrage',-22,-22,0,[('bf_banche',0,0,0),('bf_etabli',4.4,0,0)],{'g':7,'c':1}),
 L('barriere_s',['bf_barriere'],8,-37,40,-37,3.95),L('barriere_e',['bf_barriere'],42,-34,42,24,3.95),L('barriere_o',['bf_barriere'],-41,-26,-41,30,3.95),
 ('lumiere',8,-26,0,[('nu_tour_lum',0,0,-90)],{'g':7,'c':1}),('nacelle',22,24,0,[('nu_nacelle_haute',0,0,180)],{'g':7,'c':1}),('terre',-26,6,0,[('nu_terre',0,0,-90),('rp_fut_route',2.8,.9,0),('rp_fut_route',2.8,-1.4,0)],{'g':7,'c':1}),
 ('tuyaux_b',36,-10,0,[('nu_tuyaux_pile',0,0,0)],{'g':8,'c':1}),*F('palettes',['tf_caisse_g','rp_palette_bache','nu_transpal','tf_sacs'],30,-14,38,-26,-90,5),
 *F('voitures',['pk_auto','break_bleu','rp_moto'],-24,-26,-18,-30,90,13),*F('chutes',['br_palettes','tf_bobine','bf_bois','rp_fut_noir','ca_brouette','tf_palette'],-30,-6,34,-4,20,8),('panneau',2,-28,0,[('bf_panneau',0,0,0)],{'g':7,'c':1}),
 *F('buses_a_poser',['bf_buse','bf_buse','bf_buse'],16,-10,34,-30,40,5),('regards',-20,-14,0,[('rp_fut_route',0,0,0),('rp_barriere_rouge',1.6,0,-90),('rp_fut_route',3.2,0,0)],{'g':6}),('terre_b',16,24,0,[('nu_terre',0,0,0)],{'g':8,'c':1}),('banc',26,-3,0,[('ca_banc',0,0,180),('dt_seau',0,1.6,0)],{'g':6,'c':1}),
 ('eau',-20,30,0,[('nu_ibc',0,0,-90),('rp_pompe',2,0,-90),('tf_bidons_bleus',3.6,0,0)],{'g':7,'c':1})]
def parcelle(nom,u,v,cab,leg,cs=0): return[(nom+'_cab',u-5,v,cs,[(cab,0,0,0),('ca_tonneau',.8,2.4,0)],{'g':6,'c':1}),(nom+'_leg',u+3.4,v+1.6,cs,[(leg,0,0,0)],{'g':5,'c':1}),(nom+'_rang',u+3.4,v-2.6,cs,[('ca_haricots',0,0,0),('ca_arrosoir',2.6,0,0)],{'g':5,'c':1}),L(nom+'_clot',['ca_cloture_b'],u-8,v-5.6,u+8,v-5.6,2.62)]
# Le vieux potager clos nourrit tout le quartier : chaque famille a sa parcelle et son cabanon autour des murs, et la recolte part en charrette au portail.
T['LE POTAGER']=parcelle('p1',-32,-2,'ca_cabanon_vert','ca_choux')+parcelle('p2',-29,16,'ca_cabanon_rouge','ca_salades')+parcelle('p3',-22,-24,'ca_cabanon_bois','ca_tournesols')+parcelle('p4',4,-27,'ca_cabanon_vert','ca_salades')+parcelle('p5',30,-8,'ca_cabanon_rouge','ca_choux')+[
 ('recolte',26,2,0,[('cm_charrette',0,0,0),('ca_cageots',3,.2,0),('ca_cageots',3,-.9,8),('pt_sacs',-3,0,0)],{'g':7,'c':1}),('stand',25,12,0,[('ba_etal_fruit',0,0,0),('ca_vendre',0,2.6,90)],{'g':7,'c':2}),
 ('livreur',34,20,0,[('vt_camionnette',0,0,200),('nu_vespa',4,1,-90)],{'g':8,'c':2}),('banquet',2,20,0,[('ca_tablepique',0,0,0),('ca_tablepique',3.4,0,0),('rp_barbecue',6,.2,0),('ca_banc',-2.8,0,0)],{'g':7,'c':2}),
 ('puits',-10,21,0,[('rp_puits',0,0,-90),('ca_arrosoir',1.6,.4,0),('ca_arrosoir',1.6,-.5,60)],{'g':6,'c':1}),('compost',-14,-18,0,[('tf_palette',0,0,0),('ca_brouette',1.8,0,60),('nu_rateau',-1.2,0,0)],{'g':6}),
 ('epouvantail',12,-18,0,[('ca_epouvantail',0,0,0)],{'g':5}),('epouvantail_b',-24,6,0,[('ca_epouvantail',0,0,30)],{'g':5}),('ruches',14,24,0,[('ca_ruche_a',0,0,0),('ca_ruche_b',1.6,.1,0),('ca_ruche_c',3.2,0,0)],{'g':6}),
 ('linge',-14,28,0,[('ca_linge',0,0,0)],{'g':7,'c':1}),('buches',22,-18,0,[('ca_buches',0,0,0),('ca_billot',3.4,0,0)],{'g':6,'c':1}),('gamins',14,-34,0,[('rp_balancoire',0,0,0),('er_velo',3,0,70)],{'g':7,'c':1}),
 L('muret_n',['ca_muret_3'],-20,34,24,34,3.02),L('muret_e',['ca_muret_3'],40,-20,40,14,3.02),
 ('serre_b',-4,-19,0,[('ml_serre',0,0,0)],{'g':7,'c':1}),('garde',22,24,0,[('gu_sacs_l',0,0,60),('rp_caisses',3.1,0,-90)],{'g':6,'c':1})]
# Une nuit d'etoiles filantes : une colo campait autour de la coupole quand l'armee est venue guetter les avions depuis la terrasse ; l'astronome fait ses cartons.
T["L'OBSERVATOIRE"]=[
 ('tente_a',4,-22,0,[('ev_tente_a',0,0,0),('ev_bagages',3.4,0,0)],{'g':8,'c':1,'ou':[45,-45]}),('tente_b',-10,-26,0,[('ev_tente_c',0,0,80),('ev_glaciere',3.2,.4,0)],{'g':8,'c':1,'ou':[45]}),('tente_c',14,-28,0,[('ev_tente_c',0,0,30),('ev_panier_b',3.6,0,0)],{'g':8,'c':1}),('tente_d',-4,-36,0,[('ev_tente_c',0,0,10)],{'g':9,'c':1,'ou':[90,45]}),('sacs_dos',0,-22,0,[('ev_bagages',0,0,20),('ev_panier_c',1.8,.2,0),('ev_lanterne',.9,-1,0)],{'g':6}),
 ('feu',2,-28,0,[('ev_feu',0,0,0),('ev_rondin_a',0,2.3,0)],{'g':9,'c':1,'ou':[90,180]}),('rondins',8,-30,0,[('ev_rondin_b',0,0,0),('ev_rondin_a',.2,1.6,10)],{'g':7,'c':1}),('etoiles',-4,-17,0,[('mr_transat',0,0,0),('mr_transat',1.5,.1,5),('mr_transat',3,0,-5),('ev_panier_a',4.2,0,0)],{'g':6}),('etoiles_b',6,14,0,[('mr_transat',0,0,20),('mr_transat',1.5,.3,30),('ev_lanterne',.8,-1.2,0)],{'g':6}),
 ('guet',-8,15,0,[('gu_radio',0,0,0),('gu_table_carte',2.6,.2,0),('gu_sacs_l',0,2.8,90)],{'g':7,'c':1}),('projecteur',10,20,0,[('nu_tour_lum',0,0,90),('gu_groupe',2.6,0,0)],{'g':7,'c':1}),('dca',-20,-4,0,[('gu_sacs_c',0,0,0),('rp_caisses',2.8,0,0)],{'g':8,'c':2,'ou':[90]}),('dca_b',-26,-14,0,[('gu_sacs_l',0,0,0),('gu_groupe',2.4,.4,0)],{'g':8,'c':1,'ou':[90]}),
 ('dortoir',-22,10,0,[('gu_appentis',0,0,0)],{'g':9,'c':2,'ou':[90,45]}),('lits',-18,16,0,[('rp_lit_camp',0,0,-90),('rp_lit_camp',1.4,.1,-90)],{'g':8,'c':1}),('jumelles',-2,-12,0,[('ca_banc',0,0,-90),('nu_ardoise',2,.2,-90)],{'g':7,'c':1}),('jeep',-22,20,0,[('rp_jeep',0,0,-60),('rp_futs',2.8,0,0)],{'g':8,'c':2}),
 ('cartons',26,-10,0,[('fourgon',0,0,0),('tf_caisse_p',3.6,.4,20),('tf_caisse_g',3.8,-.9,0)],{'g':8,'c':2}),('livres',18,-12,0,[('nu_livres',0,0,-90),('tf_caisse_p',1.2,0,10),('dt_valise',2,.2,0)],{'g':6}),('bois',24,6,0,[('ca_buches',0,0,90),('ca_billot',0,-3.2,0)],{'g':7,'c':1}),
 ('table',14,8,0,[('ca_tablepique',0,0,20),('ca_banc',2.8,0,180)],{'g':7,'c':1}),('velos',8,-14,0,[('er_velos',0,0,0)],{'g':6,'c':1}),('car',22,28,0,[('vt_camionnette2',0,0,-20)],{'g':10,'c':2,'ou':[70]}),
 L('sentier_a',['rp_poteau'],10,34,10,10,4),L('sentier_b',['rp_poteau'],12.4,34,12.4,10,4),('vigie',-14,-14,0,[('gu_sacs_l',0,0,-60),('tf_caisse_g',2.6,.4,0)],{'g':7,'c':1}),('eau',-28,2,0,[('nu_ibc',0,0,0),('tf_bidons_bleus',2.2,0,0)],{'g':7,'c':1})]
# La derniere radio qui emet : des soldats la gardent, le groupe tourne sans arret et une equipe repare le pylone sous les barbeles.
T["L'ANTENNE"]=[
 ('poste',-20,14,0,[('gu_guerite',0,0,0),('gu_sacs_l',3.6,0,90)],{'g':7,'c':2}),('chicane',-24,8,0,[('rp_barriere_rouge',0,0,0),('rp_jersey_raye',0,-2.6,0)],{'g':6,'c':1}),
 ('camion_radio',-22,-6,90,[('gu_camion_b',0,0,0),('nu_antenne',-5,0,-90),('gu_radio',-4.6,-2.4,0)],{'g':8,'c':3}),('groupe',6,-18,0,[('rp_generateur',0,0,-90),('rp_generateur',2.4,0,-90),('rp_futs',4.8,0,0),('rp_fut_rouge',4.6,-1.4,0)],{'g':8,'c':1}),('citerne',18,-18,0,[('rp_cuve_gaz',0,0,-90)],{'g':8,'c':2}),
 ('nacelle',10,4,0,[('nu_nacelle_haute',0,0,-90)],{'g':6,'c':2}),('bobines',18,2,0,[('pu_bobine',0,0,0),('ca_etabli',3.4,0,90)],{'g':6,'c':1}),('cones',14,8,0,[('rp_cone_grand',0,0,0),('rp_cone_grand',1.8,-.4,0),('rp_cone_grand',3.6,0,0)],{'g':5}),
 L('barbeles_s',['gu_frise'],-14,-22,26,-22,3.3),L('barbeles_e',['gu_frise'],30,-20,30,16,3.3),L('barbeles_n',['gu_frise'],-8,17,26,17,3.3,0,1),*F('charbon',['ca_buches','br_palettes','tf_caisse_g'],-28,-34,-10,-36,10,6),
 ('dortoir',-8,-28,0,[('gu_tentemed',0,0,0)],{'g':9,'c':2,'ou':[90,45]}),('lits',4,-28,0,[('rp_lit_camp',0,0,-90),('rp_lit_camp',1.4,0,-90),('gu_brasero',3,.4,0)],{'g':7,'c':1}),('popote',-18,-22,0,[('er_tablecantine',0,0,0),('er_banc',0,1.1,0),('er_banc',0,-1.1,0),('gu_groupe',3.4,0,0)],{'g':7,'c':1}),
 L('solaire_a',['nu_solaire'],-36,-10,-36,-26,2.7,-90),L('solaire_b',['nu_solaire'],-32.6,-10,-32.6,-26,2.7,-90),('batterie_sol',-28,-24,0,[('tf_bloc',0,0,0),('tf_bloc',2,0,0)],{'g':6,'c':1}),
 ('dca',-30,22,0,[('gu_sacs_c',0,0,0),('tf_caisse_g',-2.4,.4,10),('gu_groupe',-2.4,-1.4,0)],{'g':8,'c':2,'ou':[90]}),('jeep',-34,10,0,[('rp_jeep',0,0,-30)],{'g':7,'c':1}),
 ('abri_a',6,24,0,[('gu_sacs_l',0,0,-90),('tf_caisse_g',2.8,0,20)],{'g':7,'c':1}),('abri_b',22,-26,0,[('gu_sacs_l',0,0,90),('tf_caisse_g',-2.6,0,5)],{'g':7,'c':1}),('herissons',-28,4,60,[('rp_herisson',0,0,0),('rp_herisson',3,.3,30)],{'g':6,'c':1})]
# Les archeologues creusaient au pied de l'aqueduc quand le front est passe dessus : le carre de fouille sert de tranchee, l'echafaudage de poste de guet.
T['LE VIEIL AQUEDUC']=[
 ('echafaudage',10,5,0,[('nu_echaf',0,0,0)],{'g':8,'c':4}),('fouille_a',14,-12,0,[('nu_planches',0,0,0),('ca_brouette',2.4,0,30),('gu_outils',2.6,2,0)],{'g':6,'c':1}),('trouvailles',22,-18,0,[('ca_tablepique',0,0,0),('tf_caisse_p',1.8,.4,0),('tf_caisse_g',3.2,0,15),('nu_ardoise',-1.6,0,-90)],{'g':7,'c':1}),
 L('carre_n',['bf_barriere'],8,-9,30,-9,3.95),L('carre_s',['bf_barriere'],8,-26,30,-26,3.95),L('carre_e',['bf_barriere'],33,-24,33,-10,3.95,0,1),('colonnes',14,-21,0,[('fs_colonne',0,0,15)],{'g':7,'c':1}),*F('terre',['nu_briques','ca_brouette','bf_gros_sacs','nu_pot_fleurs'],26,-14,16,-28,10,6),
 ('tente_chef',0,-16,0,[('gu_appentis',0,0,0),('nu_chaise_plast',3.4,.4,180)],{'g':7,'c':2}),('dortoir',-12,-24,0,[('ev_tente_c',0,0,0)],{'g':9,'c':2,'ou':[90,45]}),('dortoir_b',-18,-32,0,[('ev_tente_c',0,0,90),('ev_bagages',3.4,0,0)],{'g':9,'c':2,'ou':[45]}),('feu',4,-30,0,[('ev_feu',0,0,0),('ev_rondin_a',0,2.3,0),('ev_rondin_b',2.4,0,90)],{'g':7,'c':1}),
 ('ligne_a',14,14,0,[('gu_sacs_l',0,0,90),('gu_sacs_l',3.6,.2,90),('rp_caisses',6.6,0,-90)],{'g':7,'c':2}),('ligne_b',-6,14,0,[('gu_sacs_l',0,0,90),('rp_futs',2.8,0,0)],{'g':7,'c':1}),L('frise',['gu_frise'],-14,24,40,24,3.4),
 ('char',32,16,0,[('gu_camion_b',0,0,150)],{'g':10,'c':3,'ou':[40,-40,80]}),*F('trou',['ch_eboulis_p','ch_eboulis_c'],26,10,-2,18,30,7),('blesses',-16,12,0,[('rp_lit_camp',0,0,-90),('rp_lit_camp',1.4,0,-90),('gu_caisses_med',3.2,.2,0)],{'g':8,'c':2}),('soins',-22,18,0,[('gu_appentis',0,0,0)],{'g':10,'c':2,'ou':[90,45]}),
 *F('abris',['rp_caisses','gu_sacs_l','tf_caisse_g','gu_sacs_l','br_palettes','rp_herisson'],38,-4,-30,-20,40,8),*F('fouilles',['ca_brouette','rp_cone_grand','ca_cageots','rp_plot','nu_chariot_outil','rp_plot'],8,-16,28,-20,40,6),*F('nord',['rp_herisson','gu_sacs_c','rp_futs','rp_herisson'],-14,28,34,27,-90,7),('eau',-24,-28,0,[('nu_ibc',0,0,-90),('tf_bidons_bleus',2.2,0,0)],{'g':7,'c':1}),('caisses',4,8,0,[('br_palettes',0,0,0),('tf_caisse_g',2.4,.3,0)],{'g':6,'c':1})]
# Le dernier point d'eau de la region : les habitants font la queue avec bidons et brouettes, l'armee remplit les citernes et compte les litres.
T['LA CITERNE']=[
 ('remplissage',-6,-18,0,[('rp_camion_citerne',0,0,0),('rp_pompe',0,2.4,90),('tf_bidons_bleus',4.8,.4,0)],{'g':7,'c':2}),('distribution',14,8,0,[('nu_ibc',0,0,-90),('gu_table_carte',2.6,-.6,0),('nu_ibc',5.2,0,-90)],{'g':7,'c':2}),
 L('queue_a',['rp_barriere_police'],14,16,14,30,2.2,-90),L('queue_b',['rp_barriere_police'],17,16,17,30,2.2,-90),('queue',20,18,0,[('ca_brouette',0,0,90),('tf_bidons_bleus',0,-2.2,0),('er_velo',1.6,0,90)],{'g':6,'c':1}),('charrette',24,8,0,[('cm_charrette',0,0,-30),('ca_tonneau',2.8,0,0),('ca_tonneau',3.6,.7,0)],{'g':7,'c':1}),
 ('attente',26,-4,0,[('ca_banc',0,0,180),('ca_banc',0,2.3,180),('rp_table_parasol',-3,1,0)],{'g':7,'c':1}),('soins',28,-14,0,[('gu_tentemed',0,0,0),('gu_caisses_med',3.4,0,90)],{'g':8,'c':2}),('ambulance',20,-22,0,[('sf_ambulance',0,0,160)],{'g':8,'c':2}),
 ('convoi_a',-16,18,0,[('rp_camion_citerne',0,0,0)],{'g':8,'c':3}),('convoi_b',-26,12,0,[('rp_jeep',0,0,0),('rp_futs',4,0,0)],{'g':7,'c':1}),('garde',-24,-4,0,[('gu_sacs_l',0,0,0),('tf_caisse_g',0,2.6,0)],{'g':7,'c':1}),('garde_b',0,22,0,[('gu_sacs_l',0,0,90),('rp_caisses',3.4,0,0)],{'g':7,'c':1}),
 ('entree',22,18,40,[('rp_jersey_raye',0,0,-90),('rp_jersey',2.2,0,-90)],{'g':7,'c':1}),('tuyaux',-22,-14,0,[('pu_tuyaux',0,0,90),('ht_bac',3.6,0,90)],{'g':7,'c':1}),('cuve',-30,-20,0,[('rp_cuve_rouille',0,0,-90),('rp_groupe',2.4,-.6,-90)],{'g':8,'c':1}),
 L('grille_o',['vd_grille'],-34,-24,-34,26,4.05),L('grille_s',['vd_grille'],-32,-30,24,-30,4.05),('lavoir',8,-28,0,[('cm_lavoir',0,0,0),('ca_linge',7.6,0,0)],{'g':9,'c':3}),('bois',30,24,0,[('ca_buches',0,0,0),('nu_canape_use',3.6,0,-90)],{'g':8,'c':1}),
 ('marchand',30,2,90,[('ba_etal_broc',0,0,0)],{'g':8,'c':2}),('voitures',34,-24,0,[('tv_citadine',0,0,90),('break_bleu',3,.4,90)],{'g':8,'c':2})]
# Le transfo a saute hier : les electriciens deroulent un cable neuf et montent une cuve de secours, pendant qu'un poste empeche les pillards d'approcher.
T['LE TRANSFO']=[
 ('nacelle',12,-4,0,[('nu_nacelle_haute',0,0,-90)],{'g':7,'c':2}),('secours',14,-16,0,[('br_transfo',0,0,0),('ht_isolateurs',3.8,0,0)],{'g':8,'c':2}),('porteur',26,-10,0,[('br_camion',0,0,90)],{'g':8,'c':2}),('cable',-4,-18,0,[('ht_bobines',0,0,0)],{'g':8,'c':2}),('bobine',22,8,0,[('pu_bobine',0,0,20),('tf_bobine',2.6,.4,80)],{'g':7,'c':1}),
 ('brule',-20,-16,0,[('ch_eboulis_c',0,0,0)],{'g':8,'c':3}),*F('charge',['tf_benne','tf_bobine','br_palettes','nu_tubes','tf_caisse_g','rp_jersey','ht_bac'],-28,-16,24,-28,0,8),('extinction',-26,-6,0,[('rp_pompier',0,0,20),('rp_fut_route',4.8,.6,0)],{'g':8,'c':2}),('base',-24,14,0,[('nu_algeco',0,0,-90),('nu_ardoise',4,-1,-90)],{'g':8,'c':2}),('pause',-14,20,0,[('ca_tablepique',0,0,0),('nu_chaise_plast',2,.4,180),('ev_glaciere',-1.8,0,90)],{'g':7,'c':1}),
 ('camionnettes',14,20,0,[('vt_camionnette',0,0,-90),('fourgon',3.4,.2,-90)],{'g':8,'c':2}),('outils',4,-14,0,[('ca_etabli',0,0,-90),('tf_bidons_uses',2.8,0,0),('nu_chariot_outil',-2.4,0,-90)],{'g':6,'c':1}),('groupe',22,-2,0,[('ht_groupe',0,0,90),('rp_fut_bleu',-2,-1,0),('rp_fut_noir',-2,0,0)],{'g':8,'c':2}),
 ('poste',26,18,0,[('gu_guerite',0,0,0),('rp_jeep',4,.4,-100)],{'g':8,'c':2}),('sacs_a',-30,2,0,[('gu_sacs_l',0,0,0),('tf_caisse_g',0,-2.6,10)],{'g':7,'c':1}),('sacs_b',8,-26,0,[('gu_sacs_l',0,0,90),('rp_futs',2.8,0,0)],{'g':7,'c':1}),('sacs_c',-4,26,0,[('gu_sacs_l',0,0,-90),('rp_caisses',3.1,0,-90)],{'g':7,'c':1}),
 L('grille_n',['vd_grille'],-32,30,32,30,4.05),L('grille_e',['vd_grille'],36,-26,36,26,4.05),L('barriere',['bf_barriere'],-20,-22,12,-22,3.95,0,1),*F('cones',['rp_cone_grand','rp_fut_route','rp_cone_grand','rp_barriere_rouge','rp_fut_route'],6,6,18,-2,0,4),('poteaux',30,-22,0,[('ht_bois',0,0,0)],{'g':8,'c':2,'ou':[90]}),('lumiere',18,14,0,[('nu_tour_lum',0,0,-120)],{'g':7,'c':1})]
# La fete du moulin : on danse sur l'aire pendant que le meunier continue de moudre pour l'armee ; les tables sont dressees et les voitures garees dans le pre.
T['LE VIEUX MOULIN']=[
 ('tables_a',-8,-26,0,[('er_tablecantine',0,0,0),('er_banc',0,1.1,0),('er_banc',0,-1.1,0),('er_tablecantine',3.8,0,0),('er_banc',3.8,1.1,0),('er_banc',3.8,-1.1,0)],{'g':7,'c':2}),('tables_b',14,-26,0,[('er_tablecantine',0,0,0),('er_banc',0,1.1,0),('er_banc',0,-1.1,0),('rp_table_parasol',4,0,0)],{'g':7,'c':2}),
 ('buvette',22,-14,0,[('gf_snack_r',0,0,0),('pt_tonneau',3.6,0,0),('pt_tonneau',4.5,.4,0)],{'g':8,'c':2}),('pain',2,14,0,[('ba_etal_pain',0,0,-90),('gu_farine',3.6,-1,0),('pt_sacs',3.6,.6,0)],{'g':7,'c':2}),('four',-8,12,0,[('ca_buches',0,0,0),('ca_billot',3.4,0,0)],{'g':6,'c':1}),('scene',26,4,90,[('gm_kiosque',0,0,0)],{'g':9,'c':3}),
 ('jeux',-24,-10,0,[('gf_force',0,0,0),('gf_tir',6,0,0)],{'g':8,'c':2}),('manege',-26,6,0,[('rp_tourniquet',0,0,0),('rp_balancoire',4,0,0)],{'g':8,'c':2}),('livraison',24,14,0,[('gu_camion',0,0,-60)],{'g':9,'c':2,'ou':[60,30]}),('sacs',18,-8,0,[('pt_sacs',0,0,0),('pt_sacs_b',2,.3,0),('dt_diable',3.6,0,0)],{'g':8,'c':1}),
 ('pre_a',-18,20,0,[('tv_citadine',0,0,90),('break_bleu',3,0,90),('pk_auto',6,.2,90)],{'g':8,'c':2}),('pre_b',-2,22,0,[('rp_moto',0,0,-90),('rp_scooter',1.4,0,-90),('nu_vespa',2.8,.1,-90),('er_velo',4.2,0,80)],{'g':7,'c':1}),('charrette',-14,-17,0,[('fs_charrette',0,0,0),('bo_botte',4.2,.4,0)],{'g':7,'c':1}),
 L('ballots',['bo_botte','bo_ballots'],-20,-30,20,-30,8),L('cloture',['ca_cloture_a'],-30,26,8,26,4.02),L('cloture_o',['ca_cloture_a'],-34,-22,-34,22,4.02),L('muret',['ca_muret_3'],32,-18,32,18,3.02),('garde',30,22,0,[('gu_sacs_l',0,0,30),('rp_jeep',4,0,-90)],{'g':8,'c':2})]
# La montee aux alpages est coupee par le barrage : le berger a parque ses betes, vend son fromage aux voitures arretees et cache des resistants dans la borie.
T['LA BERGERIE']=[
 L('enclos_n',['ca_cloture_b'],-38,-2,-17,-2,2.62),L('enclos_s',['ca_cloture_b'],-38,-20,-17,-20,2.62),L('enclos_o',['ca_cloture_b'],-39.5,-19,-39.5,-3,2.62),L('enclos_e',['ca_cloture_b'],-15.5,-19,-15.5,-3,2.62),
 ('auges',-28,-8,0,[('pt_auge',0,0,0),('ca_abreuvoir',4.4,0,0)],{'g':7,'c':1}),('foin',-31,-14,0,[('bo_ballots',0,0,0),('bo_botte',3,.2,20)],{'g':7,'c':1}),('foin_b',-22,-16,0,[('botte_ronde',0,0,40)],{'g':7,'c':1}),
 ('borie',-18,22,0,[('ca_borie',0,0,0)],{'g':9,'c':3}),('planque',-10,18,0,[('gu_radio',0,0,0),('rp_lit_camp',2.4,0,-90),('tf_caisse_p',3.8,0,10)],{'g':8,'c':1}),('veille',-24,10,0,[('gu_sacs_l',0,0,0),('tf_caisse_g',-2.6,0,10)],{'g':8,'c':1}),
 ('fromage',26,10,0,[('ba_etal_pain',0,0,-90),('ca_laitiers',2.8,0,0),('ca_vendre',-3.4,0,0)],{'g':8,'c':2}),*F('bouchon',['pk_auto','fourgon','tv_citadine','break_bleu'],24,-7,42,-7,180,5),('impatients',30,-12,0,[('ca_banc',0,0,90),('ev_glaciere',1.6,0,0),('gu_bagages',3,0,0)],{'g':7,'c':1}),
 ('tonte',-4,-18,0,[('ca_etabli',0,0,-90),('pt_sacs',3.2,0,0),('pt_sacs_b',5,.2,0)],{'g':7,'c':1}),('laine',6,-24,0,[('ca_linge',0,0,0),('ca_brouette',4.4,0,0)],{'g':7,'c':1}),('roulotte',14,-18,0,[('rp_caravane',0,0,0),('nu_chaise_plast',1,2.2,90),('gu_brasero',-1,2.4,0)],{'g':8,'c':2}),
 L('muret_s',['ca_muret_3'],-20,-28,24,-28,3.02),L('muret_n',['ca_muret_3'],-8,28,22,28,3.02),('ruches',8,24,0,[('ca_ruche_a',0,0,0),('ca_ruche_b',1.6,.1,0),('ca_ruche_c',3.2,0,0)],{'g':7}),('bois',22,20,0,[('ca_buches',0,0,0),('ca_billot',3.4,0,0)],{'g':8,'c':1}),
 *F('foins',['botte_ronde','bo_ballots','botte_ronde','bo_ballots'],-34,30,-30,2,30,6),('fourrage',12,16,0,[('bo_remorque',0,0,20)],{'g':8,'c':2,'ou':[60,-40]}),('patou',-12,-8,0,[('ca_niche',0,0,0),('ca_gamelle',.9,-.8,0)],{'g':6})]
# Le pont a saute sous le convoi : le genie prepare un passage de fortune pendant que des familles attendent la nuit avec leurs valises.
T['LE PONT CASSÉ']=[
 ('genie',-28,20,0,[('bf_dalles',0,0,0),('nu_planches',4.4,0,-90)],{'g':8,'c':2}),('poutres',-34,30,0,[('nu_tubes',0,0,-90),('tf_passerelle',0,2.8,0)],{'g':8,'c':2}),('atelier',-20,32,0,[('ca_etabli',0,0,-90),('ev_bombonnes',2.6,0,0),('rp_generateur',-3,0,-90)],{'g':8,'c':1}),('grue',-30,8,0,[('rp_pelle',0,0,-60)],{'g':8,'c':2}),
 ('camion_genie',-36,-2,90,[('gu_camion_b',0,0,0)],{'g':9,'c':2,'ou':[0]}),('sacs',-20,-4,0,[('gu_sacs_l',0,0,0),('tf_caisse_g',-2.6,0,10)],{'g':8,'c':1}),('beton',-22,-14,0,[('rp_ciment',0,0,-90),('ca_brouette',2,0,30),('nu_ibc',-2.6,0,-90)],{'g':8,'c':1}),
 ('familles',2,-24,0,[('ev_feu',0,0,0),('ca_banc',0,2.6,-90),('gu_bagages',-2.6,0,20),('nu_canape_use',2.8,0,180)],{'g':8,'c':1}),('valises',10,-20,0,[('dt_valise',0,0,0),('gu_bagages',1.6,.2,10),('ca_brouette',3.8,0,0)],{'g':7,'c':1}),('charrette',-8,-22,0,[('cm_charrette',0,0,0),('nu_canape_use',3.4,.2,-90)],{'g':8,'c':1}),
 ('lits',4,-30,0,[('rp_lit_camp',0,0,-90),('rp_lit_camp',1.4,.1,-85),('ev_panier_a',2.8,0,0)],{'g':9,'c':1}),('gamelle',-6,-32,0,[('er_tablecantine',0,0,0),('er_banc',0,1.1,0),('er_banc',0,-1.1,0)],{'g':9,'c':1}),*F('voitures',['break_bleu','tv_citadine','gu_auto_a','pk_auto'],-24,-24,18,-26,60,6),
 ('nord',14,34,0,[('gu_guerite',0,0,0),('gu_sacs_l',3.8,0,90)],{'g':8,'c':2}),('convoi',14,42,0,[('gu_camion',0,0,180)],{'g':9,'c':2,'ou':[90,45]}),('epave',4,34,0,[('ch_camion_flanc',0,0,20)],{'g':10,'c':2,'ou':[90]}),
 *F('abris',['rp_caisses','rp_jersey','gu_sacs_l','br_palettes','rp_herisson','tf_caisse_g'],-38,14,8,-14,20,7),*F('rive',['rp_herisson','rp_futs','gu_sacs_l','rp_jersey_raye'],17,22,15,-34,-60,6),*F('barriere',['bf_barriere','rp_jersey_raye','bf_barriere','rp_fut_route','bf_barriere'],-15,38,-15,18,85,5),('soins',-36,38,0,[('rp_lit_camp',0,0,-90),('gu_caisses_med',2.4,0,90)],{'g':9,'c':1}),
 ('lampe',-12,26,0,[('nu_tour_lum',0,0,-90)],{'g':8,'c':1})]
# La guinguette du lac : on loue des barques et on dine au bord de l'eau ; sur l'ile, le gardien de la chapelle vit de sa peche et cache une radio.
T['LE LAC']=[
 ('guinguette',26,-36,0,[('gf_snack_c',0,0,0),('pt_tonneau',3.4,0,0),('nu_ardoise',4.6,-.4,-90)],{'g':9,'c':2}),('tables_a',20,-33,0,[('rp_table_parasol',0,0,0),('rp_table_parasol',3.8,.4,40)],{'g':8,'c':2}),('tables_b',30,-32,0,[('ca_tablepique',0,0,0),('ca_tablepique',3.4,.3,10)],{'g':8,'c':2}),
 *F('barques',['lc_barque','ev_canoe','lc_barque'],18,-29,40,-29,80,6,2),*F('face_au_lac',['ca_banc','cm_banc','ca_banc'],12,-31,24,-30,90,5),*F('lampions',['cm_lampe']*5,10,-33,44,-35,0,4),*F('salle',['er_banc','rp_table_parasol','er_velo'],8,-36,20,-46,10,7),('canoe',14,-36,0,[('ev_canoe',0,0,0),('ev_glaciere',3.2,0,0)],{'g':8,'c':1}),('transats',38,-32,0,[('mr_transat',0,0,0),('mr_transat',1.5,0,8),('mr_parasol',3.6,0,0)],{'g':8,'c':1}),
 ('velos',12,-42,0,[('er_velos',0,0,0),('mo_corbeille',2.6,0,0)],{'g':8,'c':1}),*F('autos',['tv_citadine','break_bleu','nu_vespa'],-36,-40,-24,-42,80,7),('pecheurs',-38,-33,0,[('ca_banc',0,0,90),('ev_panier_c',1.6,0,0),('ev_glaciere',-1.6,0,0)],{'g':8,'c':1}),
 ('jardin',14,0,0,[('ca_salades',0,0,0),('ca_epouvantail',0,2.8,0),('ca_arrosoir',3.6,0,0)],{'g':8,'c':1}),('peche',18,7,0,[('tf_caisse_p',0,0,0),('pr_cordages',1.8,0,0),('ev_panier_c',-1.2,0,0)],{'g':8,'c':1}),('linge',12,-6,0,[('ca_linge',0,0,30)],{'g':8,'c':1}),('radio',-4,2,0,[('gu_radio',0,0,0),('tf_caisse_g',2.4,0,10)],{'g':8,'c':1}),
 ('camp',4,-8,0,[('gu_brasero',0,0,0),('rp_lit_camp',1.6,0,-90)],{'g':8,'c':1}),('abri_ile',18,-3,0,[('gu_sacs_l',0,0,0)],{'g':8,'c':1}),('bois',14,12,0,[('ca_buches',0,0,0)],{'g':8,'c':1,'ou':[90]}),
 *F('rive',['ca_buches','gu_sacs_l','tf_caisse_g','ca_muret_3'],16,-46,44,-44,10,7)]
import os,json;_f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'morts.json');_m={tuple(q) for q in json.load(open(_f))} if os.path.exists(_f) else ()      # elague.py
for _l in T: T[_l]=[q for q in T[_l] if (_l,q[0]) not in _m]
