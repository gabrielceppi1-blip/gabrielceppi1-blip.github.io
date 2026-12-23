// Zombies, map 2: a small town in ruins at nightfall. x to the east, y to the north, degrees turn to the left.
export default{id:'valbrune',zom:1,t:'Valbrune',s:'Une petite ville en ruine, la nuit tombe',n:4,
 lim:[[-70,-60],[10,-66],[68,-58],[76,0],[66,58],[0,66],[-66,58],[-76,0]],bord:'muret',autour:'village',terre:.8,relief:.5,
 depart:[[-3,-44,0],[-1,-45,0],[1,-44,0],[3,-45,0]],
 routes:[[[0,-120],[0,-60],[2,-20],[0,20],[4,60],[4,120]],[[-120,0],[-60,2],[0,0],[60,-4],[120,0]]],
 machines:[[-14,-30,90],[16,-26,270],[-40,14,90],[40,16,270],[-18,40,0],[26,42,0]],gen:[-30,-12,90],avion:[24,-10,270],
 air:{brume:[.24,.16,.12],dens:.0095,soleil:[1,.56,.30],force:2.6,lum:.55,ciel:.55,teinte:[1,.72,.55]},
 dalles:[['pave',0,0,30,26]],
 o:`caisse_armee 8 -34 180;caisse_armee -44 -4 90;caisse_armee 42 34 270;maison_ruine -20 -22 90;maison_ruine 22 -22 -90;eglise_ruine -8 34 0;maison_brulee 30 18 -90;etage -30 20 90;commerce 36 -30 180`,
 semis:[['rocher_1',16],['caisse',10],['fut',12],['sacs_noirs',8],['pneu',10],['bois_mort',10]]};
