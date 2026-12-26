"""Part 1: the stops. Writes corr_gels.json: [file, old text (once in base), new text]."""
import json
B='/tmp/claude-0/s/676820219990/scratchpad/v26/fluide/'
C=[]
def c(f,a,b):
    for d in('base/','base26/'):
        t=open(B+d+f,encoding='utf8').read();k=t.count(a);assert k==1,(d,f,k,a[:100])
    C.append([f,a,b])
# ---- clones: a picture kept in userData was turned into a PNG and thrown away
c('jeu.js',"const C=account();await C.ready;","/* clone() of three.js writes userData as text: a picture or a matter kept there was turned into a PNG for nothing (0.4 s at the first page of the workshop). A name is enough */for(const k of[T.Texture,T.Material,T.BufferGeometry,T.Object3D])k.prototype.toJSON=function(){return{uuid:this.uuid,name:this.name}};\nconst C=account();await C.ready;")
# ---- badges of the workshop: 250 ms each, in one go, and even in the middle of a match
c('etabli.js',"for(let i=0;i<n*n;i++){M[i]=d[i*4+3]/255;S[i]=M[i]>.02?d[i*4]/255:1}\n","for(let i=0;i<n*n;i++){M[i]=d[i*4+3]/255;S[i]=M[i]>.02?d[i*4]/255:1}await doucement();\n")
c('etabli.js',"gros=flouter(M.slice(),n,Math.round(n*.007)),dur=flouter(M.slice(),n,2)","gros=flouter(M.slice(),n,Math.round(n*.007)),dur=(await doucement(),flouter(M.slice(),n,2))")
c('etabli.js'," for(let y=0;y<n;y++)for(let x=0;x<n;x++){const i=y*n+x,X=(x+.5)/n*2-1,"," for(let y=0;y<n;y++){if(!(y&3))await doucement();for(let x=0;x<n;x++){const i=y*n+x,X=(x+.5)/n*2-1,")
c('etabli.js',"C[i*3+2]=c[2]*k;if(me)R[i]+=2}\n const mk=(w,srgb)=>{const e=","C[i*3+2]=c[2]*k;if(me)R[i]+=2}}\n const mk=async(w,srgb)=>{await doucement(0);const e=")
c('etabli.js',",m=p.createImageData(n,n);w(m.data);p.putImageData(m,0,0);",",m=p.createImageData(n,n);for(let y=0;y<n;y+=32){w(m.data,y,Math.min(n,y+32));await doucement()}p.putImageData(m,0,0);")
c('etabli.js',"return{map:mk(o=>{for(let i=0;i<n*n;i++){","return{map:await mk((o,y0,y1)=>{for(let i=y0*n;i<y1*n;i++){")
c('etabli.js',"normalMap:mk(o=>{for(let y=0;y<n;y++)","normalMap:await mk((o,y0,y1)=>{for(let y=y0;y<y1;y++)")
c('etabli.js',"arm:mk(o=>{for(let i=0;i<n*n;i++){","arm:await mk((o,y0,y1)=>{for(let i=y0*n;i<y1*n;i++){")
c('etabli.js',"// ---------- Badges ----------\n","""// ---------- Badges ----------
/** The page takes its breath every six thousandths of a second (n: sooner). */
let souffleT=0;const doucement=(n=6)=>{if(performance.now()-souffleT<n)return;return attend(0).then(()=>{souffleT=performance.now()})};
""")
c('etabli.js',"const calme=async()=>{while(window.cz?.BR?.G?.on&&!on)await attend(1200)};","")
c('etabli.js',"if(document.hidden)await attend(900);await brodeDe(k)}","if(document.hidden)await attend(900);await calme();await brodeDe(k)}")
c('etabli.js',"/** It loads by itself, a little at a time, behind the menu;","/** Not during a match, nor the warm-up before it: nobody looks at the table then. */\nconst calme=async()=>{while((window.cz?.BR?.G?.on||window.cz?.ECH?.on||window.cz?.ECH?.film)&&!on)await attend(1200)};\n/** It loads by itself, a little at a time, behind the menu;")
# ---- the outline sewn on a bag: thousands of small objects for each look
c('etabli.js',"F.push(a.clone(),b.clone().sub(a),c.clone().sub(a))}}\n const P_=v3(),Q=v3(),T_=v3(),tir=(or,d)=>{let t=1e9;for(let i=0;i<F.length;i+=3){const e1=F[i+1],e2=F[i+2];P_.crossVectors(d,e2);const det=e1.dot(P_);if(Math.abs(det)<1e-14)continue;T_.copy(or).sub(F[i]);const u=T_.dot(P_)/det;if(u<-1e-4||u>1.0001)continue;Q.crossVectors(T_,e1);const v=d.dot(Q)/det;if(v<-1e-4||u+v>1.0001)continue;const k=e2.dot(Q)/det;if(k>0&&k<t)t=k}return t<1e8?t:null};",
"F.push(a.x,a.y,a.z,b.x-a.x,b.y-a.y,b.z-a.z,c.x-a.x,c.y-a.y,c.z-a.z)}}\n /* plain numbers: it is asked twelve hundred times, on thousands of triangles */const FN=new Float64Array(F),tir=(or,d)=>{const ox=or.x,oy=or.y,oz=or.z,dx=d.x,dy=d.y,dz=d.z;let t=1e9;for(let i=0;i<FN.length;i+=9){const ex=FN[i+3],ey=FN[i+4],ez=FN[i+5],fx=FN[i+6],fy=FN[i+7],fz=FN[i+8],px=dy*fz-dz*fy,py=dz*fx-dx*fz,pz=dx*fy-dy*fx,det=ex*px+ey*py+ez*pz;if(Math.abs(det)<1e-14)continue;const sx=ox-FN[i],sy=oy-FN[i+1],sz=oz-FN[i+2],u=(sx*px+sy*py+sz*pz)/det;if(u<-1e-4||u>1.0001)continue;const qx=sy*ez-sz*ey,qy=sz*ex-sx*ez,qz=sx*ey-sy*ex,v=(dx*qx+dy*qy+dz*qz)/det;if(v<-1e-4||u+v>1.0001)continue;const k=(fx*qx+fy*qy+fz*qz)/det;if(k>0&&k<t)t=k}return t<1e8?t:null};")
# ---- the shapes that bullets meet: made beside the page (a worker), all the heavy ones, before anybody shoots. One was made at the first bullet that came near: up to 0.7 s
c('solide.js',"export class Solid{\n","""/** The tree of faire(), line for line, in a helper of its own: the page goes on meanwhile. */
const AIDE=`onmessage=e=>{const[k,f]=e.data,n=f.length/9,ix=new Uint32Array(n),C=new Float32Array(n*3);for(let i=0;i<n;i++){ix[i]=i;for(let k=0;k<3;k++)C[i*3+k]=(Math.min(f[i*9+k],f[i*9+3+k],f[i*9+6+k])+Math.max(f[i*9+k],f[i*9+3+k],f[i*9+6+k]))/2}
const box=[],node=[],make=(from,to)=>{const me=node.length/2;node.push(0,0);const m=[1e9,1e9,1e9,-1e9,-1e9,-1e9],q=[1e9,1e9,1e9,-1e9,-1e9,-1e9];for(let i=from;i<to;i++){const t=ix[i]*9;for(let j=0;j<9;j++){const k=j%3,v=f[t+j];if(v<m[k])m[k]=v;if(v>m[k+3])m[k+3]=v}for(let k=0;k<3;k++){const v=C[ix[i]*3+k];if(v<q[k])q[k]=v;if(v>q[k+3])q[k+3]=v}}
box.push(m[0]-1e-4,m[1]-1e-4,m[2]-1e-4,m[3]+1e-4,m[4]+1e-4,m[5]+1e-4);let ax=0;for(let k=1;k<3;k++)if(q[k+3]-q[k]>q[ax+3]-q[ax])ax=k;if(to-from<=6||q[ax+3]-q[ax]<1e-5){node[me*2]=from;node[me*2+1]=to-from;return me}
const cut=(q[ax]+q[ax+3])/2;let i=from,j=to-1;while(i<=j){if(C[ix[i]*3+ax]<cut)i++;else{const w=ix[i];ix[i]=ix[j];ix[j--]=w}}let mid=i;if(mid-from<(to-from)*.04||to-mid<(to-from)*.04){ix.subarray(from,to).sort((x,y)=>C[x*3+ax]-C[y*3+ax]);mid=(from+to)>>1}
make(from,mid);node[me*2]=make(mid,to);node[me*2+1]=0;return me};make(0,n);const g=new Float32Array(f.length),b=new Float32Array(box),N=new Int32Array(node);for(let i=0;i<n;i++)g.set(f.subarray(ix[i]*9,ix[i]*9+9),i*9);postMessage([k,b,N,g],[b.buffer,N.buffer,g.buffer])}`;
let aide=null,qui=0;const dus=new Map;
export class Solid{
  /** The same thing as new Solid(f,two), made elsewhere; f is given away. null: this browser has no helpers, or it has failed. */
  static loin(f,two=false){if(aide===false)return Promise.resolve(null);if(!aide)try{aide=new Worker(URL.createObjectURL(new Blob([AIDE],{type:'text/javascript'})));aide.onmessage=e=>{const[k,b,N,g]=e.data,d=dus.get(k);dus.delete(k);if(d){const s=new Solid;s.two=d.two;s.box=b;s.node=N;s.f=g;d.ok(s)}};aide.onerror=()=>{aide=false;for(const d of dus.values())d.ok(null);dus.clear()}}catch{aide=false;return Promise.resolve(null)}
    return new Promise(ok=>{dus.set(++qui,{ok,two});aide.postMessage([qui,f],[f.buffer])})}
""")
T0=open(B+'base/monde.js',encoding='utf8').read();i0=T0.index("/** The shapes that bullets meet, for the houses with rooms: made ahead");i1=T0.index("const solid={};\n",i0)
c('monde.js',T0[i0:i1],"""/** skinOf without hurry: the triangles are gathered by small steps, their tree is made beside the page (solide.js, loin). only: these layers, the shape is given and not kept. */
const LOURD=12e3,rien=(ms=8)=>new Promise(r=>setTimeout(r,ms)),trianglesDe=(a,l=['near','abri','in','meuble'])=>l.flatMap(k=>a.parts[k]??[]).reduce((s,p)=>s+(p.i??0),0);
async function skinDoux(n,only,pas=()=>souffle()){const a=A[n];await ouvre([n]);if(!only&&a.vue!==undefined)return a.vue;const L=(only??['near','abri','in','meuble']).flatMap(k=>a.parts[k]??[]).filter(q=>!q.geo&&!CLEAR.test(q.m)),G=only?[]:(a.parts.meuble??[]).filter(q=>q.geo).map(q=>q.geo);if(!L.length&&!G.length)return only?null:a.vue=null;await pas();const M=[];
 for(const g of G){M.push(soupe(g));await pas()}for(const p of L){const q=new Uint16Array(a.bin,p.p,p.n*4),X=p.w?new Uint32Array(a.bin,p.x,p.i):new Uint16Array(a.bin,p.x,p.i),f=new Float32Array(p.i*3);let k=0;for(let i=0;i<p.i;i++){const j=X[i]*4;f[k++]=q[j]/65535*p.sz[0]+p.mn[0];f[k++]=q[j+2]/65535*p.sz[2]+p.mn[2];f[k++]=-(q[j+1]/65535*p.sz[1]+p.mn[1])}M.push(f);await pas()}
 const tout=()=>{const f=new Float32Array(M.reduce((s,m)=>s+m.length,0));let k=0;for(const m of M){f.set(m,k);k+=m.length}return f};let s=await Solid.loin(tout(),true);if(!s){/* no helper here */const g=Solid.doux(tout(),true);for(;;){const r=g.next();if(r.done){s=r.value;break}await pas()}}if(only)return s;return a.vue===undefined?a.vue=s:a.vue}
/** The shapes that bullets meet, of all that stands on the map: made ahead, never in the middle of a fight. ou: the nearest to this place first. */
let peauxN=0;async function peaux(inst=PL.inst,ou=SOL.depart){const moi=++peauxN,d=n=>inst[n].reduce((m,q)=>Math.min(m,Math.hypot(q[0]-ou[0],-q[1]-ou[1])),1e9),D=Object.keys(inst).filter(n=>A[n]&&A[n].vue===undefined).map(n=>[n,d(n)]).sort((a,b)=>a[1]-b[1]);let t=performance.now();const pas=async()=>{if(performance.now()-t>3){await rien();t=performance.now()}};for(const[n]of D){/* another map is wanted */if(moi!==peauxN)return;if(A[n].vue!==undefined)continue;if(trianglesDe(A[n])>2e3)await skinDoux(n,null,pas);else{await ouvre([n]);await pas();skinOf(n)}}}
""")
c('monde.js',"function octree(a){const g=formes(a);for(;;){const r=g.next();if(r.done)return r.value}}\nasync function octreeDoux(a,clos){const g=formes(a,clos);for(;;){const r=g.next();if(r.done)return r.value;await souffle()}}","function octree(a){const g=formes(a);for(;;){const r=g.next();if(r.done)return r.value}}\nasync function octreeDoux(a,clos){/* the heavy part first, beside the page */if(a.col.n&&!clos&&!solid[a.name]&&a.plein!==1&&trianglesDe(a)>LOURD){const s=await skinDoux(a.name,a.plein?['near','abri']:undefined);if(a.plein)DEMI.set(a.name,s)}const g=formes(a,clos);for(;;){const r=g.next();DEMI.delete(a.name);if(r.done)return r.value;await souffle()}}")
c('monde.js',"function skinOf(n,only){const a=A[n];","/** Made ahead by octreeDoux, for formes() that comes just after. */const DEMI=new Map;\nfunction skinOf(n,only){const a=A[n];if(only&&only[1]==='abri'&&!only[2]&&!only.brut&&DEMI.has(n))return DEMI.get(n);")
c('monde.js',"if(ILE===2){part=()=>avance('bati',.8,1);await villages(","/* the posters and the doors of the villages ask what stops a bullet: the shapes come now, and not in the middle of the first fight */const PX=peaux().catch(e=>console.warn('peaux',e));if(ILE===2){part=()=>avance('bati',.8,1);await Promise.race([PX,rien(3e4)]);await villages(")
c('sols_monts.js',"/fontes/.test(o.name)?70:0,G)}","/fontes/.test(o.name)?70:0,G);await souffle(20)}")
c('monde.js',"batie=true;ratee=false;avance('bati',1,1);setTimeout(()=>peaux().catch(e=>console.warn('peaux',e)),1200)}","batie=true;ratee=false;avance('bati',1,1)}")
c('monde.js',"phone:phone||LEGER});here=m;return m}","phone:phone||LEGER});here=m;/* the shapes of its houses, before the first bullet */peaux(m.inst,m.K.depart?.[0]?[m.K.depart[0][0],-m.K.depart[0][1]]:[0,0]).catch(e=>console.warn('peaux',e));return m}")
c('monde.js',"uMonts.value=ILE===2?1:0;NAT.ile();visible(true);return null}","uMonts.value=ILE===2?1:0;NAT.ile();visible(true);if(batie)peaux().catch(e=>console.warn('peaux',e));return null}")
# ---- the start of a match: what it asks for is looked at behind the loading screen, a little at a time
c('regles.js',"const sky=v3(0,1,0),roof=q=>!!W.shot(new T.Ray(v3(q[0],q[1]+1.1,q[2]),sky),18,null,true);","const roof=q=>W.here?couvert(q):ABRI.get(cleA(q))??couvert(q);")
c('regles.js',"function scatter(){G.items.length=0;","""/** Is there something above this place? Asked for 1 700 places at the start of each match: on the big map nothing of it ever moves, the answers are kept (avance). */
const HAUT_=v3(0,1,0),couvert=q=>!!W.shot(new T.Ray(v3(q[0],q[1]+1.1,q[2]),HAUT_),18,null,true),ABRI=new Map,cleA=q=>q[0]+' '+q[1]+' '+q[2];
/** What the start of a Battle Royale asks for, ahead: where the zone may end, which places have a roof, the pictures of the weapons of his classes. pause(): the page takes its breath. */
async function avance(pause){if(!W.here){ends??=lieux(W,AI);await pause();if(!ABRI.size)for(const kk in W.PL.inst){const k=W.A[kk]?.vieux??kk;if(HOW[k]===undefined||/^grue_/.test(k))continue;for(const[j,m]of W.PL.inst[kk].entries()){if(k==='cargo'&&j===2)continue;const a=m[3]*Math.PI/180,co=Math.cos(a),s=Math.sin(a);for(const q of SPOTS[kk]??SPOTS[k]??[])if(!q[3]){const p=[m[0]+q[0]*co-q[1]*s,m[2]+q[2],-(m[1]+q[0]*s+q[1]*co)];ABRI.set(cleA(p),couvert(p))}await pause()}}}await LA.avance(pause)}
function scatter(){G.items.length=0;""")
c('largages.js',"function debut(){","""/** The same pictures, one at a time, before the match asks for them all at once (kept by vitrine.js). */
async function avance(pause){for(const w of(A().classes??[]).flatMap(armesDe)){try{c.pic({gun:w.n,set:w.set,camo:w.camo},420,170)}catch{}await pause()}}
function debut(){""")
c('largages.js',"return{tick,draw,chart,offer,teinte,debut,","return{tick,draw,chart,offer,teinte,avance,debut,")
c('regles.js',"return{tiedes,T3,get tenu(){return tenu()},LA,","return{tiedes,avance,T3,get tenu(){return tenu()},LA,")
c('echauffe.js',"import {LIGNE} from './ligne.js';","import {LIGNE} from './ligne.js';import {souffle} from './avant.js';")
c('echauffe.js',"dit('la map est prête',96);await c.chauffe();if(n!==jeton)return;","dit('la map est prête',96);/* and what the plane will ask for, twenty seconds from now */await BR.avance(()=>souffle(12)).catch(e=>console.warn('avance',e));if(n!==jeton)return;await c.chauffe();if(n!==jeton)return;")
c('sols_monts.js',"import {images} from './murs2.js';","import {images} from './murs2.js';import {souffle} from './avant.js';")
# ---- the swings and the glow of the lamps were made at the first picture of the map: now with the rest of it, and their skins are ready too
c('monde.js',"{if(!LU&&batie&&!petite&&!phone&&!LEGER){if(PL.balancoires?.length)BAL=balancoires({scene,single,L:PL.balancoires});LU=lueurs({scene,L:lampesLieux({PL,A,floor})})}const p=cam.position,","{if(!LU&&batie&&!petite)vivants();const p=cam.position,")
c('monde.js',"/** Chooses what to draw: nothing behind, simple far away, furniture only close. */\n","const vivants=()=>{if(LU||phone||LEGER)return;if(PL.balancoires?.length)BAL=balancoires({scene,single,L:PL.balancoires});LU=lueurs({scene,L:lampesLieux({PL,A,floor})})};\n/** Chooses what to draw: nothing behind, simple far away, furniture only close. */\n")
c('monde.js',"villages({A,skinOf,terrain,road,build,tex,material,extra:fixed,shot},PL,phone);part=null;await coupe();","villages({A,skinOf,terrain,road,build,tex,material,extra:fixed,shot},PL,phone);part=null;await coupe();await ouvre((PL.balancoires??[]).map(q=>q[6]??'balancoire_siege'));vivants();await coupe();")
# ---- the haze and the soft edges change the matters (habille): before they are prepared, or some thirty programs are made once more at the first pictures
c('jeu.js',"gel++;try{scene.traverseVisible(o=>{if(o.material)L.push(o)});V3.matieres(L);","gel++;try{if(!phone)scene.traverse(habille);scene.traverseVisible(o=>{if(o.material)L.push(o)});V3.matieres(L);")
# ---- the grass: how far it goes was written in its program; a change of quality in the middle of a match made three programs again
c('nature.js',"{float L=${L.toFixed(1)};gw=mod(","{float L=cote;gw=mod(")
c('nature.js',"m.customProgramCacheKey=()=>'pousse'+kind+'|'+L;","m.customProgramCacheKey=()=>'pousse'+kind;")
c('nature.js',"ombre:uOmbre,masque:uMasque,mr:uR,pas});\n  s.vertexShader='precision highp sampler2DArray;\\n'","ombre:uOmbre,masque:uMasque,mr:uR,pas,cote:{value:L}});\n  s.vertexShader='precision highp sampler2DArray;uniform float cote;\\n'")
# ---- where the grass grows: 0.7 s in one go, now by slices
c('nature.js',"import * as T from 'three';","import * as T from 'three';import {souffle} from './avant.js';")
c('nature.js',"function masque(H,inst,A,routes,HOUSE,K){","async function masque(H,inst,A,routes,HOUSE,K){")
c('nature.js',"for(const n in inst){const a=A[n];if(!a||!inst[n].length)continue;\n","await souffle(16);for(const n in inst){const a=A[n];if(!a||!inst[n].length)continue;await souffle(16);\n")
c('nature.js',"for(const r of routes??[])for(let q=1;q<r.length;q++){const[x,y]=r[q-1],","for(const r of routes??[])for(let q=1;q<r.length;q++){if(!(q&7))await souffle(16);const[x,y]=r[q-1],")
c('monde.js',"NAT.masque(H,PL.inst,A,PL.routes,HOUSE,null);await coupe();","await NAT.masque(H,PL.inst,A,PL.routes,HOUSE,null);await coupe();")
c('monde.js',"NAT.masque(H,I,A,m.routes,HOUSE,m.K)}","await NAT.masque(H,I,A,m.routes,HOUSE,m.K)}")
c('nature.js',"for(let i=a0;i<a1;i++){let s=0;const o=i*N;for(","for(let i=a0;i<a1;i++){if(!(i&63))await souffle(16);let s=0;const o=i*N;for(")
c('nature.js',"for(let j=a0;j<a1;j++){let s=0;for(let i=a0;i<a1;i++){s+=S[i*N+j];","for(let j=a0;j<a1;j++){if(!(j&63))await souffle(16);let s=0;for(let i=a0;i<a1;i++){s+=S[i*N+j];")
# ---- the streets of the towns: 0.35 s each, now by slices
c('sols2.js',"import {US} from './murs.js';","import {US} from './murs.js';import {souffle} from './avant.js';")
c('sols2.js',"for(let j=0;j<nz;j++)for(let i=0;i<nx;i++){const a=j*(nx+1)+i,q=[a,a+1,a+nx+2,a+nx+1],mx=","for(let j=0;j<nz;j++)for(let i=0;i<nx;i++){if(!i&&!(j&7))await souffle(16);const a=j*(nx+1)+i,q=[a,a+1,a+nx+2,a+nx+1],mx=")
c('sols2.js',"for(const l of ligne){if(l.length<3)continue;","for(const l of ligne){if(l.length<3)continue;await souffle(16);")
for k in('Back of the pavement','Meshes ----------','Cast iron','Dead leaves: the wind','Grass: in the joints'):c('sols2.js'," // ---------- "+k," await souffle(16);// ---------- "+k)
c('sols2.js',"  for(const l of dos)for(const[x,z]of egrene(l,.32)){","  for(const l of dos)for(const[x,z]of(await souffle(16),egrene(l,.32))){")
c('sols2.js',"  for(const l of dos)for(const[x,z]of egrene(l,.8)){","  for(const l of dos)for(const[x,z]of(await souffle(16),egrene(l,.8))){")
c('sols2.js',"  for(const[t,n]of[[tas.dur,nS],[tas.place,nP]]){const J=JOINTS[n];","  for(const[t,n]of[[tas.dur,nS],[tas.place,nP]]){await souffle(16);const J=JOINTS[n];")
json.dump(C,open(B+'corr_gels.json','w'),ensure_ascii=False,indent=0);print(len(C))
