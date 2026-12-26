// ensembles.mjs: small groups of things that belong together: [model, across, up, turn, size]. A group is laid whole or nearly.
export const ENS={
 bosquet:[['arbre_erable',0,0],['arbre_hetre',4.4,1.2],['arbre_bouleau',-1.8,4.4],['buisson_or',2.2,-2.4],['buisson_1',-2.7,-1.2],['buisson_0',-.5,2],['rocher_1',3,4.4]],
 bosquet2:[['arbre_chene',0,0],['arbre_bouleau',5,2.4],['buisson_1',2.6,-1.4],['buisson_roux',-2.8,1.4],['buisson_or',1.4,3.4]],
 sapins:[['sapin_n1',0,0],['sapin_n2',4,1.8],['sapin_n3',-1.6,4.2],['rocher_1',2.6,-1.8],['buisson_0',-2.4,-.6]],
 pique:[['arbre_chene',0,0],['table_pique',4.6,.4,20],['table_pique',4.2,-3.4,75],['buisson_or',-3.2,-2.2],['arbre_bouleau',1.4,5]],
 ruinette:[['muret_ruine_a',0,0,0],['muret_ruine_c',-3.7,2.1,90],['muret_ruine_b',3.6,2.4,90],['buisson_1',-2,1.6],['arbre_bouleau',.6,3.8],['rocher_0',1.8,-1.5],['buisson_or',5,-1]],
 bois:[['stere',0,0,0],['stere',0,2.1,0],['tas_planches',4,.9,90],['souche_1',-2.9,1.2],['arbre_hetre',-4.6,3.6],['buisson_0',-3.4,-1.2]],
 haie:[['buisson_or',-5.4,0,null,1.15],['buisson_1',-3.1,.1,null,1.2],['arbre_erable',-1,.3,null,.8],['buisson_or',1.5,0,null,1.15],['buisson_1',3.7,0,null,1.2],['buisson_or',5.9,.1,null,1.1]],
 foin:[['botte_ronde',0,0,0],['botte_ronde',2.3,.2,6],['botte_ronde',1.1,2.7,90],['tracteur_rouge',5.8,1,80]],
 foin2:[['botte_ronde',0,0,0],['botte_ronde',2.3,.2,4],['botte_ronde',-2.3,.1,-3],['arbre_hetre',.4,4.6]],
 verger:[0,1,2].flatMap(i=>[0,1,2].map(j=>['arbre_erable',i*5-5,j*5-5,null,.55])).concat([['cloture_bois',0,-8.2,0]]),
 camp:[['tente_ocre',0,0,0],['tente_bleue',5.6,.8,15],['table_pique',2.8,-4,10],['stere',-4,-1.4,90],['arbre_bouleau',3,4.6]],
 square:[['arbre_erable',0,0],['banc_ville',0,-2.1,180],['banc_ville',0,2.1,0],['buisson_1',2.2,0],['buisson_1',-2.2,0],['poubelle_ville',1.5,-2.2,180]],
 stand:[['etal_fruits',0,0,0],['etal_miel',4.4,0,0],['parasol',-4.2,-.4,0],['arbre_erable',2.2,4.4]],
 voitures:[['auto2_berline',0,0,0],['auto2_citadine',2.8,.2,0],['auto2_berline',5.6,-.1,180]],
 depot:[['conteneur_ind_a',0,0,0],['conteneur_ind_b',.2,2.6,0],['palettes',4.1,.2,90],['futs_peints',4.2,2.3,90],['caisse',-1,-1.62,0],['caisse_b',1.2,-1.65,90]],
 depot2:[['conteneur_ind_c',0,0,0],['conteneur_ind_a',6.4,.1,0],['tonneaux',-.4,2.9,90],['palettes',5.6,1.95,0]],
 camions:[['camion_armee',0,0,0],['fourgon',3.5,.3,0],['palettes',-2.6,1,90]],
 poste:[['sacs_mur',0,-1.6,0],['sacs_mur',2.3,-.2,90],['sacs_mur',-2.3,-.2,90],['caisse_armee',.5,-.8,0],['caisse_armee',-1.1,-.8,0]],
 baches:[['camion_armee',0,0,0],['break_armee',3.8,.6,0],['caisse_armee',-2,1,90],['bidons',-1.9,-.6,90]],
 potager:[['cloture_potager',-2.2,-3,0],['cloture_potager',0,-3,0],['cloture_potager',2.2,-3,0],['cloture_potager',-3.3,-1.9,90],['cloture_potager',3.3,-1.9,90],['cloture_potager',-3.3,.3,90],['cloture_potager',3.3,.3,90],['buisson_or',-1.6,0,null,.7],['buisson_1',1.4,.2,null,.6],['arbre_erable',0,3.4,null,.6]],
 barques:[['barque',0,0,12],['barque',2.6,.4,-8],['table_pique',-3.2,.8,30],['arbre_bouleau',-1.4,4.6]]};
