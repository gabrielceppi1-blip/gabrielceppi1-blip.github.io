"""scenes.py : les 34 petites scenes, chacune racontee avec 3 a 9 objets. Repere : u le long de la route, v vers le champ (la route est du cote -v). (modele, u, v, tour, options) ; options : z='in' (sur le plancher), s = taille"""
c='ca_';CAB={'ca_cabanon_bois':'cabanon4','ca_cabanon_vert':'cabanon4','ca_cabanon_rouge':'cabanon4','ca_cabanon_bleu':'cabanon1','ca_cabanon_ocre':'cabanon1','ca_cabane_planches':'cabane3','ca_cabane_rondins':'cabane4'}
SC=[]
def sc(nom,fam,obj,bou,**k): SC.append(dict(nom=nom,fam=fam,obj=[(('ca_'+o[0][1:]) if o[0][0]=='+' else o[0],*o[1:4],(o[4] if len(o)>4 else {})) for o in obj],bou=bou,**k))
# ---- 10 cabanons
sc('le potager','cab',[('+cabanon_bois',-4.8,2.4,0),('+choux',1.4,3.6,0),('+salades',1.4,-.6,0),('+haricots',6.4,3.5,90),('+epouvantail',6.3,-.7,-15),('+brouette',-2.4,-3.6,30),('+arrosoir',-2.5,.9,40)],[(-7.4,4.2,3),(3.2,6.3,5)],coffre=1)
sc('le bûcheron','cab',[('+cabane_rondins',-2.6,2.4,0),('+buches',4.4,4.4,0),('+buches',7.0,1.4,90),('+billot',3.9,.2,20),('+brouette',2.0,-4.2,200),('+banc',-4.6,-1.3,0)],[(-6.6,5.4,4),(7.2,4.8,3)])
sc('la lessive','cab',[('+cabanon_bleu',-3.4,2.4,0),('+linge',4.6,2.0,14),('+banc',-1.6,-1.0,0),('+tonneau',1.05,.8,0),('+lettres',-6.4,-5.6,0)],[(-7.6,3.6,3),(5.2,5.4,6)],coffre=1)
sc('la barque à repeindre','cab',[('+cabane_planches',-4.0,2.2,0),('+barque',3.4,.8,14),('+tonneau',-.9,1.4,0),('pr_casiers',6.6,4.0,20),('+arrosoir',-1.0,.5,200)],[(-7.0,3.8,4),(2.0,5.2,5)],coffre=1,eau=1)
sc('les ruches','cab',[('+cabanon_vert',-5.4,2.4,0),('+ruche_a',-.4,2.4,-8),('+ruche_b',1.4,3.1,5),('+ruche_c',3.2,2.5,-4),('+ruche_a',5.0,3.2,8),('+ruche_b',6.7,2.4,-10),('+banc',-1.8,-2.0,-16)],[(0,5.4,4),(5,5.6,5)])
sc('le chien de garde','cab',[('+cabane_planches',-4.4,2.2,0),('+niche',2.6,3.6,-14),('+gamelle',1.3,1.8,0),('+cloture_a',2.2,5.4,0),('+cloture_a',5.0,3.4,90),('+tonneau',-1.4,.6,0),('+buches',-7.6,2.6,90)],[(6.4,4.8,5),(-2.0,5.8,3)])
sc('le réparateur de vélos','cab',[('+cabanon_ocre',-3.2,2.6,0),('+etabli',4.2,3.6,0),('er_velo',4.0,.2,70),('er_velo',5.1,.1,76),('er_velo',6.8,.9,25),('+tonneau',1.3,1.2,0)],[(-7.4,4.0,3),(5.4,5.4,5)],coffre=1)
sc("l'épouvantail",'cab',[('+cabanon_rouge',-5.8,2.4,0),('+tournesols',.4,4.0,0),('+tournesols',.4,.2,0),('+epouvantail',5.0,2.0,-24),('+brouette',-3.2,-3.6,20),('+cloture_b',7.2,4.6,86),('+cloture_b',7.3,1.9,92)],[(-7.8,4.6,3),(4.8,5.6,4)],coffre=1)
sc('les pommiers','cab',[('+cabane_planches',-4.8,2.2,0),('arbre_chene',2.4,3.6,40,dict(s=.44)),('arbre_chene',6.6,1.4,200,dict(s=.40)),('+echelle',2.35,2.0,0),('+cageots',4.0,.4,18),('+cageots',.4,-.4,-32),('+tonneau',-1.8,1.0,0)],[(-7.6,3.4,3),(5.6,5.2,5)])
sc('la cabane à vendre','cab',[('+cabane_rondins',-1.6,2.6,0),('+vendre',4.8,-4.4,-8),('+lettres',-5.8,-5.4,0),('+cloture_a',6.4,.6,82),('+cloture_a',4.4,5.6,6)],[(-6.0,1.0,5),(3.2,3.6,5),(6.6,3.6,3)],coffre=1)
# ---- 2 petites stations
_st=[('+sol_station',0,2.15,0,dict(z='pad')),('+pompes',-.6,-1.2,0,dict(z='pad')),('+gasoline',7.5,-3.4,0,dict(z='pad')),('+huiles',2.6,1.5,0,dict(z='pad'))]
sc('la petite station','station',_st+[('+kiosque',-1.0,3.45,0,dict(z='pad')),('tv_citadine',-6.75,-2.6,90,dict(z='pad')),('+banc',-4.6,2.7,0,dict(z='pad'))],[(-5.5,6.6,5),(4.6,6.8,6)],coffre=1)
sc('la station du dépanneur','station',_st+[('+kiosque',-.4,3.45,0,dict(z='pad')),('tv_depanneuse',-6.75,-1.9,90,dict(z='pad')),('+etabli',4.9,3.6,0,dict(z='pad')),('+tonneau',-3.9,3.0,0,dict(z='pad'))],[(5.8,6.8,6),(-4.0,6.8,5)])
# ---- 8 grands panneaux
for i,(a,plus) in enumerate(((24,[('+banc',-3.2,-1.6,10)]),(-24,[('+cloture_b',-2.7,1.0,0),('+cloture_b',2.7,1.1,4)]),(22,[('+muret_3',-3.2,.6,6),('+muret_2',3.0,.9,-8)]),(-22,[('+lettres',3.0,-2.2,0),('+cloture_a',-3.4,.8,0)]),(26,[('+buches',-3.4,1.2,12)]),(-26,[('+laitiers',2.8,-1.2,0),('+cloture_b',3.0,.8,0)]),(20,[('rocher_2',-2.8,.2,40,dict(s=.5)),('rocher_1',-3.8,1.0,120,dict(s=.42))]),(-20,[('+cloture_a',-3.2,1.0,-4),('+cloture_a',3.4,1.0,3)]))):
    sc('grande affiche %d'%(i+1),'panneau',[('+panneau',0,0,a),('+affiche_duo_%d'%i,0,0,a,dict(z='comme'))]+plus,[(-1.8,1.9,3),(2.4,2.0,4)])
