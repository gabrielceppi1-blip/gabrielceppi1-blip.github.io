# builds corr.json: every old text must be found once in S/v2/Base with the earlier changes applied
import json
B='/tmp/claude-0/s/676820219990/scratchpad/v2/Base/';D='/tmp/claude-0/s/676820219990/scratchpad/v2/br/'
L=[];T={}
def c(f,o,n):
    t=T.get(f) or open(B+f,encoding='utf8').read();k=t.count(o);assert k==1,(f,k,o[:120]);T[f]=t.replace(o,n);L.append([f,o,n])
# ---------- 1. The gas and the partners ----------
c('ia.js',"function live(a,dt){const z=c.zone();","""/** The gas of the Battle Royale: a partner never follows his chief into it and does not stand there to shoot. Outside, he runs in by the closest side; inside while his chief is outside, he waits at the edge, on that side. */
function gazeux(a,dt){if(c.mode!=='br'||a.nage||a.brain||S.trio?.ose(a))return false;const z=c.zone().zone;if(!z||z.r<3)return false;const p=chief(a),m=Math.min(6,z.r*.12),d=Math.hypot(a.x-z.x,a.z-z.z),D=Math.hypot(p.x-z.x,p.z-z.z),hors=d>z.r-1;if(!hors&&(D<z.r-m*.5||a.target)){a.g_t=0;return false}
 if(hors){a.target=a.last=null;a.h_q=null;a.low=false;a.wake=Math.max(a.wake,.6)}if(a.state!=='libre'){a.state='libre';a.path=a.steps=null;a.g_t=0}
 if((a.g_t??0)<turn&&!a.asked){a.g_t=turn+110;const q=hors?a:p,k=Math.max(0,z.r-m-2)/Math.max(1,hors?d:D),x=z.x+(q.x-z.x)*k,w=z.z+(q.z-z.z)*k,j=lie(x,w);travel(a,j>=0?X(j):z.x,j>=0?Z(j):z.z)}
 a.wx=a.wz=0;if(a.path&&!follow(a,hors?6.4:4.4,dt))a.look=Math.atan2(-a.wx,-a.wz);return true}
function live(a,dt){const z=c.zone();""")
c('ia.js',"if(grenade(a,dt))return;if(a.hu&&H.avant(a,dt))return;","if(grenade(a,dt))return;if(a.ally&&gazeux(a,dt))return;if(a.hu&&H.avant(a,dt))return;")
c('ia.js',"function ally(a,dt){const p=chief(a),s=a.slot??0,d=Math.hypot(p.x-a.x,p.z-a.z);if(d>95||","const auGaz=p=>{const z=c.mode==='br'&&!S.arene&&c.zone().zone;return!!z&&Math.hypot(p.x-z.x,p.z-z.z)>z.r};\nfunction ally(a,dt){const p=chief(a),s=a.slot??0,d=Math.hypot(p.x-a.x,p.z-a.z);if(d>95&&!auGaz(p)||")
c('trio.js',"/** Who goes to whom: every fallen one gets the closest partner whose hands are free. */","""/** Somebody who lies in the gas: he goes there only if he can come back alive. */
const GAZ=[2,4,7,11,16,20],creux=f=>hyp(f.x-G.zone.x,f.z-G.zone.z)-G.zone.r,sur=(b,f)=>{const p=creux(f);return p<1||GAZ[Math.min(5,G.phase)]*(p/2.6+6-(b.fait??0))<b.a.hp-25};
/** Who goes to whom: every fallen one gets the closest partner whose hands are free. */""")
c('trio.js',"for(const b of V)if(b.but?.k==='releve'&&!F.some(f=>f.moi===b.but.moi&&f.h===b.but.h&&f.b===b.but.b)){b.but=null;b.fait=0}","for(const b of V)if(b.but?.k==='releve'&&(!sur(b,b.but)||!F.some(f=>f.moi===b.but.moi&&f.h===b.but.h&&f.b===b.but.b))){b.but=null;b.fait=0}")
c('trio.js',"if(b.but?.k==='releve')continue;const e=hyp(b.a.x-f.x,b.a.z-f.z);","if(b.but?.k==='releve'||!sur(b,f))continue;const e=hyp(b.a.x-f.x,b.a.z-f.z);")
c('trio.js',"const API={chef:()=>chef(),pair,mate};","const API={chef:()=>chef(),pair,mate,ose:a=>{const b=de(a)?.but;return b?.k==='releve'&&creux(b)>-2}};")
# ---------- 2. The length of the match ----------
c('humains.js',"n=clamp(.5+.45*S.pace,.5,.95)","n=clamp(.34+.62*S.pace,.38,.95)")
c('humains.js',"*(1+clamp((a.h_dure??0)-3,0,4)*.15),.03,.9)}","*(1+clamp((a.h_dure??0)-3,0,4)*.15)*(S.arene?1:clamp(.5+.8*S.pace,.55,1)),.03,.9)}")
# ---------- 3. The river is a way too: a few metres of swimming instead of a detour of four hundred metres ----------
c('ia.js',"pain=new Uint8Array(N*N),bar=new Uint8Array(N*N),wall=new Uint8Array(N*N),","pain=new Uint8Array(N*N),bar=new Uint8Array(N*N),wall=new Uint8Array(N*N),/* deep water: 1; and 2 where a bank is close enough to swim across */eau=new Uint8Array(N*N),")
c('ia.js',"if(W.terrain(x,z)<-.7&&W.floor(x,z,200)<.5)wall[i]=1;","if(W.terrain(x,z)<-.7&&W.floor(x,z,200)<.5)wall[i]=eau[i]=1;")
c('ia.js',"if(e.hi>g+.55&&e.lo<g+1.5)wall[ix(x,z)]=1}}\n","if(e.hi>g+.55&&e.lo<g+1.5){wall[ix(x,z)]=1;eau[ix(x,z)]=0}}}\n")
c('ia.js',"barre=bar.slice()}\n","barre=bar.slice();/* the river: eight squares wide at the most between two banks where one goes everywhere */{let L=[];const vu=new Uint8Array(N*N);for(let i=N;i<N*N-N;i++)if(main[i]===1){vu[i]=1;for(const o of[1,-1,N,-N])if(eau[i+o]){L.push(i);break}}for(let k=0;k<5;k++){const M=[];for(const i of L)for(const o of[1,-1,N,-N]){const j=i+o;if(j>=0&&j<N*N&&eau[j]&&!vu[j]){vu[j]=1;eau[j]=2;M.push(j)}}L=M}}}\n")
c('ia.js',"a.path=B?[...A,...B]:way(","a.path=B?Object.assign([...A,...B],{gue:A.gue||B.gue}):way(")
c('ia.js',"/** The way from one place to another: a list of points, or null. */\nfunction way(x0,z0,x1,z1,most=14000,a){","/** In or out of the water: only where the bank is low. */\nconst berge=(i,j)=>Math.abs(Math.max(0,W.terrain(X(i),Z(i)))-Math.max(0,W.terrain(X(j),Z(j))))<1.3;\n/** The way from one place to another: a list of points, or null. */\nfunction way(x0,z0,x1,z1,most=14000,a){const nage=main&&main===whole&&!!a&&a.kind!=='chien'&&!(a.size>1.35);let mouille=false;")
c('ia.js',"const j=i+a*N+b;if(!free(j)||!pass(i,a*N,b))continue;const g=gs[i]+(a&&b?1.414:1)+pain[j];","const j=i+a*N+b,e_=nage&&eau[j]===2&&!(a&&b);if(!free(j)&&!e_||!(e_||eau[i]===2?!(a&&b)&&berge(i,j):pass(i,a*N,b)))continue;const g=gs[i]+(a&&b?1.414:1)+pain[j]+(e_?3.5:0);")
c('ia.js',"for(let i=best;i>=0;i=from[i])P.push(i);P.reverse();","for(let i=best;i>=0;i=from[i]){P.push(i);if(eau[i])mouille=true}P.reverse();")
c('ia.js',"k=j}if(best===e)o.push([x1,z1]);return o}","k=j}if(best===e)o.push([x1,z1]);if(mouille)o.gue=1;return o}")
c('nage.js'," if(!(a.riveT>0)){a.riveT=2.5;"," /* his way goes through the river: across, not back to the bank he comes from */if(a.path?.gue&&a.pi<a.path.length){const p=a.path[a.pi],dx=p[0]-a.x,dz=p[1]-a.z,l=Math.hypot(dx,dz)||1;a.wx=dx/l*2.5;a.wz=dz/l*2.5;a.look=Math.atan2(-dx,-dz);a.low=false;a.slip=null;return}\n if(!(a.riveT>0)){a.riveT=2.5;")
# ---------- 4. What lies under a bridge does not close it ----------
c('ia.js',"const g=W.floor(x,z,e.y+1);if(e.hi>g+.55","const g=W.floor(x,z,e.y+1),pont=W.floor(x,z,200);if(pont>g+1&&pont>e.hi-.35)continue;if(e.hi>g+.55")
# ---------- 5. Two big houses whose collision stood half a metre in front of the drawn walls ----------
c('monde.js',"/** Things whose rough box did not follow the picture: one bumps into exactly what one sees. */","""/** Their outer walls, as the file gives them, stand too far out: pulled back onto what one sees. [from this distance, to that one] along x, along z. */
const RECUL={minoterie:[7.85,7.52,7.65,7.47],manufacture:[15.1,14.92,5.02,4.84]};
/** Things whose rough box did not follow the picture: one bumps into exactly what one sees. */""")
c('monde.js',"yield;let o=exact?null:yield*Solid.doux(g.slice(0,n));","{const R=RECUL[a.name];if(R)for(let i=0;i<n;i+=3){if(Math.abs(g[i])>R[0])g[i]=Math.sign(g[i])*R[1];if(Math.abs(g[i+2])>R[2])g[i+2]=Math.sign(g[i+2])*R[3]}}yield;let o=exact?null:yield*Solid.doux(g.slice(0,n));")
# ---------- 6. Friends: what lay on the train of before stayed on the screen of the guests ----------
c('regles.js',"G.items=G.items.filter(i=>!i.on);if(!G.on||G.survie)return;","if(c.net?.on)for(const i of G.items)if(i.on)c.net.taken(i);G.items=G.items.filter(i=>!i.on);if(!G.on||G.survie)return;")
# ---------- 7. The deck of a bridge: thin walls are looked for on the deck, like the squares themselves (iles.js), not down in the valley ----------
c('ia.js',"y=(x,z)=>W.floor(x,z,W.terrain(x,z)+1.5),v=(x,z,h)","y=(x,z)=>W.floor(x,z,200),v=(x,z,h)")
# ---------- 8. Circles a little wider in the middle of the match: the last ones do not all fall in two minutes ----------
c('regles.js',"const PHASES=[[120,60,255,2],[75,55,140,4],[60,45,70,7],[45,35,30,11],[30,30,10,16],[15,45,1.5,20]];","const PHASES=[[120,60,260,2],[80,55,165,4],[75,45,95,7],[60,35,46,11],[35,30,15,16],[15,45,1.5,20]];")
c('regles.js',"AI.S.pace=clamp(.75+(AI.alive()-4-56*Math.max(0,1-Math.max(0,G.t-35)/590))/8,.06,1.15)","AI.S.pace=clamp(.75+(AI.alive()-4-56*Math.max(0,1-Math.max(0,G.t-35)/640))/8,.06,1.15)")
# ---------- 9. The host leaves while the circle closes: the one who goes on had never been told where it closes from, and his match never ended ----------
c('regles.js',"G.tag=G.mate=null;if(G.survie)SV.releve();else if(!G.arene){AI.releve();","G.tag=G.mate=null;if(!G.survie&&!G.arene&&G.closing&&G.next){const k=clamp(1-G.left/PHASES[Math.min(G.phase,5)][1],0,.95),z=G.zone,b=G.next,f=q=>(z[q]-b[q]*k)/(1-k);G.was={x:f('x'),z:f('z'),r:f('r')}}if(G.survie)SV.releve();else if(!G.arene){AI.releve();")
c('regles.js',"const k=clamp(1-G.left/PHASES[G.phase][1],0,1),a=G.was,b=G.next;","const k=clamp(1-G.left/PHASES[G.phase][1],0,1),a=G.was??={...G.zone},b=G.next;")
# ---------- 11. Far from the eyes somebody who runs down a hill gathered the speed of a fall, and died of it when one came close ----------
c('ia.js',"a.y=Math.max(g,a.y+a.vy*dt)}else{if(near&&a.vy<-13","a.y=Math.max(g,a.y+a.vy*dt);if(a.y<=g&&!(near&&a.vy<-13&&dt<.05))a.vy=0}else{if(near&&a.vy<-13")
# ---------- 12. What one picture costs ----------
# a bullet, an eye: only the squares along its way, not the eleven thousand things of the map
c('monde.js',"  for(const e of local?near(ray.origin.x,ray.origin.z):solids)test(e);for(const e of movers)if(e!==skip)test(e);\n","  if(local)for(const e of near(ray.origin.x,ray.origin.z))test(e);else if(petite)for(const e of solids)test(e);else{const o=ray.origin,d=ray.direction,h=Math.sqrt(d.x*d.x+d.z*d.z),pas=h>1e-5?5/h:1e9;let q=1e9;stamp++;for(let t=0;;t+=pas){const s=t<far?t:far,x=o.x+d.x*s,z=o.z+d.z*s,k=Math.floor(x/CELL)*4096+Math.floor(z/CELL);if(k!==q){q=k;const L=grid.get(k);if(L)for(const e of L)if(e.stamp!==stamp){e.stamp=stamp;test(e)}}if(t>=far||x>520&&d.x>0||x<-520&&d.x<0||z>520&&d.z>0||z<-520&&d.z<0)break}}for(const e of movers)if(e!==skip)test(e);\n")
c('monde.js',"const x=k.x[i],y=k.y[i],z=k.z[i],r=k.r*k.s[i],d=Math.hypot(x-cx,y-cy,z-cz);if(d-r>cull||d-r>loin)continue;","const x=k.x[i],y=k.y[i],z=k.z[i],r=k.r*k.s[i],dx=x-cx,dy=y-cy,dz=z-cz,d=Math.sqrt(dx*dx+dy*dy+dz*dz);if(d-r>cull||d-r>loin)continue;")
# what lies on the ground: no copy of the whole list at each picture
c('regles.js',"for(const i of[...G.items]){if(i.k==='arme'||i.f||Math.abs(i.x-p.x)>1.2","for(let n_=G.items.length;n_--;){const i=G.items[n_];if(!i||i.k==='arme'||i.f||Math.abs(i.x-p.x)>1.2")
# the small map: thirty times a second, and its canvas is not made again each time
c('jeu.js',"function chart(){const S=mc.width=mc.height=big?900:phone?220:300,","function chart(){const S=big?900:phone?220:300;if(mc.width!==S)mc.width=mc.height=S;else{mp.setTransform(1,0,0,1,0,0);mp.clearRect(0,0,S,S)}const ")
c('jeu.js',"if(!big||hud>.03||cz.manual||mc.dataset.big!=='1')chart();","if((carteT+=dt)>(big?.03:.031)||cz.manual&&!cz.mesure||mc.dataset.big!==(big?'1':'')){carteT=0;chart()}")
c('jeu.js',"if((hud+=dt)>.08||cz.manual){hud=0;","if((hud+=dt)>.08||cz.manual&&!cz.mesure){hud=0;")
c('jeu.js',"let offered=null,hud=0;","let offered=null,hud=0,carteT=0;")
# the arsenal gets ready behind the menu, never while one plays
c('etabli.js',"await attend(20);if(prete)for(const k of[...CL.atouts,CL.spe]){await brodeDe(k);await attend(30)}","const calme=async()=>{while(window.cz?.BR?.G?.on&&!on)await attend(1200)};await attend(20);if(prete)for(const k of[...CL.atouts,CL.spe]){await calme();await brodeDe(k);await attend(30)}await calme();")
# ---------- 13. The parapets of a slanting bridge took the whole road: they only take their own place ----------
c('ia.js',"m=/^(sapin|arbre|poteau|lampadaire)/.test(e.n)?.5:.75,r=e.r+1.5;","m=/^parapet/.test(e.n)?.5:/^(sapin|arbre|poteau|lampadaire)/.test(e.n)?.5:.75,r=e.r+1.5;")
# a lamp post is its pole, not the box around its arm over the road
c('ia.js',"if(pont>g+1&&pont>e.hi-.35)continue;if(e.hi>g+.55&&e.lo<g+1.5){","if(pont>g+1&&pont>e.hi-.35)continue;if(e.hi>g+.55&&e.lo<g+1.5){if(/^(mat_route|lampadaire)/.test(e.n)){if(Math.hypot(a,q)>1.3)continue}")
# ---------- 14. Three friends: the death of a guest reached the other guest before his last steps, which put him back on his feet there for ever: no tag, nobody could raise him ----------
c('reseau.js',"if(d.remote){d.pend=!!o.p;d.hidden=false;d.up=false;","if(d.remote){d.pend=!!o.p;d.hidden=false;d.up=false;d.mort_=performance.now();")
c('reseau.js'," if(!a.alive||!a.up){a.alive=true;a.dead=0;"," /* the host passes on what was said before he fell */if(!a.alive&&performance.now()-(a.mort_??-9e9)<900)return;\n if(!a.alive||!a.up){a.alive=true;a.dead=0;")
# ---------- 15. The two factory chimneys were hollow: whoever climbed on their base could end up inside, for good ----------
c('monde.js',"g=new Float32Array(c.n*9);let n=0;const t=new T.Triangle;if(!exact)","g=new Float32Array(c.n*9+(a.name==='cheminee'?576:0));let n=0;const t=new T.Triangle;if(a.name==='cheminee')for(const r of[1.5,1.05,.6,.2])for(let k=0;k<8;k++){const u=k*Math.PI/4,w=u+Math.PI/4,A=[Math.cos(u)*r,Math.sin(u)*r],B=[Math.cos(w)*r,Math.sin(w)*r];for(const[p,y]of[[A,1.2],[B,1.2],[B,7],[A,1.2],[B,7],[A,7]]){g[n++]=p[0];g[n++]=y;g[n++]=p[1]}}if(!exact)")
# ---------- 16. The first bullet near a house froze the game up to half a second: the shape that bullets meet (walls, rooms, furniture) was made at that moment. It is made ahead now, two thousandths of a second at a time ----------
c('monde.js',"const solid={};\n","""/** The shapes that bullets meet, for the houses with rooms: made ahead, in the background, never in the middle of a fight. */
async function peaux(){const rien=()=>new Promise(r=>setTimeout(r,14));for(const n of Object.keys(PL.inst)){const a=A[n];if(!a?.plein||a.vue!==undefined)continue;await rien();if(a.vue!==undefined)continue;const L=['near','abri','in','meuble'].flatMap(k=>a.parts[k]??[]).filter(q=>!q.geo&&!CLEAR.test(q.m)),G=(a.parts.meuble??[]).filter(q=>q.geo),M=[];if(!L.length&&!G.length)continue;let t=performance.now();const pause=async()=>{if(performance.now()-t>2){await rien();t=performance.now()}};
 for(const p of G){M.push(soupe(p.geo));await pause()}for(const p of L){const q=new Uint16Array(a.bin,p.p,p.n*4),X=p.w?new Uint32Array(a.bin,p.x,p.i):new Uint16Array(a.bin,p.x,p.i),f=new Float32Array(p.i*3);let k=0;for(let i=0;i<p.i;i++){const j=X[i]*4;f[k++]=q[j]/65535*p.sz[0]+p.mn[0];f[k++]=q[j+2]/65535*p.sz[2]+p.mn[2];f[k++]=-(q[j+1]/65535*p.sz[1]+p.mn[1])}M.push(f);await pause()}
 const f=new Float32Array(M.reduce((s,m)=>s+m.length,0));let k=0;for(const m of M){f.set(m,k);k+=m.length}const g=Solid.doux(f,true);for(;;){const r=g.next();if(r.done){if(a.vue===undefined)a.vue=r.value;break}await pause()}}}
const solid={};
""")
c('monde.js',"let ic=1;","let ic=1;setTimeout(()=>peaux().catch(e=>console.warn('peaux',e)),1200);")
json.dump(L,open(D+'corr.json','w',encoding='utf8'),ensure_ascii=False);print(len(L),'changements')
