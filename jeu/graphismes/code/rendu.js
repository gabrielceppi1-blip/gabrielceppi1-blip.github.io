// The new picture, for any place: sky and clouds, hour and weather, light that comes back, grass by rings, crowds of trees by weight, rain, lamps. It knows nothing of the place nor of the game mode: a place gives its heights, its pictures of the ground, its lamps (monte), the game calls image() before each picture, choisis() when it chooses what to draw, apres() once it is drawn.
import * as T from 'three';
import {US} from './murs.js';import {M2} from './m2j_base.js';
import {uMonts} from './iles.js';
import {VIE} from './decors2.js';
import * as VIT from './vitres.js';
import {follower} from './image.js';
import {AIR,doux} from './air.js';
import * as CLA from './clarte.js';
import {ciel as dome} from './ciel.js';
import {nuages} from './nuages.js';
import {brins} from './prairie.js';
import {eau as nappe} from './eau.js';
import {averse} from './averse.js';
import {foule,rangs} from './foule.js';
import {horloge} from './horloge.js';
import {NIVEAUX} from './niveaux.js';
const mix=(a,b,t)=>a+(b-a)*t;/** Colour of the street lamps: a warm white; the orange of before made the cobbles and the bricks glow like embers. */const L_=0xffcd98;
/** What the rest of the game asks. on: this page uses the new picture; ici: one stands in a place that has it. */
export const RN={/* a telephone keeps the picture it knows on the small maps */on:M2||!window.CZ_TEL,/** the great map of this page is MONTAMBRE 2 */m2:M2,/** one stands on it */ile:false,ici:false,/** rain heard, 0 to 1 */pluie:0,/** smoke, dust: they take no light, they are told how much there is */clair:1,/** how far a bot sees, 1: as before */portee:1,R:null,
 /** Before any material is made. */
 avant(){if(!RN.on)return;CLA.clarte();/* a lamp close by lights the walls, not the weapon that is held under it: what is nearer than an arm takes a third of it */{const C=T.ShaderChunk,a='getPointLightInfo( pointLight, geometryPosition, directLight );';if(C.lights_fragment_begin.includes(a))C.lights_fragment_begin=C.lights_fragment_begin.replace(a,a+'\ndirectLight.color*=mix(.30,1.,smoothstep(.75,1.7,length(geometryPosition)));');else console.warn('lampe et arme')}for(const k of['standard','physical'])for(const u of['clVis','clTeinte','clBoite','clHaut','clNeige'])T.ShaderLib[k].uniforms[u]={value:null};/* every material of the game (hands, weapons, bodies, blood) looks at the same air, from its first program: nothing to ask of anybody */const c=T.UniformsUtils.clone;T.UniformsUtils.clone=u=>{const r=c(u);if(u.clBoite)CLA.lie({uniforms:r});return r}},
 levels:q=>{RN.q=q;return RN.R.levels(q)},image(dt,cam){if(RN.ici)RN.R.image(dt,cam)},apres(){if(RN.ici)RN.R.apres()},/** The grass bends under those who walk near the eye. */pas(L,e){if(RN.ici)RN.R.marche(L,e)}};