/** By quarter: metres between two groups, then the groups, on the grass and on a paved floor. */
export const PAR={'NOIR-CORBEAU':[11,['ruinette','bosquet','bosquet2','haie','bois','camp','foin2'],['ruinette']],'PORT-ROUILLE':[13,['bosquet','haie','bosquet2'],['depot','depot2','camions']],'FORT-SILENCE':[15,['bosquet','poste','haie','baches'],['baches','poste']],'BRAISE-NOIRE':[14,['bosquet','haie','bosquet2'],['depot','camions','depot2']],'TÔLE-FROIDE':[14,['bosquet','haie'],['depot2','camions','depot']],VERTIGE:[13,['bosquet','square','haie'],['square','stand','voitures']],'MIDI-PILE':[13,['square','haie','bosquet','verger'],['square','stand','voitures']],'GARE-MINUIT':[13,['bosquet','haie','square'],['square','voitures']],'CLAIR-ALLÉE':[13,['potager','haie','verger','pique','bosquet'],['square']],"BOTTE-D'OR":[15,['foin','haie','verger','foin2','bosquet2'],['foin2']],'EAU-QUI-DORT':[13,['pique','barques','bosquet','haie'],['pique']],'CLAQUE-DENTS':[13,['sapins','bois','sapins'],['bois']],'MORTE-LUNE':[13,['sapins','ruinette','bois','camp'],['bois']],'COUDE-À-COUDE':[12,['verger','haie','bosquet','potager'],['square']],'COUP-FRANC':[14,['bosquet','haie','pique','bosquet2'],['square','voitures']]};
/** Laid by hand round the castle: x, y, turn. */
export const CHATEAU={ruines:[[-597.5,46,52,7.5,5.5,3.2,0],[-576,42,20,9,6,3.6,0],[-600,20.5,8,11,6,4.6,1],[-622,30,60,6.5,5,2.8,0],[-548,74,335,7,5,3,0]],puits:[[-588.5,27.5,20]],charrettes:[[-590,52.5,110],[-606,35.5,200],[-571,76,70],[-617.5,36.5,30]],
 groupes:[['stand2',-613,46.5,52],['bosquet',-632.2,22.5,20],['foin2',-632.6,36.8,52],['camp',-601.6,63.4,140],['haie',-638.6,33.9,52],['haie',-611.6,68.5,52],['bosquet2',-606.5,54.5,0],['ruinette',-626,31,60],['camp',-630,20,30],['foin2',-583,33,15],['bosquet2',-569,30,0],['haie',-575,54,350],['haie',-560,57,12],['bosquet',-556,48,40],['bosquet2',-543,60,0],['ruinette',-590,13,20],['bosquet',-612,12,80],['bois',-566,62.5,14],['haie',-566,77.5,336],['haie',-584,80,66],['haie',-590,97,66],['bosquet2',-590,84,30],['haie',-556,113,336],['haie',-573,119,336],['bosquet',-541,96,0],['haie',-547,103,66],['bosquet2',-546,84,0],['pique',-598,112,10],['bosquet',-601,98,0]]};
ENS.stand2=[['etal_a',0,0,0],['etal_b',4.6,.2,0],['etal_c',9.2,.1,0],['tonneaux',-3.8,.6,0]];
