// Against the dead: the forge. A furnace fed by the generator, an anvil, a hammer: the weapon in hand goes in, comes out stronger, and it shows on its steel.
import * as T from 'three';
import {v3} from './monde.js';
import {balises,rond,pose,lieu,lueur,halo} from './explosif.js';
const R=(a,b)=>a+Math.random()*(b-a),clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ease=k=>k*k*(3-2*k),ramp=(t,a,b)=>ease(clamp((t-a)/(b-a)));
/** Price, damage, magazine of each step. The heavy launchers have their own figures. */
export const PRIX=[5000,15000,40000],FORCE=[1,1.75,3.2,6],PLUS=[1,1.25,1.5,2],LOURD=[1,1.35,1.8,2.4];
const NOMS=['Acier gravé','Acier bleui au feu','Or usé'],MOTS=['Acier retaillé et gravé à la main.','Trempé trois fois : le feu a laissé ses couleurs sur le métal.','La dernière passe : plaquée or, déjà usée par le combat.'];
/** What the forge changes in the figures of a weapon, called each time it is put together. */
export const plus=a=>{const n=a.fo??0;if(a.obus){a.size=a.base.size;a.load*=1-.11*n}else if(n)a.size=Math.round(a.size*PLUS[n])};
// ---------- The steel ----------
const N=512,wave=(x,y,s)=>{const f=(i,j)=>{const v=Math.sin(i*127.1+j*311.7+s*74.7)*43758.5453;return v-Math.floor(v)},X=Math.floor(x),Y=Math.floor(y),u=x-X,v=y-Y,a=u*u*(3-2*u),b=v*v*(3-2*v);return(f(X,Y)*(1-a)+f(X+1,Y)*a)*(1-b)+(f(X,Y+1)*(1-a)+f(X+1,Y+1)*a)*b};
/** Hand engraving: scrolls and leaves cut with a burin, over fine hatching. Red: the cut lines. Green: scratches. Blue: slow clouds, for the colours of the fire and the wear. */
let cut=null;function gravure(){if(cut)return cut;const e=document.createElement('canvas');e.width=e.height=N;const p=e.getContext('2d');p.fillStyle='#000';p.fillRect(0,0,N,N);p.lineCap='round';const wrap=f=>{for(const x of[-N,0,N])for(const y of[-N,0,N]){p.save();p.translate(x,y);f();p.restore()}};
 const scroll=(x,y,r,a,s)=>{p.beginPath();for(let i=0;i<=46;i++){const k=i/46,g=a+s*k*8.2,q=r*(1-k*.93),X=x+Math.cos(g)*q,Y=y+Math.sin(g)*q;i?p.lineTo(X,Y):p.moveTo(X,Y)}p.stroke();for(let i=0;i<7;i++){const k=i/8,g=a+s*k*8.2,q=r*(1-k*.93),X=x+Math.cos(g)*q,Y=y+Math.sin(g)*q,l=r*.30*(1-k*.6),d=g+s*.5;p.beginPath();p.moveTo(X,Y);p.quadraticCurveTo(X+Math.cos(d+.5)*l*.7,Y+Math.sin(d+.5)*l*.7,X+Math.cos(d)*l,Y+Math.sin(d)*l);p.quadraticCurveTo(X+Math.cos(d-.5)*l*.6,Y+Math.sin(d-.5)*l*.6,X,Y);p.stroke()}};
 p.strokeStyle='rgb(46,0,0)';p.lineWidth=1;for(let i=-N;i<N*2;i+=7){p.beginPath();p.moveTo(i,0);p.lineTo(i+N,N);p.stroke()}
 for(let j=0;j<4;j++)for(let i=0;i<4;i++){const x=(i+.5+(j%2)*.5)*N/4,y=(j+.5)*N/4,s=(i+j)%2?1:-1,a=(i*2.1+j*1.3)%6.28;p.strokeStyle='#000';p.lineWidth=9;wrap(()=>scroll(x,y,N*.105,a,s));p.strokeStyle='rgb(255,0,0)';p.lineWidth=3.4;wrap(()=>scroll(x,y,N*.105,a,s))}
 const im=p.getImageData(0,0,N,N),d=im.data;for(let y=0;y<N;y++)for(let x=0;x<N;x++){const i=(y*N+x)*4,b=(k,s)=>{const w=N/k;return wave(x/w,y/w,s)};d[i+1]=0;const u=x/N,v=y/N,sm=(f)=>f(u,v)*(1-u)*(1-v)+f(u-1,v)*u*(1-v)+f(u,v-1)*(1-u)*v+f(u-1,v-1)*u*v;d[i+2]=255*(.65*sm((a,b)=>wave(a*5+20,b*5+20,3))+.35*sm((a,b)=>wave(a*17+40,b*17+40,8)))}p.putImageData(im,0,0);
 p.globalCompositeOperation='lighter';let r=7;const n=()=>(r=r*16807%2147483647)/2147483647;for(let i=0;i<260;i++){const x=n()*N,y=n()*N,a=n()<.7?.5+n()*.5:n()*6.28,l=10+n()*60;p.strokeStyle=`rgba(0,255,0,${.15+n()*.6})`;p.lineWidth=.5+n()*1.1;wrap(()=>{p.beginPath();p.moveTo(x,y);p.lineTo(x+Math.cos(a)*l,y+Math.sin(a)*l);p.stroke()})}
 const t=new T.CanvasTexture(e);t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=4;return cut=t}
