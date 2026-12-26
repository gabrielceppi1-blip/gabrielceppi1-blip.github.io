// The objects of the second great ending, beside those of finale_objets.js. Same axes: metres, x right, y up, front towards -z, feet, wheels or tracks at y = 0. Made by outils/pack.py from plus_finale2.py.
import * as T from 'three';
import {OBJETS,objet} from './finale_objets.js';
import {ARMS,pieces} from './fusils.js';
/** tourelle: from the hull; canon: from the turret; bouche: the end of the gun, from the gun; chenille.route: [z, y] of each link, along the ground towards the front, then over the top. technique_barres: goes on « technique », same origin; arme, tireur, drapeau: where the machine gun (its higher post), the gunner and the small flag come. */
export const OBJETS2={
/*PLACES*/
/*PREVU*/
};
/** Who stands where in the bed: [x, y of the soles, z, yaw, clip]. The bar is .38 m in front of each of them, 1.14 m above his soles. First list: with the machine gun, whose gunner is the last one. Second list: six men, no machine gun. Other clips that fit everywhere: benne_vise (both hands on the weapon), benne_montre (weapon on the back, shows something). */
OBJETS2.technique_debout=[[-.46,.48,.50,0,'benne_tire'],[.46,.48,.50,0,'benne_tient'],[-.42,.45,1.58,1.571,'benne_leve'],[.42,.45,1.58,-1.571,'benne_vise'],[0,.45,1.99,0,'benne_mitraille']];
OBJETS2.technique_debout6=[[-.56,.48,.50,0,'benne_tient'],[0,.48,.50,0,'benne_tire'],[.56,.48,.50,0,'benne_vise'],[-.42,.45,1.52,1.571,'benne_tire'],[.42,.45,1.52,-1.571,'benne_montre'],[0,.45,1.98,0,'benne_leve']];
/** On the steps of the armoured car, one hand on the edge of its roof. */
OBJETS2.quatre4_debout=[[-1.12,.56,-.10,0,'marchepied_g'],[1.12,.56,-.10,0,'marchepied']];
/*DEBOUT3*/
Object.assign(OBJETS,OBJETS2);
const ombres=o=>o.traverse(m=>{if(m.isMesh){m.castShadow=m.receiveShadow=true;m.userData.vif=true}});
/** A part put on something: its two versions. */
const bout=(W,L,n,p,o)=>{const g=new T.Group,a=W.single(n),c=W.single(n,'far');c.visible=false;g.add(a,c);g.position.set(...p);o.add(g);L.push([a,c]);ombres(g);return g};
/** The pick-up of the army: « technique » + bars + the gun on its higher post + the small flag. arme:false: six men, no gun. The handle of objet() (o, roule, loin, arme…) and: debout (the places), vent(t, f) for the flag, tireur(): where the gunner stands for the way the gun points now ([x,y,z,yaw]; keep arme.rotation.y between -limite and limite: beyond, the barrel meets the men in front). */
export function pickup(W,{arme=true,drapeau=true}={}){const q=objet(W,'technique',{arme:false}),b=OBJETS2.technique_barres,pres=q.loin,L=[];bout(W,L,'technique_barres',[0,0,0],q.o);if(arme)q.arme=bout(W,L,'technique_arme',b.arme,q.o);if(drapeau){q.flag=bout(W,L,'drapeau_pickup',b.drapeau,q.o);q.vent=flotte(q.flag);q.vent(0)}
 q.debout=arme?OBJETS2.technique_debout:OBJETS2.technique_debout6;q.loin=v=>{pres(v);for(const[a,c]of L){a.visible=!v;c.visible=v}};q.tireur=()=>{const g=q.arme?.rotation.y??0,[x,y,z]=b.tireur,r=z-b.arme[2];return[b.arme[0]+Math.sin(g)*r,y,b.arme[2]+Math.cos(g)*r,g]};return q}
