/* node essai_train.mjs : le vrai m2j_train.js (copie), faux monde autour : deux allers-retours */
import assert from 'node:assert/strict';import fs from 'node:fs';import {registerHooks} from 'node:module';
const T=await import('/home/user/gabrielceppi1-blip.github.io/jeu/outils/node_modules/three/build/three.module.js'),faux={'./monde.js':"import*as T from 'three';export const v3=(x=0,y=0,z=0)=>new T.Vector3(x,y,z)",'./decors2.js':'export const mobile=m=>m','./m2j_base.js':'export const CIEL2={}'};
registerHooks({resolve(s,c,n){if(s==='three')return{url:'file:///home/user/gabrielceppi1-blip.github.io/jeu/outils/node_modules/three/build/three.module.js',shortCircuit:true};if(faux[s])return{url:'data:text/javascript,'+encodeURIComponent(faux[s]),shortCircuit:true};return n(s,c)}});
const g=()=>({addColorStop(){}});globalThis.document={createElement:()=>({getContext:()=>({createRadialGradient:g,fillRect(){}})})};
const {boucle}=await import('./m2j_train.js'),f=JSON.parse(fs.readFileSync('../ligne.json')),voie=f.voie,G=f.gares,X=f.croisements.filter(c=>c[2]==='niveau');
const monde=b=>({PL:{rail:{voie:voie.map(p=>[...p]),gares:G.map(([nom,s])=>({nom,x:voie[s][0],y:voie[s][1]})),passages:X.map(c=>voie[c[0]].slice(0,2)),tunnels:[],boucle:b},inst:{feu_passage:X.map(c=>[voie[c[0]][0]+3,voie[c[0]][1],voie[c[0]][2],0])}},single:()=>new T.Group().add(new T.Mesh(new T.BoxGeometry(1,1,1),new T.MeshBasicMaterial)),octree:()=>({o:{},r:7,hi:4}),A:{},movers:[]});
let cors=0;const tr=boucle({W:monde(false),scene:new T.Scene,blob:null,horn:()=>cors++,bell(){}}),dt=1/30,oeil=new T.Vector3(1e4,0,1e4);tr.s=0;tr.move(0);
const c=tr.cars,ec=c.slice(1).map((k,i)=>k.back-c[i].back);let pas=0,ecart=0,feux=[0,0],av=c.map(k=>k.p.clone()),blanc=new Set;
for(let i=0;i<tr.H.T*2/dt+3;i++){tr.move(dt);tr.draw(dt,oeil);c.forEach((k,j)=>{pas=Math.max(pas,k.p.distanceTo(av[j]));av[j].copy(k.p);assert(k.on);if(j)ecart=Math.max(ecart,Math.abs(k.p.distanceTo(c[j-1].p)-ec[j-1]))})
 const r=tr.H.sens(tr.s/20)<0;blanc.add((r?'retour ':'aller ')+c[0].o.children.filter(o=>o.isSprite).map(o=>o.material.color.r.toFixed(2)+'/'+o.material.color.g.toFixed(2))[0])}
assert(pas<20*dt*1.12,'un wagon saute '+pas);assert(ecart<.25,'attelage tire '+ecart);assert.equal(tr.tours,2);assert(cors>=2*2*(G.length-2),'corne '+cors);assert.equal(blanc.size,2);
/* un pieton devant la tete est ecarte, a l'aller comme au retour ; derriere, non */
for(const e of[1,-1]){let u=tr.H.S.find(q=>q.k==='va'&&tr.H.sens(q.t+8)===e).t+8;tr.s=u*20;tr.move(dt);const k=e>0?c[0]:c.at(-1),w=new T.Vector3;tr.at(tr.metre+(e>0?12:-c.at(-1).back-12),w);const a={x:w.x,y:k.p.y,z:w.z};tr.dodge(a,dt);assert(Math.hypot(a.x-w.x,a.z-w.z)>.1,'pieton devant, sens '+e);tr.at(tr.metre+(e>0?-LONGUEUR()-14:14),w);const b={x:w.x,y:k.p.y,z:w.z};tr.dodge(b,dt);assert(Math.hypot(b.x-w.x,b.z-w.z)<.01,'pieton derriere, sens '+e)}
function LONGUEUR(){return c.at(-1).back+13}
console.log('OK : 2 allers-retours, pas max',pas.toFixed(2),'m, attelages a',ecart.toFixed(2),'m pres, corne',cors,'fois, lampes',[...blanc].join(' ; '));