/** The same material after k passes at the forge. Glass, lights and cartridges are left alone by the caller. */
export function acier(m,k){const n=m.clone(),before=m.onBeforeCompile;n.name=m.name;n.userData={...m.userData,forge:k};n.onBeforeCompile=(s,r)=>{before?.call(m,s,r);s.uniforms.grav={value:gravure()};s.vertexShader='varying vec3 vGp,vGn;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvGp=position;vGn=normal;');
  const look=[`fA=mix(vec3(.050,.051,.052),vec3(.150,.150,.150),l)*(.82+.36*cl);fA=mix(fA,fA*.22,e*.88);fA+=vec3(.16)*sc*.55;fR=mix(.46,.70,e)-sc*.08;fM=.72;`,
   `float z=vGp.z*2.9+(cl-.5)*.62+vGp.y*2.2+.15;float b=fract(z);vec3 st=vec3(.215,.160,.080),br=vec3(.150,.078,.042),vi=vec3(.082,.046,.076),bl=vec3(.040,.056,.092),gr=vec3(.098,.102,.106);vec3 h=mix(st,br,smoothstep(0.,.16,b));h=mix(h,vi,smoothstep(.12,.28,b));h=mix(h,bl,smoothstep(.24,.46,b));h=mix(h,gr,smoothstep(.56,.84,b));h=mix(h,st,smoothstep(.86,1.,b));fA=h*(.45+1.10*l);fA=mix(fA,fA*.18,e*.80);fA+=vec3(.14)*sc*.5;fR=mix(.36,.62,e);fM=.80;`,
   `float wr=smoothstep(.60,.72,cl+l*.10+sc*.06);vec3 g=mix(vec3(.58,.33,.075),vec3(.74,.48,.15),cl)*(.38+.72*l);g=mix(g,vec3(.10,.055,.02),e*.90);g=mix(g,vec3(.105,.10,.095)*(.6+l),wr*.85);g+=vec3(.20,.16,.08)*sc*.5;fA=g;fR=mix(mix(.33,.58,e),.50,wr);fM=mix(.96,.75,wr);`][k-1];
  s.fragmentShader='varying vec3 vGp,vGn;uniform sampler2D grav;float fR,fM;\n'+s.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>
  {vec3 w=pow(abs(normalize(vGn)),vec3(5.));w/=w.x+w.y+w.z;vec3 q=vGp*6.8;vec3 c=texture2D(grav,q.zy).rgb*w.x+texture2D(grav,q.xz).rgb*w.y+texture2D(grav,q.xy).rgb*w.z;float e=c.r,sc=c.g,cl=c.b,l=clamp(dot(diffuseColor.rgb,vec3(.3,.59,.11))*3.2,0.,1.);l=mix(.38,l,.72);vec3 fA;${look}diffuseColor.rgb=fA;}`)
  .replace('#include <roughnessmap_fragment>','#include <roughnessmap_fragment>\nroughnessFactor=mix(roughnessFactor,fR,.80);').replace('#include <metalnessmap_fragment>','#include <metalnessmap_fragment>\nmetalnessFactor=mix(metalnessFactor,fM,.90);')};n.customProgramCacheKey=()=>(m.customProgramCacheKey?.()??'')+'forge'+k;return n}
// ====================================================================================
export function forge(c){
const{W,AI,G,$,scene,body,phone,say,log,tone,puff,ARMS}=c,S={job:null,echo:0,hits:0},mark=balises({W,$,G,c}),on=()=>!!c.CO.S.on,fr=n=>n.toLocaleString('fr-FR'),x_=n=>'×'+String(n).replace('.',',');
const F=pose(c,'forge',2.35,1.05),coal=[],t1=v3(),t2=v3(),t3=v3();
// The fire: coals that burn, a glow in the window and on the ground.
const lit=new T.Group,fire=lueur(0xff7a26,1.15,-.45,.92,-.02),core=lueur(0xffd08a,.55,-.45,.86,-.03),lamp=lueur(0xffc98a,1.2,1.42,2.52,.28),sol=new T.Mesh(new T.PlaneGeometry(4.6,3.2).rotateX(-Math.PI/2),new T.MeshBasicMaterial({map:halo(),color:0xff7a30,blending:T.AdditiveBlending,transparent:true,depthWrite:false,opacity:.34,polygonOffset:true,polygonOffsetFactor:-6}));sol.position.set(-.35,.05,.85);lit.add(fire,core,lamp,sol);F.o.add(lit);
F.near.traverse(m=>{if(m.isMesh&&/charbon|brique/.test(m.material.name)){m.material=m.material.clone();m.material.emissive=new T.Color(/charbon/.test(m.material.name)?0xff4a0c:0xc22a06);m.material.emissiveIntensity=0;coal.push(m.material)}});
const ham=new T.Group;{const h=W.single('marteau_forge');h.traverse(m=>{if(m.isMesh){m.castShadow=true;m.userData.vif=true}});ham.add(h)}scene.add(ham);ham.visible=false;
// ---------- Sparks: short lines that fall and bounce once ----------
const NS=phone?60:130,sp=new T.InstancedMesh(new T.BoxGeometry(.006,.006,1).translate(0,0,-.5),new T.MeshBasicMaterial({color:0xffffff,blending:T.AdditiveBlending,transparent:true,depthWrite:false}),NS),PS=Array.from({length:NS},()=>({t:0,p:v3(),v:v3(),y:0,T:1})),M=new T.Matrix4,Q=new T.Quaternion,E=new T.Euler,col=new T.Color,Z1=v3(0,0,1);let at=0;sp.setColorAt(0,col);sp.count=0;sp.visible=false;sp.frustumCulled=false;scene.add(sp);
const spray=(p,n,v,dir)=>{const y=F.q?F.q.y:p.y-.9;for(let i=0;i<n;i++){const s=PS[at++%NS],a=R(0,6.28),k=R(.3,1);s.p.copy(p);s.v.set(Math.cos(a)*v*k,R(.2,1.15)*v*.8,Math.sin(a)*v*k);if(dir)s.v.addScaledVector(dir,v*.9);s.t=s.T=R(.35,.95);s.y=y}};
function sparks(dt){let n=0;for(const s of PS){if(s.t<=0)continue;s.t-=dt;s.v.y-=8.5*dt;s.p.addScaledVector(s.v,dt);if(s.p.y<s.y+.01&&s.v.y<0){s.p.y=s.y+.01;s.v.y*=-.35;s.v.x*=.6;s.v.z*=.6}const l=s.v.length(),k=clamp(s.t/s.T);Q.setFromUnitVectors(Z1,t1.copy(s.v).divideScalar(l||1));sp.setMatrixAt(n,M.compose(s.p,Q,t2.set(1+k*.6,1+k*.6,clamp(l*.028,.012,.13))));sp.setColorAt(n,col.setRGB(3.4*k+.5,1.9*k*k+.10,.75*k*k*k));n++}sp.count=n;sp.visible=n>0;if(n){sp.instanceMatrix.needsUpdate=true;sp.instanceColor.needsUpdate=true}}
// ---------- The scene ----------
const HITS=[.545,.615,.685,.755,.825],OUT=.90,DUR=5.6;
/** The weapon alone, that can be made red hot. */
function piece(i){const g=new T.Group,h=[];for(const[a,m,x]of c.build(i).L){const q=new T.Mesh(a,[].concat(m).map(m=>{if(!m.emissive)return m;const n=m.clone();n.onBeforeCompile=m.onBeforeCompile;n.customProgramCacheKey=m.customProgramCacheKey;n.emissive=new T.Color(1,.13,.012);n.emissiveMap=null;n.emissiveIntensity=0;h.push(n);return n})[0]);q.matrixAutoUpdate=false;q.matrix.copy(x);q.castShadow=true;q.userData.vif=true;q.frustumCulled=false;g.add(q)}g.hot=h;scene.add(g);return g}
const kill=g=>{if(!g)return;scene.remove(g);for(const m of g.hot)m.dispose()};
const K=(t,L)=>{let i=0;while(i<L.length-2&&t>L[i+1][0])i++;const k=ease(clamp((t-L[i][0])/(L[i+1][0]-L[i][0])));return L[i].slice(1).map((v,j)=>v+(L[i+1][j+1]-v)*k)};
function run(k){const s=c.held(),a=ARMS[s.a];c.store();const w={a:s.a,set:s.set??a.set,camo:c.camo(a.n)},old=piece({...w,fo:s.fo??0});s.fo=k;const fresh=piece({...w,fo:k});fresh.visible=false;S.hits=0;c.shop(null);c.hide();const b=G.busy={k:'forge',t:DUR,T:DUR,m:'La forge travaille…',at:[body.start.x,body.start.z],f:()=>end()};S.job={b,s,k,old,fresh,cur:G.cur,step:0};if(c.net?.on)c.net.send({k:'explo',a:'forge'})}
/** The weapon goes back to the hands, whatever has happened. */
function end(){const J=S.job;if(!J)return;S.job=null;kill(J.old);kill(J.fresh);ham.visible=false;const a=ARMS[J.s.a],mine=G.slots.includes(J.s);if(mine){a.fo=J.k;if(G.slots[J.cur]===J.s&&!G.dead&&c.arme.none&&G.on)c.equip(J.cur);else c.refit();J.s.n=a.ammo=a.size;say(a.n+' '+'★'.repeat(J.k),2.5);log(NOMS[J.k-1]+' · dégâts '+x_((a.obus?LOURD:FORCE)[J.k]));tone(660,.12,.25);setTimeout(()=>tone(990,.12,.45),130)}}
const hot=(g,h)=>{for(const m of g.hot){m.emissiveIntensity=h*.95}};
function scene_(dt){const J=S.job;if(!J)return;if(G.busy!==J.b){end();return}const t=clamp(1-J.b.t/J.b.T),q=F.q,cam=c.camera;
 // The places it goes through, in the axes of the forge: x, up, z, then turn, roll. The hand is where the eye is.
 t1.set(.16,-.20,-.55).applyQuaternion(cam.quaternion).add(cam.position);const dx=t1.x-q.x,dz=t1.z-q.z,co=Math.cos(q.yaw),si=Math.sin(q.yaw),H=[dx*co-dz*si,t1.y-q.y,dx*si+dz*co,Math.atan2(Math.sin(c.yaw-q.yaw),Math.cos(c.yaw-q.yaw)),0],MOUTH=[-.45,.93,.62,0,0],IN=[-.45,.93,.16,0,0],UP=[.62,1.20,.46,.9,.8],AN=[.95,.868,.32,1.67,1.57];
 const P=K(t,[[0,...H],[.13,...MOUTH],[.20,...IN],[.41,...IN],[.455,...MOUTH],[.49,...UP],[.525,...AN],[.86,...AN],[.93,...UP],[1,...H]]),g=t>.875?J.fresh:J.old;J.old.visible=g===J.old;J.fresh.visible=g===J.fresh;const hitK=HITS.reduce((m,h)=>Math.max(m,t>h&&t<h+.02?1-(t-h)/.02:0),0);
 F.at(P[0],P[1]-hitK*.006,P[2],g.position);g.quaternion.setFromEuler(E.set(0,q.yaw+P[3],P[4],'YXZ'));const h=ramp(t,.22,.40)*(1-ramp(t,.55,.875)*.72)*(1-ramp(t,.868,.885));hot(g,h*(1-.12*Math.sin(t*160)*ramp(t,.4,.5)*0));
 const once=(n,f)=>{if(J.step===n){J.step++;f()}};
 if(t>.16)once(0,()=>{c.play('feu_forge',.8);F.at(-.45,.92,.05,t3);spray(t3,26,1.7)});if(t>.20&&t<.42&&Math.random()<dt*46){F.at(-.45+R(-.12,.12),.90,.06,t3);spray(t3,2,1.1);if(Math.random()<.3)puff(t3,v3(R(-.2,.2),1.1,R(-.2,.2)),.9,.7,0x4a4642)}if(t>.42&&J.step===1)once(1,()=>{c.play('recharge0',.7,.6)});
 // Five blows of the hammer.
 for(let i=0;i<HITS.length;i++)if(t>HITS[i]&&J.step===2+i){J.step++;const w=[-.10,.08,-.04,.14,.02][i];F.at(.95+w,.90,.34,t3);spray(t3,phone?16:30,2.6+i*.15);c.sound('enclume',t3,1.5,1+i*.03);c.shake(.018);puff(t3,v3(0,.3,0),.10,.9,0xffb050,1)}
 {const w=t<HITS[0]?0:t<HITS[1]?1:t<HITS[2]?2:t<HITS[3]?3:4,off=[-.10,.08,-.04,.14,.02],n=HITS.findIndex(h=>h>t),nx=n<0?1:HITS[n],pv=n>0?HITS[n-1]:.50,u=n<0?1:clamp((t-pv)/(nx-pv)),lift=n<0?ramp(t,HITS[4],.88):u<.72?Math.sin(clamp(u/.72)*Math.PI/2):1-((u-.72)/.28)**2,x=n<0?off[4]:off[Math.max(0,n-1)]+(off[n]-off[Math.max(0,n-1)])*ease(u);ham.visible=t>.505&&t<.89;if(ham.visible){F.at(.95+x,.905,.34+.36,ham.position);ham.rotation.set(-Math.PI/2+.10+lift*1.02,q.yaw,0,'YXZ')}}
 if(t>.862&&J.step===7)once(7,()=>{c.play('trempe',.85);F.at(.95,.92,.34,t3);for(let i=0;i<14;i++)puff(t2.copy(t3).add(v3(R(-.35,.35),R(0,.1),R(-.12,.12))),v3(R(-.5,.5),R(.7,1.9),R(-.5,.5)),R(.8,1.5),R(.8,1.5),0xd9dad8)})}
// ---------- Prices and words ----------
const step=()=>c.held()?.fo??0;
function can(k){const n=+k[2],s=c.held();if(!on())return'La forge est froide : démarre le générateur.';if(!s)return'Prends une arme en main.';if((s.fo??0)>=n)return'C’est déjà fait.';if((s.fo??0)<n-1)return'Fais d’abord l’étape d’avant.';return G.cash<PRIX[n-1]?`Il te manque ${fr(PRIX[n-1]-G.cash)} $.`:''}
const isF=k=>/^fo[123]$/.test(k),price=k=>isF(k)?PRIX[+k[2]-1]:0,say_=(a,n)=>a.obus?`Dégâts ${x_(LOURD[n])} · recharge ${Math.round(11*n)} % plus courte`:`Dégâts ${x_(FORCE[n])} · chargeur +${Math.round((PLUS[n]-1)*100)} %`;
/** The three steps, on the weapon in hand. */
function cards(){const s=c.held();if(!s)return[];const a=ARMS[s.a],f=s.fo??0;return[1,2,3].map(n=>({id:'fo'+n,t:a.n+' '+'★'.repeat(n),d:NOMS[n-1]+'. '+MOTS[n-1]+' Reste sur l’arme toute la partie, même si tu la poses.',c:PRIX[n-1],pic:{gun:a.n,set:s.set??a.set,camo:'*'+n},r:['#aab2b6','#4f7fd0','#e2a53a'][n-1],no:can('fo'+n),now:n===f+1?f?say_(a,f):'Arme d’origine':'',next:f<n?say_(a,n):'',n:f>=n?'FAIT':NOMS[n-1].toUpperCase()}))}
function buy(k){if(!isF(k))return false;run(+k[2]);return true}
function offer(){if(!F.q||G.shop)return null;const p=body.start;F.at(.1,0,.75,t3);if(Math.hypot(t3.x-p.x,t3.z-p.z)>2.5||Math.abs(F.q.y+.28-p.y)>1.8)return null;if(!on())return{t:'Forge · elle est froide, démarre le générateur',f:()=>tone(160,.2,.18)};const s=c.held();if(!s)return{t:'Forge · prends une arme en main',f:()=>tone(160,.2,.18)};const f=s.fo??0,n=ARMS[s.a].n;if(f>=3)return{t:'Forge · '+n+' ★★★, rien à ajouter',f:()=>{}};return{t:`Forger ${n} ${'★'.repeat(f+1)} · ${fr(PRIX[f])} $`,f:()=>c.stand([F.q.x,-F.q.z])}}
/** Damage of what is in hand. */
const dmg=a=>FORCE[a.fo??0]*(a.tr?1.06:1);
/** Puts the look of the forge, or that of the arsenal, on a weapon of the player. */
function dress(a){if(!a.fo&&!a.o.userData.forge)return;a.o.userData.forge=a.fo||0;c.paint(a,a.fo?'*'+a.fo:c.camo(a.n))}
let look=0;function hud(){mark('forge','forge','#ff9a4a',on()?F.q:null,2.2,'');const a=c.arme;if(a?.fo&&!a.none&&(look=(look+1)%6)===0){let ok=true;a.o.traverse(m=>{if(ok&&m.isMesh&&m.visible&&m.userData.nu&&m.material!==m.userData.nu&&!m.material.userData?.forge)ok=false;if(ok&&m===a.core.children[0]&&!m.material.userData?.forge)ok=false});if(!ok)dress(a)}}
const chart=(mp,u,big,yaw)=>rond(mp,u,F.q,W,big,yaw,on()?'#b4541c':'#5b6266','forge');
function draw(dt){if(!F.q){if(sp.visible)sparks(9);return}const p=c.camera.position,t=performance.now()/1000,o=on();F.lod(p);lit.visible=o;const k=(S.job&&S.job.step>0&&S.job.step<3||S.echo>3.4?1.5:1)*(.86+.10*Math.sin(t*11)+.06*Math.sin(t*23.7));for(const m of coal)m.emissiveIntensity=o?2.2*k:0;if(o){fire.material.opacity=.60*k;core.material.opacity=.75*k;fire.scale.setScalar(1.05+.12*k);sol.material.opacity=.26*k;const d=F.o.position.distanceTo(p);if(d<60&&Math.random()<dt*5){F.at(-.45,2.75,-.55,t3);puff(t3,v3(R(-.1,.1),1.1,R(-.1,.1)),1.6,1.5,0x4c4945)}if(d<26&&Math.random()<dt*1.4){F.at(-.45+R(-.1,.1),.92,.05,t3);spray(t3,2,.8)}}
 // What the others see when a friend is at work here.
 if(S.echo>0){const w=S.echo;S.echo-=dt;if(Math.random()<dt*20&&S.echo>3){F.at(-.45,.92,.05,t3);spray(t3,2,1.2)}for(const h of HITS){const e=DUR*(1-h);if(w>e&&S.echo<=e){F.at(.95+R(-.1,.1),.90,.34,t3);spray(t3,24,2.7);c.sound('enclume',t3,1.3)}}}
 scene_(dt);sparks(dt)}
function begin(away){stop();F.on(lieu(c,'forge',2.8,away))}
function stop(){const J=S.job;S.job=null;if(J){kill(J.old);kill(J.fresh);if(G.busy===J.b)G.busy=null}ham.visible=false;S.echo=0;for(const s of PS)s.t=0;sp.visible=false;sp.count=0;F.off();mark('forge','forge','#ff9a4a',null,0,'');for(const a of ARMS)if(a.fo){a.fo=0;c.fit(a,a.set);dress(a)}}
/** {a:'forge'}: a friend has put a weapon in the fire. */
function net(o){if(o.a==='forge'&&F.q)S.echo=DUR}
return{S,F,begin,stop,offer,hud,chart,draw,can:k=>isF(k)?can(k):'',isF,price,buy,cards,dmg,dress,net,run,step,etoiles:s=>s?.fo?' '+'★'.repeat(s.fo):''}}
