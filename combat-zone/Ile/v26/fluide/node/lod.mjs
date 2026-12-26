import fs from 'fs';
const D='/tmp/claude-0/s/676820219990/scratchpad/plus26/',A={};for(const f of fs.readdirSync(D)){if(!f.endsWith('.json')||!fs.existsSync(D+f.slice(0,-5)+'.bin'))continue;const t=fs.readFileSync(D+f,'utf8');if(!t.includes('"assets"'))continue;let j;try{j=JSON.parse(t)}catch{continue}if(!j.assets)continue;for(const n in j.assets)A[n]={...j.assets[n],f:f.slice(0,-5)}}
const PL=JSON.parse(fs.readFileSync(D+'placements_2.json')),K={};let L=[];
for(const n of Object.keys(PL.inst)){const a=A[n];if(!a)continue;const l=Object.keys(a.parts).map(k=>k+':'+Math.round(a.parts[k].reduce((s,p)=>s+(p.i??0),0)/3)+'('+a.parts[k].length+')').join(' ');L.push([n,PL.inst[n].length,!!a.pied,l])}
const c={};for(const[n,k,p,l]of L){const s=l.replace(/:\d+\(\d+\)/g,'');(c[s]??=[]).push(n)}for(const s in c)console.log(s,c[s].length,c[s].slice(0,14).join(' '));
for(const n of['maison_val_01','maison_cha_03','manufacture','centre','sapin_a','arbre_a','immeuble','garage_trevanne','auto_rouge'].filter(n=>A[n])){console.log('##',n,A[n].f);for(const l in A[n].parts)console.log('  ',l,A[n].parts[l].map(p=>p.m+' '+(p.i/3|0)+(p.k!==undefined?'k':'')).join(' ; ').slice(0,900))}
