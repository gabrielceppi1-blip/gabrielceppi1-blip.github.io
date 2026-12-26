"""The passage from one shape to the next, little by little. Writes corr.json: [file, old text (once in Final26), new text]."""
import json
B='/tmp/claude-0/s/676820219990/scratchpad/v26/fondu/'
C=[]
def c(f,a,b):
    t=open(B+'base/'+f,encoding='utf8').read();k=t.count(a);assert k==1,(f,k,a[:100]);C.append([f,a,b])
c('monde.js',"import {fond} from './fond.js';","import {fond} from './fond.js';import {FONDU,DEBUT,fondre,sansFondu,fond_ as fonduMis} from './fondu.js';")
c('monde.js',"export async function world(gl,scene,phone,step,opt={},menu=null){\n","export async function world(gl,scene,phone,step,opt={},menu=null){\nif(phone||LEGER)sansFondu();\n")
# every matter of what is put down on a map
c('monde.js',"const o=new T.InstancedMesh(shape(p,a,l==='in'),material(","const o=new T.InstancedMesh(shape(p,a,l==='in'),(l==='in'||!fonduMis()?m=>m:fondre)(material(")
c('monde.js',"p.k!==undefined||p.geo?.attributes.eclat?'eclat':kind,n),0);o.instanceMatrix=im;","p.k!==undefined||p.geo?.attributes.eclat?'eclat':kind,n)),0);o.instanceMatrix=im;")
c('monde.js',"avec=n=>material(n,HALLS[k.n]?'hall':'air',k.n);seul=","avec=n=>fondre(material(n,HALLS[k.n]?'hall':'air',k.n));seul=")
c('monde.js',"k.fond=FOND.prend(loins,k.mats,k.tint,k.count);k.reste=!!loins[2]}","k.fond=FOND.prend(loins,k.mats,k.tint,k.count,/* where its far shape begins and ends (fondu.js) */fonduMis()?{pres:k.proche??0,quoi:(a.parts.moyen?1:0)+(loins[2]?2:0),r:i=>k.r*k.s[i]}:null);k.reste=!!loins[2]}")
c('monde.js',"function add(L,k,i){const n=L.n++;for(let j=0;j<16;j++)L.im.array[n*16+j]=k.mats[i*16+j];for(let j=0;j<3;j++)L.ic.array[n*3+j]=k.tint[i*3+j]}",
"""/** de, a: it comes from this distance and goes to that one, little by little (fondu.js); 0: it is all there. */
function add(L,k,i,de=0,a=0){const n=L.n++,A=L.im.array,o=n*16;for(let j=0;j<16;j++)A[o+j]=k.mats[i*16+j];if(de)A[o+3]=de;if(a)A[o+7]=a;for(let j=0;j<3;j++)L.ic.array[n*3+j]=k.tint[i*3+j];if(L.teints)for(const[q,g]of L.teints)for(let j=0;j<3;j++)q.array[n*3+j]=k.tint[i*3+j]*g[j]}""")
t=open(B+'base/monde.js',encoding='utf8').read();i=t.index("  for(const k of kinds){let dm=1e9;for(const L of k.layers)L.n=0;const near=(k.house?");j=t.index("    flush(k,dm/zoom)}if(!here)FOND.envoie()}",i)
c('monde.js',t[i:j],"""  /* the shapes change by their size on the screen: the angle of view (zoom), and how many points high the picture is */const doux=fonduMis(),B0=doux?DEBUT:1,net=phone?1:Math.min(1.15,Math.max(.9,innerHeight*Math.min(devicePixelRatio||1,1.5)/1080)),Z0=zoom*net,mil=120*Z0*Math.min(1,D.cull);if(doux){FONDU[0]=cx;FONDU[1]=cy;FONDU[2]=cz;FONDU[3]=(FONDU[3]+5.588238)%64*(BOUGE.on?1:0);FONDU[4]=mil;FONDU[5]=D.big*Z0;FONDU[6]=Math.min(1,D.big/95)*Z0;FONDU[7]=D.big*.55}
  for(const k of kinds){let dm=1e9;for(const L of k.layers)L.n=0;const near=(k.house?k.proche?k.proche*Math.min(1,D.big/95):D.big:k.tree?D.tree:k.n==='bois_arbre'?14:k.auto?D.near*.40:k.r>2.4?D.near:D.prop)*Z0,cull=k.house||k.n==='pile'?2000:(k.tree?620*D.cull:Math.min(900,(40+k.r*95)*D.cull)*zoom)*(doux?1.075:1),{near:N,far:F,moyen:Y,meuble:B,in:I,loin:G,abri:O}=k.has,far2=near+(k.auto?near*1.7:k.house?D.big*.55:k.tree?near*1.4:0),fini=doux&&!k.house&&k.n!=='pile',seul_=!F&&k.fond===undefined;/* no farther shape than this one */
    for(let i=0;i<k.count;i++){const x=k.x[i],y=k.y[i],z=k.z[i],r=k.r*k.s[i],dx=x-cx,dy=y-cy,dz=z-cz,/* to the foot of it, as in the program of the card */pied=k.mats[i*16+13]-cy,d=Math.sqrt(dx*dx+pied*pied+dz*dz),/* where the near shape ends, the middle one, the far one, and all of it */t0=near+(k.house?r:0),t1=Y?Math.max(t0,mil+r):t0,t2=Math.max(far2+r,t1),tc=fini?cull+r:0,cache=d-r>cull||d-r>loin;if(k.fond!==undefined)FOND.etat(k.fond+i,cache||d<t1*B0?0:k.reste?(d<t2?1:0)|(d>=t2*B0?2:0):1);if(cache)continue;let out=false;for(let p=0;p<6;p++){const n=P[p].normal;if(n.x*x+n.y*y+n.z*z+P[p].constant<-r){out=true;break}}if(out)continue;
      if(d<t0||seul_&&!Y){const a=!doux?0:seul_&&!Y?tc:t0;if(N)add(N,k,i,0,a);if(O)add(O,k,i,0,a);if(k.P){const f=doux&&d>t0*B0?(d/t0-DEBUT)/(1-DEBUT):0;for(const q of k.P[i]){q.fd=f;leaves.push(q)}}}if(d>=t0*B0&&!(seul_&&!Y)){if(d-r<dm)dm=d-r;const de=doux?t0:0;if(Y&&(d<t1||seul_))add(Y,k,i,de,!doux?0:seul_?tc:t1);if(d>=t1*B0){if(k.fond!==undefined)FOND.vue(k.fond+i,(d-r)/zoom);const de=doux?t1:0,autre=G||k.reste;if(F&&(d<t2||!autre))add(F,k,i,de,doux&&autre?t2:tc);if(G&&d>=t2*B0)add(G,k,i,doux?t2:0,tc)}}
      if((B||I)&&d-r<D.inner*(I?zoom:1)){if(I)add(I,k,i);const b=D.inner*.7*(doux?1.04:1);if(B&&d-r<b)add(B,k,i,0,doux?b+r:0);if(k.serre&&d<k.serre*k.s[i])add(k.has.lourd,k,i,0,doux?k.serre*k.s[i]:0)}
      else if(I&&d<t0)add(I,k,i)}
""")
c('monde.js',"const frustum=new T.Frustum,pm=new T.Matrix4;\n","const frustum=new T.Frustum,pm=new T.Matrix4;/* « Netteté et vitesse » adds up several pictures: the pattern of the passages moves, and is not seen any more */const BOUGE={on:false};\n")
c('monde.js',"set loin(v){loin=v},get loin(){return loin},skinOf,enter,","set loin(v){loin=v},get loin(){return loin},trame:BOUGE,skinOf,enter,")
c('jeu.js',"composer?.jette();composer=null;if(!phone&&IMG.niveau<3)","composer?.jette();composer=null;W.trame.on=!!NET_&&!phone&&IMG.niveau<3;if(!phone&&IMG.niveau<3)")
# the common far meshes: two shapes at once during the passage, and what the card must know of each house
c('fond.js',"function prend(couches,mats,tint,n){const h0=etats.length;","function prend(couches,mats,tint,n,suit=null){const h0=etats.length;")
c('fond.js',"const p={g,mats,tint,i,vu,q:null,de:0,n:g.index.count};","const p={g,mats,tint,i,vu,q:null,de:0,n:g.index.count,t:teinte,s:suit&&[suit.pres,suit.quoi>1&&c>1?4+(suit.quoi&1):suit.quoi,suit.r(i)]};")
c('fond.js',"const mt=p.mats.subarray(p.i*16,p.i*16+16),","const mt=p.mats.slice(p.i*16,p.i*16+16);if(p.s){mt[3]=p.s[0];mt[7]=p.s[1];mt[11]=p.s[2]}const ")
c('fond.js',"""  /** Place h shows nothing of itself here (0), its far shape (1) or its farther one (2). */
  etat(h,e){const v=etats[h];if(v===e)return;etats[h]=e;const P=pieces[h];if(P[v])plie(P[v],false);if(P[e])plie(P[e],true)},""","""  /** Place h shows nothing of itself here (0), its far shape (1), its farther one (2) or, on the way, both (3). */
  etat(h,e){const v=etats[h];if(v===e)return;etats[h]=e;const P=pieces[h];for(const b of[1,2])if((v^e)&b&&P[b])plie(P[b],!!(e&b))},""")
