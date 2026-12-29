"""coins.py : les coins de vie. (largeur le long du mur, profondeur, [(objet, u le long du mur, v distance du mur, tour[, dz])]). L'avant regarde dehors."""
b,r='dt_',0
V=dict(
 reserve=(4.7,1.3,[('dt_farine',-1.65,.62,0),('dt_diable',-.55,.34,6),('dt_cagettes',1.05,.30,0),('dt_seau',-.5,.95,0)]),
 livraison=(4.6,1.3,[('tf_caisse_g',-1.4,.62,0),('tf_caisse_p',-.2,.45,9),('dt_sacpoub',.95,.36,0),('mo_poubelle',1.95,.38,0)]),
 terrasse=(4.6,1.0,[('mo_jardiniere',-1.75,.40,0),('vt_banc',0,.42,0),('dt_urne',1.75,.42,0)]),
 etabli=(4.8,1.25,[('dt_etabli',0,.33,0),('dt_fut_a',-1.75,.42,0),('dt_bouteille',1.85,.24,90),('dt_outils',-.75,.86,12)]),
 futs=(4.4,1.75,[('dt_fut_a',-1.75,.42,0),('dt_fut_b',-1.05,.44,40),('tf_bidons_uses',.35,.86,0),('dt_diable',1.75,.34,-6)]),
 pneus=(4.8,2.2,[('pk_pneus',-1.3,1.1,0),('dt_escabeau',.75,.72,0),('dt_outils',1.75,.3,0)]),
 fauteuils=(5.,1.3,[('dt_roulant',-2.0,.58,5),('dt_roulant',-1.2,.58,-7),('sf_m_brancard',.55,.42,0),('dt_bouteille',2.1,.24,90)]),
 pause=(4.6,1.,[('mo_corbeille',-1.6,.40,0),('vt_banc',0,.42,0),('dt_urne',1.6,.42,0)]),
 dechets=(4.0,1.,[('mo_poubelle',-1.5,.38,0),('dt_sacpoub',-.4,.38,0),('tf_caisse_p',.85,.46,-7),('dt_seau',1.6,.28,0)]),
 cartables=(4.0,.9,[('er_banc',0,.36,0),('dt_sac_a',-1.25,.28,10),('dt_sac_b',1.2,.28,-12),('dt_sac_a',.45,.36,4,.47)]),
 potager=(4.6,1.5,[('mo_jardiniere',-1.85,.42,0),('dt_brouette',-.7,.80,0),('dt_arrosoir',.4,.35,8),('dt_farine',1.55,.62,0)]),
 peche=(5.6,2.4,[('pr_cordages',-1.5,1.2,0),('tf_bidons_bleus',.75,.85,0),('tf_caisse_p',2.15,.46,0)]),
 quai=(4.6,1.3,[('tf_caisse_g',-1.4,.62,0),('dt_diable',-.3,.34,0),('dt_fut_b',.5,.42,70),('dt_cagettes',0,0,0)][:3]+[('dt_seau',1.2,.3,0)]),
 bagages=(5.2,1.4,[('gm_bagages',-.9,.72,0),('dt_valise',1.15,.25,4),('dt_valise',1.35,.72,-22),('dt_sac_a',2.1,.30,0)]),
 attente=(4.4,1.1,[('mo_corbeille',-1.65,.40,0),('gm_banc',0,.50,0),('dt_valise',1.5,.40,80),('dt_sac_a',.55,.48,0,.44)]),
 poste=(5.2,1.4,[('tf_sacs',-1.0,.66,0),('dt_diable',.75,.34,0),('tf_caisse_p',1.75,.46,8)]),
 ciment=(5.2,1.6,[('dt_ciment',-1.6,.78,0),('dt_brouette',0,.80,0),('dt_seau',.75,.30,0),('dt_escabeau',1.75,.72,0)]),
 plans=(5.0,1.35,[('bf_etabli',-.9,.66,0),('dt_fut_b',.95,.44,0),('dt_diable',1.75,.34,0),('dt_seau',.95,1.0,0)]),
 tonneaux=(5.0,1.6,[('pv_tonneau',-2.0,.42,0),('pt_tonneau',-1.2,.42,30),('bo_botte',.15,.75,0),('tf_caisse_p',1.7,.46,-6)]),
 lots=(4.6,1.3,[('dt_cagettes',-1.1,.30,0),('tf_caisse_g',.75,.62,0),('tf_caisse_p',1.8,.46,5)]),
 repos=(4.4,1.,[('mo_jardiniere',-1.6,.40,0),('pt_banc',0,.42,0),('mo_corbeille',1.55,.40,0)]),
 bancpierre=(4.4,1.,[('dt_urne',-1.6,.44,0),('ml_banc',0,.36,0),('dt_urne',1.6,.44,0)]),
 oiseau=(3.6,1.1,[('dt_plante',-1.3,.36,0),('dt_oiseau',0,.55,0),('dt_plante',1.3,.36,60)]),
 jardinage=(5.0,1.7,[('dt_buches',-1.6,.86,0),('dt_brouette',.05,.80,0),('dt_arrosoir',1.0,.30,0),('dt_seau',1.85,.30,0)]),
 avion=(5.2,1.5,[('dt_escabeau',-1.8,.72,0),('dt_fut_a',-.6,.44,0),('dt_fut_b',.1,.46,50),('dt_outils',.85,.28,0),('dt_diable',1.75,.34,0)]),
 bobines=(5.6,1.75,[('pu_bobine',-1.6,.72,0),('tf_caisse_g',.35,.62,0),('tf_bidons_bleus',1.9,.85,0)]),
 chariot=(5.0,1.3,[('br_palettes',-.95,.62,0),('tf_chariot',1.4,.55,0)]),
 isolateurs=(4.8,1.35,[('ht_isolateurs',-1.5,.62,0),('tf_bobine',.2,.56,0),('dt_outils',1.35,.28,0),('dt_seau',1.95,.28,0)]),
 bois=(5.0,1.7,[('dt_buches',-1.6,.86,0),('dt_brouette',0,.80,0),('pt_tonneau',1.05,.42,0),('dt_seau',1.75,.30,0)]),
 foin=(4.4,1.6,[('bo_botte',-1.2,.75,0),('dt_arrosoir',.15,.32,0),('tf_caisse_p',1.2,.46,8)]),
 pasporte=(4.2,1.,[('dt_plante',-1.5,.36,0),('pt_banc',0,.42,0),('dt_arrosoir',1.55,.30,0)]),
 plage=(4.6,1.6,[('mr_transat',-1.4,.80,4),('mr_transat',-.2,.80,-4),('dt_seau',.7,.40,0),('dt_cagettes',0,0,0)][:3]+[('tf_caisse_p',1.6,.46,0)]))
