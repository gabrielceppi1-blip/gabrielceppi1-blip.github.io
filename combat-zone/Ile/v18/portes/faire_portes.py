# The doors and the furnished houses, as small replacements of the shared files.
import json
B='/tmp/claude-0/s/676820219990/scratchpad/v18/Base/';L=[]
def ed(f,*P):
    t=open(B+f,encoding='utf8').read()
    for o,n in P:
        assert t.count(o)==1,(f,t.count(o),o[:110]);L.append([f,o,n])
ed('monde.js',
("import {Capsule} from 'three/examples/jsm/math/Capsule.js';","import {Capsule} from 'three/examples/jsm/math/Capsule.js';\nimport {garnir,soupe} from './dedans.js';"),
("const LUM={};for(const n of['cabane','maison','baraque','etage','caserne','immeuble','residence'])LUM[n]=","const LUM={};for(const n of new Set(['cabane','maison','baraque','etage','caserne','immeuble','residence',...files.flatMap(f=>Object.keys(f.D.assets).filter(k=>f.D.assets[k].parts.in))]))if(F[`lum_${n}.webp`])LUM[n]="),
("    else if(kind==='meuble')ao=","    else if(kind==='eclat'){/* furniture: the light of the room, laid on each of its points */s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\\nattribute vec4 eclat;varying vec3 vE;').replace('#include <project_vertex>','vE=eclat.rgb;\\n#include <project_vertex>');head='varying vec3 vE;';ao='{reflectedLight.directDiffuse=vec3(0.);reflectedLight.directSpecular=vec3(0.);reflectedLight.indirectDiffuse=diffuseColor.rgb*(vE*vE*11.25+.02);reflectedLight.indirectSpecular*=.16;}'}\n    else if(kind==='meuble')ao="),
("if(ILE===2&&kind!=='in'&&kind!=='meuble'){s.uniforms.blanc","if(ILE===2&&kind!=='in'&&kind!=='meuble'&&kind!=='eclat'){s.uniforms.blanc"),
("function geometry(p,bin,baked){const g=","function geometry(p,bin,baked){if(p.geo)return p.geo;const g="),
("if(baked)g.setAttribute('lumiere',new T.BufferAttribute(new Float32Array(bin,p.l,p.n*2),2));\n","if(baked)g.setAttribute('lumiere',new T.BufferAttribute(new Float32Array(bin,p.l,p.n*2),2));if(p.k!==undefined)g.setAttribute('eclat',new T.BufferAttribute(new Uint8Array(bin,p.k,p.n*4),4,true));\n"),
("function skinOf(n){const a=A[n];if(a.vue!==undefined)return a.vue;const L=['near','in','meuble'].flatMap(l=>a.parts[l]??[]).filter(p=>!CLEAR.test(p.m));if(!L.length)return a.vue=null;let N=0;for(const p of L)N+=p.i;const f=new Float32Array(N*3);let k=0;","function skinOf(n,only){const a=A[n];if(!only&&a.vue!==undefined)return a.vue;const L=(only??['near','abri','in','meuble']).flatMap(l=>a.parts[l]??[]).filter(p=>!p.geo&&!CLEAR.test(p.m)),G=only?[]:(a.parts.meuble??[]).filter(p=>p.geo).map(p=>soupe(p.geo));if(!L.length&&!G.length)return only?null:a.vue=null;let N=0;for(const p of L)N+=p.i;for(const g of G)N+=g.length/3;const f=new Float32Array(N*3);let k=0;for(const g of G){f.set(g,k);k+=g.length}"),
("missing(o,v.f,more);","missing(o,v.f,more,a);"),
("function missing(o,f,out){","""/** In front of a door and through it: the steps one sees there are climbed on gentle slopes, their upright faces stop nobody. */
function devant(a,...P){const D={s:[0,1],n:[0,-1],e:[1,0],w:[-1,0]};return a.battants.some(q=>{const[u,v]=D[q.v],w=(a.battants.some(o=>o!==q&&o.s!==q.s&&o.v===q.v&&o.z===q.z&&o.d[0]===q.d[0]&&o.d[1]===q.d[1])?q.w:Math.max(q.w,.9)/2)+.16,t=P.map(p=>(p.x-q.d[0])*u+(p.z+q.d[1])*v),s=P.map(p=>(p.z+q.d[1])*u-(p.x-q.d[0])*v),y=P.map(p=>p.y-q.z);return Math.max(...t)>.04&&Math.min(...t)<(q.av??0)+.8&&Math.max(...s)>-w&&Math.min(...s)<w&&Math.max(...y)>-1.1&&Math.min(...y)<2})}
function missing(o,f,out,a){"""),
("if(N.length()<8e-4)continue;","if(N.length()<8e-4||a.battants&&Math.abs(N.y)<.6*N.length()&&devant(a,A,B,C))continue;"),
("return a.vue=new Solid(f,true)}","return only?new Solid(f,true):a.vue=new Solid(f,true)}"),
("if(solid[a.name])return solid[a.name];const v=skinOf(a.name)","if(solid[a.name])return solid[a.name];const v=a.plein===1?null:skinOf(a.name,a.plein?['near','abri']:undefined)"),
("/** Puts the objects of a map in the world. */","""/** The leaf of a door: its hinge in the world, and the plank that stops people, bullets and eyes while it is shut. */
let doors=[],petite=false;const leaves=[],plank={};
function leaf(q,m,n){const[x,y,z,d,s]=m,g=d*Math.PI/180,C=Math.cos(g),S=Math.sin(g),yaw=(d+q.a)*Math.PI/180,X=x+(q.x*C-q.y*S)*s,Y=z+q.z*s,Z=-(y+(q.x*S+q.y*C)*s),b=new T.BoxGeometry(q.w,q.h,.1).translate(q.s*q.w/2,q.h/2,0).toNonIndexed(),e={o:plank[q.m]??=new Solid(new Float32Array(b.attributes.position.array)),x:X,y:Y,z:Z,c:Math.cos(yaw),s:Math.sin(yaw),k:s,r:q.w*s+.12,lo:Y,hi:Y+q.h*s,n:q.m,b:null,leaf:1};e.R=Math.hypot(e.r,(e.hi-e.lo)/2);
 const D={id:doors.length,q,e,inst:m,house:n,x:X,y:Y,z:Z,yaw,s,cx:x+(q.d[0]*C-q.d[1]*S)*s,cz:-(y+(q.d[0]*S+q.d[1]*C)*s),open:0,k:0,lock:0};/* on a small map: shut for everybody, or open, as the house was before */if(petite){D.lock=e.lock=A[n].ferme?1:0;D.open=D.k=D.lock?0:1}nail(e,!D.open);doors.push(D);return D}
/** Puts a plank in the way, or takes it off. */
function nail(e,on){if(!!e.up===!!on)return;e.up=!!on;const m=e.r+2.6;if(on)solids.push(e);else{const i=solids.indexOf(e);if(i>=0)solids.splice(i,1)}for(let i=Math.floor((e.x-m)/CELL);i<=Math.floor((e.x+m)/CELL);i++)for(let j=Math.floor((e.z-m)/CELL);j<=Math.floor((e.z+m)/CELL);j++){const q=i*4096+j,L=grid.get(q)??grid.set(q,[]).get(q);if(on)L.push(e);else{const i=L.indexOf(e);if(i>=0)L.splice(i,1)}}}
/** Puts the objects of a map in the world. */"""),
("for(const[n,L,skin]of groups){const a=A[n],col=","for(const[n,L,skin]of groups){const a=A[n];if(a.garni&&!a.garnie){a.garnie=1;a.parts={...a.parts,meuble:[...(a.parts.meuble??[]),...garnir(a,k=>A[k])]}}const col="),
("k.r=R;k.cy=cy;k.house=HOUSE.test(n);","k.r=R;k.cy=cy;k.house=HOUSE.test(n);if(a.battants?.length)k.P=L.map(m=>a.battants.map(q=>leaf(q,m,n)));"),
("material(skin?.[p.m]??p.m,kind,n),0)","material(skin?.[p.m]??p.m,p.k!==undefined||p.geo?.attributes.eclat?'eclat':kind,n),0)"),
("shape=(p,a,b)=>shapes[a.name+p.p]??=boxed(geometry(p,a.bin,b),p,a.name)","shape=(p,a,b)=>p.geo??(shapes[a.name+p.p]??=boxed(geometry(p,a.bin,b),p,a.name))"),
("function choose(cam){","function choose(cam){leaves.length=0;"),
("if(d-(k.house?r:0)<near||!F){if(N)add(N,k,i)}else","if(d-(k.house?r:0)<near||!F){if(N)add(N,k,i);if(O)add(O,k,i);if(k.P)leaves.push(...k.P[i])}else"),
("{near:N,far:F,meuble:B,in:I,loin:G}=k.has","{near:N,far:F,meuble:B,in:I,loin:G,abri:O}=k.has"),
("const test=e=>{const X=x-e.x,Z=z-e.z;if(X*X","const test=e=>{if(e.leaf&&!c.leafs&&!e.lock)return;const X=x-e.x,Z=z-e.z;if(X*X"),
("let best=null,far=max;const test=e=>{","let best=null,far=max;const test=e=>{if(e.leaf&&local===true)return;"),
("const ISLE={H,chunks,grid,solids,kinds,cells,","const ISLE={H,chunks,grid,solids,kinds,cells,doors,"),
("({H,chunks,grid,solids,kinds,cells}=ISLE);","({H,chunks,grid,solids,kinds,cells,doors}=ISLE);petite=false;"),
("chunks=[];grid=new Map;solids=[];kinds=[];cells=new Map;cranes.length=0;","chunks=[];grid=new Map;solids=[];kinds=[];doors=[];petite=true;cells=new Map;cranes.length=0;"),
("return{nat:NAT,","return{nat:NAT,get doors(){return doors},leaves,nail,"))
ed('ia.js',("for(const e of W.solids){if(/^(digue","for(const e of W.solids){if(e.leaf||/^(digue"))
ed('reseau.js',("switch(o.k){\n case'monde':","switch(o.k){\n case'porte':g.portes?.from(o.i,o.o);break;\n case'monde':for(const i of o.pt??[])g.portes?.from(i,1);"),
("const world=()=>{const G=g.BR.G;return{k:'monde',","const world=()=>{const G=g.BR.G;return{k:'monde',pt:g.portes?.all.filter(d=>d.open).map(d=>d.id),"),
(" parcelOpen(c){"," porte(i,o){if(N.on)send({k:'porte',i,o})},\n parcelOpen(c){"))
ed('jeu.js',
("const ledge=new Capsule(v3(),v3(),R-.03);","const ledge=new Capsule(v3(),v3(),R-.03);body.leafs=ledge.leafs=true;"),
("const NET=network({$,","const PT=portes({W,scene,body,at:(...a)=>at(...a),net:()=>NET.on?NET:null,say:t=>BR.shout(t,2)});\nconst NET=network({$,portes:PT,"),
("const r=BR.offer();if(r)return r;const p=body.start;for(let i=0;i<W.cranes.length","const r=BR.offer();if(r)return r;{const d=PT.offer(yaw);if(d)return d}const p=body.start;for(let i=0;i<W.cranes.length"),
("W.choose(camera);if(CINE.on&&BR.EX.S.monte)","W.choose(camera);PT.draw();if(CINE.on&&BR.EX.S.monte)"),
("NET.tick(dt);AI.tick(dt);","NET.tick(dt);AI.tick(dt);PT.tick(dt,AI.actors.filter(a=>a.alive&&!a.player&&!a.remote&&!a.seat_&&!a.quad));"),
("const cz=window.cz={MO,","const cz=window.cz={PT,MO,"),
("function boom(p,r,dmg,by,from){p=p.clone();","function boom(p,r,dmg,by,from){p=p.clone();PT.souffle(p,r*.7);"),
("const L=[...W.matieres(),...NAGE.matieres()]","const L=[...W.matieres(),...NAGE.matieres(),...PT.matieres()]"),
("joue=m;document.body.classList.remove('fini');BR.stop();","joue=m;document.body.classList.remove('fini');BR.stop();PT.neuf();"))
ed('regles.js',(" const S=mix(BEST).slice(0,1500),IN=[],ROOF=[];"," /* every house first gets one place for a chest, then the others */const HO=new Set,PR=[],RE=[];for(const q of mix(BEST))HO.has(q[4])?RE.push(q):(HO.add(q[4]),PR.push(q));const S=[...PR,...RE].slice(0,1700),IN=[],ROOF=[];"),
("CH.fill([[...only(mix(HIGH),1),...only(ROOF,.5)],IN],phone?120:220,c.body.clone());","{const PI=PR.filter(q=>!q[3]),k=new Set(PI);CH.fill([[...only(mix(HIGH),1),...only(ROOF,.5)],PI,IN.filter(q=>!k.has(q))],phone?160:W.here?220:360,c.body.clone())}"))
t=open(B+'jeu.js',encoding='utf8').read();i=t.index("import {quads}") if "import {quads}" in t else t.index("import ");j=t.index('\n',i);line=t[i:j]
assert t.count(line)==1;L.append(['jeu.js',line,line+"\nimport {portes} from './portes.js';"])
json.dump(L,open('/tmp/claude-0/s/676820219990/scratchpad/v18/portes/corr_portes.json','w'),ensure_ascii=False,indent=0);print(len(L),'remplacements')
