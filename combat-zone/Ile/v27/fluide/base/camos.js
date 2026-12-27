// Weapon finishes. Each one is a small picture made here, laid over the metal from three sides at once.
import * as T from 'three';
import {acier} from './forge.js';
import {VIFS,vif,image} from './eclats.js';
export const RARE=['#9aa3a8','#5fae4b','#3f8fe0','#a45ee5','#e8a72c'],RARES=['Commun','Rare','Épique','Légendaire','Prestige'];
export const CAMOS={
 usine:{t:'Sortie d’usine',r:0,c:0},
 foret:{t:'Sous-bois',r:0,c:600,p:['#2f3a22','#4b5230','#6d6440','#1c2016'],k:'taches',s:3},
 hiver:{t:'Neige',r:0,c:600,p:['#c9ced0','#e6e8e8','#8d979b','#5d666b'],k:'taches',s:3},
 urbain:{t:'Béton',r:0,c:600,p:['#53585b','#7b8083','#33373a','#9a9c9b'],k:'taches',s:3.4},
 terre:{t:'Labour',r:1,c:900,p:['#5a4430','#7c6244','#3a2b1e','#93805d'],k:'taches',s:2.6},
 tigre:{t:'Tigre',r:1,c:1200,p:['#4e5630','#1a1c12','#6f7044','#23261a'],k:'raies',s:3},
 carreaux:{t:'Trame',r:1,c:1200,p:['#3c4630','#5d6546','#23291c','#7e8160'],k:'carres',s:1},
 nuit:{t:'Noir mat',r:1,c:1200,p:['#121314','#18191a','#0e0f10','#1d1e20'],k:'taches',s:8,m:.15,g:.86},
 rouille:{t:'Épave',r:2,c:2000,p:['#5a2c16','#7d4320','#3b3431','#8f5a2c'],k:'taches',s:9,g:.92,m:.3},
 carbone:{t:'Carbone',r:2,c:2200,p:['#17191b','#25282b'],k:'tresse',s:1,g:.34,m:.4},
 noyer:{t:'Noyer verni',r:2,c:2400,p:['#4c2a14','#6d4020','#32190b','#82522c'],k:'veines',s:2,g:.36,m:0},
 damas:{t:'Acier damassé',r:3,c:3800,p:['#8d9296','#4d5256','#b9bdbf','#33373a'],k:'veines',s:4,g:.26,m:1},
 bleui:{t:'Acier bleui',r:3,c:3800,p:['#1d2a49','#2b3d66','#432f55','#19203a'],k:'taches',s:1.3,g:.2,m:1},
 sang:{t:'Rescapé',r:3,c:4200,p:['#4a4744','#4a4744','#5d0f0b','#3c3a38'],k:'gouttes',s:3,g:.5,m:.5},
 or:{t:'Or gravé',r:4,c:9000,p:['#f0c566','#fbd688','#a06f26','#fff0c4'],k:'grave',s:3,g:.2,m:1},
 obsidienne:{t:'Obsidienne',r:4,c:9000,p:['#0c0b10','#171520','#4a1d16','#08070a'],k:'fissures',s:3,g:.12,m:.35}};