# au milieu d'une cour vide : un petit carre de murets bas a haie, avec ses bancs dos a la haie
ILOT=dict(
 haie=(5.0,2.5,[('dt_pil_{m}',-2.22,0,0),('dt_mur_{m}_h',-1,0,0),('dt_mur_{m}_h',1,0,0),('dt_pil_{m}',2.22,0,0),('vt_banc',0,.72,0),('mo_corbeille',1.65,.70,0),('vt_banc',.0,-.72,180)]),
 caisses=(4.4,2.6,[('tf_caisse_g',-1.2,.1,0),('tf_palette',.6,-.05,0),('dt_sacpoub',.6,-.05,0,.13),('dt_diable',1.7,.1,-90),('dt_fut_b',-.1,.2,0)]),
 bancs=(4.8,2.2,[('mo_jardiniere',-1.75,0,0),('mo_bloc',0,0,0),('mo_jardiniere',1.75,0,0)]))
# lieu : matiere des murets, sortes, coins, ilot, grand ou petit
LIEUX={'VERTIGE':('b',' gh','reserve terrasse livraison pause dechets lots','haie'),'CENT-MARCHES':('p',' gh','terrasse pause bancpierre lots repos livraison','haie'),'MORTE-LUNE':('p',' g','bancpierre jardinage oiseau pasporte','haie'),
 'VENT-DEBOUT':('c','  ','avion futs etabli pneus chariot livraison','caisses'),'SANG-FROID':('b',' hg','fauteuils pause dechets terrasse livraison repos','haie'),'DERNIER-RANG':('b',' hg','cartables potager repos dechets terrasse','haie'),'GRAND-FRISSON':('w',' h','tonneaux lots repos foin livraison dechets','haie'),
 'BÉTON-FRAIS':('c','  ','ciment plans futs chariot etabli dechets','caisses'),'PORT-ROUILLE':('c','  ','peche quai futs bobines livraison etabli','caisses'),'FORT-SILENCE':('p','  ','tonneaux foin bois livraison lots','caisses'),'BRAISE-NOIRE':('b','  ','bobines etabli futs chariot pneus dechets','caisses'),
 'GARE-MINUIT':('b',' gh','bagages attente poste repos livraison terrasse','haie'),'COUP-FRANC':('w',' h','repos lots dechets pause livraison terrasse','haie'),'HAUTE-TENSION':('c','  ','isolateurs bobines etabli futs chariot dechets','caisses'),'TÔLE-FROIDE':('c','  ','chariot bobines reserve futs livraison etabli','caisses'),
 'BOIS-DEBOUT':('p','  ','bois futs etabli','caisses'),"BOTTE-D'OR":('p','  ','foin bois tonneaux potager','caisses'),'CLAIR-ALLÉE':('w',' hg','pasporte jardinage repos potager',''),'BONNE-AFFAIRE':('p',' h','reserve lots livraison terrasse','haie'),'MARÉE-BASSE':('w','  ','plage quai repos',''),
 'PLEIN-PHARE':('w','  ','futs etabli attente dechets','bancs'),'PIERRE-FENDUE':('p','  ','etabli futs bois','caisses'),'LA BERGERIE':('p','  ','foin bois tonneaux',''),'LA CITERNE':('c','  ','futs livraison etabli','caisses'),'LE PONT CASSÉ':('p','  ','bois futs',''),'LE VIEUX MOULIN':('p','  ','foin bois reserve pasporte',''),
 "L'ANTENNE":('c','  ','isolateurs futs etabli','caisses'),'LE TERRAIN VAGUE':('b','  ','livraison futs dechets','caisses'),'LA CASSE':('b','  ','pneus etabli futs','caisses'),'LE KIOSQUE':('p',' h','repos oiseau pause','haie'),'LE POTAGER':('p','  ','potager foin jardinage',''),'LE TRANSFO':('b','  ','isolateurs bobines futs','caisses'),'LES TUYAUX':('c','  ','ciment bobines futs','caisses')}
