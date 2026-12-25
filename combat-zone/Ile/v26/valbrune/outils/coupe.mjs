// coupe.mjs model: top view of what stops a body in a house (collision between 0.8 and 1.5 m), local frame, north up.
import fs from 'fs';const D='/tmp/claude-0/s/676820219990/scratchpad/plus25';const k=process.argv[2],d=JSON.parse(fs.readFileSync(`${D}/plus_${k}.json`)),a=d.assets[k],bin=fs.readFileSync(`${D}/plus_${k}.bin`);
const F=new Float32Array(bin.buffer.slice(bin.byteOffset+a.col.p,bin.byteOffset+a.col.p+a.col.n*36));const G=.3,W=Math.ceil(16/G),g=Array.from({length:W},()=>Array(W).fill('.'));
for(let t=0;t<F.length;t+=9){const P=[0,3,6].map(c=>[F[t+c],F[t+c+2],F[t+c+1]]);for(let i=0;i<=60;i++)for(let j=0;j<=60-i;j++){const u=i/60,v=j/60,q=[0,1,2].map(n=>P[0][n]+(P[1][n]-P[0][n])*u+(P[2][n]-P[0][n])*v);if(q[1]<.8||q[1]>1.5)continue;const x=Math.floor((q[0]+8)/G),y=Math.floor((q[2]+8)/G);if(g[y]?.[x])g[y][x]='#'}}
for(const b of a.battants){const x=Math.floor((b.d[0]+8)/G),y=Math.floor((b.d[1]+8)/G);g[y][x]=b.v.toUpperCase()}
console.log(g.reverse().map(r=>r.join('')).filter(r=>/[#A-Z]/.test(r)).join('\n'));console.log(JSON.stringify(a.battants.map(b=>[b.x,b.y,b.d,b.v,b.a,b.w])),a.pied)
