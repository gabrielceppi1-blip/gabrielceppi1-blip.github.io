// node essai_ping.mjs [dossier jeu] : les repères du joueur, avec un faux monde plat et de vrais vecteurs (three). Chaque sorte, double appui, retrait, durée, trois au plus, grande carte, équipiers.
import assert from 'node:assert';import{pathToFileURL}from'node:url';import{createRequire}from'node:module';import path from'node:path';
const J=path.resolve(process.argv[2]??'/home/user/gabrielceppi1-blip.github.io/jeu'),D=f=>pathToFileURL(f).href,T=await import(D(createRequire(J+'/outils/x.js').resolve('three')).replace(/three\.cjs$/,'three.module.js'));
const{reperes,SORTES,REGLES}=await import(D(J+'/battle-royale/code/repere_joueur.js'));globalThis.setTimeout=f=>f();let faits=0;
const el=()=>{faits++;return{style:{},className:'',append(){},insertAdjacentHTML(){}}};globalThis.document={createElement:el};
/** Flat ground at y 0; the camera at 1.6 looks where one says; mur: nothing is seen past x = mur. */
function monde(o={}){faits=0;const cam=new T.PerspectiveCamera(70,1.6,.1,2000);cam.position.set(0,1.6,0);const dit=[],carte={className:''},ath={append(){},firstElementChild:{append(){}}},cars=[],MQ={but:null},m={mur:1e9,mode:'sol',dit,cars,MQ,cam,carte};
 const G=m.G={on:true,t:100,dead:0,zone:{x:0,z:0,r:500},items:[],duo:3,...o};let id=0;const bot=m.bot=q=>{const a={id:++id,name:'b'+id,alive:true,state:'libre',team:id,x:0,y:0,z:0,look:0,yaw:0,armor:100,i_poche:1,arm:{},lv:0,...q};AI.actors.push(a);return a};
 const AI=m.AI={actors:[],S:{},player:{x:0,y:0,z:0,alive:true},nearFree:(x,z)=>Math.round(x+2e3)*1e4+Math.round(z+2e3),X:j=>Math.floor(j/1e4)-2e3,Z:j=>j%1e4-2e3};
 const W=m.W={terrain:()=>0,PL:{shops:[[80,-60,0]]},sight:(a,b)=>Math.max(a.x,b.x)<m.mur,shot(r,max){let d=1e9;if(r.direction.y<-1e-4)d=-r.origin.y/r.direction.y;if(r.direction.x>1e-4)d=Math.min(d,(m.mur-r.origin.x)/r.direction.x);return d<max?{distance:d}:null}};
 const CH=m.CH={all:[],drops:[]},CT=m.CT={V:{cartes:[]}},T3=m.T3={S:{on:true,B:[]},va(a,x,z,v,dt,r){const d=Math.hypot(x-a.x,z-a.z);if(d<r)return true;const p=Math.min(v*dt,d);a.x+=(x-a.x)/d*p;a.z+=(z-a.z)/d*p;return false},prend(a,b,i){G.items.splice(G.items.indexOf(i),1);a.pris=i}};
 m.pins=0;m.R=reperes({G,W,AI,ARMS:[{n:'M4A1'},{n:'RPG-7'}],CH,CT,T3,MQ,$:k=>k==='carte'?carte:ath,v:new T.Vector3,ray:new T.Ray,tone(){},log:t=>dit.push(t),epingle(){m.pins++},nom:()=>'M4A1',teinte:()=>'#abc',camera:()=>cam,mode:()=>m.mode,where:()=>AI.player,ride:()=>m.ride,cars:()=>cars,phone:false});
 m.vers=(x,y,z)=>cam.lookAt(x,y,z);m.pas=(s,dt=.05)=>{for(let i=0;i<s/dt-1e-6;i++){G.t+=dt;for(const a of AI.actors)if(a.rj&&a.alive&&!a.target)AI.S.ordre(a,dt);m.R.tick(dt);m.R.hud()}};m.appuie=()=>{m.R.appuie();return m.R.L.at(-1)};m.R.begin();return m}