# ---- 8 aires de bord de route
sc('le pique-nique','aire',[('+tablepique',-2.0,0,10),('+tablepique',2.0,.6,-14),('arbre_hetre',.2,3.6,70,dict(s=.8)),('+tonneau',4.4,-.8,0),('+banc',-4.8,1.6,28)],[(5.0,3.4,5)])
sc('le vieux tracteur','aire',[('bo_tracteur',-1.8,.6,18),('botte_ronde',3.4,2.0,30),('botte_ronde',5.0,.6,75),('+cloture_b',-5.6,4.0,0),('+cloture_b',-3.0,4.1,2),('+laitiers',2.6,-2.0,10)],[(-5.8,2.4,4),(1.0,4.2,4)])
sc('le calvaire','aire',[('+calvaire',0,.8,0),('+banc',-3.4,-.4,22),('+banc',3.4,-.4,-22),('+muret_3',-3.0,3.8,0),('+muret_3',3.0,3.8,0),('+muret_2',0,3.9,2)],[(-5.4,3.0,4),(5.4,3.0,4)])
sc('la bergerie de pierre','aire',[('+borie',-2.8,1.4,0),('+muret_3',1.9,4.2,0),('+muret_3',4.9,4.1,-3),('+muret_3',6.5,2.4,88),('+abreuvoir',3.4,1.2,14),('+muret_2',5.4,-.7,4)],[(-6.6,3.0,4),(1.6,5.4,4)])
sc('les foins','aire',[('bo_remorque',-3.0,.8,8),('bo_ballots',2.6,1.4,-10),('bo_botte',1.0,-1.6,35),('botte_ronde',4.9,-.4,20),('+echelle',2.4,-.1,0) if 0 else ('+tonneau',5.6,2.2,0)],[(-5.6,3.6,5)])
sc('la barrière du champ','aire',[('+barriere',0,0,0),('+cloture_a',4.3,0,0),('+cloture_a',-4.3,0,0),('+laitiers',2.9,-1.2,0),('+lettres',-2.9,-1.2,0)],[(-5.2,1.4,5),(5.0,1.4,5)])
sc("l'arrêt de bus",'aire',[('+abribus',0,-1.4,0),('+banc',0,-1.1,0),('+arret',3.0,-3.2,0),('+lettres',-3.2,-2.4,0),('er_velo',2.8,-.4,80)],[(-3.4,1.4,4),(2.4,2.0,5)])
sc('le vieux puits','aire',[('cm_puits',0,.6,0),('+banc',-3.0,-.2,20),('+muret_3',2.4,2.6,0),('+muret_2',-2.6,2.8,-6),('+tonneau',2.0,-.4,0),('+arrosoir',1.2,-1.0,30)],[(-4.8,2.0,4),(4.6,1.6,5)],secours=1)
sc('le petit pont','pont',[('+pont',0,0,90,dict(z='pont')),('+banc',3.6,-7.4,-25),('+lettres',2.4,-9.0,0) if 0 else ('+tonneau',-2.6,-7.0,0)],[(-3.8,-6.0,4),(3.4,7.2,5)])
# ---- 6 haies
sc('haie et murets','haie',[('+muret_3',-5.0,-1.0,2),('+muret_3',-1.9,-1.0,-2),('+muret_2',.7,-1.1,3),('+muret_3',5.6,-1.0,0)],[(-5.4,.6,5),(0,.5,5),(5.2,.6,5)])
sc('haie et clôture','haie',[('+cloture_b',-5.4+2.7*i,-1.0,(0,2,-2,1,0)[i]) for i in range(5)],[(-5.0,.7,5),(.4,.8,5),(5.0,.6,5)])
sc('haie et bois coupé','haie',[('+buches',-1.8,-1.0,4),('+billot',1.4,-1.4,0),('+cloture_a',5.6,-.6,0)],[(-6.0,0,5),(-.6,1.0,5),(4.8,.8,5)])
sc('haie et banc','haie',[('+banc',0,-1.6,0),('+muret_2',-3.0,-.8,0),('+muret_2',3.0,-.8,0),('+tonneau',1.6,-1.5,0)],[(-5.6,0,6),(0,.4,5),(5.6,0,6)])
sc('haie et lisses','haie',[('+cloture_a',-5.4,-.8,0),('+cloture_a',-1.3,-.8,1),('+cloture_a',5.0,-.8,-2),('+laitiers',1.9,-1.4,0)],[(-5.0,.8,5),(.2,.9,5),(5.2,.8,6)])
sc('haie et rochers','haie',[('rocher_1',-2.0,-.9,60,dict(s=.5)),('rocher_2',-3.4,-.4,10,dict(s=.42)),('+cloture_b',3.2,-1.0,-2),('+cloture_b',5.9,-1.0,2)],[(-5.8,.5,5),(.4,.6,6),(5.0,.6,5)])
