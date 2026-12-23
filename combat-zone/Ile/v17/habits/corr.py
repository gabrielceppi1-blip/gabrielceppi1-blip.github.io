# Writes corr_habits.json and puts the corrections on a fresh copy of the assembled sources (Ile/). python3 corr.py
import json,shutil,glob,os
S='/tmp/claude-0/s/676820219990/scratchpad'; B=S+'/v17/final/Tout/'; H=S+'/v17/habits/'
L=[]
def ed(f,o,n): L.append([f,o,n])
ed('heros.js',"const REF={soldat:[20,.50]","export const REF={soldat:[20,.50]")
ed('vue3.js',"import {v3} from './monde.js';","import {v3,json} from './monde.js';\nimport {TEINTES,motif,vide as blanc} from './heros.js';")
ed('vue3.js',"/** The body of the matches, two bones for each point,","""/** The body of the menus is the same one at another rest: where each point lies there (rep; w: cloth or not) and which way it looks (ren), so that the drawing of the cloth falls at the same place. Of each body: how much higher it stands here, how much bigger it is. */
const CHEZ={soldat:[.012,1.0495],soldat2:[.012,1.0586],raid:[.0465,1.0784]};
function repos(k,A,h){const[bas,z]=CHEZ[k],D=json(`heros_${k}.json`).tete,X=H.map((_,i)=>v3(...D[i<10?i:i<14?i+34:i<18?i+11:i+30])),n=A.position.count,r=new Int16Array(n*4),m=new Int8Array(n*4),v=v3(),q=Q(),B=new T.Matrix4,N=new T.Matrix3,
 /* how each bone goes from there to here; the hands and the toes turn with the bone before them */L=H.map((p,i)=>{const o=Q(),s=v3(z,z,z);if(!i||i===5)q.identity();else if(i<5||i%4!==1){const a=X[i+1].clone().sub(X[i]),b=H[i+1].clone().sub(p);s.x=clamp(b.length()/a.length(),z*.8,z*1.3);o.setFromUnitVectors(AX,a.normalize());q.setFromUnitVectors(a,b.normalize())}return new T.Matrix4().compose(v3(p.x,p.y+bas,p.z),q.clone().multiply(o),s).multiply(new T.Matrix4().compose(X[i],o,v3(1,1,1)).invert()).elements});
 for(let i=0;i<n;i++){const b=A.os.array[i*2],e=L[A.os.array[i*2+1]],g=A.poids.array[i*2+1]/255,x=A.uv.array[i*2]/65535;for(let j=0;j<16;j++)B.elements[j]=L[b][j]*(1-g)+e[j]*g;v.fromArray(A.normal.array,i*4).applyMatrix3(N.setFromMatrix4(B).transpose()).normalize().multiplyScalar(127).toArray(m,i*4);v.fromArray(A.position.array,i*3).applyMatrix4(B.invert()).multiplyScalar(32767/2.5).toArray(r,i*4);
  /* the left half of the picture is the cloth; the third body also has its gloves and its boots there */r[i*4+3]=x>=.5||k==='raid'&&b>6&&(b%8===1?x<.26:(b+2)%8>4&&x>.4)?0:32767-A.peau.array[i]*128}
 h.setAttribute('rep',new T.BufferAttribute(r,4,true));h.setAttribute('ren',new T.BufferAttribute(m,4,true))}
/** The body of the matches, two bones for each point,""")
ed('vue3.js',"h.setAttribute(a,A[a]);return h})()}","h.setAttribute(a,A[a]);if(!mince)repos(k,A,h);return h})()}")
ed('vue3.js',"rougi={value:0},tissus={};","""rougi={value:0},tissus={};
/** The drawing of the cloth, as in the menus: one shader for all the outfits, only these numbers and two pictures change. A plain outfit has none (mq.x is 0): nothing moves. gris: how much of its colour the helmet keeps; eq: place of the emblem on the chest. */
const habit={mot:{value:blanc},mq:{value:new T.Vector4(0,1,1,1)},mp:{value:.5},ms:{value:1},gris:{value:1},ecu:{value:blanc},eq:{value:new T.Vector4(0,1,1,0)}};let cousu='';
function dessin(k){const z=TEINTES[c.C.a.tenue],e=z?.m&&c.C.a.embleme;motif(habit,z);habit.gris.value=z?.s??1;
 /* embroidered by the shop, once for each emblem */if(e&&e!==cousu){const t=window.cz?.MENU?.BQ?.brode(e,128,true);if(t){cousu=e;if(habit.ecu.value!==blanc)habit.ecu.value.dispose();habit.ecu.value=t}}habit.eq.value.set(...(k==='raid'?[-.070,1.297]:[-.066,1.284]),.032,e&&cousu?1:0)}""")
ed('vue3.js',"s.fragmentShader=q.fragmentShader;Object.assign(s.uniforms,{ton,rougi});","""s.fragmentShader=q.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec4 vR;varying vec3 vN,vE;uniform sampler2D mot,ecu;uniform vec4 mq,eq;uniform float mp,ms,gris;').replace('#include <color_fragment>','#ifdef USE_MAP\\n{vec3 o=sampledDiffuseColor.rgb;float g=dot(o,vec3(.3,.59,.11));vec3 w=vN*vN;w*=w;w/=w.x+w.y+w.z+1e-6;vec3 q=vR.xyz*mq.y,t=texture2D(mot,q.zy).rgb*w.x+texture2D(mot,q.xz).rgb*w.y+texture2D(mot,q.xy).rgb*w.z;t=mix(vec3(dot(t,vec3(.3,.59,.11))),t,ms)*mq.w*clamp(pow(max(g,0.)*mq.z,mp),.32,1.7);diffuseColor.rgb=mix(diffuseColor.rgb,mix(mix(vec3(g),o,gris)*vI,min(t,vec3(.86)),vR.w),mq.x*(1.-vM));vec4 b=texture2D(ecu,vE.xy*.5+.5);diffuseColor.rgb=mix(diffuseColor.rgb,b.rgb,b.a*eq.w*vR.w*step(max(abs(vE.x),abs(vE.y)),.98)*step(vN.z,-.2)*step(vE.z,-.02));}\\n#endif\\n#include <color_fragment>');Object.assign(s.uniforms,{ton,rougi},habit);""")
ed('vue3.js',"attribute float pli,peau;uniform vec3 ton;","attribute vec4 rep;attribute vec3 ren;uniform vec4 eq;varying vec4 vR;varying vec3 vN,vE;attribute float pli,peau;uniform vec3 ton;")
ed('vue3.js',"vF=rougi;')}","vF=rougi;vR=vec4(rep.xyz*2.5,rep.w);vN=ren;vE=vec3((position.xy-eq.xy)/eq.z*vec2(-1.,1.),position.z);')}")
ed('vue3.js',"ton.value.set(...t.c);","ton.value.set(...t.c);dessin(k);")
json.dump(L,open(H+'corr_habits.json','w'),ensure_ascii=False,indent=1)
for f in glob.glob(B+'*.js'): shutil.copy(f,H+'Ile/')
for f,o,n in L:
    b=open(B+f,encoding='utf8').read(); assert b.count(o)==1,(f,b.count(o),o[:80]); s=open(H+'Ile/'+f,encoding='utf8').read(); assert s.count(o)==1,(f,s.count(o),o[:80]); open(H+'Ile/'+f,'w',encoding='utf8').write(s.replace(o,n))
print(len(L),'corrections, ',sum(len(n)-len(o) for _,o,n in L),'characters more')
