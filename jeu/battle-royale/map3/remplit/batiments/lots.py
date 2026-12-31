"""lots.py : ce qu'on met et ou. Un lot = [(modele, u le long du mur, recul du mur, tour en plus, dz)] ; tour 0 = dos au mur. '|' dans un nom = le premier qui existe."""
import re
DOS={n:180 for n in('sf_m_lavabo','sf_m_wc','sf_m_laveuse','sf_m_casier','sf_m_sieges','sf_m_lit','sf_m_lit_vieux','sf_m_brancard','sf_m_table_ex','sf_m_sofa','sf_m_bureau','sf_m_fontaine_eau','er_four','rp_lit_camp_')}
o=lambda n,u=0,v=0,t=0,z=0:(n,u,v,t,z)
LOTS={
 'lit':[o('cl_lit')],'lit_fer':[o('ml_mb_lit_fer')],'etagere':[o('cl_etagere')],'armoire':[o('ml_mb_armoire_b')],'armoire2':[o('ml_mb_armoire')],
 'table':[o('cl_table',0,.55),o('cl_chaise',-.35,.02,180-180),o('cl_chaise',.4,1.5,180)],'coin':[o('ba_gueridon',0,.1),o('cl_chaise',-.68,.12,20),o('cl_chaise',.7,.15,-25)],
 'bureau_b':[o('ml_mb_bureau'),o('ml_mb_chaise',.1,.75,180)],'sofa':[o('sf_m_sofa'),o('cl_basse',0,1.25)],'canape':[o('ml_mb_canape'),o('cl_basse',0,1.1)],'fauteuil':[o('ml_mb_club')],'voltaire':[o('ml_mb_voltaire',0,.05,18),o('dt_lampadaire',.65,.02)],
 'malle':[o('ml_mb_malle')],'biblio':[o('ml_mb_biblio_h')],'plante':[o('dt_plante')],'plante2':[o('sf_m_plante')],'lavabo':[o('sf_m_lavabo')],'wc':[o('sf_m_wc')],'laveuse':[o('sf_m_laveuse')],'four':[o('er_four')],
 'poste':[o('sf_m_bureau'),o('sf_m_chaise',0,.8,180)],'casier':[o('sf_m_casier')],'casiers':[o('sf_m_casier',-.74),o('sf_m_casier'),o('sf_m_casier',.74)],'fontaine':[o('sf_m_fontaine_eau')],'sieges':[o('sf_m_sieges')],'chaise':[o('sf_m_chaise')],
 'lit_h':[o('sf_m_lit'),o('sf_m_moniteur',.95,.1)],'brancard':[o('sf_m_table_ex')],'roulant':[o('sf_m_roulant')],'lit_v':[o('sf_m_lit_vieux')],
 'etabli':[o('dt_etabli')],'etabli2':[o('bf_etabli')],'diable':[o('dt_diable')],'futs':[o('dt_fut_a',-.32),o('dt_fut_b',.33,.06)],'futs3':[o('rp_futs')],'gene':[o('rp_generateur')],'escabeau':[o('dt_escabeau')],
 'caisses':[o('tf_caisse_g',-.6),o('tf_caisse_p',.6,.05,12)],'caisse':[o('tf_caisse_p',0,.02,8)],'palette':[o('tf_palette'),o('dt_farine',0,.02,0,.147)],'seau':[o('dt_seau',-.2,.02),o('dt_outils',.3,.03)],'armoires':[o('ht_armoires')],
 'med':[o('gu_caisses_med')],'armes':[o('gu_caisse_m',0,.02),o('gu_caisse_f',.1,.55,6)],'carte':[o('gu_table_carte')],'radio':[o('gu_radio')],'camp':[o('rp_lit_camp'),o('gu_caisse_m',0,2.05,0)],'camp2':[o('rp_lit_camp',-.75),o('rp_lit_camp',.75)],'baril':[o('ca_tonneau')],
 'banc':[o('er_banc')],'banc_g':[o('gm_banc')],'valises':[o('dt_valise',-.35,.03),o('dt_valise',.3,.06,20)],'bagages':[o('gu_bagages')],'roul':[o('dt_roulant')],
 'cagettes':[o('dt_cagettes')],'presentoir':[o('ba_caisses')],'comptoir':[o('sf_m_bureau')],'huiles':[o('ca_huiles')],'farine':[o('dt_farine')],'laitiers':[o('ca_laitiers')],'botte':[o('bo_botte')],'outils':[o('gu_outils')],'pneus':[o('pk_pneus')],
 'tapis':[o('er_tapis')],'velo':[o('er_velo',0,.05)],'sac':[o('dt_sacpoub')],
 # toits
 'clim':[o('dt_clim',0,.25)],'clims':[o('dt_clim',-.55,.25),o('dt_clim',.55,.25)],'sacs':[o('gu_sacs_l',0,.1)],'transat':[o('mr_transat',0,.1,180)],'glaciere':[o('ev_glaciere'),o('cl_chaise',.85,.1,-15)],'bache':[o('gu_baches')],
 # balcons
 'bac':[o('dt_bac',0,.02)],'bacs':[o('dt_bac',-.6,.02),o('dt_bac',.6,.02)],'urne':[o('dt_urne',0,.04)],'arrosoir':[o('dt_plante',-.4,.03),o('dt_arrosoir',.35,.05)],'gueridon':[o('ba_gueridon',0,.08),o('cl_chaise',.72,.1,-25)],'chaise_b':[o('cl_chaise',0,.05,10)],'pots':[o('dt_plante',-.3,.03),o('dt_seau',.2,.03),],
}
CH,NU='cl_chaise','nu_'
MURAL=('nu_cadre_','nu_horloge')      # accroches au mur : cuire.py les colle, controle.py ne les compte pas comme flottants
LOTS.update({ # ensembles qui se lisent d'un coup d'oeil ; dz en toutes lettres = pose SUR ce modele
 'salon_a':[o(NU+'canape_use'),o(NU+'tapis_a',0,.8),o(NU+'basse_a',0,1.35),o(NU+'lampe',1.55,.03),o(NU+'cadre_a',0,0,0,1.35)],'salon_b':[o(NU+'canape'),o(NU+'tapis_b',0,.85),o(NU+'basse_a',0,1.3),o(NU+'monstera',1.7,.03),o(NU+'cadre_d',0,0,0,1.4)],
 'salon_tv':[o(NU+'console'),o(NU+'tele_plate',0,.01,0,NU+'console'),o(NU+'tapis_b',0,.6),o(NU+'fauteuil',-.15,1.75,172),o(NU+'plante_d',1.15,.05)],'salon_tv2':[o(NU+'console'),o(NU+'tele_plate',0,.01,0,NU+'console'),o(NU+'fauteuil',.1,1.5,188)],
 'sofa_s':[o(NU+'canape_use'),o(NU+'basse_a',0,1.25),o(NU+'cadre_d',0,0,0,1.35)],'lecture':[o(NU+'livres'),o(NU+'fauteuil',1.05,.12,-18),o(NU+'lampe',1.95,.03)],'lecture_b':[o(NU+'livres_b'),o(NU+'pilea',.1,.03,0,NU+'livres_b')],'livres_2':[o(NU+'livres'),o(NU+'livres_b',1.04)],
 'ch_a':[o(NU+'lit_defait'),o(NU+'chevet',-1.45,.02),o(NU+'pilea',-1.45,.06,0,NU+'chevet'),o(NU+'cadre_a',0,0,0,1.25)],'ch_b':[o(NU+'lit_simple'),o(NU+'chevet',.86,.02),o(NU+'pilea',.86,.06,0,NU+'chevet'),o(NU+'cadre_d',0,0,0,1.25)],
 'ch_c':[o('cl_lit'),o(NU+'chevet',1.12,.02),o(NU+'chevet',-1.12,.02),o(NU+'cadre_a',0,0,0,1.35)],'bur_pc':[o('ml_mb_bureau'),o(NU+'vieux_pc',-.2,.07,0,'ml_mb_bureau'),o('ml_mb_chaise',.05,.72,180)],
 'cui_a':[o(NU+'cuisine_b'),o(NU+'frigo',1.38,.02),o(NU+'cuisiniere',-1.28,.02)],'cui_b':[o(NU+'cuisine_c'),o(NU+'frigo',-1.23,.02)],'cui_c':[o(NU+'cuisine_c')],'cui_t':[o(NU+'table_r',0,.55),o(NU+'chaise_a',0,.02),o(NU+'chaise_a',.02,1.6,180),o(NU+'chaise_a',.86,.82,-90)],
 'cui_f':[o(NU+'frigo',-.4,.02),o(NU+'cuisiniere',.25,.02)],'sdb_a':[o(NU+'baignoire'),o(NU+'lavabo_c',1.35,.0)],'sdb_b':[o(NU+'lavabo_m'),o('sf_m_wc',1.0,.02)],'sdb_c':[o(NU+'lavabo_c'),o('sf_m_wc',.75,.02)],'linge_m':[o(NU+'laveuse',-.35,.02),o(NU+'laveuse',.35,.02)],
 'poste_n':[o(NU+'poste'),o(NU+'horloge',.3,0,0,1.85)],'poste_pc':[o(NU+'bureau'),o(NU+'vieux_pc',-.25,.12,0,NU+'bureau'),o('sf_m_chaise',0,.95,180)],'archives':[o(NU+'etag_fer',-.54),o(NU+'etag_fer',.54),o('dt_cagettes',0,.05,0,NU+'etag_fer')][:2]+[o(NU+'livres_b',1.65)],
 'reunion':[o('cl_table',0,.7),o(CH,-.4,.08),o(CH,.4,.08),o(CH,-.4,1.62,180),o(CH,.4,1.62,180),o(NU+'horloge',0,0,0,1.85)],
 'caisse_n':[o(CH,0,.03),o('ml_mb_bureau',0,.62,180),o(NU+'caisse_enr',.4,.7,180,'ml_mb_bureau')],'caisse_v':[o(CH,0,.03),o('ml_mb_bureau',0,.62,180),o(NU+'caisse_enr',.4,.7,180,'ml_mb_bureau'),o(NU+'vitrine',1.95,.62)],
 'vitrine':[o(NU+'vitrine')],'rayons':[o(NU+'rayon_chips'),o(NU+'boissons',2.14)],'boissons':[o(NU+'boissons')],'chips':[o(NU+'rayon_chips')],'gondole':[o(NU+'rayon')],'distribs':[o(NU+'distrib',-.54,.02),o(NU+'distrib_b',.52,.02)],
 'atelier_n':[o('dt_etabli'),o(NU+'coffre_out',-1.55,.02),o(NU+'chariot_outil',.35,1.5,8),o(NU+'horloge',.6,0,0,1.9)],'atelier_c':[o(NU+'chariot_outil'),o(NU+'coffre_out',1.0,.02)],'tour':[o('cl_table'),o(NU+'tour_met',0,.15,0,'cl_table'),o('dt_fut_a',1.2,.03)],'etag':[o(NU+'etag_fer',-.54),o(NU+'etag_fer',.54),o('tf_caisse_p',1.52,.03,8)],
 'stock':[o(NU+'caisses_vertes'),o(NU+'caisse_sout',1.3,.05,6)],'vest':[o(NU+'vestiaire'),o('er_banc',0,1.25,180)],'vest_s':[o(NU+'vestiaire')],'dort_a':[o(NU+'lit_simple',-.86),o(NU+'chevet',0,.02),o(NU+'lit_simple',.86)],'dort_b':[o('ml_mb_lit_fer',-.93),o(NU+'chevet',0,.02),o('ml_mb_lit_fer',.93)],
 'qg':[o('ml_mb_bureau'),o(NU+'vieux_pc',-.2,.07,0,'ml_mb_bureau'),o(NU+'radio_mil',1.1,.03),o('sf_m_chaise',.05,.75,180)],'camp_v':[o('rp_lit_camp'),o(NU+'caisse_mil',1.05,.05)],
 'classe':[o(NU+'ardoise',0,.05),*[o(NU+m,u,v+(.62 if m=='chaise_ec' else 0),180 if m=='chaise_ec' else 0) for v in(1.7,3.) for u in(-.55,.55) for m in('pupitre','chaise_ec')]],'pupitres':[*[o(NU+m,u,v,t) for u in(-.5,.5) for m,v,t in(('pupitre',.75,180),('chaise_ec',.1,0))]],
 'table_c':[o('ba_gueridon',0,.12),o(CH,-.68,.15,60),o(CH,.7,.15,-60)],'patere':[o(NU+'patere',0,.03)],'attente_n':[o('gm_banc'),o(NU+'horloge',0,0,0,1.8),o(NU+'plante_d',1.35,.05)],'plante':[o(NU+'plante_d',0,.03)],'plante2':[o(NU+'monstera',0,.03)],'plante3':[o(NU+'plante_b',0,.03)],
 'casier':[o(NU+'vestiaire')],'casiers':[o(NU+'vestiaire')],'piano':[o('ml_mb_piano')],'horl':[o('ml_mb_horloge')],'loge':[o(NU+'console'),o(CH,0,.75,180),o(NU+'patere',1.1,.03),o(NU+'cadre_d',0,0,0,1.0)],'toile':[o(NU+'cadre_a',-.55,0,0,1.35),o(NU+'cadre_d',.5,0,0,1.4)],'bancs':[o('gm_banc',-1.05,.02),o('gm_banc',1.05,.02)],
 'solaires':[o(NU+'solaire',-1.03,.25),o(NU+'solaire',1.03,.25)],'clim_n':[o(NU+'clim_toit',0,.3)],'extract':[o(NU+'extracteur',0,.25)],'chem':[o(NU+'cheminee',0,.15)],'antenne':[o(NU+'antenne',0,.2)],'rateau':[o(NU+'rateau',0,.2)],'parab':[o(NU+'parabole',0,.15)],'eau_t':[o(NU+'eau_toit',0,.25)],
 'jard_n':[o(NU+'jard_balcon',0,.02)],'pots':[o(NU+'pot_fleurs',-.35,.03),o(NU+'plante_e',.3,.04)],'arrosoir':[o(NU+'plante_b',-.4,.03),o('dt_arrosoir',.35,.05)],'monobloc':[o(NU+'chaise_plast',0,.06,12),o(NU+'plante_c',.55,.05)],
})
P=lambda *a:list(a)
# type de piece -> lots, dans l'ordre (les premiers d'abord, puis tirage dans la suite)
# '>' = essaye dans l'ordre (le plus grand d'abord), les ensembles deja vus dans le batiment passent apres ; sinon tire au hasard
PIECES={
 'salon':P('>salon_a|salon_b|salon_tv|sofa_s|salon_tv2','>salon_tv|salon_tv2|lecture|livres_2|lecture_b','lecture|livres_2','cui_t','piano|horl','toile','plante2|plante','bur_pc','lecture_b'),
 'chambre':P('>ch_a|ch_c|ch_b|lit_fer','>bur_pc|lecture_b|livres_2','armoire|armoire2','toile','malle','lecture_b','plante|plante2','voltaire'),
 'cuisine':P('>cui_a|cui_b|cui_c|cui_f','>cui_t|table_c','linge_m|laveuse','cui_f','plante','etagere','patere'),'sdb':P('>sdb_a|sdb_b|sdb_c|lavabo','linge_m|laveuse','plante'),'couloir':P('toile|plante','patere','banc','horl','plante3'),
 'bureau':P('>poste_n|poste_pc|bur_pc','>reunion|poste_pc|archives','archives|livres_2','poste_pc|poste_n','plante2|plante','fontaine','toile','patere','sieges'),
 'atelier':P('>atelier_n|atelier_c|tour','>etag|tour|stock','stock|caisses','vest|vest_s','tour','futs|futs3','etabli2','diable|gene','escabeau','palette','armoires','atelier_c'),
 'magasin':P('>caisse_v|caisse_n','>rayons|chips|boissons|gondole','gondole|vitrine','boissons|chips','etag','distribs','presentoir|cagettes','plante2'),
 'hopital':P('lit_h','>sdb_c|lavabo','lit_h','vest_s','roulant|brancard','chaise','plante2|plante'),'attente':P('>attente_n|sieges','distribs','sieges','poste_pc','plante2','fontaine','toile'),
 'caserne':P('>dort_b|camp2|camp_v|camp','>qg|carte','vest|vest_s','stock|armes','camp_v|camp','med','radio|carte','cui_t','baril'),
 'ecole':P('>classe|pupitres','>poste_n|bur_pc|lecture_b','livres_2|lecture_b','pupitres','vest_s','plante','toile'),'dortoir':P('>dort_a|dort_b|ch_b|lit_fer','>vest|vest_s|bur_pc','ch_b','bur_pc','malle','lecture_b','plante'),
 'gare':P('>attente_n|bancs|banc_g','>distribs|valises','valises','sieges|banc_g','patere','bagages','caisse_n','plante2'),
 'cafe':P('>caisse_v|caisse_n','cui_t|table_c','table_c|coin','cui_t|table','distribs','coin|table_c','toile','plante2'),'ferme':P('>atelier_n|etag|etabli','botte','laitiers|baril','farine','stock|cagettes','botte','diable','atelier_c'),
 'garage':P('>atelier_n|atelier_c','pneus','futs|futs3','etag','outils|seau','vest_s','tour'),
 'theatre':P('>loge|salon_b|sofa_s','piano','>loge|sofa_s','vest_s','malle|bagages','bancs|sieges','toile','horl','patere'),'bains':P('>sdb_a|sdb_b|sdb_c','>vest|vest_s','sdb_b|sdb_c','banc_g|banc','plante2|plante','linge_m','sdb_a'),
 'chapelle':P('>bancs|banc_g','>bancs|banc_g','toile','piano','horl','livres_2|lecture_b','plante'),'cirque':P('>stock|caisses','botte','loge','bancs|banc','malle','baril|laitiers','caisses|palette'),
 'observatoire':P('>poste_n|poste_pc','>qg|reunion','livres_2|archives','poste_pc','vest_s','ch_b','plante'),'moulin':P('farine','>etag|palette','atelier_n|etabli2','baril|laitiers','diable','farine','cagettes'),
 'cabane':P('>ch_b|camp_v|camp','>cui_t|table_c','coffre_o|atelier_c','cui_f|cui_c','etag|etagere','lecture_b','malle|caisse'),
}
LOTS['coffre_o']=[o(NU+'coffre_out')]
FAM=[(r'cm_theatre|gf_(scene|theatre)','theatre'),(r'bains|thermes','bains'),(r'chapelle|eglise','chapelle'),(r'cirque','cirque'),(r'rp_(maison|entree|coupole|dome)|observ','observatoire'),(r'moulin','moulin'),(r'bergerie','ferme'),(r'cabane|refuge|gardien|qt_abri|phare|affut|baraque|pc_cab|mirador','cabane'),(r'gymnase','caserne'),(r'er_internat|vt_hotel|cm_pension|pp_motel','hotel'),(r'sf_ecole|er_principal|cm_biblio|vd_aeroclub','ecole'),(r'sf_(parking|garage)|vt_parking|cm_garage|pp_garage|gm_travee','garage'),(r'sf_(cafeteria)|cantine|cm_cafe|ba_cafe|cf_bar|buvette|cf_club|mr_cabines','cafe'),(r'sf_(admin)|bureau|direction|mairie|banque|douane|controle|capi|poste|pu_radio|rp_rotonde|peage|cabine|vd_tour|gm_tour','bureau'),
 (r'sf_(centrale|lingerie)|atelier|hangar|halle|turbines|chaudiere|chaufferie|pompe|usine|centrale|remise|chantier|brique|tf_|rotonde|depot|lampes|tri|consigne|loft|criee|garage|cale|br_|ht_|baraque|gf_(autos|glaces|hante|jeux)','atelier'),(r'sf_','hopital'),(r'dispensaire|secours','hopital'),
 (r'librairie|boulangerie|marche|boucherie|horloger|luthier|kiosque|station|cm_halle|gaufre|orangerie','magasin'),(r'fs_|pompiers|base|bastion','caserne'),(r'gm_(hall|aile)|aerogare|cm_gare|gf_gare|gf_entree','gare'),(r'bo_|sechoir|grange|ecuries|serre|bergerie|pigeonnier|lavoir','ferme')]
