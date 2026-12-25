"""Part 1: the stops. Writes corr_gels.json: [file, old text (once in base), new text]."""
import json
B='/tmp/claude-0/s/676820219990/scratchpad/v26/fluide/'
C=[]
def c(f,a,b):
    t=open(B+'base/'+f,encoding='utf8').read();k=t.count(a);assert k==1,(f,k,a[:100]);C.append([f,a,b])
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
c('monde.js',"/** The shapes that bullets meet, for the houses with rooms: made ahead, in the background, never in the middle of a fight. */\nasync function peaux(){const rien=()=>new Promise(r=>setTimeout(r,14));for(const n of Object.keys(PL.inst)){const a=A[n];if(!a?.plein||a.vue!==undefined)continue;await rien();await ouvre([n]);if(a.vue!==undefined)continue;const L=","""/** The shapes that bullets meet, for the houses with rooms and all that is heavy: made ahead, beside the page (solide.js, loin), never in the middle of a fight. ou: the nearest to this place first. */
let peauxN=0;async function peaux(inst=PL.inst,ou=SOL.depart){const moi=++peauxN,rien=()=>new Promise(r=>setTimeout(r,8)),poids=a=>['near','abri','in','meuble'].flatMap(k=>a.parts[k]??[]).reduce((s,p)=>s+(p.i??0),0),d=n=>inst[n].reduce((m,q)=>Math.min(m,Math.hypot(q[0]-ou[0],-q[1]-ou[1])),1e9),D=Object.keys(inst).filter(n=>A[n]&&(A[n].plein||poids(A[n])>15e3)).map(n=>[n,d(n)]).sort((a,b)=>a[1]-b[1]);for(const[n]of D){const a=A[n];if(a.vue!==undefined)continue;await rien();/* another map is wanted */if(moi!==peauxN)return;await ouvre([n]);if(a.vue!==undefined)continue;const L=""")
c('monde.js',"M.push(f);await pause()}\n const f=new Float32Array(M.reduce((s,m)=>s+m.length,0));let k=0;for(const m of M){f.set(m,k);k+=m.length}const g=Solid.doux(f,true);","M.push(f);await pause()}\n const f=new Float32Array(M.reduce((s,m)=>s+m.length,0));let k=0;for(const m of M){f.set(m,k);k+=m.length;await pause()}{const s=await Solid.loin(f,true);if(s){if(a.vue===undefined)a.vue=s;continue}if(!f.length){/* the helper took it and died */await rien();if(a.vue===undefined)skinOf(n);continue}}const g=Solid.doux(f,true);")
c('monde.js',"batie=true;ratee=false;avance('bati',1,1);setTimeout(()=>peaux().catch(e=>console.warn('peaux',e)),1200)}","batie=true;ratee=false;avance('bati',1,1);peaux().catch(e=>console.warn('peaux',e))}")
c('monde.js',"phone:phone||LEGER});here=m;return m}","phone:phone||LEGER});here=m;/* the shapes of its houses, before the first bullet */peaux(m.inst,m.K.depart?.[0]?[m.K.depart[0][0],-m.K.depart[0][1]]:[0,0]).catch(e=>console.warn('peaux',e));return m}")
c('monde.js',"uMonts.value=ILE===2?1:0;NAT.ile();visible(true);return null}","uMonts.value=ILE===2?1:0;NAT.ile();visible(true);if(batie)peaux().catch(e=>console.warn('peaux',e));return null}")
json.dump(C,open(B+'corr_gels.json','w'),ensure_ascii=False,indent=0);print(len(C))
