// The places made for two against two, once in the world: read when one goes there and given back when one leaves; what moves in them, what one hears.
import * as T from 'three';
import {Solid} from './solide.js';
import {ESC} from './liste_esc.js';
import {poseEsc} from './cartes_esc.js';
import {defile,neige} from './defile.js';
import {ouvre} from './serre_esc.js';
const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),R=(a,b)=>a+Math.random()*(b-a);
/** Before plan(): the edge, the starts and the flag of the place, as its builder left them. */
export function fiche(id,json){const K=ESC.find(k=>k.id===id);if(!K)return null;const c=json(`plus_esc_${id}.json`).carte;Object.assign(K,{lim:c.lim??K.lim,A:c.A??K.A,B:c.B??K.B,drapeau:c.drapeau??K.drapeau,vide:c.vide,meteo:c.meteo,vent:c.vent,feuille:c});return K}
/** The words of air.js for this place. */
import {LIEUX} from './beaute_air.js';
const JOUR={image:'jour',cap:[-.696,.616,.37],soleil:[1,.83,.61],force:6.6,lum:2.05,teinte:[1.18,1.14,1.02],brume:[.40,.50,.66],chaud:[.55,.42,.27],dens:.00135,base:0,fonte:.020,rase:.65,haut:[-.02,.16,.94],sous:[.17,.155,.115],rais:.35,plancher:[.075,.080,.090]},FILM={expo:1.32,ct:.17,sat:1.09,froid:[-.004,.001,.010]};
/* the foot of the mist is given from the main floor of the place */
export const airDe=K=>{const a=K.feuille.air??{};return{...JOUR,...a,force:(a.force??JOUR.force)*1.25,oeil:.7,...LIEUX[K.id],base:(a.base??0)+(K.y0??5),film:{...FILM,...a.film}}};
/** Puts the place in the world. o: what monde.js lends {json, bytes, tex, souffle, extra, solids, grid, CELL, A, phone}. */
export async function pose(m,o){const K=m.K,id=m.id,y0=K.y0??5,P=new Map,gris=()=>{const t=new T.DataTexture(new Uint8Array([128,128,255,255]),1,1);t.wrapS=t.wrapT=T.RepeatWrapping;t.needsUpdate=true;return t};
 const fait=async g=>{for(;;){const r=g.next();if(r.done)return r.value;await o.souffle()}};
 /* its own pictures are given back at the end; those of the game are shared with the rest */
 const tex=(n,c,q={})=>{if(n==='tree_small_02_loin.webp')n='esct_arbre_loin.webp';const k=n+(c?1:0);if(!P.has(k))P.set(k,(/^esc/.test(n)?o.tex(n,c,{...q,libre:1}):o.tex(n,c,q)).catch(e=>{console.warn('lieu',id,n,e.message);return gris()}));return P.get(k)};
 const h0=performance.now(),E=await poseEsc(id,{lire:(n,J)=>ouvre(o.bytes(n),J),json:o.json,tex,y0,phone:o.phone,souffle:o.souffle});E.o.traverse(q=>{if(q.isMesh&&/def_|tun_|fumee|lueur|cimes/.test(q.name))q.castShadow=false});
 const h1=performance.now(),nom='esc_'+id,corps=await fait(Solid.doux(E.col)),vue=await fait(Solid.doux(E.vue,true)),lo=[1e9,1e9,1e9],hi=[-1e9,-1e9,-1e9];let r=0;for(const f of[E.col,E.vue])for(let i=0;i<f.length;i+=3){if(f===E.vue&&Math.max(Math.abs(f[i]),Math.abs(f[i+2]))>60)continue;r=Math.max(r,Math.hypot(f[i],f[i+2]));for(let k=0;k<3;k++){lo[k]=Math.min(lo[k],f[i+k]);hi[k]=Math.max(hi[k],f[i+k])}}
 const e={o:corps,v:vue,x:0,y:0,z:0,c:1,s:0,k:1,r,lo:lo[1],hi:hi[1],n:nom,b:new T.Box3(new T.Vector3(...lo),new T.Vector3(...hi)),R:1e4};o.solids.push(e);const C=o.CELL;for(let i=Math.floor((lo[0]-3)/C);i<=Math.floor((hi[0]+3)/C);i++)for(let j=Math.floor((lo[2]-3)/C);j<=Math.floor((hi[2]+3)/C);j++){const q=i*4096+j;(o.grid.get(q)??o.grid.set(q,[]).get(q)).push(e)}
 o.A[nom]={name:nom,parts:{near:[]},col:{n:1},vue};o.extra.add(E.o);
 // What runs past the train, what falls from the sky.
 const D=id==='train'?defile(E):null,N=K.meteo==='neige'&&!o.phone?neige({n:2200,taille:.036,vent:K.vent??(D?[-22,0]:[1.2,.4]),dedans:(K.feuille.dedans??DEDANS[id]??[]).map(([a,b,c,d,h])=>[a,b,c,d,h+y0])}):null;if(D)E.o.position.y=y0;if(N)o.extra.add(N.o);
 let son=null;const L0=E.lum.value,air=airDe(K);m.E=E;m.D=D;window.CHRONO=[Math.round(h1-h0),Math.round(performance.now()-h1)];
 /** Each picture. s: {sun, scene, audio, sortie, bruit (a second of noise), at}. */
 m.vif=(dt,eye,h,s)=>{dt=Math.min(.1,dt);E.tick(dt);N?.tick(dt,eye,h);if(s.audio&&!son)son=sons(id,s,y0,K);son?.tick(dt,eye,D);
  if(D){D.tick(dt,eye.x);s.sun.intensity=air.force*D.soleil;s.scene.environmentIntensity=air.lum*(1-.75*D.noir);E.lum.value=L0*(1-.30*D.noir+.45*D.eclair)}};
 const was=m.sort;m.sort=()=>{m.sort=was;was?.();son?.fin();son=null;delete o.A[nom];const M=new Set;E.o.traverse(q=>{if(q.material)M.add(q.material);if(q.isMesh)q.geometry.dispose()});for(const q of M)q.dispose();N?.o.geometry.dispose();N?.o.material.dispose();for(const[k,p]of P)if(/^esc/.test(k))p.then(t=>t.dispose());P.clear()};return E}