MOTS={'hotel':P('dortoir','chambre','salon'),'ecole':P('ecole'),'garage':P('garage'),'cafe':P('cafe','cafe','cuisine'),'bureau':P('bureau'),'atelier':P('atelier'),'hopital':P('hopital','hopital','attente'),'magasin':P('magasin'),'caserne':P('caserne'),'gare':P('gare'),'ferme':P('ferme'),'logement':P('salon','chambre','cuisine'),**{k:P(k) for k in('theatre','bains','chapelle','cirque','observatoire','moulin','cabane')}}
def famille(n): return next((f for r,f in FAM if re.search(r,n)),'logement')
SAUTE=re.compile(r'gt_|_mur|_sol|dalle|rails|tuyau|conduite|cuve|pont|tunnel|jetee|virage|pelouse|coaster|roue|manege|chute|bassin|rack|citerne|pylone|parabole|cargo|chalutier|grue|aqueduc|blocs|marches|etang|refend|quai|filets|passerelle|gloriette|(?<!bur)eau$|ecran|silos|terrasse|pile|cour$')
GRANDES={'VERTIGE':1,'HAUTE-TENSION':1,'MORTE-LUNE':1,'PORT-ROUILLE':1,'SANG-FROID':1,'GARE-MINUIT':1,'DERNIER-RANG':1,'CENT-MARCHES':1}
TOIT=P('antenne','parab','clim_n','extract','solaires','rateau','chem','eau_t','extract','clims')
HABITE=P('sacs','armes','glaciere','caisses','transat','bache')
BALCON=P('jard_n|bacs|bac','gueridon','urne|pots','arrosoir','transat','monobloc|chaise_b','pots','velo','jard_n')