const ami=(m,q)=>{const a=m.bot({ally:true,team:0,...q});m.T3.S.B.push({a});return a};
// nothing while there is none
{const m=monde();m.pas(5);assert.equal(faits,0,'rien ne se fabrique sans repère');assert.equal(m.pins,0)}
// each kind of thing, then it disappears with the thing
{const m=monde(),G=m.G,voit=(k,x,y,z)=>{m.G.t+=1;m.vers(x,y,z);const p=m.appuie();assert.equal(p?.k,k,`${k} : ${p?.k}`);m.R.L.length=0;return p};
 const i=k=>({k,a:0,lv:2,n:1,x:0,y:0,z:0});for(const[n,k]of['arme','plaque','argent','munitions','soin'].entries()){const o={...i(k),x:10+n*4,z:-20};G.items.push(o);const p=voit(k,o.x,.35,o.z);assert.equal(p.i,o)}
 assert.equal(Math.round(voit('lieu',-30,0,-30).x),-30);m.CH.all.push({x:-20,y:0,z:-10,open:false});const c=voit('coffre',-20,.35,-10);c.o.open=true;voit('lieu',-20,.35,-10);
 m.CT.V.cartes.push({x:-40,y:0,z:20,on:true});voit('contrat',-40,.35,20);voit('shop',80,.5,60);m.cars.push({p:{x:30,y:0,z:30},dead:false});voit('vehicule',30,.6,30);m.ride=m.cars[0];assert.equal((m.G.t+=1,m.vers(30,.6,30),m.appuie()).k,'lieu','pas sa propre voiture');m.R.L.length=0;
 const e=m.bot({x:120,z:-120});voit('ennemi',120,1.1,-120);m.mur=60;const p=voit('lieu',120,1.1,-120);assert(Math.abs(p.x-60)<.1,'derrière un mur : le mur');e.alive=false;
 G.t+=1;m.vers(0,90,-1);assert.equal(m.appuie(),undefined,'le ciel')}
// an enemy: followed one second, then the mark stays; six seconds
{const m=monde(),e=m.bot({x:50,z:0});m.vers(50,1.1,0);const p=m.appuie();e.x=52;m.pas(.5);assert.equal(p.x,52);m.pas(1);const x=p.x;e.x=70;m.pas(1);assert.equal(p.x,x);m.pas(4.2);assert(!m.R.L.length,'6 s')}
{const m=monde(),e=m.bot({x:50,z:0});m.vers(50,1.1,0);m.appuie();e.alive=false;m.pas(.6);assert(!m.R.L.length,'mort : enlevé')}
// a place: 25 s; pressed again: taken away; twice quickly: an enemy; three at the most
{const m=monde();m.vers(0,0,-40);assert.equal(m.appuie().k,'lieu');m.pas(24);assert.equal(m.R.L.length,1);m.pas(2);assert.equal(m.R.L.length,0);
 m.appuie();m.pas(1);m.appuie();assert.equal(m.R.L.length,0,'le sien : enlevé');m.pas(1);m.appuie();m.pas(.1);const p=m.appuie();assert.equal(m.R.L.length,1);assert.equal(p.k,'ennemi');assert(Math.abs(p.z+40)<.1);m.pas(7);
 for(let i=0;i<5;i++){m.pas(1);m.vers(i*20-40,0,-60);m.appuie();assert(m.R.L.length<=3)}assert.equal(m.R.L.length,3);assert(Math.abs(m.R.L[0].x)<.1,'les plus vieux partent')}