/** The tank, ready to move. tourelle (rotation.y), canon (rotation.x: up is positive, -.12 to .35), recul(0 to 1), roule(metres of the left track, metres of the right one), bouche(v): the end of the gun in the world, loin(true). */
export function char(W){const q=objet(W,'char'),d=OBJETS2.char,pres=q.loin,L=[],R=d.chenille.route,N=R.length,z0=d.canon.place[2],M=new T.Matrix4,A=new T.Matrix4,B=new T.Matrix4,PI_=new T.Matrix4().makeRotationY(Math.PI),I=[];q.tourelle=bout(W,L,d.tourelle.objet,d.tourelle.place,q.o);q.canon=bout(W,L,d.canon.objet,d.canon.place,q.tourelle);
 const lots=(n,k)=>W.single(n).children.map(m=>{const i=new T.InstancedMesh(m.geometry,m.material,k);i.frustumCulled=false;i.castShadow=i.receiveShadow=true;i.userData.vif=true;q.o.add(i);I.push(i);return i}),mail=lots('char_maillon',2*N),roues=Object.entries(d.roues).map(([k,P])=>({P,L:lots('char_'+k,P.length)})),fait=[0,0];
 function pose(){for(const c of[0,1]){const s=c?1:-1,u=-fait[c]/d.chenille.pas,f=u-Math.floor(u);for(let i=0;i<N;i++){const a=R[i],b=R[(i+1)%N],e=R[(i+2)%N],z=a[0]+(b[0]-a[0])*f,y=a[1]+(b[1]-a[1])*f,g0=Math.atan2(b[1]-a[1],a[0]-b[0]),g1=Math.atan2(e[1]-b[1],b[0]-e[0]),g=g0+Math.atan2(Math.sin(g1-g0),Math.cos(g1-g0))*f*.999;M.makeRotationX(g).setPosition(s*d.chenille.x,y,z);for(const l of mail)l.setMatrixAt(c*N+i,M)}}
  for(const{P,L}of roues)P.forEach(([x,y,z,r],i)=>{M.makeRotationX(-fait[x>0?1:0]/r).setPosition(x,y,z);if(x<0)M.multiply(PI_);for(const l of L)l.setMatrixAt(i,M)});for(const i of I)i.instanceMatrix.needsUpdate=true}
 pose();q.roule=(g,r=g)=>{fait[0]+=g;fait[1]+=r;pose()};q.recul=k=>{q.canon.position.z=z0+.42*k};q.bouche=(v=new T.Vector3)=>q.canon.localToWorld(v.set(...d.bouche));q.loin=v=>{pres(v);for(const[a,c]of L){a.visible=!v;c.visible=v}for(const i of I)i.visible=!v};return q}
