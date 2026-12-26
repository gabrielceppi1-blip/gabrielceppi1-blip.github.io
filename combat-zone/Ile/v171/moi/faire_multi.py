# Writes corr_multi.json: the 17 small maps get the light of the Battle Royale, the big new objects around them and the small ones along their walls.
import json
S='/tmp/claude-0/s/676820219990/scratchpad/v171/';L=[]
def ed(f,o,n):
    t=open(S+'Base/'+f,encoding='utf8').read();assert t.count(o)==1,(f,t.count(o),o[:90]);L.append([f,o,n])
# ---- the light: no more flat grey
ed('air.js',"quai7:['gris',{cap:[-.45,.62,.55],soleil:[1,.92,.82],force:3.4,lum:1.9,brume:[.36,.41,.46],chaud:[.24,.20,.15],film:{sat:1.02,bal:[.98,1,1.03]}}]","quai7:['jour',{cap:[-.62,.46,.52],soleil:[1,.84,.63],force:6.9,mouille:.7,flaques:-.2,brume:[.38,.49,.64]}]")
ed('air.js',"depot9:['gris',{cap:[.55,.55,.62],force:3.6,soleil:[1,.93,.84],lum:1.9,brume:[.38,.42,.46],chaud:[.22,.19,.15]}]","depot9:['jour',{cap:[.74,.36,.46],soleil:[1,.76,.49],force:7.2,mouille:.8,flaques:-.15,brume:[.42,.48,.57],film:{chaud:[1.05,1,.93]}}]")
ed('air.js',"usine:['gris',{cap:[-.60,.48,.60],force:3.8,soleil:[1,.88,.72],lum:1.85,brume:[.37,.39,.40],chaud:[.30,.24,.16],film:{bal:[1.02,1,.96],sat:.98}}]","usine:['jour',{cap:[-.66,.44,.52],soleil:[1,.82,.59],force:6.8,mouille:.6,flaques:-.3,brume:[.40,.47,.58]}]")
ed('air.js',"base:['gris',{cap:[.50,.42,.70],force:3.6,soleil:[1,.90,.78],lum:1.9,brume:[.40,.45,.50],film:{bal:[.97,1,1.04]}}]","base:['jour',{cap:[.58,.46,.60],soleil:[1,.87,.69],force:6.7,brume:[.40,.51,.68],film:{bal:[.985,1,1.02]}}]")
ed('air.js',"ruines:['gris',{cap:[.62,.36,.66],force:4.2,soleil:[1,.82,.62],lum:1.8,brume:[.38,.38,.38],chaud:[.38,.28,.18],dens:.006,film:{sat:.92}}]","ruines:['feu',{cap:[.72,.27,.50],soleil:[1,.66,.39],force:7,lum:2.6,teinte:[1.05,.88,.80],brume:[.46,.36,.36],chaud:[.80,.42,.17],dens:.0052,haut:[-.02,.17,.93],sous:[.20,.16,.13],rais:.7,plancher:[.115,.105,.115],film:{expo:1.26,ct:.20,sat:1.10,froid:[-.005,.000,.014],chaud:[1.06,1,.91]}}]")
ed('air.js',"chantier:['doux',{cap:[-.80,.42,.30],soleil:[1,.78,.50],force:5.4}]","chantier:['jour',{cap:[-.80,.40,.36],soleil:[1,.78,.52],force:7,brume:[.42,.48,.57]}]")
ed('air.js',"casse:['doux',{cap:[.75,.44,.40],soleil:[1,.80,.54],force:5}]","casse:['jour',{cap:[.76,.40,.42],soleil:[1,.78,.53],force:7,mouille:.5,flaques:-.3,brume:[.42,.48,.56]}]")
# ---- the maps read what is added to them
ed('cartes.js',"import {PLUS,PEU} from './decor_liste.js';","import {PLUS,PEU,MULTI} from './decor_liste.js';")
ed('cartes.js',"if(A.valise&&PLUS[id])read(PLUS[id].o.replace(/\\n/g,''));","if(A.valise&&PLUS[id])read(PLUS[id].o.replace(/\\n/g,''));const MU=A.valise&&A.grue_quai&&A.helico_geant?MULTI[id]:null;if(MU?.o)read(MU.o);")
ed('cartes.js',"[...K.semis,...!A.valise?[]:PLUS[id]?.semis??PEU]","[...K.semis,...!A.valise?[]:PLUS[id]?.semis??MU?.semis??PEU]")
ed('cartes.js',"for(const t of(K.loin??'').split(';').filter(Boolean)){","for(const t of(MU?.loin??K.loin??'').split(';').filter(Boolean)){")
# a crane is not a wall: the fence goes on under its jib
ed('cartes.js',"if(solid.some(h=>big(h)&&apart({x,y,w:l/m/2-.3,h:.2,","if(solid.some(h=>big(h)&&!/^grue/.test(h.k)&&apart({x,y,w:l/m/2-.3,h:.2,")
# the houses beyond the fence no longer grow into each other
ed('cartes.js',"push(k,x,y,d,0,nat?.85+r()*.5:1);i++}}","if(!nat){const a=d*Math.PI/180,B=box({x,y,c:Math.cos(a),s:Math.sin(a),b,q:1},.7);if(solid.some(e=>(e.house||/^(silo|conteneur|pylone|tuyaux)/.test(e.k))&&apart(B,box(e))))continue}push(k,x,y,d,0,nat?.85+r()*.5:1);i++}}")
# made of several things: a big helicopter on the ground, a car of the army on its wheels
ed('cartes.js',"abreuvoir:(x,y,d,z)=>[['barque',x,y,d,z]],","abreuvoir:(x,y,d,z)=>[['barque',x,y,d,z]],helico_pose:(x,y,d,z)=>{const a=d*Math.PI/180,p=v=>[x-v*Math.sin(a),y+v*Math.cos(a)];return[['helico_geant',x,y,d,z],['helico_geant_avant',...p(7.228),d+24,z+5.493],['helico_geant_arriere',...p(-7.167),d-31,z+6.691],['helico_geant_rampe',...p(-6.192),d,z+1.32]]},blinde:(x,y,d,z)=>{const a=d*Math.PI/180,c=Math.cos(a),s=Math.sin(a);return[['quatre4',x,y,d,z],...[[-.995,1.929],[.995,1.929],[-.995,-1.756],[.995,-1.756]].map(([u,v])=>['quatre4_roue',x+u*c-v*s,y+u*s+v*c,d+(u<0?180:0),z+.559])]},")
MULTI='''/** What the maps of the multiplayer got from the later ones: loin: far things to look at, beyond the fence; o: placed by hand; semis: along the walls. */
const INDUS=[['palettes',4],['palette_seule',5],['touret',4],['bidons',5],['parpaings',4],['sacs_ciment',3],['chariot_outils',2],['bouteilles_gaz',3],['casiers',3],['etagere_rouillee',2],['jantes',4],['detritus',9],['diable',1]],
VILLAGE=[['detritus',8],['chaise_plastique',4],['chaises_plastique',2],['palette_seule',3],['bouteilles_gaz',2],['bidons',3],['parpaings',3],['jouets',2],['valise',2],['televiseur',1],['canape_dehors',1],['touret',1]],
RURAL=[['tas_planches',3],['stere',4],['palettes',3],['palette_seule',3],['bidons',4],['touret',2],['parpaings',2],['jantes',2],['detritus',5],['bouteilles_gaz',2]];
export const MULTI={
quai7:{loin:'grue_quai 12 -47 0;grue_quai 12 47 0;hall_acier -62 4 90;citerne -48 -34 90;citerne -48 -50 90;entrepot -52 44 90;cargo 46 4 0;chalutier 39 66 20;silo -24 -46 0;silo -30 -46 0;pylone -38 60 20',o:'projecteur -21.500 -21.500 45;projecteur 20 21.700 -135',semis:INDUS},
depot9:{loin:'hall_acier -4 60 0;citerne 60 -10 90;citerne 60 6 90;citerne 60 22 90;tuyaux_haut 48 -16 90;tuyaux_haut 48 -4 90;tuyaux_haut 48 8 90;tuyaux_haut 48 20 90;grue_haute -62 34 -20;pylone -52 -46 30',o:'projecteur -37 -31 45;projecteur 36 31 -135',semis:INDUS},
usine:{loin:'hall_acier -68 2 90;citerne 62 -14 90;citerne 62 2 90;citerne 62 18 90;tuyaux_haut 50 -8 90;tuyaux_haut 50 4 90;tuyaux_haut 50 16 90;grue_haute 24 56 75;pylone -54 48 30;pylone 56 -44 30',o:'tuyaux_haut -8 20.700 0;tuyaux_haut 4 20.700 0;projecteur -39 30 -45',semis:INDUS},
base:{loin:'poste_radar -60 40 -40;hall_acier 14 62 0;pylone 62 34 30;pylone 66 -10 60;citerne -8 -58 0',o:'helico_pose 21 23.500 0;blinde -4 -14.500 78;radar -30.500 30.500 200;projecteur -37 -13.300 90;projecteur 36.500 -4 -90;mat_drapeau 9.500 5 0;pile_munitions -12 11.500 90;sacs_mur -39 -12.500 90;sacs_mur -39 -1.500 90;porte_base -43.300 -7 90',semis:[['palettes',4],['palette_seule',4],['bidons',5],['touret',2],['bouteilles_gaz',3],['jantes',3],['chariot_outils',2],['casiers',3],['pile_munitions',3],['sacs_mur',5],['detritus',4]]},
gare:{loin:'hall_acier -6 64 0;citerne 46 46 0;citerne 62 46 0;pylone -58 12 0;pylone 60 -14 0;chateau_eau -44 42 0',o:'projecteur 38 24 -120;projecteur -38 -18 60',semis:INDUS},
scierie:{loin:'halle_scierie -58 0 100;concasseur 54 14 110;pylone 50 -40 60',semis:[['grumes',3],['stere',5],['tas_planches',5],['palettes',2],['palette_seule',3],['bidons',3],['touret',2],['chariot_outils',1],['jantes',2],['detritus',3]]},
hameau:{semis:[['stere',5],['tas_planches',3],['mur_pierre',3],['bidons',2],['palette_seule',2],['chaise_plastique',3],['jouets',1],['bouteilles_gaz',2],['jantes',1],['detritus',3]]},
marche:{semis:[...VILLAGE,['diable',3],['palettes',3]]},
chantier:{loin:'grue_haute -58 -22 20;pylone 58 40 30',semis:[['palettes',5],['palette_seule',4],['sacs_ciment',5],['parpaings',8],['touret',5],['tas_planches',4],['chariot_outils',2],['escabeau',2],['bidons',3],['bouteilles_gaz',2],['diable',2],['detritus',6]]},
port:{loin:'grue_quai 20 -52 0;cargo 62 -8 0;phare -30 60 0;chalutier 48 30 40;bateau_peche 44 -30 200;barque 42 8 60;pylone -52 -40 20',semis:[...VILLAGE,['palettes',3],['jantes',2]]},
cite:{semis:[...VILLAGE,['canape_dehors',1],['televiseur',1],['jantes',2],['linge',1]]},
bourg:{semis:VILLAGE},lilas:{semis:[['chaise_plastique',3],['jouets',2],['detritus',4],['palette_seule',2],['bouteilles_gaz',1],['linge',1]]},
ferme:{loin:'pylone 54 34 40;pylone -56 -36 40',semis:[...RURAL,['mur_pierre',2]]},
ruines:{loin:'immeuble_eventre -56 -20 90;maison_eventree -54 26 80;mairie_ecole 56 14 -90;eglise_creuse 54 -40 -50;maison_eventree -14 58 175;immeuble_eventre 26 56 190;maison_eventree -24 -56 10',semis:[['muret_ruine_a',2],['muret_ruine_b',3],['muret_ruine_c',2],['terre_gravats',2],['terre_gravats_b',3],['terre_briques',6],['barbeles',3],['barricade',1],['parpaings',4],['valise',4],['chaise_plastique',3],['televiseur',1],['bidons',3],['detritus',9]]},
casse:{loin:'hall_acier 4 60 0;concasseur -58 6 90;pylone 54 -8 0',semis:[...INDUS,['jantes',5],['bidons',3]]},
cale:{loin:'grue_quai 8 -46 0;grue_quai 8 46 0;entrepot -44 -20 90;entrepot -44 24 90;cargo 40 4 0;silo -24 -44 0;silo -30 -46 0;pylone -34 50 0',semis:[['palette_seule',2],['bidons',2],['touret',1],['jantes',1],['detritus',5]]}};
/** A little of it on the small maps of the other modes. */
export const PEU='''
ed('decor_liste.js',"/** A little of it on the small maps of the other modes. */\nexport const PEU=",MULTI)
json.dump(L,open(S+'moi/corr_multi.json','w'),ensure_ascii=False,indent=1);print(len(L),'corrections')