// the great map
{const m=monde();m.MQ.but={x:200,z:100};m.pas(.1);assert.equal(m.R.L[0]?.k,'lieu');m.pas(40);assert.equal(m.R.L.length,1,'reste');m.vers(200,.6,100);m.appuie();assert.equal(m.MQ.but,null);m.pas(1);assert.equal(m.R.L.length,0);m.MQ.but={x:9,z:9};m.pas(.1);m.MQ.but=null;m.pas(.1);assert.equal(m.R.L.length,0)}
// refused
for(const o of[{duel:{}},{dead:1},{shop:[0,0]},{survie:true},{on:false}]){const m=monde(o);m.vers(0,0,-40);assert.equal(m.appuie(),undefined)}{const m=monde();m.mode='avion';m.vers(0,0,-40);assert.equal(m.appuie(),undefined);m.mode='sol';m.carte.className='grande';assert.equal(m.appuie(),undefined)}
// the partners: come and wait; stop when it is taken away; a fallen friend first; nobody goes in the gas
{const m=monde(),a=ami(m,{x:3,z:3}),b=ami(m,{x:-3,z:3});m.vers(0,0,-40);m.appuie();assert(a.rj&&b.rj);m.pas(8);for(const q of[a,b])assert(Math.hypot(q.x,q.z+40)<5,'arrivé');assert(a.rj,'il attend');m.pas(11);assert(!a.rj&&!b.rj,'rend la main')}
{const m=monde(),a=ami(m,{});m.vers(0,0,-90);m.appuie();m.pas(1);m.appuie();assert(!a.rj,'annulé');m.pas(1);m.appuie();m.T3.S.B[0].but={k:'releve'};m.pas(.1);assert(!a.rj,'relever d’abord')}
{const m=monde({zone:{x:0,z:0,r:30}}),a=ami(m,{});m.vers(0,0,-90);m.appuie();assert(!a.rj);assert(m.dit.some(t=>/hors zone/.test(t)))}
{const m=monde(),a=ami(m,{});m.vers(0,0,-300);m.appuie();a.x=1e4;m.T3.va=()=>false;m.pas(61);assert(!a.rj,'60 s au plus')}
// the one who needs it takes it
{const m=monde(),a=ami(m,{armor:150,i_poche:3}),b=ami(m,{armor:50,i_poche:0}),i={k:'plaque',x:10,y:0,z:-15};m.G.items.push(i);m.vers(10,.35,-15);m.appuie();assert(!a.rj&&b.rj?.k==='prend');m.pas(5);assert.equal(b.pris,i);m.pas(.6);assert.equal(m.R.L.length,0)}
{const m=monde(),a=ami(m,{lv:1}),b=ami(m,{lv:3});m.G.items.push({k:'arme',a:0,lv:2,x:10,y:0,z:-15});m.vers(10,.35,-15);m.appuie();assert(a.rj&&!b.rj);m.G.items[0]={k:'arme',a:1,lv:4,x:20,y:0,z:-15};m.pas(1);assert(!a.rj,'déjà prise');m.vers(20,.35,-15);m.appuie();assert(!a.rj&&!b.rj,'pas un lance-roquettes')}
// an enemy: they look, and see him from behind; those who are on their way go on
{const m=monde(),a=ami(m,{x:2}),e=m.bot({x:50,z:0});m.vers(50,1.1,0);m.appuie();m.pas(.1);assert.equal(a.alarm,e);assert(Math.abs(Math.abs(a.look)-Math.PI/2)<.1);m.pas(6);assert(!a.rj)}
{const m=monde(),a=ami(m,{x:2}),e=m.bot({x:50,z:4});m.vers(50,0,0);m.appuie();m.pas(.1);m.appuie();m.pas(.1);assert.equal(a.alarm,e,'près de l’endroit montré')}
{const m=monde(),a=ami(m,{x:2}),e=m.bot({x:50,z:0});m.vers(0,0,-60);m.appuie();m.pas(1);m.vers(50,1.1,0);m.appuie();m.pas(.1);assert.equal(a.rj.k,'va');assert.equal(a.alarm,e)}
// they show an enemy: once every twelve seconds, and never in place of his own marks
{const m=monde(),a=ami(m,{x:2}),e=m.bot({x:50,z:0});a.target=e;m.pas(.6);assert.equal(m.R.L[0].par,a.name);m.pas(10);assert.equal(m.dit.length,1);m.pas(3);assert.equal(m.dit.length,2);m.R.L.length=0;a.target=null;for(let i=0;i<3;i++){m.pas(1);m.vers(i*20-20,0,-60);m.appuie()}a.target=e;m.pas(13);assert(m.R.L.every(p=>!p.par)&&m.R.L.length===3)}
{const m=monde({duo:true});m.T3.S.on=false;const a=m.G.mate=m.bot({ally:true,team:0});m.vers(0,0,-40);m.appuie();assert.equal(a.rj?.k,'va','duo');m.R.stop();assert.equal(m.AI.S.ordre,null);assert.equal(m.R.L.length,0)}
console.log('repères : tout est bon,',Object.keys(SORTES).length,'sortes,',REGLES.max,'au plus');