c('fond.js',"vue(h,d){const P=pieces[h][etats[h]];if(P)for(const p of P)if(!(p.vu<d))p.q.tour=tour},","vue(h,d){for(const b of[1,2])if(etats[h]&b){const P=pieces[h][b];if(P)for(const p of P)if(!(p.vu<d))p.q.tour=tour}},")
# doors of the houses, vehicles, small things of the streets
c('jeu.js',"c.near.visible=d<(phone?45:c.auto?60:110)||c===ride;c.far.visible=!c.near.visible;c.blob.visible=d<160;if(c.o.visible&&c.far.visible&&FLOTTE.prend(c))","(c.passe??=deux(c.near,c.far))(c===ride?0:d,(phone?45:c.auto?60:110)*vuDe);c.blob.visible=d<160;if(c.o.visible&&!c.near.visible&&FLOTTE.prend(c))")
c('jeu.js',"  FLOTTE.debut();for(const c of cars){const d=c.p.distanceTo(e);","  FLOTTE.debut();const vuDe=phone?1:Math.max(1,Math.tan(37.5*Math.PI/180)/Math.tan(camera.fov*Math.PI/360));for(const c of cars){const d=c.p.distanceTo(e);")
c('jeu.js',"import {taillePage} from './taille_page.js';","import {taillePage} from './taille_page.js';import {deux} from './fondu.js';")
c('portes.js',"import {v3} from './monde.js';","import {v3} from './monde.js';import {fondre} from './fondu.js';")
c('portes.js',"Q,S.setScalar(d.s));}for(const o of L)o.setMatrixAt(c,M)}","Q,S.setScalar(d.s));/* it goes with the near shape of its house */if(d.fd){M.elements[7]=d.fd;M.elements[11]=-1}}for(const o of L)o.setMatrixAt(c,M)}")
c('sols_monts.js',"import {images} from './murs2.js';","import {images} from './murs2.js';import {eparpille,fond_} from './fondu.js';")
c('sols_monts.js',"if(loin){const l=new T.LOD,","if(loin){const doux=fond_();if(doux)eparpille(o.material,loin+8);const l=new T.LOD,")
c('sols_monts.js',"l.addLevel(new T.Object3D,loin+q.boundingSphere.radius*.6)","l.addLevel(new T.Object3D,loin+(doux?8+q.boundingSphere.radius*.9:q.boundingSphere.radius*.6))")
c('jeu.js',"await souffle();const FLOTTE=flotte(scene,cars);","await souffle();/* before anything of them is drawn */for(const c of cars)c.passe=deux(c.near,c.far);const FLOTTE=flotte(scene,cars);")
c('portes.js',"const o=new T.InstancedMesh(m.geometry,m.material,MAX);","const o=new T.InstancedMesh(m.geometry,fondre(m.material),MAX);")
c('train.js',"import {mobile} from './decors2.js';","import {mobile} from './decors2.js';import {deux} from './fondu.js';")
c('train.js',"c.near.visible=d<75;c.far.visible=!c.near.visible;","c.passe(d,75);")
c('train.js',"e.car=c;cars.push(c);","c.passe=deux(a,f);e.car=c;cars.push(c);")
# the same colours from one shape to the next
c('monde.js',"import {fusion,carreaux,portee} from './economie.js';","import {TEINTES} from './teintes_niveaux.js';import {fusion,carreaux,portee} from './economie.js';")
c('monde.js',"const loins={},avec=n=>","const teinteDe=(l,p)=>{const L=!phone&&!skin&&TEINTES[n]?.[l[0]],q=L&&L.find(q=>q[0]===a.parts[l].indexOf(p));return q?[q[1]/100,q[2]/100,q[3]/100]:null},loins={},avec=n=>")
c('monde.js',"avec(skin?.[p.m]??p.m),ILE===2?portee(p,a.bin):undefined]);","avec(skin?.[p.m]??p.m),ILE===2?portee(p,a.bin):undefined,teinteDe(l,p)]);")
c('monde.js',"&&(HALLS_)" if False else "o.instanceColor=ic;if(ILE===2&&/^(far|loin)$/.test(l))o.userData.vu=portee(p,a.bin);","o.instanceColor=ic;{const g=o.instanceColor&&/^(moyen|far|loin)$/.test(l)?teinteDe(l,p):null;if(g){const q=new T.InstancedBufferAttribute(new Float32Array(L.length*3),3);q.setUsage(T.DynamicDrawUsage);o.instanceColor=q;(teints??=[]).push([q,g])}}if(ILE===2&&/^(far|loin)$/.test(l))o.userData.vu=portee(p,a.bin);")
c('monde.js',"    const ms=garde.map(p=>{","    let teints=null;const ms=garde.map(p=>{")
c('monde.js',"k.layers.push({l,im,ic,ms,n:0})}","k.layers.push({l,im,ic,ms,n:0,teints})}")
c('monde.js',"L.ic.clearUpdateRanges();L.ic.addUpdateRange(0,L.n*3);L.ic.needsUpdate=true}}}","L.ic.clearUpdateRanges();L.ic.addUpdateRange(0,L.n*3);L.ic.needsUpdate=true;if(L.teints)for(const[q]of L.teints){q.clearUpdateRanges();q.addUpdateRange(0,L.n*3);q.needsUpdate=true}}}}")
c('fond.js',"P[c]=couches[c].map(([g,m,vu])=>{","P[c]=couches[c].map(([g,m,vu,teinte])=>{")
c('fond.js',"ti=p.tint.subarray(p.i*3,p.i*3+3);","ti=p.tint.slice(p.i*3,p.i*3+3);if(p.t)for(let c=0;c<3;c++)ti[c]*=p.t[c];")
# points without a direction gave « not a number » in the light: up
c('monde.js',"b[i*3]=r[i*4];b[i*3+1]=r[i*4+2];b[i*3+2]=-r[i*4+1]}","b[i*3]=r[i*4];b[i*3+1]=r[i*4+2];b[i*3+2]=-r[i*4+1];if(!b[i*3]&&!b[i*3+1]&&!b[i*3+2])b[i*3+1]=127}")
C=[x for x in C if x]
json.dump(C,open(B+'corr.json','w'),ensure_ascii=False,indent=0);print(len(C))
