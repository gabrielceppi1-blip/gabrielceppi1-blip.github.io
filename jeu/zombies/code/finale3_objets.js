// The three vehicles added to the second great ending: army lorry, armoured 6x6, « insurgé » (heavy armoured pick-up). Same axes as finale_objets.js: metres, x right, y up, front towards -z, wheels at y = 0. Made by S/v21/vehicules/outils/pack.py from plus_finale3.py.
import * as T from 'three';
import {OBJETS,objet} from './finale_objets.js';
import {OBJETS2} from './finale2_objets.js';
/** roues: hubs, front axle first, left then right; braque: how much each axle steers (1: all); tourelle.place: from the body; canon.place: from the turret; bouche: end of the gun, from the gun; echappement: where the smoke comes out; barre: the rails. */
export const OBJETS3={
 camion:{taille:[2.83,2.35,6.96],bas:0.329,roues:[[1.117,0.548,-1.95],[-1.117,0.548,-1.95],[1.117,0.548,1.311],[-1.117,0.548,1.311],[1.117,0.548,2.585],[-1.117,0.548,2.585]],rayon:0.549,roue:'camion_roue',braque:[1,0,0],plancher:1.374,barre:[1.37,2.51,0.12,3.52],sortie:[[-0.5,1.374,3.25,3.142],[0.5,1.374,3.25,3.142]],phares:[[-0.835,1.28,-2.86],[0.835,1.28,-2.86]],echappement:[-1.15,0.7,-0.15],sieges:[[-0.47,1.52,-0.87,0],[0.47,1.52,-0.87,0]],fanion:[-1.37,1.62,3.47]},
 camion_roue:{taille:[0.49,1.1,1.1],bas:-0.549},
 camion_barres:{taille:[2.79,0.79,3.47],bas:1.75},
 camion_bache:{taille:[2.82,1.84,3.49],bas:1.374},
 blinde:{taille:[2.8,2.17,5.74],bas:0.284,roues:[[-1.017,0.615,-1.481],[1.017,0.615,-1.481],[-1.017,0.615,0.0],[1.017,0.615,0.0],[-1.017,0.615,1.481],[1.017,0.615,1.481]],rayon:0.617,roue:'blinde_roue',braque:[1,0.45,0],pont:2.12,tourelle:{objet:'blinde_tourelle',place:[0.0,2.0,-0.562]},canon:{objet:'blinde_canon',place:[0.069,0.312,-0.663]},bouche:[0.0,0.0,-2.075],tireur:[0.26,1.52,0.21],recul:0.18,phares:[[-0.74,1.62,-2.86],[0.74,1.62,-2.86]],echappement:[1.3,1.9,1.2]},
 blinde_roue:{taille:[0.42,1.22,1.22],bas:-0.61},
 blinde_tourelle:{taille:[2.19,0.85,2.44],bas:-0.01},
 blinde_canon:{taille:[0.66,0.52,2.35],bas:-0.279},
 insurge:{taille:[2.94,2.3,5.28],bas:0.35,roues:[[-1.275,0.643,-1.655],[1.275,0.643,-1.655],[-1.275,0.643,1.664],[1.275,0.643,1.664]],rayon:0.643,roue:'insurge_roue',braque:[1,0],plancher:1.32,marchepied:[1.29,0.72,-0.86,0.98],barre_dehors:[0.86,2.22,-0.74,0.74],tourelle:{objet:'insurge_tourelle',place:[0.0,2.416,0.557]},canon:{objet:'insurge_arme',place:[0.0,0.511,-0.899]},bouche:[-0.002,0.009,-0.805],tireur:[0.0,1.627,-0.017],phares:[[-0.86,1.34,-2.52],[0.86,1.34,-2.52]],feux:[[-0.45,1.7,-2.55],[-0.15,1.7,-2.55],[0.15,1.7,-2.55],[0.45,1.7,-2.55]],echappement:[-0.62,0.75,2.3]},
 insurge_roue:{taille:[0.64,1.3,1.3],bas:-0.65},
 insurge_tourelle:{taille:[1.19,0.61,1.53],bas:0.0},
 insurge_arme:{taille:[0.33,0.21,1.44],bas:-0.08},
};
/** Who stands where: [x, y of the soles, z, yaw, clip]. */
OBJETS3.camion_debout=[[-.36,1.374,.50,0,'benne_tire'],[.36,1.374,.50,0,'benne_vise'],[-.99,1.374,.95,1.571,'benne_tire'],[.99,1.374,.95,-1.571,'benne_tient'],[-.99,1.374,1.72,1.571,'benne_leve'],[.99,1.374,1.72,-1.571,'benne_tire'],[-.99,1.374,2.48,1.571,'benne_vise'],[.99,1.374,2.48,-1.571,'benne_montre'],[-.99,1.374,3.20,1.571,'benne_tient'],[.99,1.374,3.20,-1.571,'benne_leve']];
/** Under the canvas, on the two benches. */
OBJETS3.camion_assis=[3.10,2.48,1.86,1.24,.62].flatMap(z=>[[-1.08,1.374,z,-1.571,'assis'],[1.08,1.374,z,1.571,'assis']]);
OBJETS3.insurge_debout=[[-1.29,.72,-.42,0,'accroche_gauche'],[1.29,.72,-.42,0,'accroche_droite'],[-1.29,.72,.45,0,'accroche_gauche'],[1.29,.72,.45,0,'accroche_droite'],[-.55,1.32,1.54,0,'benne_tire'],[.55,1.32,1.54,0,'benne_vise'],[0,1.627,.541,0,'benne_mitraille']];
/** Four on the rear deck, one knee bent, and last the head of the crew in his hatch (his place for a turret that points ahead; else tireur()). */
OBJETS3.blinde_debout=[[-.72,2.07,1.10,1.571,'accroupi'],[.72,2.09,1.20,-1.571,'accroupi'],[-.70,2.07,1.95,2.2,'accroupi'],[.70,2.09,2.00,-2.4,'accroupi'],[.26,1.52,-.353,0,'benne_montre']];
Object.assign(OBJETS,OBJETS3);Object.assign(OBJETS2,OBJETS3);
const ombres=o=>o.traverse(m=>{if(m.isMesh){m.castShadow=m.receiveShadow=true;m.userData.vif=true}});
/** A part put on something: its two versions. */
const bout=(W,L,n,p,o)=>{const g=new T.Group,a=W.single(n),c=W.single(n,'far');c.visible=false;g.add(a,c);g.position.set(...p);o.add(g);L.push([a,c]);ombres(g);return g};
/** What the three have in common. The handle: o, d (its table), debout (the places), phares ([x,y,z] of the lamps), echappement, roule(metres, angle of the front wheels), secoue(t, f): the body rolls and bumps on its springs, the wheels stay (f 0 to 1), loin(true): light version; for those with a turret: tourelle (rotation.y), arme (= canon: rotation.x, up is positive), recul(0 to 1), bouche(v): the end of the gun in the world, tireur(): [x,y,z,yaw] of the gunner for the way the turret points now. */
function base(W,nom,debout){const q=objet(W,nom,{arme:false}),d=OBJETS3[nom],pres=q.loin,L=[],C=new T.Group;q.d=d;q.debout=debout;q.phares=d.phares;q.echappement=d.echappement;
 /* the body in a group of its own, so that it moves on its springs */ C.add(q.near,q.far);q.o.add(C);q.caisse=C;const B=d.braque??[1,0,0,0],Z=[...new Set(q.roues.map(r=>r.z))].sort((a,b)=>a-b);for(const r of q.roues)r.k=B[Z.indexOf(r.z)]??0;
 q.roule=(v,a=0)=>{for(const r of q.roues){r.w.rotation.x-=v/d.rayon;r.g.rotation.y=a*r.k}};
 q.secoue=(t,f=.5)=>{C.rotation.z=f*(Math.sin(t*3.1)*.018+Math.sin(t*7.3)*.009);C.rotation.x=f*(Math.sin(t*2.6+1)*.014+Math.sin(t*8.7)*.006);C.position.y=f*(Math.sin(t*5.3)*.025+Math.sin(t*11.9)*.012)};
 /** Where somebody who stands on it is now, once the body has moved: [x,y,z,yaw,clip] of the table → the same, moved, in the axes of the vehicle. */
 q.place=p=>{const v=new T.Vector3(p[0],p[1],p[2]).applyEuler(C.rotation).add(C.position);return[v.x,v.y,v.z,p[3],p[4]]};
 if(d.tourelle){q.tourelle=bout(W,L,d.tourelle.objet,d.tourelle.place,C);if(d.canon){q.arme=q.canon=bout(W,L,d.canon.objet,d.canon.place,q.tourelle);const z=d.canon.place[2];q.recul=k=>{q.canon.position.z=z+(d.recul??.06)*k}}
  q.bouche=(v=new T.Vector3)=>(q.canon??q.tourelle).localToWorld(v.set(...d.bouche));
  if(d.tireur)q.tireur=()=>{const g=q.tourelle.rotation.y,t=d.tourelle.place,[x,y,z]=d.tireur;return[t[0]+Math.sin(g)*z+Math.cos(g)*x,y,t[2]+Math.cos(g)*z-Math.sin(g)*x,g]}}
 q.bout=(n,p=[0,0,0])=>bout(W,L,n,p,C);q.loin=v=>{pres(v);for(const[a,c]of L){a.visible=!v;c.visible=v}};return q}
/** The army lorry. bache:true: with its canvas (the men sit under it, two at the back); false: open, rails, ten men standing. */
export function camion(W,{bache=false}={}){const q=base(W,'camion',bache?OBJETS3.camion_assis:OBJETS3.camion_debout);q.benne=q.bout(bache?'camion_bache':'camion_barres');return q}
/** The armoured lorry with six wheels; its turret and its gun turn. */
export function blinde(W){return base(W,'blinde',OBJETS3.blinde_debout)}
/** The « insurgé »: heavy armoured pick-up. debout: the four who hang outside, the two of the bed, and last the gunner (his place for a turret that points ahead; else tireur()). */
export function insurge(W){return base(W,'insurge',OBJETS3.insurge_debout)}
