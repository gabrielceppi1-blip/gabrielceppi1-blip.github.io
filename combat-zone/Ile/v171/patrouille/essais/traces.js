// Where everybody walks, second by second. args {m,sec0,sec1,seed}
const G=cz.BR.G,AI=cz.AI;if(G.on)cz.BR.quit();await new Promise(r=>setTimeout(r,500));calm(0);let s0=A.seed??5;const mr=Math.random;Math.random=()=>{s0=s0+0x6D2B79F5|0;let t=Math.imul(s0^s0>>>15,1|s0);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
cz.begin(A.m);for(let i=0;i<200&&!G.on;i++)await new Promise(r=>setTimeout(r,200));G.safe=1e9;const T={};for(let k=0;k<A.sec1*2;k++){for(let i=0;i<15;i++)cz.tick(1/30);G.safe=1e9;if(k<A.sec0*2)continue;for(const a of AI.actors)if(a.alive&&a.state!=='saut'&&a.state!=='avion')(T[a.id]??=[]).push(k,Math.round(a.x*10),Math.round(a.z*10));if((k&15)===0)await new Promise(r=>setTimeout(r))}
Math.random=mr;cz.BR.quit();return JSON.stringify(T)
