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
P=lambda *a:list(a)
# type de piece -> lots, dans l'ordre (les premiers d'abord, puis tirage dans la suite)
PIECES={
 'salon':P('sofa|canape','biblio|etagere','voltaire','plante2|plante','fauteuil','table','malle'),'chambre':P('lit|lit_fer','armoire_b|armoire','bureau_b','malle','fauteuil','etagere','plante'),
 'cuisine':P('table','four','etagere','laveuse','cagettes','plante'),'sdb':P('lavabo','wc','laveuse'),'couloir':P('plante','malle','banc','chaise'),
 'bureau':P('poste','casier','etagere','poste','fontaine','plante2','sieges','biblio'),'atelier':P('etabli','futs','caisses','diable','etabli2','palette','escabeau','gene','futs3','outils','armoires','seau'),
 'magasin':P('comptoir','etagere','cagettes','presentoir','etagere','palette','huiles','caisse','diable'),'hopital':P('lit_h','casier','lavabo','lit_h','chaise','roulant','brancard','plante2'),'attente':P('sieges','plante2','fontaine','sieges','comptoir','roul'),
 'caserne':P('camp','armes','casiers','camp2','med','carte','baril','radio','malle'),'ecole':P('poste','etagere','banc','poste','casiers','plante','etagere'),'dortoir':P('lit_fer','casier','lit_fer','malle','bureau_b','etagere'),
 'gare':P('banc_g','valises','sieges','bagages','banc_g','plante2','roul'),'cafe':P('coin','table','coin','comptoir','etagere','coin','plante2'),'ferme':P('botte','laitiers','farine','baril','etabli','botte','cagettes','diable'),'garage':P('etabli','futs','outils','pneus','seau','caisse'),
}
FAM=[(r'er_internat|vt_hotel|cm_pension|pp_motel','hotel'),(r'sf_ecole|er_principal|cm_biblio|vd_aeroclub','ecole'),(r'sf_(parking|garage)|vt_parking|cm_garage|pp_garage|gm_travee','garage'),(r'sf_(cafeteria)|cantine|cm_cafe|ba_cafe|cf_bar|buvette|cf_club|mr_cabines','cafe'),(r'sf_(admin)|bureau|direction|mairie|banque|douane|controle|capi|poste|pu_radio|rp_rotonde|peage|cabine|vd_tour|gm_tour','bureau'),
 (r'sf_(centrale|lingerie)|atelier|hangar|halle|turbines|chaudiere|chaufferie|pompe|usine|centrale|remise|chantier|brique|tf_|rotonde|depot|lampes|tri|consigne|loft|criee|garage|cale|br_|ht_|baraque|gf_(autos|glaces|hante|jeux)','atelier'),(r'sf_','hopital'),(r'dispensaire|secours','hopital'),
 (r'librairie|boulangerie|marche|boucherie|horloger|luthier|kiosque|station|cm_halle|gaufre|orangerie','magasin'),(r'fs_|pompiers|base|bastion','caserne'),(r'gm_(hall|aile)|aerogare|cm_gare|gf_gare|gf_entree','gare'),(r'bo_|sechoir|grange|ecuries|serre|bergerie|pigeonnier|lavoir','ferme')]
MOTS={'hotel':P('dortoir','chambre','salon'),'ecole':P('ecole'),'garage':P('garage'),'cafe':P('cafe','cafe','cuisine'),'bureau':P('bureau'),'atelier':P('atelier'),'hopital':P('hopital','hopital','attente'),'magasin':P('magasin'),'caserne':P('caserne'),'gare':P('gare'),'ferme':P('ferme'),'logement':P('salon','chambre','cuisine')}
def famille(n): return next((f for r,f in FAM if re.search(r,n)),'logement')
SAUTE=re.compile(r'gt_|_mur|_sol|dalle|rails|tuyau|conduite|cuve|pont|tunnel|jetee|virage|pelouse|coaster|roue|manege|chute|bassin|rack|citerne|pylone|parabole|cargo|chalutier|grue|aqueduc|blocs|marches|etang|refend|quai|filets|passerelle|gloriette|eau$|ecran|silos|bains|theatre|cirque|terrasse|chapelle|pile|cour$')
GRANDES={'VERTIGE':1,'HAUTE-TENSION':1,'MORTE-LUNE':1,'PORT-ROUILLE':1,'SANG-FROID':1,'GARE-MINUIT':1,'DERNIER-RANG':1,'CENT-MARCHES':1}
TOIT=P('nu_ant|clim','nu_parab|clim','clims','nu_vent|clim','nu_chem|caisse','nu_antenne_b|nu_ant|clim','nu_reserv|nu_eau|nu_chateau|palette','clim')
HABITE=P('sacs','armes','glaciere','caisses','transat','bache')
BALCON=P('bacs|bac','gueridon','urne|pots','nu_etend|nu_linge|arrosoir','transat','chaise_b','arrosoir','velo','bac')