/** A rope of 14 m that hangs from o. plie(t, f, tend): it swings (f: 0 to 1), tend: 1 when somebody is on it. */
export function corde(W){const o=new T.Group,G=[];for(const l of['near'])o.add(W.single('corde',l));o.traverse(m=>{if(m.isMesh){m.geometry=m.geometry.clone();m.castShadow=true;m.userData.vif=true;m.frustumCulled=false;G.push([m.geometry,m.geometry.attributes.position.array.slice()])}});return{o,plie(t,f=.6,tend=0){for(const[g,p]of G){const q=g.attributes.position,a=q.array;for(let i=0;i<a.length;i+=3){const k=-p[i+1]/14,w=f*(1-.8*tend);a[i]=p[i]+w*k*(Math.sin(t*1.7-k*3.2)*.42+Math.sin(t*3.9-k*7)*.10);a[i+2]=p[i+2]+w*k*(Math.cos(t*1.35-k*2.7)*.34+k*.35)}q.needsUpdate=true}}}}
/** A wreck to be thrown: one already in the game (no weight), put on its middle so that it turns well. Returns {o, r}: r = how far its middle stays from the ground when it lies. */
export function carcasse(W,nom='auto_brulee'){const o=new T.Group,m=W.single(nom),b=new T.Box3().setFromObject(m),c=b.getCenter(new T.Vector3);m.position.sub(c);ombres(m);o.add(m);return{o,r:(b.max.y-b.min.y)/2,taille:b.getSize(new T.Vector3).toArray()}}
/** What happens in the poses made of one piece, in pictures (30 a second; the share of the clip is picture / images). vide: clics (the empty trigger), lache (he lets it hang), change (a.gun becomes 'M9' and pendu() is shown), vise. fusil: prend (the giver opens his hand at donne of « tend », the taker has it at prend of « arme_fusil »), claque (the bolt). insigne: sort (it leaves the chest), passe (it lies in the other hand); play « donne » and « recoit » together, face to face, 1.06 m apart. */
export const TEMPS2=/*TEMPS*/;
/** Where the body is while it jumps down (« saute_benne »): i picture (a.t*48), a and b [x,y,z] of the soles before and after. */
export const saut=(i,a,b)=>{const{pousse:p,touche:t}=TEMPS2.saute,k=Math.min(1,Math.max(0,(i-p)/(t-p))),h=.28+Math.max(0,b[1]-a[1]);return[a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k*k+4*h*.55*k*(1-k),a[2]+(b[2]-a[2])*k]};
/** Hanging outside (accroche_gauche on the left side of the vehicle, right hand on the bar; accroche_droite on the right side): the bar runs along the vehicle, this far inwards and above the step. */
export const BARRE_DEHORS={dedans:.43,haut:1.50};
const mat4=a=>new T.Matrix4().set(...a.flat());
/** A weapon as the hand of somebody holds it, alone: to be put where PP.hold(a, M) says. */
export function arme(W,nom='M4A1'){const o=new T.Group,a=ARMS.find(b=>b.n===nom);for(const[p,x=0,y=0,z=0]of pieces(a)){const g=W.single(p,'far');g.position.set(x,y-.055-a.grip[1],z+.083+a.grip[0]);o.add(g)}ombres(o);return o}
/** The empty rifle that hangs in front of him once he has drawn his pistol. suis() after each movement; shown from picture « change » on. */
export function pendu(W,PP,a,nom='M4A1'){const o=new T.Group,K=mat4(/*PENDU*/);o.add(arme(W,nom));o.matrixAutoUpdate=false;return{o,suis(v=true){PP.hold(a,o.matrix,3);o.matrix.multiply(K);o.matrixWorldNeedsUpdate=true;o.visible=v&&!a.hidden}}}
/** The badge in the hands: suis() after each movement. d gives, r receives. */
export function insigne(W,PP,d,r){const o=new T.Group,D=mat4(/*DONNEUR*/),R=mat4(/*RECEVEUR*/),I=TEMPS2.insigne;o.add(W.single('insigne'));ombres(o);o.matrixAutoUpdate=false;return{o,suis(){const i=d.clip==='donne'?d.t*I.images:999,a=i<I.passe?d:r;PP.hold(a,o.matrix,17);o.matrix.multiply(i<I.passe?D:R);o.matrixWorldNeedsUpdate=true;o.visible=i>=I.sort&&!a.hidden}}}
/** The metal case, open: capot(k) turns the cover of the switch up (0 shut, 1 open), presse(k) pushes the red button in. tient(PP,a,lui) puts it in the hands of the one who plays « appuie » (lui true: the thumb falls on the switch at picture 38) or « presente » (the commander: the cover goes up between 22 and 27). */
export function mallette(W){const q=objet(W,'mallette'),d=OBJETS2.mallette,g=new T.Group;g.add(W.single('mallette_capot'));g.position.set(...d.capot.place);ombres(g);q.o.add(g);q.capot=k=>{g.rotation.x=d.capot.ouvert*k};q.capot(0);const t=TEMPS2.mallette;q.tient=a=>{const p=a.clip==='presente'?t.place_presente:t.place,s=Math.sin(a.yaw),c=Math.cos(a.yaw);q.o.position.set(a.x+p[0]*c+p[2]*s,a.y+p[1]-.02,a.z-p[0]*s+p[2]*c);q.o.rotation.set(0,a.yaw,0)};return q}
/** Moves a cloth of the pack that flies towards +z: the far edge most. Returns f(t seconds, force 0 to 1). */
function flotte(g){const G=[];g.traverse(e=>{if(e.isMesh){e.geometry=e.geometry.clone();G.push([e.geometry,e.geometry.attributes.position.array.slice()])}});return(t,f=.8)=>{for(const[h,p0]of G){const p=h.attributes.position,a=p.array;for(let i=0;i<a.length;i+=3){const z=p0[i+2],k=Math.max(0,z-.03)/.95;a[i]=p0[i]+(Math.sin(z*5.2-t*11*(.5+f))*.11+Math.sin(z*9-t*17+p0[i+1]*3)*.035)*k*(.3+.7*f);a[i+1]=p0[i+1]-(1-f)*k*k*.35}p.needsUpdate=true;h.computeVertexNormals()}}}
