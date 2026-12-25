import {single,tri,carte,boite,PIECES}from './commun.js';
const mm=v=>Number.isFinite(v)?Math.round(v*1e4)/10:'-';
for(const[k,s]of[['poignee',-1],['lampe',-1],['opt_point',1],['opt_holo',1],['opt_x4',1],['opt_x6',1]]){const o=single(k),L=tri(o,o),b=boite(L),c=carte(L,0,2,1),h=(x,z)=>s>0?c.lo(x,z):c.hi(x,z);console.log(k,'boite',b.map(mm).join(' '));
 // profile across, at several places along the barrel
 for(let z=b[2]+.004;z<b[5];z+=(b[5]-b[2])/9){let l='';for(let x=-.016;x<=.0161;x+=.002)l+=String(mm(h(x,z))).padStart(6);console.log('  z',mm(z),l)}}
