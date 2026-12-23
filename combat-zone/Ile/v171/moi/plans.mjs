// The drawing of the small maps, without a page: node plans.mjs <folder of the sources> <out.json> [ids]
import fs from 'fs';import path from 'path';
const S='/tmp/claude-0/s/676820219990/scratchpad/',SRC=path.resolve(process.argv[2]),OUT=process.argv[3];
const ctx=()=>new Proxy({},{get:(t,k)=>k in t?t[k]:k==='createImageData'?(w,h)=>({data:new Uint8ClampedArray(w*h*4)}):k==='getImageData'?(x,y,w,h)=>({data:new Uint8ClampedArray(w*h*4)}):()=>({}),set:(t,k,v)=>{t[k]=v;return true}});
globalThis.document={createElement:()=>({getContext:ctx,width:0,height:0})};globalThis.window=globalThis;
const D=S+'plus17/',B=[S+'v15/donnees/petit/',S+'v15/donnees/'],A={},N=['batiments','objets','lieux','village','rues0','rues1','rues2','rues3','train','armes','armes2','soins','machines',...fs.readdirSync(D).filter(n=>/^plus_\w+\.json$/.test(n)).sort().map(n=>n.slice(0,-5))];
const find=n=>{for(const d of[D,...B])if(fs.existsSync(d+n))return d+n;return null};for(const n of N){const f=find(n+'.json');if(!f){console.error('absent',n);continue}Object.assign(A,JSON.parse(fs.readFileSync(f)).assets)}
const pf=find('portes.json'),P=pf?JSON.parse(fs.readFileSync(pf)):{};
// the sources are modules without package.json: read them as .mjs copies
const T='/tmp/claude-0/s/676820219990/scratchpad/v171/moi/_m/';fs.mkdirSync(T,{recursive:true});for(const n of['cartes','carte_bus','carte_ville','decor_liste'])fs.writeFileSync(T+n+'.mjs',fs.readFileSync(SRC+'/'+n+'.js','utf8').replace(/from '\.\/(\w+)\.js'/g,"from './$1.mjs'"));
const M=await import(T+'cartes.mjs?'+Date.now()),ids=(process.argv[4]??M.CARTES.filter(k=>!k.zom).map(k=>k.id).join()).split(',');const w0=console.warn;console.warn=(...a)=>w0('  !',...a);
const R={};for(const id of ids){const m=M.plan(id,A,P),K=m.K,L=[];for(const k in m.inst){const a=A[k];if(!a?.parts)continue;const Q=a.parts.near??a.parts.far;let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9,h=0;for(const p of Q){x0=Math.min(x0,p.mn[0]);y0=Math.min(y0,p.mn[1]);x1=Math.max(x1,p.mn[0]+p.sz[0]);y1=Math.max(y1,p.mn[1]+p.sz[1]);h=Math.max(h,p.mn[2]+p.sz[2])}for(const[x,y,z,d,s]of m.inst[k])L.push([k,+x.toFixed(2),+y.toFixed(2),+z.toFixed(2),+(+d).toFixed(1),s,x0,y0,x1,y1,h])}
 R[id]={t:K.t,lim:K.lim,A:K.A,B:K.B,sites:K.sites??[],routes:K.routes??[],dalles:K.dalles??[],half:m.half,L}}
fs.writeFileSync(OUT,JSON.stringify(R));console.log(Object.entries(R).map(([k,v])=>k+':'+v.L.length).join(' '));
