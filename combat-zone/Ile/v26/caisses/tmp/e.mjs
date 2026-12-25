import {emplacements,absent,dores} from '../neuf/coffres_places.js';import fs from 'fs';
const p=JSON.parse(fs.readFileSync(process.argv[2]));const G=emplacements(p.inst,{});console.log(G.length,G.reduce((a,g)=>a+g.n,0),G[0]);
let s=0,n=0;const O=[];for(let t=0;t<200;t++){const L=[];for(const g of G){const a=absent(g.n);for(let i=0;i<g.n;i++)if(i!==a)L.push({x:g.L[i][0],y:g.L[i][1],z:g.L[i][2]})}s+=L.length;O.push(dores(L,p.noms).size)}console.log(s/200,O.reduce((a,b)=>a+b)/200,Math.min(...O),Math.max(...O))