/** Where no flake is seen: [x0, x1, z0, z1, top], heights from the main floor. */
const DEDANS={train:[[-16.2,-5.8,-1.95,1.95,2.95],[5.8,16.2,-1.95,1.95,2.95],[-23.7,-17.2,-1.95,1.95,2.95],[17.2,23.7,-1.95,1.95,2.95]],toits:[[-3,3,-3,3,3.4],[-6.4,6.4,4.4,10,-.2]]};
// ---------- What one hears ----------
/** eau: [x, y, reach, how loud, tone] water that runs; vent: how loud the wind, its tone; oiseaux: a bird every so many seconds; mer: the waves; goutte: a drop every so many seconds; rail: the wheels; grince: iron that creaks; crepite: fires. */
const BRUITS={cloitre:{vent:[.030,420],eau:[[0,.4,9,.16,2100]],oiseaux:4,goutte:2.4},rotonde:{vent:[.036,300],goutte:1.7,grince:19,oiseaux:14},serre:{vent:[.018,520],eau:[[0,-1.7,8,.12,2500]],goutte:.8,oiseaux:8},toits:{vent:[.085,360],grince:26},chai:{vent:[.022,560],oiseaux:3.4,insectes:1},train:{vent:[.10,620],rail:1},palace:{vent:[.030,340],mer:.13,oiseaux:0,goutte:2.8},theatre:{vent:[.014,180],grince:31}};
function sons(id,s,y0,K){const a=s.audio,B=BRUITS[id]??{},out=a.createGain();out.gain.value=1;out.connect(s.sortie);const N=[],V=(f,q,type='bandpass',r=1)=>{const n=a.createBufferSource(),b=a.createBiquadFilter(),g=a.createGain();n.buffer=s.bruit;n.loop=true;n.playbackRate.value=r;b.type=type;b.frequency.value=f;b.Q.value=q;g.gain.value=0;n.connect(b).connect(g).connect(out);n.start(0,Math.random()*.8);const o={n,b,g};N.push(o);return o};
 const vent=B.vent&&V(B.vent[1],.8),siffle=B.vent&&V(B.vent[1]*2.6,5),mer=B.mer&&V(420,.35),eaux=(B.eau??[]).map(e=>({e,v:V(e[4],.7)})),rail=B.rail&&[V(110,1.1,'lowpass'),V(900,.5),V(2600,1.6)],mouche=B.insectes&&V(4300,14);let t=Math.random()*9,to=R(1,5),tg=R(1,4),tr=R(6,18),tc=0;
 const va=(p,v,k=.15)=>p.setTargetAtTime(v,a.currentTime,k),place=(x,z,eye)=>{const q=a.createStereoPanner(),dx=x-eye.x,dz=z-eye.z;q.pan.value=clamp((dx*Math.cos(s.cap())-dz*Math.sin(s.cap()))/(Math.hypot(dx,dz)+3),-.8,.8);q.connect(out);return q};
 /* a bird: two to six short whistles, each kind has its own way */
 const oiseau=eye=>{const g=R(0,6.28),d=R(14,34),q=place(eye.x+Math.sin(g)*d,eye.z+Math.cos(g)*d,eye),n=2+(Math.random()*5|0),f=R(2300,4400),k=R(.75,1.35),l=R(.05,.13),v=.05/(1+d*.05);for(let i=0;i<n;i++){const h=a.currentTime+i*(l+R(.04,.09)),o=a.createOscillator(),e=a.createGain();o.frequency.setValueAtTime(f*(i%2?k:1),h);o.frequency.exponentialRampToValueAtTime(f*(i%2?1:k),h+l);e.gain.setValueAtTime(.0001,h);e.gain.linearRampToValueAtTime(v,h+l*.3);e.gain.exponentialRampToValueAtTime(.0001,h+l);o.connect(e).connect(q);o.start(h);o.stop(h+l+.02)}};
 const goutte=eye=>{const g=R(0,6.28),d=R(2,11),q=place(eye.x+Math.sin(g)*d,eye.z+Math.cos(g)*d,eye),h=a.currentTime,o=a.createOscillator(),e=a.createGain(),f=R(900,1900);o.frequency.setValueAtTime(f,h);o.frequency.exponentialRampToValueAtTime(f*1.7,h+.05);e.gain.setValueAtTime(.045/(1+d*.2),h);e.gain.exponentialRampToValueAtTime(.0001,h+.09);o.connect(e).connect(q);o.start(h);o.stop(h+.1)};
 const grince=eye=>{const g=R(0,6.28),d=R(9,18),q=place(eye.x+Math.sin(g)*d,eye.z+Math.cos(g)*d,eye),h=a.currentTime,l=R(.5,1.1),o=a.createOscillator(),b=a.createBiquadFilter(),e=a.createGain();o.type='sawtooth';o.frequency.setValueAtTime(R(70,120),h);o.frequency.linearRampToValueAtTime(R(130,210),h+l);b.type='bandpass';b.frequency.value=R(700,1300);b.Q.value=7;e.gain.setValueAtTime(.0001,h);e.gain.linearRampToValueAtTime(.05/(1+d*.1),h+l*.4);e.gain.exponentialRampToValueAtTime(.0001,h+l);o.connect(b).connect(e).connect(q);o.start(h);o.stop(h+l+.02)};
 const choc=(v,k)=>{const h=a.currentTime+k,o=a.createOscillator(),e=a.createGain();o.frequency.setValueAtTime(130,h);o.frequency.exponentialRampToValueAtTime(48,h+.09);e.gain.setValueAtTime(v,h);e.gain.exponentialRampToValueAtTime(.0001,h+.13);o.connect(e).connect(out);o.start(h);o.stop(h+.15)};
 return{tick(dt,eye,D){t+=dt;const raf=.62+.38*Math.sin(t*.37)*Math.sin(t*.113+1),haut=clamp((eye.y-y0-1.6)/4);if((tc-=dt)<0){tc=.2;
   if(vent){va(vent.g.gain,B.vent[0]*(raf+.9*haut),.4);va(vent.b.frequency,B.vent[1]*(.8+.5*raf),.5);va(siffle.g.gain,B.vent[0]*.16*raf*(1+2*haut),.5)}if(mer){const w=.5+.5*Math.sin(t*.71+Math.sin(t*.19)*1.7),k=1/(1+Math.max(0,8-eye.z)*.07);va(mer.g.gain,B.mer*k*(.25+.75*w*w),.3);va(mer.b.frequency,300+520*w,.3)}
   for(const{e,v}of eaux)va(v.g.gain,e[3]/(1+(Math.hypot(eye.x-e[0],eye.z+e[1])/e[2]*2.4)**2),.2);if(mouche)va(mouche.g.gain,.012*(Math.sin(t*2.1)>.2?1:.15)*Math.max(0,1-Math.hypot(eye.x+12,eye.z-7)/9),.1);
   if(rail){const n=D?.noir??0,d=clamp((3.1-(eye.y-y0))/2),w=Math.abs(eye.x)<5?1.25:1;va(rail[0].g.gain,.30*w*(1+.6*n),.15);va(rail[1].g.gain,(.05+.05*(1-d))*w*(1+1.2*n),.15);va(rail[2].g.gain,.012*w*(1+n),.15);va(rail[1].b.frequency,900*(1-.35*n),.2)}}
  if(D?.choc)for(const k of[0,.085])choc(.11*(1+.5*(D.noir??0)),k);
  if(B.oiseaux&&(to-=dt)<0){to=R(.4,1.8)*B.oiseaux;oiseau(eye)}if(B.goutte&&(tg-=dt)<0){tg=R(.3,1.9)*B.goutte;goutte(eye)}if(B.grince&&(tr-=dt)<0){tr=R(.5,1.6)*B.grince;grince(eye)}},
  fin(){try{for(const q of N){q.g.gain.setTargetAtTime(0,a.currentTime,.1);q.n.stop(a.currentTime+.6)}setTimeout(()=>out.disconnect(),900)}catch{}}}}
