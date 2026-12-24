// They must always arrive: every place where the player can stand, on foot or by climbing, and where the dead cannot walk. A {carte, ms, pas, tir: how many of the main places, max: seconds allowed}
const poser=(x,y,z,a=0)=>{cz.go(x,y,z);cz.look(a,0)},zz=ms=>new Promise(r=>setTimeout(r,ms)),W=cz.W,B=cz.BR,AI=cz.AI,K=cz.keys,T=cz.T,P=cz.body.start,V3=(x,y,z)=>new T.Vector3(x,y,z),f1=v=>+(+v).toFixed(1),G=B.G,V=B.SV.V;window.SOURD=1;
const lache=()=>{for(const q in K)K[q]=0};if(!(G.on&&G.survie&&W.here?.id===A.carte&&A.garde)){if(G.on)B.quit();await zz(500);lache();calm(0);cz.begin('survie',undefined,A.carte);for(let i=0;i<300&&!G.on;i++)await zz(300);for(let i=0;i<100&&document.getElementById('charge').style.display!=='none';i++)await zz(300);await zz(600);calm(1);cz.show(true);for(let i=0;i<900&&cz.CINE.on;i++)cz.tick(1/30);if(!G.on)return'NE PART PAS'}
const T0=performance.now(),vires=()=>{for(let i=AI.actors.length;i--;)AI.actors.splice(i,1)};
V.wait=9e9;vires();const q=cz.body.clone(),pas=A.pas??.7,H=W.here.half+2,edge=W.here.edge,n=Math.ceil(2*H/pas),cols=[],ND=[];
const libre=(x,y,z,h,r=.25)=>{q.radius=r;q.start.set(x,y+r+.04,z);q.end.set(x,y+h-r,z);return!W.touch(q)};
// every floor of every column
const buE=B.BU?.car?.e,iB=buE?W.movers.indexOf(buE):-1;if(iB>=0)W.movers.splice(iB,1);
for(let i=0;i<n;i++)for(let j=0;j<n;j++){const x=-H+i*pas,z=-H+j*pas,c=cols[i*n+j]=[];if(edge(x,z)>-.25)continue;const t=W.terrain(x,z);let y=t+14,last=1e9;for(let k=0;k<9;k++){const g=W.under(x,y,z,y-t+.6);if(g<t-.5)break;if(g<last-.3){last=g;if(libre(x,g,z,1.15)){const N={i:ND.length,x,y:g,z,c:i*n+j,d:libre(x,g,z,1.75)?1:0,L:[],R:[],z0:0};ND.push(N);c.push(N)}}if(g<=t+.05)break;y=g-.35;/* below this floor: go down until free */let s=0;while(y>t&&!libre(x,y-.2,z,.3,.1)&&s++<20)y-=.25;if(y<=t)y=t+.4}
 if(i%20===0&&j===0)await zz(0)}
