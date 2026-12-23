// Zombies, map 1: a bus line that joins a few places lost in the fog. x to the east, y to the north, degrees turn to the left.
export default{id:'ligne',zom:1,t:'Ligne 13',s:'Un bus relie des lieux perdus dans le brouillard',n:4,
 lim:[[-120,-90],[-60,-104],[60,-104],[122,-86],[130,20],[112,84],[40,102],[-50,100],[-118,82],[-130,0]],bord:'rien',autour:'foret',terre:.6,relief:1.2,
 depart:[[-6,-70,0],[-3,-71,0],[0,-70,0],[3,-71,0]],
 routes:[[[-100,-60],[-60,-74],[0,-76],[60,-74],[96,-56],[106,0],[90,56],[30,76],[-40,74],[-92,54],[-108,0],[-100,-60]]],
 machines:[[-14,-62,180],[70,-60,90],[84,40,90],[-20,60,0],[-86,30,270],[-70,-50,200]],gen:[14,-60,90],avion:[-24,-60,180],
 air:{brume:[.30,.33,.34],dens:.021,soleil:[.86,.9,.95],force:1.5,lum:.95,ciel:.92,teinte:[.8,.86,.92]},
 dalles:[['bitume',0,-62,40,16]],
 o:`caisse_armee 6 -58 180;caisse_armee -80 40 90;caisse_armee 80 -44 270;garage -18 -52 180;commerce 22 -52 180;grange_verte 74 48 100;maison -30 58 0;maison -84 -34 90`,
 semis:[['caisse',14],['fut',14],['buisson_0',40],['buisson_1',40],['sapin',90],['bois_mort',20],['rocher_1',14]],
 ceinture:[['sapin',420],['arbre_b',60],['rocher_2',20]]};
