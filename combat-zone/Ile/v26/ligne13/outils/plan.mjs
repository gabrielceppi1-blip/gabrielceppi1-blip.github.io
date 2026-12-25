// node plan.mjs <fiches.json> <code folder> <map id> <out.json> : runs the true plan() of cartes.js without the game, to know where everything really lands
import fs from 'fs';import path from 'path';import {pathToFileURL} from 'url';
const [,,F,CODE,ID,OUT]=process.argv,A=JSON.parse(fs.readFileSync(F)),q=new Proxy(()=>{},{get:(t,k)=>k==='createImageData'?(w,h)=>({data:new Uint8ClampedArray(w*h*4)}):q,set:()=>true,apply:()=>q});
globalThis.document={createElement:()=>({width:0,height:0,getContext:()=>q})};const absent=new Set;console.warn=(a,b,c,d)=>{if(a==='carte')absent.add(d)};
// the code of the game has no package.json: a copy read as modules
const T=fs.mkdtempSync(path.join(path.dirname(path.resolve(OUT)),'plan_'));for(const f of['cartes.js','carte_bus.js','carte_ville.js','decor_liste.js','liste_esc.js'])fs.copyFileSync(path.join(CODE,f),path.join(T,f));
fs.writeFileSync(path.join(T,'sol_rue.js'),'export const creux=(r,x,y,h)=>h');/* only for the street of the Vieux Bourg */fs.writeFileSync(path.join(T,'package.json'),'{"type":"module"}');
const {plan,CARTES}=await import(pathToFileURL(path.join(T,'cartes.js')));const P=(()=>{try{return JSON.parse(fs.readFileSync(process.env.PORTES))}catch{return {}}})();const m=plan(ID,A,P),K=m.K;
const haut=[];for(let y=-140;y<=140;y+=1)for(let x=-150;x<=150;x+=1){const i=(448-y)*897+(x+448);haut.push(+m.H[i].toFixed(3))}
fs.writeFileSync(OUT,JSON.stringify({inst:m.inst,routes:m.routes,shops:m.shops,lim:m.lim,K:Object.fromEntries(Object.entries(K).filter(([k,v])=>typeof v!=='function')),haut,x0:-150,y0:-140,w:301,h:281,absent:[...absent]}));console.log('kinds',Object.keys(m.inst).length,'things',Object.values(m.inst).reduce((a,b)=>a+b.length,0),'absent',[...absent].join(' '));fs.rmSync(T,{recursive:true});