const t1=performance.now()-T0;
// from one place to the next: the player (P), the dead (Z)
const mid=(a,b,h)=>libre((a.x+b.x)/2,h,(a.z+b.z)/2,1.15,.2);
for(const a of ND){const i=a.c/n|0,j=a.c%n;for(const[p,r]of[[1,0],[-1,0],[0,1],[0,-1]]){const c=cols[(i+p)*n+j+r];if(!c)continue;for(const b of c){const h=b.y-a.y;if(h>1.95||h<-14)continue;if(Math.abs(h)<=.6){if(!mid(a,b,Math.max(a.y,b.y)))continue}else if(h>0){if(!libre(a.x,b.y,a.z,1.15,.2)||!mid(a,b,b.y))continue}else{if(!libre(b.x,a.y,b.z,1.15,.2)||!mid(a,b,a.y))continue}a.L.push(b);b.R.push(a);if(h<=.55&&h>=-.55&&b.d&&a.d)a.z0=1}}}
const near=(x,z,y)=>{let b=null,d=1e9;for(const a of ND){const e=Math.hypot(a.x-x,a.z-z)+Math.abs(a.y-y)*2;if(e<d){d=e;b=a}}return b};
const s0=near(P.x,P.z,P.y-.28),flot=(s,ok,k='L')=>{const m=new Set([s]),F=[s];while(F.length){const a=F.pop();for(const b of a[k])if(!m.has(b)&&ok(a,b)){m.add(b);F.push(b)}}return m};
const J=flot(s0,()=>1),marche=(a,b)=>Math.abs(b.y-a.y)<=.55&&a.d&&b.d,M=flot(s0,marche),RET=flot(s0,()=>1,'R');
// groups of places where only the player goes
const vu=new Set,GR=[];for(const a of J){if(M.has(a)||vu.has(a))continue;const L=[a];vu.add(a);for(let k=0;k<L.length;k++)for(const b of[...L[k].L,...L[k].R])if(J.has(b)&&!M.has(b)&&!vu.has(b)&&Math.abs(b.y-L[k].y)<.6){vu.add(b);L.push(b)}GR.push(L)}
const ray=new T.Ray(V3(0,0,0),V3(0,-1,0)),qui=a=>{ray.origin.set(a.x,a.y+.5,a.z);return W.shot(ray,1.2)?.e?.n??'sol'};
const PIEGE=GR.filter(L=>!L.some(a=>RET.has(a))).map(L=>[qui(L[0]),L.length,f1(L[0].x),f1(-L[0].z),f1(L[0].y)].join(' '));
// trial: he stands there, the dead come
GR.sort((a,b)=>b.length-a.length);const mieux=L=>{let x=0,z=0;for(const a of L){x+=a.x;z+=a.z}x/=L.length;z/=L.length;return L.reduce((p,a)=>Math.hypot(a.x-x,a.z-z)<Math.hypot(p.x-x,p.z-z)?a:p)};
const ESS=[];for(const L of GR){if(L.length<(A.min??2))continue;const a=mieux(L);ESS.push({a,k:'haut',L})}let sd=5;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647,MM=[...M];for(let i=0;i<(A.tir??60);i++)ESS.push({a:MM[rnd()*MM.length|0],k:'sol'});
let deb=0;const LENT=[],JAMAIS=[],TPS=[];const max=A.max??70;V.wave=A.manche??8;V.mix={marcheur:3,coureur:1};V.sur={};
if(iB>=0&&A.bus)W.movers.push(buE);if(B.BU?.B&&!A.bus)B.BU.stop();
const ordre=ESS.slice();if(A.de)ordre.splice(0,A.de);let faits=0;
for(const e of ordre){if(performance.now()-T0>(A.ms??240000))break;faits++;const a=e.a;vires();B.SV.stop();V.flot=true;V.wait=0;V.left=0;V.boss=0;V.heli=0;V.gap=0;G.dead=0;G.hp=100;G.armor=0;G.safe=0;poser(a.x,a.y,a.z,0);const X=P.x,Z=P.z;let t=0,hit=0;while(t<max){lache();G.safe=0;G.hp=100;G.jus={};if(AI.actors.length>=(A.nb??7))V.gap=9;cz.tick(1/30);t+=1/30;if(G.hp<100||G.pin){hit=1;break}if(Math.hypot(P.x-X,P.z-Z)>1.2){/* pushed or slid */poser(a.x,a.y,a.z,0)}if(G.dead){hit=1;break}}
 if(G.pin)B.SV.BT.free();TPS.push(t);const d=[qui(a),e.k,e.L?.length??'',f1(a.x),f1(-a.z),f1(a.y),'h'+f1(a.y-W.terrain(a.x,a.z)),hit?t.toFixed(0)+' s':'JAMAIS'];if(!hit){d.push(AI.actors.filter(z=>z.alive&&z.team==='z').map(z=>[f1(Math.hypot(z.x-a.x,z.z-a.z)),f1(z.y-a.y),z.v?.toFixed(1),z.clip,z.up?.toFixed(1),f1(z.x),f1(-z.z)].join('/')).slice(0,7).join(' '));JAMAIS.push(d.join(' '))}else if(t>(A.lent??32))LENT.push(d.join(' '));if(faits%5===0)await zz(0)}
V.flot=false;V.wait=9e9;vires();TPS.sort((a,b)=>a-b);
return`${A.carte} : ${ND.length} places en ${(t1/1000).toFixed(0)} s, le joueur va sur ${J.size}, les morts à pied sur ${M.size}, ${GR.length} endroits que lui seul atteint (${GR.filter(L=>L.length>=(A.min??2)).length} essayés) ; pièges ${PIEGE.length} : ${PIEGE.slice(0,25).join(' | ')}\n${faits}/${ESS.length} essais, arrivée : milieu ${TPS[TPS.length>>1]?.toFixed(0)} s, 9 sur 10 ${TPS[TPS.length*.9|0]?.toFixed(0)} s\nJAMAIS ${JAMAIS.length}\n  ${JAMAIS.slice(0,A.dit??40).join('\n  ')}\nLENT ${LENT.length}\n  ${LENT.slice(0,30).join('\n  ')}`