/** gl, scene, camera, sun: those of the game; suit: its small shadow that follows the eye (image.js) or null; nat: nature.js; temps, oeil: its uniforms. niv: the weight (niveaux.js). */
export function rendu({gl,scene,camera,sun,suit,nat,temps,oeil,niv='normal'}){
 let NIV=NIVEAUX[niv],nom=niv,E=null,t=0,L=null,grand=false,eteints=[],AIRE=null;const G=new T.Group,herbe=new T.Group,pluie={value:0},SU=suit??follower(scene,sun,NIV.suit);G.name='rendu neuf';G.add(herbe);scene.add(G);
 const FOULE=foule({scene:G,soleil:sun,suit:SU.l,ombre:NIV.ombre}),RANGS=[],LAMPES=[],FEUX=[],SIENS=[];let NU,CIEL,HO,AVE,lac=null;
 for(let i=0;i<4;i++){const l=new T.PointLight(L_,0,27,1.55);G.add(l);FEUX.push(l)}
 const dit=e=>{E=e;for(const l of LAMPES)if(l.g)l.g.emissiveIntensity=9*e.lampes;VIE.lampes.value=e.lampes;if(VIT.VU?.nuit)VIT.VU.nuit.value=e.lampes*1.75;RN.pluie=e.pluie;RN.clair=mix(1,.09,e.nuit)*(1-.35*e.nuages)*mix(.55,1,Math.min(1,e.force/6+e.nuit))};
 /** The sky: made again when the weight changes. */
 const cielDe=()=>{if(CIEL){G.remove(CIEL.dome,AVE.o);CIEL.dome.geometry.dispose();CIEL.dome.material.dispose();AVE.o.geometry.dispose();NU.jette?.()}NU=nuages({gl,...NIV.nuages});CIEL=dome({gl,scene,nues:NU});CIEL.dome.renderOrder=-1;CIEL.dome.frustumCulled=false;AVE=averse({n:NIV.pluie});G.add(CIEL.dome,AVE.o);if(L)L.dome();heureDe()},heureDe=()=>{HO=horloge({gl,scene,sun,CIEL,NU,eau:L?.eau??-1e3,pluie,humide:nat.humide,dit,vif:R.vif})};
 const herbes=()=>{for(const o of[...herbe.children]){herbe.remove(o);o.geometry.dispose()}RANGS.length=0;nat.grass(NIV.touffes,76,oeil);nat.group.userData.herbe=1;{const g=nat.group.children[3].geometry,P=new Float32Array(NIV.feuilles*4);for(let i=0;i<P.length;i++)P[i]=Math.random()*[28,28,6.2832,1][i%4];g.setAttribute('place',new T.InstancedBufferAttribute(P,4));g.instanceCount=NIV.feuilles}[.68,1.45,.62].forEach((k,i)=>RANGS.push(rangs(nat.group.children[i],76*k,L.solh)));for(const h of NIV.herbe){const b=brins({NAT:nat,u:{sol:L.uSol,haut:L.uHaut,ombre:L.uOmbre,temps,pas:L.pas},oeil,...h});b.name='brins '+h.L;herbe.add(b);RANGS.push(rangs(b,h.L,L.solh))}};
 const dir=new T.Vector3,CR=new T.Color,FI={bal:[1,1,1],vig:.5,ct:.24,pied:.2};
 /** A great place: the frame of the great shadow and the picture of the open sky go with the eye; from the plane, the shadow of the whole island, less mist. */let haut=null,tM=0;const suis=e=>{const y=e.y-L.solh(e.x,e.z),h=haut?y>95:y>130,o=sun.target.position;scene.fog.density*=mix(1,.30,Math.min(1,Math.max(0,(y-50)/130)));if(h!==haut){haut=h;const s=sun.shadow,c=s.camera,k=h?900:L.ombre??105;Object.assign(c,{left:-k,right:k,top:k,bottom:-k,near:h?60:300,far:h?2600:960});c.updateProjectionMatrix();s.bias=h?-.0016:-.0006;s.normalBias=h?1.2:.06;nat.group.visible=herbe.visible=!h;for(const m of L.eaux??[])m.receiveShadow=!h;if(h)CLA.CL.boite.value.w=0;o.y=1e9;tM=0}
  const X=h?0:Math.round(e.x/8)*8,Z=h?60:Math.round(e.z/8)*8;if(Math.hypot(o.x-X,o.z-Z)>(h?1:34)||o.y>1e8){o.set(X,h?0:L.solh(X,Z),Z);sun.target.updateMatrixWorld();HO.bouge();grand=true}
  if(!h&&!L.attend?.()&&t-tM>1.2&&(tM===0||Math.hypot(L.boite[0]-e.x,L.boite[1]-e.z)>44)){tM=t;L.boite[0]=X;L.boite[1]=Z;R.mesure(true)}};
 const R={G,FOULE,pluie,get niv(){return NIV},get nom(){return nom},get E(){return E},get t(){return t},get HO(){return HO},/** true: a day goes by in minutes, the shadows follow closer */vif:false,/** moment(t): what the sky is at second t (temps.js) */moment:null,
  /** lieu: {uSol, uOmbre, uHaut, solh(x, z), eau, lampes: [[x, y, z]…], pas: uniform of the steps in the grass, dome(): tells the game which dome is the sky, boite: [x, z, side], ombre: half side of the great shadow}. All its meshes are in G already. */
  monte(lieu){L=lieu;R.dome=()=>CIEL.dome;R.monts();if(!L.eaux&&L.eau>-1e3){const g=new T.PlaneGeometry(896,896,8,8).rotateX(-Math.PI/2);g.translate(0,L.eau,0);lac=nappe({niveau:L.eau,u:{haut:L.uHaut,temps,pluie},geo:g});lac.name='lac';G.add(lac)}
   for(const[x,y,z]of L.lampes){const p=new T.Mesh(new T.CylinderGeometry(.045,.07,3.9,8),R.poteau??=new T.MeshStandardMaterial({color:0x2c3430,roughness:.5,metalness:.6}));p.position.set(x,y+1.95,z);p.castShadow=true;const g=new T.Mesh(new T.SphereGeometry(.17,12,8),new T.MeshStandardMaterial({color:0xfff0d8,emissive:0xffb060,emissiveIntensity:0,roughness:.3}));g.position.set(x,y+3.95,z);LAMPES.push({p:new T.Vector3(x,y+3.7,z),g:g.material});G.add(p,g);SIENS.push(p,g)}
   for(const[x,y,z]of L.feux??[])LAMPES.push({p:new T.Vector3(x,y,z)});/* lamps whose post stands there already: only their light and their bulb */for(const[x,y,z]of L.points??[]){const g=new T.Mesh(new T.SphereGeometry(.11,10,6),new T.MeshStandardMaterial({color:0xfff0d8,emissive:0xffc890,emissiveIntensity:0,roughness:.3}));g.position.set(x,y,z);LAMPES.push({p:new T.Vector3(x,y-.12,z),g:g.material});G.add(g);SIENS.push(g)}
   for(const[x,y,z]of L.dedans??[])LAMPES.push({p:new T.Vector3(x,y,z),dedans:1});
   G.visible=true;herbes();if(CIEL){L.dome();heureDe()}else cielDe();R.cadre();doux(sun.shadow);R.taille();CLA.relie(G)},
  /** Leaves the place (small maps: one goes from one to the other). What was made for it is given back; the sky, the crowds' programs and the clouds stay for the next one. */
  quitte(){if(!L)return;for(const o of SIENS){G.remove(o);o.geometry.dispose()}SIENS.length=LAMPES.length=RANGS.length=0;for(const o of[...herbe.children]){herbe.remove(o);o.geometry.dispose();o.material.dispose()}if(lac){G.remove(lac);lac.geometry.dispose();lac=null}AIRE?.jette();AIRE=null;for(const f of FEUX)f.intensity=0;for(const o of eteints)o.castShadow=true;eteints=[];G.visible=false;CLA.CL.haut.value.w=0;CLA.CL.neige.value=0;L=null},
  /** A place whose light is cooked for one hour (two against two): it only takes the sky and its clouds that drift. e: its moment; null: over. */
  seul(e){if(!e){for(const f of FEUX)f.visible=true;herbe.visible=true;if(AVE)AVE.o.visible=true;G.visible=false;return}if(!CIEL)cielDe();for(const f of FEUX)f.visible=false;herbe.visible=AVE.o.visible=false;G.visible=true;CIEL.va(e);NU.tout(e,t);return CIEL.dome},
  derive(dt,e){t+=dt;NU.avance(e,t,1);if(CIEL.U?.temps)CIEL.U.temps.value=t%4000},
  /** The frame of the great shadow: the game sets its own when one arrives. */
  cadre(){if(L.suit){haut=null;grand=true;return}const s=sun.shadow,o=L.ombre??105;Object.assign(s.camera,{left:-o,right:o,top:o,bottom:-o,near:430,far:830});s.camera.updateProjectionMatrix();s.bias=-.0006;s.normalBias=.06;grand=true},monts(){if(L?.garde)return;/* a small map keeps its own walls and ground */uMonts.value=1;US.eau.value=.12;US.fin.value=2;US.age.value=.5},
  /** The points of the two shadows. */
  taille(){for(const[s,n]of[[sun.shadow,NIV.carte],[SU.l.shadow,NIV.suit]]){const m=Math.min(n,gl.capabilities.maxTextureSize);if(s.mapSize.x!==m){s.mapSize.set(m,m);s.map?.dispose?.();s.map=null}s.needsUpdate=true}},
  /** Looks at the place from above: how much sky each corner sees. Once, everything in place. */
  mesure(suite){if(!suite)R.regle(R.moment(t));sun.updateMatrixWorld();FOULE.tout(1,L.suit?[L.boite[0],L.boite[1],L.boite[2]/2]:null);const y0=L.suit?L.solh(L.boite[0],L.boite[1]):0;const autres=scene.children.filter(o=>o!==G&&!o.isLight&&o.visible&&!L.siens?.has(o));L.tout?.();/* siens: what belongs to the place outside G; tout(): all of it in the picture */AIRE?.jette();AIRE=CLA.mesure({gl,scene,cx:L.boite[0],cz:L.boite[1],cote:L.boite[2],n:256,ciel:y0+(L.suit?85:75),bas:y0-(L.suit?60:8),cache:[CIEL.dome,lac,...(L.eaux??[]),nat.group,herbe,AVE.o,...autres].filter(Boolean),arbres:o=>o.userData.arbre,force:L.force});grand=true},
  /** Everything at once: the beginning, or somebody asks for another hour. */
  regle(e){HO.regle(e,t);grand=true},saute(T_){t=T_},
  niveau(n){if(n===nom||!NIVEAUX[n])return;nom=n;NIV=NIVEAUX[n];FOULE.ombre=NIV.ombre;for(const e of FOULE.E){const s=NIV[e.genre];if(s){e.seuils=s;if(e.pres)e.pres=NIV.meubles[0]*.7}}if(L){herbes();CLA.relie(G);cielDe();R.taille();R.regle(R.moment(t))}},
  herbes(){if(L)herbes()},
  marche(A,e){const o=L.pas.value,p=[];for(const a of A){if(a.dead||a.hidden)continue;const d=(a.x-e.x)**2+(a.z-e.z)**2;if(d<500)p.push([d,a])}p.sort((a,b)=>a[0]-b[0]);o[0].set(e.x,e.y-1.6,e.z,.8);for(let i=1;i<8;i++){const a=p[i-1]?.[1];a?o[i].set(a.x,a.y,a.z,1):o[i].set(0,-99,0,0)}},
  /** Before each picture: the hour, the lamps, the rain. */
  image(dt,cam){t+=dt;const q=HO.suit(R.moment(t),t,2);if(q===1)grand=true;const e=cam.position;if(L.suit)suis(e);const D=LAMPES.filter(l=>Math.abs(l.p.x-e.x)<70&&Math.abs(l.p.z-e.z)<70).map(l=>[l.p.distanceTo(e),l]).filter(d=>!d[1].dedans||d[0]<8).sort((a,b)=>a[0]-b[0]),m=D[FEUX.length]?.[0]??1e9;/* a lamp that gives its place to another has gone out before */FEUX.forEach((f,i)=>{const l=D[i];if(!l){f.intensity=0;return}f.position.copy(l[1].p);/* a lamp of a room lights the bodies and the hands; its walls have their own light already */const r=l[1].dedans;f.distance=r?8:27;f.intensity=(E.lampes??0)*(r?5*Math.min(1,(8-l[0])/2):/* right under it, the eye closes a little: the weapon would be white */50*(.42+.58*Math.min(1,Math.max(0,(l[0]-2)/9))))*Math.min(1,Math.max(0,(m-l[0])/(r?1:6)))});AVE.va(E,e,t);if(CIEL.U?.temps)CIEL.U.temps.value=t%4000},
  /** What to draw. Another eye than the player's (the small round map) sees everything, simple. */
  choisis(cam){if(cam!==camera){FOULE.tout(1);L.grand?.(true);return}SU.at(cam);FOULE.choisis(cam,!grand,grand);for(const f of RANGS)f(cam);L.choisis?.(cam);
   if(grand){grand=false;L.grand?.(true);sun.shadow.needsUpdate=true;/* the great shadow holds what does not move; the one that follows waits for the next picture */SU.l.shadow.autoUpdate=false;SU.l.shadow.needsUpdate=!SU.l.shadow.map;const vu=o=>{if(o===G||L.siens?.has(o))return;if(o.isMesh&&o.castShadow){o.castShadow=false;eteints.push(o)}for(const c of o.children)vu(c)};vu(scene);R.grandes=(R.grandes??0)+1}},
  apres(){if(eteints.length){for(const o of eteints)o.castShadow=true;eteints=[]}SU.l.shadow.autoUpdate=true;L?.grand?.(false)},
  levels(q=2){dir.copy(sun.position).sub(sun.target.position).normalize();CR.copy(sun.color).multiplyScalar(sun.intensity*.16);return{beau:q>0,oeil:.62,coins:q>0?.78:0,lueur:.17+.17*E.nuit,seuil:mix(1.9,1.0,E.nuit),rayons:q>0?.70*(1-E.nuages*.6)*(1+1.8*E.brume)*(1-.6*E.nuit):0,portee:80,brume:scene.fog.density**2,teinte:CR,soleil:dir,sun,film:{...FI,...E.film},expo:gl.toneMappingExposure*.72}}};
 return R}
