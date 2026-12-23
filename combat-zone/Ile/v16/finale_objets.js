// The objects of the great ending: where their wheels, blades, seats, guns and doors are. Metres, in the axes of the object: x right, y up, front towards -z. Made by outils/table.py from plus_finale.py.
// taille: [width, height, length]; bas: lowest point; roues: hubs, front first, left then right; sieges: [x,y,z,yaw] where the hips come; arme: where the pivot of technique_arme comes.
import * as T from 'three';
export const OBJETS={
 buggy_roue:{taille:[0.34,0.95,0.95],bas:-0.476},
 buggy:{taille:[2.33,1.53,4.31],bas:0.289,roues:[[-0.86,0.476,-1.396],[0.86,0.476,-1.396],[-0.86,0.476,1.319],[0.86,0.476,1.319]],rayon:0.476,roue:'buggy_roue',sieges:[[-0.374,0.62,-0.06,0],[0.374,0.62,-0.06,0],[-0.374,0.62,0.72,0],[0.374,0.62,0.72,0]],arme:[0.0,1.818,-0.02],phares:[[-0.6,0.98,-2.06],[0.6,0.98,-2.06]]},
 quatre4_roue:{taille:[0.44,1.11,1.12],bas:-0.555},
 quatre4:{taille:[2.66,2.96,6.46],bas:0.399,roues:[[-0.995,0.559,-1.929],[0.995,0.559,-1.929],[-0.995,0.559,1.756],[0.995,0.559,1.756]],rayon:0.559,roue:'quatre4_roue',sieges:[[-0.52,1.28,-0.282,0],[0.52,1.28,-0.282,0],[-0.52,1.28,0.705,0],[0.52,1.28,0.705,0]],portes:[[-1.0,1.7,-0.36],[1.0,1.7,-0.36],[-1.0,1.7,0.55],[1.0,1.7,0.55],[0.0,1.6,3.0]],arme:[0.0,2.62,0.05],phares:[[-0.98,1.29,-2.85],[0.98,1.29,-2.85]]},
 technique_arme:{taille:[1.13,0.72,1.64],bas:-0.283,bouche:[-0.002,0.067,-1.017],poignees:[0.0,0.02,0.619],axe:[0,0,0]},
 technique_roue:{taille:[0.27,0.65,0.65],bas:-0.325},
 technique:{taille:[1.92,1.63,4.78],bas:0.166,roues:[[-0.732,0.325,-1.68],[0.736,0.325,-1.68],[-0.774,0.325,1.09],[0.769,0.325,1.09]],rayon:0.325,roue:'technique_roue',sieges:[[-0.38,0.62,-0.3,0],[0.38,0.62,-0.3,0]],arme:[0.0,1.34,1.02],tireur:[0.0,0.6,1.97],benne:[[-0.52,0.6,0.75],[0.52,0.6,0.75],[-0.52,0.6,1.8],[0.52,0.6,1.8]],phares:[[-0.68,0.84,-2.4],[0.68,0.84,-2.4]]},
 helico_geant:{taille:[4.96,6.46,19.27],bas:-0.018,rotors:{avant:{objet:'helico_geant_avant',place:[0.017,5.493,-7.228],incline:[-0.1226,0,-0.0012],sens:1,pales:3},arriere:{objet:'helico_geant_arriere',place:[0.017,6.691,7.167],incline:[-0.0076,0,-0.0012],sens:-1,pales:3}},rampe:{objet:'helico_geant_rampe',place:[-0.0,1.32,6.192],ferme:0,ouvert:1.021,seuil:[0.0,0.0,8.292]},plancher:1.357,soute:[[-1.1,1.357,4.5],[1.1,1.357,4.5],[-1.1,1.357,3.0],[1.1,1.357,3.0],[-1.1,1.357,1.5],[1.1,1.357,1.5],[-1.1,1.357,0.0],[1.1,1.357,0.0],[-1.1,1.357,-1.5],[1.1,1.357,-1.5],[-1.1,1.357,-3.0],[1.1,1.357,-3.0]],roues:[[-1.944,0.0,-2.592],[1.944,0.0,-2.592],[-1.944,0.0,5.4],[1.944,0.0,5.4]],pilotes:[[-0.9,2.1,-7.32],[0.9,2.1,-7.32]]},
 helico_geant_avant:{taille:[19.56,0.62,17.02],bas:-0.404},
 helico_geant_arriere:{taille:[19.37,0.62,18.14],bas:-0.404},
 helico_geant_rampe:{taille:[3.88,1.18,1.91],bas:-0.254},
 chasseur:{taille:[11.19,4.77,15.99],bas:-1.058,origine:'milieu du fuselage',tuyeres:[[-0.45,0.014,7.194],[0.45,0.014,7.194]],rayon_tuyere:0.38,emports:[{objet:'missile_air',place:[4.607,-0.652,3.096]},{objet:'missile_air',place:[3.777,-0.734,2.456]},{objet:'missile_air',place:[2.824,-0.763,1.241]},{objet:'bombe',place:[1.732,-0.944,-0.106]},{objet:'bombe',place:[-1.732,-0.944,-0.106]},{objet:'missile_air',place:[-2.824,-0.763,1.241]},{objet:'missile_air',place:[-3.777,-0.734,2.456]},{objet:'missile_air',place:[-4.607,-0.652,3.096]}],bouts:[[-5.6,-0.198,4.347],[5.6,-0.198,4.347]],pilote:[0.0,0.672,-3.557]},
 missile_air:{taille:[0.42,0.41,3.66],bas:-0.204,origine:'milieu',feu:[0.0,0.0,1.83]},
 bombe:{taille:[0.47,0.47,3.27],bas:-0.233,origine:'milieu'},
 bouclier:{taille:[0.64,1.35,0.21],bas:0.0,poignee:[0.0,0.8,0.107],fenetre:[0.0,1.17,0.0],devant:'-z'},
 sac_geant:{taille:[0.66,1.02,0.39],bas:-0.46,origine:'milieu du dos du sac, contre le dos du soldat ; le sac part vers +z',antenne:[0.215,0.6,0.13],pose:{os:3,y:1.16}},
 tente_poste:{taille:[13.2,4.44,9.37],bas:-0.277,ouverture:'-z',interieur:[8.18,4.12],lampes:[[-2.2,2.347,0.1],[0.0,2.347,0.1],[2.2,2.347,0.1]],table:[0.98,0,0,1.571]},
 mat_drapeau:{taille:[0.84,8.02,0.84],bas:-0.25,drapeau:{objet:'drapeau',haut:[0.085,7.45,0.0],bas:[0.085,2.7,0.0]}},
 drapeau:{taille:[2.1,1.4,0.0],bas:-1.4,origine:'coin du haut, côté mât ; la toile part vers +x et descend ; 24 × 12 carreaux',large:2.1,haut:1.4},
 projecteur:{taille:[2.75,4.7,4.13],bas:-0.0,lampes:[[0.146,4.441,-0.97,-0.406,-0.608,-0.683],[0.238,3.802,-0.816,-0.406,-0.608,-0.683],[-0.441,4.441,-0.621,-0.406,-0.608,-0.683],[-0.349,3.802,-0.466,-0.406,-0.608,-0.683]],eclaire:'-z et vers le bas'},
 radar:{taille:[2.76,3.01,4.12],bas:-0.0,parabole:{objet:'radar_parabole',place:[0.0,3.0,0.752]}},
 radar_parabole:{taille:[2.23,2.23,1.53],bas:-0.575,origine:'axe vertical, sur le cône'},
 table_carte:{taille:[2.12,1.63,1.0],bas:0.0,lampe:[-0.72,1.2,0.2],carte:[0,0.8,0]},
 pile_munitions:{taille:[3.6,1.37,2.18],bas:0.0},
 porte_base:{taille:[11.3,4.92,4.0],bas:0.0,barriere:{objet:'porte_barriere',place:[-2.52,1.04,0.18],ferme:0,ouvert:1.45,axe:'z'},passage:5.5,devant:'-z'},
 porte_barriere:{taille:[5.6,0.28,0.2],bas:-0.13},
 lit_medical:{taille:[1.19,1.99,1.97],bas:0.0,couche:[0.0,0.493,0.0],tete:'-z'},
 panneau:{taille:[2.48,2.72,0.44],bas:-0.3,face:'-z'},
 balise_piste:{taille:[0.69,0.29,0.33],bas:0.0,lampe:[0,0.21,0]},
 sacs_mur:{taille:[3.05,0.84,0.73],bas:-0.02},
};
/** One object ready to move: {o, d, near, far, roues, rotors, rampe, arme, tourne, barriere, drapeau}. loin(true) shows its light version. arme: put the machine gun on it. */
export function objet(W,nom,{arme=nom==='technique',emports=true}={}){const d=OBJETS[nom],o=new T.Group,near=W.single(nom),far=W.single(nom,'far'),q={nom,d,o,near,far,roues:[],rotors:[],lampes:d.lampes??(d.lampe?[d.lampe]:[])},both=[];o.rotation.order='YXZ';far.visible=false;o.add(near,far);
 /** A part that moves: its own two versions, on its axis. */
 const bout=(n,p)=>{const g=new T.Group,a=W.single(n),b=W.single(n,'far');b.visible=false;g.add(a,b);g.position.set(p[0],p[1],p[2]);o.add(g);both.push([a,b]);return g};
 for(const[x,y,z]of d.roue?d.roues:[]){const g=bout(d.roue,[x,y,z]),w=new T.Group;while(g.children.length){const m=g.children[0];if(x<0)m.rotation.y=Math.PI;w.add(m)}g.add(w);q.roues.push({g,w,x,z,avant:z<0})}
 for(const k in d.rotors??{}){const r=d.rotors[k],g=bout(r.objet,r.place),t=new T.Group;while(g.children.length)t.add(g.children[0]);g.rotation.set(...r.incline);t.rotation.y=k==='arriere'?Math.PI/3:0;g.add(t);q.rotors.push({g,t,sens:r.sens})}
 if(d.rampe)q.rampe=bout(d.rampe.objet,d.rampe.place);if(d.parabole)q.tourne=bout(d.parabole.objet,d.parabole.place);if(d.barriere)q.barriere=bout(d.barriere.objet,d.barriere.place);if(d.drapeau)q.drapeau=bout(d.drapeau.objet,d.drapeau.haut);
 if(arme&&d.arme){q.arme=bout('technique_arme',d.arme)}if(emports&&d.emports)q.emports=d.emports.map(e=>bout(e.objet,e.place));
 /** v: metres driven, a: angle of the front wheels. */
 q.roule=(v,a=0)=>{for(const r of q.roues){r.w.rotation.x-=v/d.rayon;r.g.rotation.y=r.avant?a:0}};
 /** k: turns of the blades, in radians. */
 q.souffle=k=>{for(const r of q.rotors)r.t.rotation.y+=k*r.sens};
 /** 0 shut, 1 open: ramp of the helicopter, barrier of the gate. */
 q.ouvre=k=>{if(q.rampe)q.rampe.rotation.x=d.rampe.ouvert*k;if(q.barriere)q.barriere.rotation.z=d.barriere.ouvert*k};
 let l=false;q.loin=v=>{if(v===l)return;l=v;near.visible=!v;far.visible=v;for(const[a,b]of both){a.visible=!v;b.visible=v}};
 /** The cloth in the wind: t seconds, f 0 to 1. */
 if(q.drapeau){const G=[];for(const m of both.find(b=>b[0].parent===q.drapeau))m.traverse(e=>{if(e.isMesh){e.geometry=e.geometry.clone();G.push([e.geometry,e.geometry.attributes.position.array.slice()])}});q.vent=(t,f=.8)=>{for(const[g,p0]of G){const p=g.attributes.position,a=p.array;for(let i=0;i<a.length;i+=3){const x=p0[i],y=p0[i+1],k=x/d_.large;a[i]=x*(.93+.05*f)-Math.abs(y)*(1-f)*.12*k;a[i+1]=y-(1-f)*k*k*.75-Math.sin(t*2.1+x)*.03*k;a[i+2]=(Math.sin(x*3.4-t*6.2*(.5+f)+y*.7)*.20+Math.sin(x*6.1-t*9.3+y*1.9)*.06)*k*(.35+.65*f)}p.needsUpdate=true;g.computeVertexNormals()}};const d_=OBJETS.drapeau;q.vent(0)}
 o.traverse(m=>{if(m.isMesh){m.castShadow=m.receiveShadow=true;m.userData.vif=true}});return q}
/** The big bag on the back of somebody: suis() after each movement. PP: the people (perso.js), a: the actor. */
export function dos(W,PP,a,loin=false){const q=new T.Group,m=W.single('sac_geant',loin?'far':'near'),d=OBJETS.sac_geant.pose;m.position.set(0,d.y,PP.box(d.os,a.kind)[5]-.03);q.add(m);q.matrixAutoUpdate=false;q.traverse(e=>{if(e.isMesh){e.castShadow=true;e.frustumCulled=false;e.userData.vif=true}});return{o:q,a,suis(){PP.hold(a,q.matrix,d.os);q.matrixWorldNeedsUpdate=true;q.visible=!a.hidden}}}
