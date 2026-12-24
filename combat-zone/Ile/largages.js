// Strategic drops of the Battle Royale: once in each match, one or two zones before the last one, a plane passes over the next circle and lets 5 or 6 parcels go. Each one holds the player's five classes, to take as they are. Here too: the screen where one chooses.
import * as T from 'three';
import {v3} from './monde.js';
import {market} from './magasin.js';
import {armesDe,mots,atoutsDe,NB} from './classes.js';
import {choisir} from './atouts.js';
import {SOL} from './iles.js';
const R=(a,b)=>a+Math.random()*(b-a),VITE=48,LOIN=430,DUREE=90,LV=3,esc=t=>String(t).replace(/[&<>"]/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m]));
const CSS=`
#tescl{position:fixed;inset:0;z-index:4;display:none;pointer-events:auto;font-family:Cz,"Barlow Condensed","Roboto Condensed","Arial Narrow",Arial,sans-serif;font-weight:600;color:#eef1f0;text-shadow:none;background:linear-gradient(180deg,rgba(7,10,12,.92),rgba(7,10,12,.86) 70%,rgba(7,10,12,.34) 81%,rgba(7,10,12,.10))}
body.choixcl #tescl{display:block}body.choixcl :is(#action,#annonce,#mission,#viseur,#carte,#zone,#vivants,#infos,#journal,#touche,#tactile,#cap,#bonus,#medailles,#gain){visibility:hidden!important}
#tescl header{position:absolute;left:56u;right:56u;top:26u;height:62u;display:flex;align-items:center;gap:26u}#tescl h2{margin:0;font-weight:700;font-size:58u;line-height:1;text-transform:uppercase}#tescl h2:before{content:"";display:inline-block;width:10u;height:44u;margin-right:18u;background:var(--ac,#ffb629);vertical-align:-4u}#tescl header p{margin:8u 0 0;font:500 21u/1.2 var(--texte,Inter,Arial);color:#c3ccce}
#tescl .rang{position:absolute;left:56u;right:56u;top:102u;height:694u;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14u}
#tescl .c{position:relative;display:flex;flex-direction:column;min-width:0;height:100%;margin:0;padding:14u 18u 13u;border:1px solid rgba(255,255,255,.17);border-top:5u solid #a55ad8;border-radius:0;background:linear-gradient(180deg,rgba(56,65,70,.90),rgba(17,22,25,.95));color:#eef1f0;font:inherit;text-align:left;cursor:pointer;overflow:hidden}
#tescl .c.vise,#tescl .c:hover{outline:3px solid #fff;outline-offset:-1px;background:linear-gradient(180deg,rgba(82,93,99,.94),rgba(27,34,38,.97))}
#tescl .c>b{display:block;padding-right:52u;font-weight:700;font-size:34u;line-height:1.05;text-transform:uppercase;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#tescl .c kbd{position:absolute;right:14u;top:14u;min-width:34u;padding:2u 0;box-sizing:border-box;background:#e9eef1;color:#12181b;font:700 25u/1.15 Cz,Arial;text-align:center}
#tescl .a{display:block;min-height:0}#tescl .a img{display:block;width:100%;height:160u;margin:2u 0;object-fit:contain;filter:brightness(1.32) drop-shadow(0 6u 8u rgba(0,0,0,.5))}#tescl .a+.a{margin-top:9u;padding-top:7u;border-top:1px solid rgba(255,255,255,.13)}#tescl .a+.a img{height:106u}
#tescl .a i{display:block;font-style:normal;font-weight:700;font-size:27u;line-height:1.1}#tescl .a em{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:4;overflow:hidden;margin-top:3u;font:500 18.5u/1.32 var(--texte,Inter,Arial);color:#b9c4c7}#tescl .a+.a em{-webkit-line-clamp:3}
#tescl .t{display:grid;gap:5u;margin-top:auto;padding-top:9u;border-top:1px solid rgba(255,255,255,.13)}#tescl .t span{display:flex;align-items:center;gap:10u;font-size:21u;line-height:1.1;white-space:nowrap}#tescl .t svg{flex:none;width:25u;height:25u;color:var(--ac,#ffb629)}
#tescl footer{position:absolute;left:56u;right:56u;top:806u;display:flex;gap:30u;font-size:21u;color:#d3dada}#tescl footer kbd{margin-right:9u;padding:1u 9u;background:#e9eef1;color:#12181b;font:700 20u/1.3 Cz,Arial}
#tescl .poi{position:absolute;width:24px;height:24px;margin:-2px 0 0 -2px;pointer-events:none;z-index:9;filter:drop-shadow(0 1px 2px #000)}
@media(max-height:480px){#tescl header{top:8u;height:44u;left:26u;right:26u}#tescl h2{font-size:40u}#tescl h2:before{height:30u}#tescl .rang{top:58u;height:484u;left:26u;right:26u;gap:8u}#tescl .c{padding:8u 10u}#tescl .c>b{font-size:26u}#tescl .c kbd{display:none}#tescl .a img{height:104u}#tescl .a+.a img{height:62u}#tescl .a em{-webkit-line-clamp:3;font-size:15.5u}#tescl .a+.a em{-webkit-line-clamp:2}#tescl .t span{font-size:18u}#tescl footer{top:556u;left:26u;right:26u}#tescl footer button{height:64u;margin:0 0 0 auto;padding:0 40u;border:0;background:#e9eef1;color:#12181b;font:700 26u Cz,Arial}}
`.replace(/(-?\d*\.?\d+)u\b/g,'calc($1*var(--u))');
/** The shop and the screen of the classes have the same keys, pointer and gamepad: only one is open at a time. */
let ecran=null;
export function comptoir(o){const M=market(o),q=()=>ecran?.on?ecran:M;return{get on(){return M.on||!!ecran?.on},open:s=>M.open(s),paint:(...a)=>M.paint(...a),close(){M.close();ecran?.close()},move:(x,y)=>q().move(x,y),click:()=>q().click(),key:n=>q().key(n),turn:d=>q().turn(d)}}
export function largages(c,o){const{W,scene,AI,ARMS,phone,tone,play,puff,body}=c,{G,CH}=o,A=()=>c.compte.a;
// ---------- What is built once, behind the loading of the game ----------
const POOL=(()=>{const g=CH.cloth([.29,.12,.42]),m=new T.MeshStandardMaterial({vertexColors:true,roughness:.85,side:T.DoubleSide}),L=[];for(let i=0;i<8;i++){const a=i*.785;L.push(Math.cos(a)*3.15,3.6,Math.sin(a)*3.15,Math.cos(a)*.35,.6,Math.sin(a)*.25)}const f=new T.BufferGeometry;f.setAttribute('position',new T.Float32BufferAttribute(L,3));
 return Array.from({length:6},()=>{const o=new T.Group,b=W.single('coffre_arme'),v=new T.Mesh(g,m),l=new T.LineSegments(f,CH.lineM);b.scale.setScalar(1.25);b.position.y=-.02;v.position.y=1.6;o.add(b,v,l);o.traverse(m=>{if(m.isMesh)m.castShadow=false});o.visible=false;scene.add(o);return{o,v,l}})})();
/** Once on the ground it is solid, as soon as nobody stands in it: the box of the armoury has the same size. */
const CORPS=W.octree(W.A.caisse_armee),K=1.26;
function dure(q){if(q.e||!CORPS||[AI.player,...AI.actors].some(a=>a.alive&&Math.hypot(a.x-q.x,a.z-q.z)<1.25&&Math.abs(a.y-q.f)<2.4))return;const a=q.m.o.rotation.y;q.e={o:CORPS.o,x:q.x,y:q.f,z:q.z,c:Math.cos(a),s:Math.sin(a),k:K,r:CORPS.r*K,lo:q.f+CORPS.lo*K,hi:q.f+CORPS.hi*K,R:CORPS.r*K+1,n:'caisse_armee'};W.movers.push(q.e)}
function molle(q){const i=q.e?W.movers.indexOf(q.e):-1;if(i>=0)W.movers.splice(i,1);q.e=null}
/** The violet smoke: six tall columns, one single draw. */
const FUM=(()=>{const n=phone?11:20,g=new T.InstancedBufferGeometry,a=[];g.setAttribute('position',new T.Float32BufferAttribute([-.5,-.5,0,.5,-.5,0,.5,.5,0,-.5,.5,0],3));g.setAttribute('uv',new T.Float32BufferAttribute([0,0,1,0,1,1,0,1],2));g.setIndex([0,1,2,0,2,3]);for(let i=0;i<6;i++)for(let k=0;k<n;k++)a.push(i,(k+Math.random()*.7)/n,Math.random());g.setAttribute('a',new T.InstancedBufferAttribute(new Float32Array(a),3));g.instanceCount=6*n;
 const m=new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{map:{value:null},t:{value:0},o:{value:Array.from({length:6},()=>new T.Vector4(0,-900,0,0))}},vertexShader:`attribute vec3 a;uniform vec4 o[6];uniform float t;varying vec2 u;varying float f,d,s;void main(){vec4 O=o[int(a.x+.5)];float k=fract(a.y+t*(.062+.022*a.z)),r=a.z*6.283+t*.16*(a.z-.5);float h=k*sqrt(k);vec3 c=O.xyz+vec3(h*k*10.+sin(t*.5+a.z*40.+k*6.)*1.9*k,.35+h*38.,h*k*4.5+cos(t*.43+a.z*31.+k*5.)*1.9*k);vec4 m=viewMatrix*vec4(c,1.);m.xy+=mat2(cos(r),-sin(r),sin(r),cos(r))*position.xy*(1.1+9.4*k*(1.6-.6*k));u=uv;f=O.w*(1.35-.35*k)*smoothstep(0.,.04,k)*(1.-smoothstep(.45,1.,k));d=-m.z;s=a.z;gl_Position=O.w>0.?projectionMatrix*m:vec4(2.,2.,2.,1.);}`,
  fragmentShader:`uniform sampler2D map;varying vec2 u;varying float f,d,s;void main(){float a=min(1.,texture2D(map,u).a*f*.66)*smoothstep(1.,4.,d);gl_FragColor=vec4(mix(vec3(.27,.12,.40),vec3(.56,.34,.74),clamp(u.y*.75+s*.3,0.,1.)),a);\n#include <colorspace_fragment>\n}`});
 const q=new T.Mesh(g,m);q.frustumCulled=false;q.renderOrder=4;q.visible=false;scene.add(q);return q})();
const VEC=FUM.material.uniforms.o.value;
// ---------- The screen ----------
const E=(()=>{const st=document.createElement('style');st.textContent=CSS;document.head.append(st);const e=document.createElement('div');e.id='tescl';document.body.append(e);let q=null,x=.5,y=.5;
 const L=()=>[...e.querySelectorAll('.c')],vise=k=>L().forEach((b,i)=>b.classList.toggle('vise',i===k)),sous=()=>document.elementFromPoint(x*innerWidth,y*innerHeight)?.closest?.('#tescl button'),point=()=>{const p=e.querySelector('.poi');if(p){p.style.left=x*100+'%';p.style.top=y*100+'%'}};
 const arme=(w,i)=>{const m=mots(w.n,w.set);return`<span class="a"><img src="${c.pic({gun:w.n,set:w.set,camo:w.camo},420,170)}" alt=""><i>${w.n}</i><em>${m.length?m.map(esc).join(' · '):'Sans accessoire'}</em></span>`};
 const act=b=>{if(!b)return;if(b.dataset.ferme)o.shop(null);else prendre(q,+b.dataset.k)};
 e.addEventListener(phone?'click':'pointerdown',v=>{if(!document.pointerLockElement){v.preventDefault();v.stopPropagation();act(v.target.closest('button'))}});
 return{get on(){return!!q},get q(){return q},ouvre(p){q=p;x=.5;y=.42;document.body.classList.add('choixcl');e.innerHTML=`<header><h2>Tes classes</h2><p>Prends-en une, telle quelle. La partie continue autour de toi.</p></header><div class="rang">${A().classes.map((cl,i)=>`<button class="c" data-k="${i}"><b>${esc(cl.nom)}</b>${phone?'':`<kbd>${i+1}</kbd>`}${armesDe(cl).map(arme).join('')}<span class="t">${atoutsDe(cl)}</span></button>`).join('')}</div><footer>${phone?'<button data-ferme="1">Refermer</button>':`<span><kbd>1</kbd>à<kbd style="margin-left:9px">5</kbd>ou un clic : prendre la classe</span><span><kbd>${c.keyName('KeyE')}</kbd>ou<kbd style="margin-left:9px">Échap</kbd>refermer</span>`}</footer>${phone?'':'<svg class="poi" viewBox="0 0 24 24"><path d="M3 2l17 9-7.500 2L9 20z" fill="#fff" stroke="#12181b" stroke-width="1.300"/></svg>'}`;point();vise(phone?-1:2)},
  close(){if(!q)return;q=null;document.body.classList.remove('choixcl');e.innerHTML=''},
  move(dx,dy){if(!q||phone)return;x=Math.max(0,Math.min(1,x+dx/innerWidth));y=Math.max(0,Math.min(1,y+dy/innerHeight));point();const b=sous();vise(b?.dataset.k?+b.dataset.k:-1)},click(){act(sous())},key(n){if(q&&n>=1&&n<=NB)prendre(q,n-1)},
  turn(d){if(!q)return;const l=L(),k=(l.findIndex(b=>b.classList.contains('vise'))+d+l.length)%l.length,r=l[k].getBoundingClientRect();x=(r.left+r.width/2)/innerWidth;y=(r.top+r.height*.45)/innerHeight;point();vise(k);tone(1450,.04,.03)}}})();ecran=E;
// ---------- Where they land ----------
const RAIL=W.PL.rail?.voie??[],cap=body.clone();
/** Dry, flat, where one can walk, away from the rails: looked at first, it costs nothing. */
function bonne(x,z){const j=AI.ix(x,z),y=W.terrain(x,z);if(y<1.4||!AI.free(j)||!AI.linked(j)||![[2,0],[-2,0],[0,2],[0,-2]].every(([u,w])=>AI.free(AI.ix(x+u,z+w)))||RAIL.some(p=>Math.abs(p[0]-x)<6&&Math.abs(p[1]+z)<6))return false;for(let i=0;i<8;i++){const a=i*Math.PI/4;if(Math.abs(W.terrain(x+Math.cos(a)*1.7,z+Math.sin(a)*1.7)-y)>.5)return false}return true}
/** Nothing above, nothing beside: never on a roof or in a house. */
function libre(x,z){const y=W.terrain(x,z);if(AI.HOMES.some(h=>h.in?.(x,z)))return false;for(let i=0;i<7;i++){const a=i*1.047,r=i?1.5:0,X=x+Math.cos(a)*r,Z=z+Math.sin(a)*r;if(W.under(X,y+90,Z,110)>W.terrain(X,Z)+.4)return false}cap.radius=.55;cap.start.set(x,y+.75,z);cap.end.set(x,y+1.5,z);return!W.touch(cap)}
/** n places in the circle z, far from each other; a circle too narrow or too built up is left a little, never the zone of now. */
function places(z,n,Z=G.zone){let best=[];for(const k of[.92,1.3,1.8,2.6]){const C=[],r=z.r*k;for(let i=0;i<320;i++){const a=R(0,6.283),d=Math.sqrt(Math.random())*r,x=z.x+Math.cos(a)*d,q=z.z+Math.sin(a)*d;if(Math.hypot(x-Z.x,q-Z.z)<Math.max(Z.r-3,z.r)&&bonne(x,q))C.push([x,q])}
  for(let e=Math.max(6,z.r*.62);e>=Math.max(3.6,z.r/3);e*=.88){const L=[];for(const p of C){if(L.length>=n)break;if(L.every(o=>Math.hypot(o[0]-p[0],o[1]-p[1])>=e)&&(p[2]??=libre(p[0],p[1])))L.push(p)}if(L.length>best.length)best=L;if(L.length>=n)break}
  if(best.length>=5)break}return best.map(p=>[p[0],p[1]])}
// ---------- The flight and the fall ----------
let S=null,zone=0,fait=false,attente=0,serie=0,ouie=false,redit=0;const net=()=>c.net?.on?c.net:null,chef=()=>!net()?.guest;
function lance(z=G.next??G.zone){fait=true;const n=Math.random()<.5?5:6;let L=places(z,n);if(L.length<4)L=places(G.zone,n);if(!L.length)return null;const a=R(0,6.283),d=[Math.cos(a),Math.sin(a)];L.sort((p,q)=>p[0]*d[0]+p[1]*d[1]-q[0]*d[0]-q[1]*d[1]);arrive({i:Date.now()%1e6+'_'+ ++serie,c:[z.x,z.z],d,L,t:0});dis();return S}
const f2=v=>Math.round(v*100)/100,dis=()=>{redit=4;if(S&&net()&&chef())net().send({k:'strat',i:S.i,c:S.c.map(f2),d:S.d,L:S.L.map(q=>[f2(q.x),f2(q.z)]),t:f2(S.t),o:S.L.map(q=>f2(q.ouvert))})};
/** Everything follows from the hour of the plane: the pages of the friends see the same thing, and so does one who comes late. */
function arrive(e){vide();const n=e.L.length,tc=LOIN/VITE,y=SOL.ciel-6;S={i:e.i,t:e.t,c:e.c,d:e.d,dit:e.t>20,L:e.L.map(([x,z],k)=>{const r=tc+(k-(n-1)/2)*.62-.3,s=(r-tc)*VITE,f=Math.max(W.terrain(x,z),W.under(x,W.terrain(x,z)+.6,z,2));return{k,x,z,f,r,T:(y-f)/11.4+k*1.35,x0:e.c[0]+e.d[0]*s,y0:y,z0:e.c[1]+e.d[1]*s,p:v3(x,y,z),a:k*1.7,land:false,fold:0,ouvert:e.o?.[k]??0,deja:false,fini:false,e:null,par:null,parT:0,m:POOL[k]}})};FUM.material.uniforms.map.value??=c.feu().smokeT[1];
 if(e.t<tc+16){const p=c.avion;p.d.set(e.d[0],0,e.d[1]);p.p.set(e.c[0]+e.d[0]*(e.t*VITE-LOIN),SOL.ciel,e.c[1]+e.d[1]*(e.t*VITE-LOIN));p.o.rotation.y=Math.atan2(-p.d.x,-p.d.z);p.o.visible=true;S.vol=true}}
function recu(e){if(G.survie||G.arene||!Array.isArray(e.L)||!e.L.length)return;fait=true;if(S?.i!==e.i)arrive({...e,L:e.L.slice(0,6)});else{if(Math.abs(S.t-e.t)>1.5)S.t=e.t;S.L.forEach((q,k)=>{if(e.o?.[k]&&!q.ouvert)q.ouvert=e.o[k]})}}
const premier=q=>{if(!q.ouvert)q.ouvert=Math.max(.1,S.t);if(net())net().send({k:'stratpris',i:S.i,q:q.k})};
function tombe(q,dt){const s=S.t-q.r,u=s/q.T,{o:b,v,l}=q.m;if(s<0||q.fini)return;
 if(u<1){const w=1-(1-u)**1.7,k=Math.min(1,s/.9),h=1-u;q.p.set(q.x0+(q.x-q.x0)*w+Math.sin(s*.9+q.a)*1.7*h,q.y0+(q.f-q.y0)*(1-(1-u)**1.18),q.z0+(q.z-q.z0)*w+Math.cos(s*.8+q.a)*1.7*h);b.rotation.set(Math.sin(s*1.25+q.a)*.10,q.a+s*.12,Math.cos(s*1.1+q.a)*.10);v.visible=l.visible=true;v.position.set(0,1.6,0);v.scale.setScalar(.08+.92*k*k)}
 else{if(!q.land){q.land=true;q.p.set(q.x,q.f,q.z);b.rotation.set(0,q.a+q.T*.12,0);l.visible=false;if(S.t-q.r-q.T<1){q.fold=1.6;c.sound('pas1',q.p,2.6,.42);for(let i=0;i<9;i++)puff(v3(q.x,q.f+.2,q.z),v3(R(-2.8,2.8),1,R(-2.8,2.8)),.9,1.9,0x9c8f78)}else v.visible=false}
  if(q.fold>0){q.fold-=dt;const k=Math.max(0,q.fold/1.6);v.scale.set(1+(1-k)*.25,Math.max(.03,k*k),1+(1-k)*.25);v.position.set((1-k)*2.6,1.6*k-1.42*(1-k)+.02,(1-k)*.8)}else if(S.t-q.r-q.T>40)v.visible=false;
  if(!q.e)dure(q);if(q.ouvert&&S.t-q.ouvert>DUREE){q.fini=true;molle(q);if(E.q===q)o.shop(null)}}
 b.position.copy(q.p)}
function tick(dt){if(!G.on||G.survie||G.arene)return;
 if(!S&&!fait&&zone&&chef()&&G.phase>=zone&&G.phase<5&&!G.end&&(attente+=dt)>1.5)lance();
 if(!S)return;S.t+=dt;if(!S.dit&&S.t>1.2){S.dit=true;o.say(`LARGAGES STRATÉGIQUES : ${S.L.length} colis tombent, tes\u00a0classes\u00a0sont\u00a0dedans`,7);tone(392,.16,.35);setTimeout(()=>tone(523,.16,.35),190);setTimeout(()=>tone(784,.16,.7),380)}
 if(S.vol&&(!c.avion.o.visible||S.t>40)){S.vol=false}
 for(const q of S.L)tombe(q,dt);if(E.on){const p=body.start,q=E.q;if(G.dead||c.mode!=='sol'||Math.hypot(p.x-q.x,p.z-q.z)>3.8)o.shop(null)}
 if(net()&&chef()&&(redit-=dt)<0&&!S.L.every(q=>q.fini))dis()}
/** What is seen: nothing of it during a film. */
function draw(dt,film){const on=!!S&&!film;let k=0,n=0;FUM.visible=false;if(!S)return;FUM.material.uniforms.t.value+=dt;for(const q of S.L){const s=S.t-q.r,vu=on&&s>=0&&!q.fini;q.m.o.visible=vu;const w=VEC[k++];if(vu){const f=q.ouvert?Math.min(1,Math.max(0,DUREE-S.t+q.ouvert)/5):1;w.set(q.p.x+(q.land?.4:0),q.p.y+(q.land?.4:.8),q.p.z+(q.land?.3:0),Math.min(1,s/2.5)*f);n++}else w.w=0}for(;k<6;k++)VEC[k].w=0;FUM.visible=n>0}
/** One sign each on the maps, from the moment the plane is announced. */
function chart(mp,u,big,yaw){if(!S?.dit)return;for(const q of S.L){if(q.fini)continue;const a=(big?9:9.5)*W.ic,C=q.deja?'#6d6872':'#7527ad';mp.save();mp.translate(u(q.x),u(q.z));mp.rotate(big?0:-yaw);if(!q.land){const k=(S.t*.8+q.k*.17)%1;mp.strokeStyle=`rgba(226,190,255,${1-k})`;mp.lineWidth=2.4*W.ic;mp.beginPath();mp.arc(0,0,a*(1+k*1.5),0,7);mp.stroke()}mp.fillStyle=q.deja?'#b9b6bd':'#fff';mp.strokeStyle=C;mp.lineWidth=1.7*W.ic;mp.fillRect(-a,-a,2*a,2*a);mp.strokeRect(-a,-a,2*a,2*a);mp.fillStyle=C;mp.beginPath();mp.arc(0,-a*.10,a*.66,Math.PI,0);mp.closePath();mp.fill();mp.beginPath();mp.moveTo(-a*.6,-a*.06);mp.lineTo(-a*.16,a*.46);mp.moveTo(a*.6,-a*.06);mp.lineTo(a*.16,a*.46);mp.lineWidth=1.2*W.ic;mp.stroke();mp.fillRect(-a*.24,a*.36,a*.48,a*.36);mp.restore()}}
// ---------- What the player does ----------
function offer(){if(!S)return null;const p=body.start,y=o.feet();let b=null,d=2.5;for(const q of S.L)if(q.land&&!q.fini){const e=Math.hypot(q.x-p.x,q.z-p.z);if(e<d&&Math.abs(q.f-y)<1.7){d=e;b=q}}if(!b)return null;if(!b.deja)return{t:'Ouvrir le largage stratégique',o:b,f:()=>{G.shop=[b.x,-b.z];E.ouvre(b);play('pompe',.7,.6);tone(523,.10,.4)}};return G.items.some(i=>i.k==='arme'&&!i.f&&Math.hypot(i.x-p.x,i.z-p.z)<1.9&&Math.abs(i.y-y)<1.3)?null:{t:'Déjà pris',o:b,f(){tone(160,.15,.15)}}}
/** The whole class, as it is in the menu: both weapons with their accessories and paint, everything full. What one had stays on the ground. */
function prendre(q,k){const cl=A().classes?.[k];if(!cl||!q||!S||q.deja||q.fini||G.dead||c.mode!=='sol')return;o.shop(null);q.deja=true;premier(q);const p=body.start,y=o.feet(),dx=p.x-q.x,dz=p.z-q.z,l=Math.hypot(dx,dz)||1;
 [0,1].forEach(i=>{const s=i?.6:-.6,x=p.x+dx/l*.75-dz/l*s,z=p.z+dz/l*.75+dx/l*s;o.jette(i,x,W.under(x,y+.7,z,3),z)});
 const L=armesDe(cl).map(w=>{const a=ARMS.findIndex(a=>a.n===w.n);c.fit(ARMS[a],w.set);return{k:'arme',a,lv:LV,set:{...w.set},n:ARMS[a].size,ca:w.camo}});for(const g of L){const n=ARMS[g.a].cal;G.bag[n]=Math.max(G.bag[n],o.capB(n))}o.put(1,L[1]);o.put(0,L[0]);
 G.vest=3;G.armor=Math.max(G.armor,o.capA());G.plates=Math.max(G.plates,o.capP());G.kits=Math.max(G.kits,Math.min(o.capK(),G.kits+1));choisir(cl.atouts);c.event('caisses');play('recharge0',.7);tone(784,.10,.5);setTimeout(()=>tone(1175,.08,.8),110);o.say('CLASSE '+cl.nom.toUpperCase(),2)}
/** The paint of a weapon held: the one of the class it came with, else the player's own. */
function teinte(a,s){if(!a||a.none)return;if(s?.ca){if(!a.fo)c.paint(a,s.ca);a.o.userData.ca=1}else if(a.o.userData.ca){a.o.userData.ca=0;c.paint(a,c.mine(a.n).camo)}}
// ---------- What the others do ----------
const vers=q=>AI.actors.reduce((n,a)=>n+(a.alive&&a.i_lar?.q===q?1:0),0),meneur=a=>a.owner?.alive?a.owner:AI.player,dist=(a,b)=>Math.hypot(a.x-b.x,a.z-b.z);
const lache=a=>{const q=a.i_lar?.q;if(q){if(q.par===a)q.par=null;(a.i_vus??=[]).push(q)}a.i_lar=null;a.path=null;a.low=false};
/** The closest parcel that not too many already want. The timid ones let it go. */
function choix(a){const z=G.next??G.zone;let b=null,s=1e9;for(const q of S.L){if(q.fini||S.t<q.r+2||a.i_vus?.includes(q))continue;const d=dist(a,q),n=vers(q);if(n>=3+(q.k&1)||d>(a.ally?30:105)||a.ally&&dist(meneur(a),q)>24||dist(q,z)>z.r+8)continue;const k=d+n*22+R(0,14);if(k<s){s=k;b=q}}if(b&&!a.ally&&Math.random()>(a.arm?.45:.6)+.5*(a.brave??.5)){(a.i_vus??=[]).push(b);return null}return b}
/** Each has his own place around it, r metres away. True once there. */
function va(a,m,r,dt){const q=m.q;if(!m.ou){for(let i=0;i<16&&!m.ou;i++){const g=m.g+(i%2?1:-1)*i*.3,x=q.x+Math.cos(g)*r,z=q.z+Math.sin(g)*r,j=AI.ix(x,z);if(AI.free(j)&&AI.linked(j)&&(r<2||AI.actors.every(b=>b===a||!b.alive||!b.i_lar?.ou||Math.hypot(b.i_lar.ou[0]-x,b.i_lar.ou[1]-z)>3)))m.ou=[x,z]}m.ou??=[q.x+Math.cos(m.g)*r,q.z+Math.sin(m.g)*r];a.path=null}
 const l=Math.hypot(m.ou[0]-a.x,m.ou[1]-a.z);if(l<(r<2?.5:.9)){a.path=null;a.wx=a.wz=0;return true}if(l<3&&r<2)AI.go(a,...m.ou,2.6,dt,.3);else{if(!a.path&&!a.asked)AI.travel(a,...m.ou);AI.follow(a,l>12?5:4.2,dt)}if(a.wx||a.wz)a.look=Math.atan2(-a.wx,-a.wz);return false}
/** Told by ia.js for each one who has nobody in front of him: true while he is busy with a parcel. Those who still have no weapon come for one. */
AI.S.colis=(a,dt)=>{let m=a.i_lar;if(!S||a.nage||a.duel){if(m)lache(a);return false}
 if(!m){if((a.i_larT=(a.i_larT??R(0,1.5))-dt)>0||a.inside||/entrer|sortir/.test(a.state))return false;a.i_larT=R(.8,1.8);const q=choix(a);if(!q)return false;m=a.i_lar={q,e:'va',t:0,p:0,g:Math.atan2(a.z-q.z,a.x-q.x)+R(-.7,.7),ou:null};a.path=a.home=null;a.state='libre'}
 const q=m.q,z=G.next??G.zone;m.t+=dt;if(q.fini||m.t>(m.fin??55)||dist(q,z)>z.r+.5&&(G.closing?dist(q,G.zone)>G.zone.r-4:G.left<3)||a.ally&&dist(meneur(a),q)>34){lache(a);return false}
 // One at a time beside it; the others wait further, each on his side.
 if(m.e==='va'){if(q.land&&dist(a,q)<13&&(!q.par||q.par===a||!q.par.alive||S.t-q.parT>4)){q.par=a;q.parT=S.t;m.e='prend';m.ou=null}else{if(va(a,m,5.5+(a.id%3)*1.6,dt)){a.look=Math.atan2(q.x-a.x,q.z-a.z)+Math.sin(S.t*.8+a.id)*1.1;a.low=(a.brave??.5)<.4}return true}}
 if(m.e==='prend'){q.parT=S.t;if(va(a,m,1.3,dt)){a.look=Math.atan2(a.x-q.x,a.z-q.z);a.low=true;if((m.p+=dt)>1.5){a.low=false;prise(a,q);q.par=null;Object.assign(m,{e:'garde',t:0,fin:a.ally?2:R(9,20),ou:null,g:m.g+R(-.8,.8)})}}return true}
 if(va(a,m,6+(a.id%4)*1.4,dt)){a.look=Math.atan2(q.x-a.x,q.z-a.z)+Math.sin(S.t*.6+a.id*2)*1.2;a.low=(a.brave??.5)<.45}return true};
/** He leaves with something better. */
function prise(a,q){premier(q);const old=a.arm&&{k:'arme',a:a.arm.i,lv:Math.round(a.lv??0),n:ARMS[a.arm.i].size,used:1},L=[0,1,6,8,9,10,12,13,14,2],i=L[Math.random()*L.length|0];AI.arm(a,i);a.lv=LV;a.set=o.tenue(i,LV);a.armor=100;a.hp=Math.max(100,a.hp);S.bots=(S.bots??0)+1;const x=a.x+(a.x-q.x)*.4,z=a.z+(a.z-q.z)*.4;if(old&&!a.ally&&!a.arm.obus)o.pose(old,x,W.under(x,a.y+.7,z,3),z);c.sound('pompe',q.p,.5,.6);c.sound('recharge0',q.p,.5,1.2)}
// ---------- Before, after ----------
/** The pictures of the classes and the paint of their weapons, made before the match rather than when the screen opens. */
function prepare(){const L=(A().classes??[]).flatMap(armesDe);try{for(const w of L)c.pic({gun:w.n,set:w.set,camo:w.camo},420,170);const g=c.gl,P=L.filter(w=>w.camo!=='usine');if(!g?.compile||!P.length)return;const r=new T.WebGLRenderTarget(8,8),old=g.getRenderTarget();g.setRenderTarget(phone?null:r);for(const w of P){const a=ARMS.find(a=>a.n===w.n);c.paint(a,w.camo);g.compile(a.o,c.camera,scene);c.paint(a,c.mine(a.n).camo)}g.setRenderTarget(old);r.dispose()}catch(e){console.warn('classes',e)}}
function vide(){if(S?.vol)c.avion.o.visible=false;for(const q of S?.L??[])molle(q);S=null;FUM.visible=false;for(const w of VEC)w.w=0;for(const m of POOL)m.o.visible=false}
function debut(){vide();fait=false;attente=0;zone=G.survie||G.arene?0:3+(Math.random()<.5?1:0);if(!ouie&&c.net?.listen){ouie=true;c.net.listen('strat',recu);c.net.listen('stratpris',e=>{const q=S?.i===e.i&&S.L[e.q];if(q&&!q.ouvert){q.ouvert=Math.max(.1,S.t);c.sound('pompe',q.p,.5,.6)}})}if(!G.survie)prepare()}
function stop(){vide();fait=true;zone=0;E.close();choisir(A().atouts);for(const a of ARMS)if(a.o.userData.ca)teinte(a)}
return{tick,draw,chart,offer,teinte,debut,stop,lance,places,prendre,E,FUM,POOL,get S(){return S},get zone(){return zone},set zone(v){zone=v}}}