for(const k in VIFS){const v=VIFS[k];CAMOS[k]={t:v.t,r:v.r,c:v.c,d:v.d,v:1,m:.35,g:.24,f:n=>image(k,n)}}
// Seamless noise: the edges meet.
export const rnd=s=>()=>(s=Math.imul(s^s>>>15,2246822507)+0x9e3779b9|0,((s^s>>>13)>>>0)/4294967296);
export function field(n,cells,seed,oct=4){const f=new Float32Array(n*n);let amp=1,sum=0;const r=rnd(seed);for(let o=0;o<oct;o++){const c=Math.max(1,Math.round(cells*2**o)),g=Float32Array.from({length:c*c},r);for(let y=0;y<n;y++)for(let x=0;x<n;x++){const u=x/n*c,v=y/n*c,i=u|0,j=v|0,a=u-i,b=v-j,s=a*a*(3-2*a),t=b*b*(3-2*b),i1=(i+1)%c,j1=(j+1)%c;f[y*n+x]+=amp*((g[j*c+i]*(1-s)+g[j*c+i1]*s)*(1-t)+(g[j1*c+i]*(1-s)+g[j1*c+i1]*s)*t)}sum+=amp;amp*=.5}for(let i=0;i<f.length;i++)f[i]/=sum;return f}
const rgb=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
/** Patterns for the cloth only. */
export const TISSUS={};
export function pattern(id,n=512){const C=CAMOS[id]??TISSUS[id];if(C.f)return C.f(n);const P=C.p.map(rgb),e=document.createElement('canvas');e.width=e.height=n;const p=e.getContext('2d'),im=p.createImageData(n,n),d=im.data,seed=[...id].reduce((a,c)=>a*31+c.charCodeAt(0)|0,7),a=field(n,C.s,seed),b=field(n,C.s*1.6,seed+9),f=field(n,48,seed+3,2);
 for(let y=0;y<n;y++)for(let x=0;x<n;x++){const i=y*n+x,u=x/n,v=y/n;let c=P[0],k=1;
  if(C.k==='taches'){c=a[i]>.56?P[1]:b[i]>.58?P[2]:a[i]<.40?P[3]:P[0]}
  else if(C.k==='raies'){const w=Math.sin((v*7+a[i]*1.7)*6.2832)+(b[i]-.5)*2.2;c=w>.55?P[1]:w<-.75?P[2]:P[0]}
  else if(C.k==='carres'){const q=16,I=((y/q|0)*q)*n+(x/q|0)*q;c=a[I]>.62?P[1]:b[I]>.60?P[2]:a[I]<.36?P[3]:P[0]}
  else if(C.k==='tresse'){const q=16,X=x/q|0,Y=y/q|0,o=(X+Y)%4<2,t=o?(x%q)/q:(y%q)/q;c=o?P[1]:P[0];k=.7+.6*Math.sin(t*3.1416)}
  else if(C.k==='veines'){const w=.5+.5*Math.sin((v*C.s*2+a[i]*3.4)*6.2832),z=b[i];c=P[0].map((q,j)=>q*(1-w)+P[1][j]*w);if(w>.93)c=P[3];if(w<.08)c=P[2];k=.9+.2*z}
  else if(C.k==='gouttes'){c=a[i]>.60||b[i]>.66?P[2]:a[i]<.36?P[3]:P[0]}
  else if(C.k==='grave'){const A=Math.sin((u*6+Math.sin(v*18.85)*.20)*6.2832),B=Math.sin((v*6+Math.sin(u*18.85)*.20)*6.2832),w=Math.min(Math.abs(A),Math.abs(B)),z=Math.abs(A*B);c=w<.085?P[2]:z>.93?P[3]:a[i]>.5?P[1]:P[0];k=.93+.07*Math.sin((A*B>0?u+v:u-v)*402.12)}
  else if(C.k==='fissures'){const w=Math.abs(a[i]-.5),z=Math.abs(b[i]-.5);c=w<.007||z<.005?P[2]:a[i]>.55?P[1]:P[0];if(w<.0025)c=[190,70,30]}
  k*=.86+.28*f[i];d[i*4]=c[0]*k;d[i*4+1]=c[1]*k;d[i*4+2]=c[2]*k;d[i*4+3]=255}
 p.putImageData(im,0,0);return e}
export const made={};export const cover=id=>made[id]??=(()=>{const t=new T.CanvasTexture(pattern(id));t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=CAMOS[id]?.v?T.MirroredRepeatWrapping:T.RepeatWrapping;t.anisotropy=4;t.image.suite?.(()=>{t.needsUpdate=true});return t})();
const copies=new Map;/* phones: the still picture */export const FIGE={on:false};
/** The same material, painted. */
export function paint(m,id){if(!id||id==='usine'||id[0]!=='*'&&!CAMOS[id]||/optique|lunette|holo|verre|glass|point|balles|lampe|douille|Laiton|rouge/i.test(m.name)||m.transparent)return m;const k=m.uuid+id;if(copies.has(k))return copies.get(k);if(id[0]==='*'){const q=acier(m,+id[1]);copies.set(k,q);return q}const C=CAMOS[id];if(C.v&&!FIGE.on){const q=vif(m,id);copies.set(k,q);return q}const n=m.clone(),t=cover(id),G=(C.g??.62).toFixed(3),Me=(C.m??.18).toFixed(3),before=m.onBeforeCompile;n.name=m.name;
 n.onBeforeCompile=(s,r)=>{before?.call(m,s,r);s.uniforms.camo={value:t};s.uniforms.camoG={value:+G};s.uniforms.camoM={value:+Me};s.vertexShader='varying vec3 vCp,vCn;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvCp=position;vCn=normal;');
  s.fragmentShader='varying vec3 vCp,vCn;uniform sampler2D camo;uniform float camoG,camoM;\n'+s.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>
  {vec3 w=pow(abs(normalize(vCn)),vec3(5.));w/=w.x+w.y+w.z;vec3 q=vCp*5.2;vec3 c=texture2D(camo,vec2(vCn.x>0.?-q.z:q.z,q.y)).rgb*w.x+texture2D(camo,q.xz).rgb*w.y+texture2D(camo,q.xy).rgb*w.z;float l=dot(diffuseColor.rgb,vec3(.3,.59,.11));diffuseColor.rgb=c*(.55+.9*smoothstep(.0,.16,l));}`)
  .replace('#include <roughnessmap_fragment>',`#include <roughnessmap_fragment>\nroughnessFactor=mix(roughnessFactor,camoG,.72);`).replace('#include <metalnessmap_fragment>',`#include <metalnessmap_fragment>\nmetalnessFactor=mix(metalnessFactor,camoM,.85);`)};
 n.customProgramCacheKey=()=>(m.customProgramCacheKey?.()??'')+'camo';/* one shader for all the paintings */copies.set(k,n);return n}
/** Paints a whole weapon, attachments left as they are. */
export function dress(o,id){o.userData.peau=id;o.traverse(m=>{if(!m.isMesh||id?.[0]==='*'&&m.parent?.userData.acc)return;m.userData.nu??=m.material;m.material=Array.isArray(m.userData.nu)?m.userData.nu.map(x=>paint(x,id)):paint(m.userData.nu,id)})}
