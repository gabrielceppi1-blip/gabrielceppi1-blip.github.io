/* node essai.mjs [ligne.json du jeu] : le va-et-vient par calcul (horaire seul) ; la boucle d'aujourd'hui doit rester identique */
import assert from 'node:assert/strict';import fs from 'node:fs';import {horaire} from './m2j_horaire.js';
const vieux=(await import('/home/user/gabrielceppi1-blip.github.io/jeu/battle-royale/code/m2j_horaire.js').catch(async()=>{fs.copyFileSync('/home/user/gabrielceppi1-blip.github.io/jeu/battle-royale/code/m2j_horaire.js','./vieux.mjs');return import('./vieux.mjs')})).horaire;
{const L={length:3462},g=[0,700,1500,2100,2600,3100],a=horaire(L,g,20),b=vieux(L,g,20);assert.equal(a.T,b.T);for(let u=0;u<a.T;u+=1.7){assert.equal(a.ou(u),b.ou(u));assert.equal(a.arret(u),b.arret(u))}}
const f=JSON.parse(fs.readFileSync(new URL('../ligne.json',import.meta.url))),g=f.gares.map(q=>q[1]),N=f.long??g.at(-1)+62,H=horaire({length:N+1},g,20,{navette:true,tient:12}),dt=.05;
let av=H.ou(0),vu=[],der=null,demi=0,s0=H.sens(0),vmax=0;
for(let u=0;u<H.T-1e-6;u+=dt){const s=H.ou(u),e=H.sens(u),d=s-av;assert(Math.abs(d)<=20*dt+1e-3,`saut de ${d} a ${u}`);assert(s-92.6>=0&&s+6.6<=N,`le train sort de la voie : ${s}`);if(Math.abs(d)>1e-6&&H.arret(u)<=0&&H.arret(u-dt)<=0)assert.equal(Math.sign(d),e,'sens faux a '+u);vmax=Math.max(vmax,Math.abs(d)/dt);av=s;
 const a=H.arret(u);if(a>0){const i=H.prochaine(u).i;if(der!==i){vu.push([i,+a.toFixed(0)]);assert(Math.abs(s-48-g[i])<.01,'arret mal place')}der=i}else der=null;if(e!==s0){demi++;s0=e}}
const n=g.length,att=[...Array(n).keys(),...[...Array(n-2).keys()].map(k=>n-2-k)];assert.deepEqual(vu.map(v=>v[0]),att);assert(vu.every(([i,t])=>t===(i%(n-1)?12:25)));assert.equal(demi,1);assert(Math.abs(H.ou(H.T-1e-4)-H.ou(0))<.01);
console.log('OK : boucle inchangee ;',n,'gares, arrets',vu.length,', aller-retour',Math.round(H.T),'s, vitesse max',vmax.toFixed(1),'m/s');