GRANDS=list(LIEUX)[:15]
# dedans, au rez-de-chaussee et aux etages signales trop vides : (batiment, [niveaux au-dessus du sol du batiment], objets contre un mur, au milieu)
DEDANS=[('entrepot_ba_cafe',0,'dt_plante dt_cadre dt_lampadaire sf_m_plante',''),('entrepot_pp_motel',0,'cl_basse dt_lampadaire dt_cadre dt_valise ml_mb_malle','dt_tapis_b'),('entrepot_pt_tour',0,'tf_sacs pt_tonneau tf_caisse_p dt_diable',''),('entrepot_pt_tour',1,'ml_mb_malle dt_lampadaire tf_caisse_p',''),
 ('entrepot_pt_meunier',0,'ml_mb_armoire_b dt_plante dt_cadre','dt_tapis_a'),('entrepot_pt_bergerie',0,'bo_botte pt_tonneau tf_caisse_p dt_seau dt_etabli',''),('entrepot_pt_bergerie',1,'ml_mb_malle bo_botte tf_caisse_p',''),('entrepot_pk_atelier',0,'dt_etabli dt_fut_a dt_bouteille dt_escabeau dt_outils cl_etagere',''),
 ('entrepot_pf_tour',0,'dt_etabli dt_fut_b tf_caisse_p dt_cadre cl_etagere dt_seau',''),('entrepot_pf_bureau',0,'cl_etagere dt_plante dt_cadre dt_lampadaire','dt_tapis_b')]
