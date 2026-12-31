// node jeu/battle-royale/essai_finesse.mjs [dossier jeu] : la file des annonces, l'aide à la visée et les aides à l'écran, sur le vrai code.
import assert from 'node:assert';import{pathToFileURL}from'node:url';import path from'node:path';
const J=pathToFileURL(path.resolve(process.argv[2]??new URL('..',import.meta.url).pathname)).href,{annonces}=await import(J+'/battle-royale/code/annonces.js'),{freinVisee}=await import(J+'/armes/code/aide_visee.js');
const neuf=()=>{const G={},vu=[],F=annonces(G,t=>vu.push(t));return{G,F,vu,va(s){for(let i=0;i<s*50;i++)F.tick(.02)}}};
{const m=neuf();m.F.dit('A',5);m.va(1);m.F.dit('B',4);assert.deepEqual(m.vu,['A']);m.va(1.7);assert.deepEqual(m.vu,['A','B']);m.va(3);assert.equal(m.vu.length,2);m.va(1.5);assert.deepEqual(m.vu,['A','B','']);m.va(5);assert.equal(m.vu.length,3)}
{const m=neuf();m.F.dit('EVENT',5);m.va(.5);m.F.dit('ZONE',3.2,2);assert.deepEqual(m.vu,['EVENT','ZONE']);m.va(3.3);assert.equal(m.vu.at(-1),'EVENT','coupé trop tôt : revient')}
{const m=neuf();m.F.dit('EVENT',5);m.va(2);m.F.dit('ZONE',3.2,2);m.va(4);assert.deepEqual(m.vu,['EVENT','ZONE',''],'déjà lu : ne revient pas')}
{const m=neuf();m.F.dit('X',5,2);for(const k of['3','2','1']){m.F.dit(k,1,3);assert.equal(m.vu.at(-1),k);m.va(.5)}}
{const m=neuf();m.F.dit('PORTE',2);m.va(.3);m.F.dit('PORTE',2);assert.equal(m.F.L.length,0);for(const k of'abcdef')m.F.dit(k,4);assert.equal(m.F.L.length,3);m.F.vide();m.va(1);assert.equal(m.vu.at(-1),'');assert(!(m.G.say>0))}
{const m=neuf();m.F.dit('LONG',5);m.G.say=0;m.F.tick(.02);assert.equal(m.vu.at(-1),'');m.F.dit('B');assert.equal(m.vu.at(-1),'B')}
const v=(x,y,z)=>({x,y,z,clone(){return v(x,y,z)},set(a,b,c){this.x=a;this.y=b;this.z=c}}),e=Array(16).fill(0);e[10]=1;/* looks towards -z */
const a={alive:true,x:0,y:.4,z:-30,size:1},opt={aideVise:1};let mur=true,n=0;const f=freinVisee({AI:{actors:[a]},W:{sight(){n++;return mur}},camera:{matrixWorld:{elements:e},position:v(0,1.6,0)},opt});let t=0;const k=()=>f(t+=100);
assert.equal(k(),.55);assert.equal(f(t+5),.55);assert.equal(n,1);mur=false;assert.equal(k(),1);mur=true;a.x=5;assert.equal(k(),1);a.x=0;a.ally=true;assert.equal(k(),1);a.ally=false;a.z=30;assert.equal(k(),1,'derrière');a.z=-120;assert.equal(k(),1,'trop loin');a.z=-30;opt.aideVise=0;assert.equal(k(),1);
console.log('annonces et aide à la visée : bon');
{const{readFileSync}=await import('node:fs'),s=readFileSync(new URL(J+'/menus/code/entree.js'),'utf8'),i=s.indexOf('const UNE='),j=s.indexOf('/** Time that really passes'),opt={aides:1},C={a:{options:opt,lecons:{}},save(){}},c={mode:'sol',phone:false,grande:()=>false,touche:k=>k};
 const o=new Function('C','c','esc','touche','let L={};'+s.slice(i,j)+';return une')(C,c,x=>x,k=>`<${k}>`),G={plates:2,armor:0,cash:0,say:0,busy:null,duel:null},joue=s=>{const v=new Set;for(let i=0;i<s*10;i++){const h=o(G,.1);if(h)v.add(h)}return[...v]};
 assert.match(joue(6)[0],/Digit3/);assert.equal(joue(20).length,0,'une seule fois');c.mode='pickup';assert.match(joue(6)[0],/descendre/);c.mode='sol';G.cash=1500;assert.match(joue(2)[0],/acheter/);G.cash=0;joue(1);G.cash=1500;assert.equal(joue(9).length,0);assert.deepEqual(Object.keys(C.a.lecons),['une_plaque','une_auto','une_shop']);C.a.lecons={};opt.aides=0;assert.equal(joue(5).length,0,'coupées');console.log('aides : bon')}
