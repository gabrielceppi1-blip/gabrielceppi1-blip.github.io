// falls on every object of the place, then walks four ways: where is one held? (args {de,a} part of the list, ms)
const G=cz.BR.G,W=cz.W,T0=performance.now(),B=()=>cz.body.start,K=cz.keys;G.safe=1e9;const S=W.solids,out={},n0=A.de??0;let i=n0,vus=0;const seen=new Set;
const lache=()=>{for(const q in K)K[q]=0};const pas=s=>{for(let k=0;k<Math.round(s*20);k++)cz.tick(.05)};
for(;i<Math.min(S.length,A.a??1e9)&&performance.now()-T0<(A.ms??40000);i++){const s=S[i],X=s.x,Z=s.z;if(W.terrain(X,Z)<1.6)continue;const key=s.n+Math.round(X)+'_'+Math.round(Z);if(seen.has(key))continue;seen.add(key);vus++;
 lache();const top=W.under(X+.03,W.terrain(X,Z)+26,Z+.03,30);cz.go(X+.03,Math.max(top,W.terrain(X,Z))+1.5,Z+.03);pas(.9);const a=[B().x,B().z];let m=0;K.KeyW=1;for(let d=0;d<4&&m<.6;d++){cz.look(d*1.571+.3,0);pas(.35);m=Math.max(m,Math.hypot(B().x-a[0],B().z-a[1]))}
 if(m<.6){pas(1.8);for(let d=0;d<4&&m<1;d++){cz.look(d*1.571,0);pas(.6);m=Math.max(m,Math.hypot(B().x-a[0],B().z-a[1]))}const l=out[s.n]??=[0,0,[]];l[m<1?1:0]++;if(m<1&&l[2].length<3)l[2].push([+X.toFixed(1),+(B().y-.3).toFixed(1),+Z.toFixed(1)])}}lache();
return JSON.stringify({fait:i,sur:S.length,essais:vus,pris:out})
