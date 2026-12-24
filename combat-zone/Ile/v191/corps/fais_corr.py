"""python3 fais_corr.py : builds corr.json, checked against Base."""
import json,os
D=os.path.dirname(os.path.abspath(__file__)); B=D+'/../Base/'
L=[
# ---------- perso.js: four bones for each point, 29 bones in the picture of the movements ----------
('perso.js',"import {bouts} from './nage.js';","import {bouts} from './nage.js';\nimport {allonge,NOS,reduit,poignetDe,HOMMES} from './corps.js';"),
('perso.js',"const anim=new T.DataTexture(raw,NB*3,","const long=allonge(raw,D.images,NB),anim=new T.DataTexture(long,NOS*3,"),
('perso.js',"const PAS={soldat:[8,24,60],soldat2:[8,24,60],raid:[8,24,60],","const PAS={...Object.fromEntries(HOMMES.map(n=>[n,[6,16.5,46]])),"),
# the outfits that few people wear: their pictures come with the first one who does
('perso.js',"await kind(n,n==='behemoth');","await kind(n,n==='behemoth'||!!D.gens[n].tard);"),
('perso.js',"if(!later)await img();","if(!later)await img();else if(kinds[G.comme]){/* dressed like the outfit it comes from until its own cloth is there */const m=kinds[G.comme].lod[0].o.material;mat.map=m.map;mat.normalMap=m.normalMap;mat.color.set(0xffffff)}"),
('vitrine.js',"foret:{t:'Sanglier',f:'Troupes de montagne',g:'soldat2',c:[.62,.80,.52]","foret:{t:'Sanglier',f:'Troupes de montagne',g:'foret',c:[1,1,1]"),
('vitrine.js',"nuit:{t:'Minuit',f:'Unité d’intervention',g:'soldat',c:[.55,.62,.80]","nuit:{t:'Minuit',f:'Unité d’intervention',g:'nuit',c:[1.4,1.4,1.45]"),
('vitrine.js',"neige:{t:'Hermine',f:'Troupes de montagne',g:'soldat2',c:[1.5,1.55,1.6]","neige:{t:'Hermine',f:'Troupes de montagne',g:'neige',c:[1,1,1]"),
('vitrine.js',"brique:{t:'Tison',f:'Contractuels',g:'raid',c:[1.25,.72,.58]","brique:{t:'Tison',f:'Contractuels',g:'brique',c:[1,1,1]"),
('vitrine.js',"acier:{t:'Enclume',f:'Unité d’intervention',g:'soldat',c:[1.45,1.45,1.5]","acier:{t:'Enclume',f:'Unité d’intervention',g:'acier',c:[1,1,1]"),
('vitrine.js',"ocre:{t:'Vieux loup',f:'Contractuels',g:'raid',c:[1.35,1.12,.72]","ocre:{t:'Vieux loup',f:'Contractuels',g:'ocre',c:[1,1,1]"),
('heros.js',"TEINTES={ombre:{g:'soldat',c:[.74,.76,.80],s:1},sable:{g:'soldat2',c:[1,1,1],s:1},raid:{g:'raid',c:[1,1,1],s:1},foret:{g:'soldat2',c:[.62,.80,.52],s:.6},nuit:{g:'soldat',c:[.52,.66,1.14],s:1},neige:{g:'soldat2',c:[2.1,2.2,2.3],s:.12},brique:{g:'raid',c:[1.20,.70,.54],s:.8},acier:{g:'soldat',c:[2.3,2.35,2.42],s:.3},ocre:{g:'raid',c:[1.14,1.0,.68],s:.85}}","TEINTES={ombre:{g:'soldat',c:[1,1,1],s:1},sable:{g:'soldat2',c:[1,1,1],s:1},raid:{g:'raid',c:[1,1,1],s:1},...Object.fromEntries(['foret','nuit','neige','brique','acier','ocre'].map(g=>[g,{g,c:g==='nuit'?[1.4,1.4,1.45]:[1,1,1],s:1}]))}"),
('heros.js',"REF={soldat:[20,.50],soldat2:[10,.22],raid:[8,.42]}","REF={soldat:[29,.32],soldat2:[7.7,.10],raid:[13,.42]}"),
('heros.js',"bin=bytes(`perso_heros_${n}.bin`)","bin=bytes(`perso_heros_${d.de??n}.bin`)"),
# one relief for the three outfits of the man
('perso.js',"relief?W.tex(`p_${n}_n.webp`,0,{full:1})","relief?W.tex(`p_${G.relief??n}_n.webp`,0,{full:1})"),
# any bone, the added ones too
('perso.js',"HF(raw[((f|0)*NB*3+bone*3+r)*4+c])","HF(long[((f|0)*NOS*3+bone*3+r)*4+c])"),
# the parts of a new body have a number: sans can name them (4 helmet, 5 goggles, 6 balaclava, 7 headset…)
('perso.js',"sans.some(c=>a>c[0]&&v>c[1]&&a<c[2]&&v<c[3])))I.push(...q)","sans.some(c=>a>c[0]&&v>c[1]&&a<c[2]&&v<c[3])||sans.includes(A.peau.array[q[0]]/2)))I.push(...q)"),
('perso.js',"hold,box,draw,","hold,/** The left wrist of somebody as he is drawn, for a watch of montres.js (y out of the dial, x towards the hand), at the size of his sleeve. */poignet:(a,M)=>(typeof SQ!=='undefined'&&SQ.os?SQ.os(a,24,M):hold(a,M,24)).multiply(poignetDe(D.gens[a.kind]?.base)),base:n=>D.gens[n]?.base??null,box,draw,"),
('finale.js',"PP.derive('soldat_j','soldat',NEUF?[]:[LUNETTES]);PP.derive('soldat2_j','soldat2',[LUNETTES]);PP.derive('colonel','soldat',NEUF?[CASQUE]:[CASQUE,LUNETTES],true)","PP.derive('soldat_j','soldat',[5]);PP.derive('soldat2_j','soldat2',[5]);PP.derive('colonel','soldat',[4,5,7],true)"),
('perso.js',"attribute vec2 os,poids;","attribute vec4 os,poids;"),
('perso.js',"osse(os.y,poids.y,mA,mB,mC);","osse(os.y,poids.y,mA,mB,mC);osse(os.z,poids.z,mA,mB,mC);osse(os.w,poids.w,mA,mB,mC);"),
('perso.js',"n=r.nv,S=20,","n=r.nv,S=r.S??20,"),
('perso.js',"b=new Uint8Array(n*2),w=new Uint8Array(n*2),","b=new Uint8Array(n*4),w=new Uint8Array(n*4),"),
('perso.js',"for(let k=0;k<2;k++){b[i*2+k]=dv.getUint8(o+16+k);w[i*2+k]=dv.getUint8(o+18+k)}}","for(let k=0,z=S===24?4:2,m=typeof SQ==='undefined'?NOS:SQ.LARG/3;k<z;k++){b[i*4+k]=reduit(dv.getUint8(o+16+k),m);w[i*4+k]=dv.getUint8(o+16+z+k)}}"),
('perso.js',"s('os',b,2);s('poids',w,2,true);","s('os',b,4);s('poids',w,4,true);"),
('perso.js',"g.setAttribute('os',one(GUN,2));g.setAttribute('poids',one(1,2));","g.setAttribute('os',one(GUN,4));g.setAttribute('poids',one(1,4));"),
('perso.js',"b[p*2]===5","b[p*4]===5"),
('perso.js',"for(let i=0;i<O.length/2;i++)if(O[i*2]===bone&&w[i*2]>153)","for(let i=0;i<O.length/4;i++)if(O[i*4]===bone&&w[i*4]>153)"),
# ---------- heros.js: the man of the menus, all his triangles ----------
('heros.js',"import {cover} from './camos.js';","import {cover} from './camos.js';\nimport {auBras} from './montre3.js';"),
('heros.js',"H=b.H;measure();","H=b.H;measure();cale();"),
('heros.js',"/** Puts on an outfit; the old one stays until the new one is ready. */","/** The watch of the player, at the end of his left sleeve. */\nconst BM=auBras(bones[I.LeftForeArm]),cale=()=>{const L=K.Left,x=L.l0.clone(),y=L.p.clone().negate();y.addScaledVector(x,-y.dot(x)).normalize();const z=x.clone().cross(y);BM.nid.matrix.makeBasis(x.clone().multiplyScalar(.93),y.clone().multiplyScalar(.915),z.clone().multiplyScalar(.95)).setPosition(x.multiplyScalar(L.l2*.93).addScaledVector(y,.002).addScaledVector(z,.003));BM.nid.matrixWorldNeedsUpdate=true};S.montre=id=>{BM.met(id);BM.tick(null)};\n/** Puts on an outfit; the old one stays until the new one is ready. */"),
('menu.js',"function mine(){c.porte?.(me.montre,me.tenue);","function mine(){c.porte?.(me.montre,me.tenue);V.man?.montre?.(me.montre);"),
('heros.js',"L.push(image(`heros_${n}_${p}_${c}.webp`,c==='c'))","L.push(image(`heros_${c==='c'?n:d.relief?.[p]??(typeof d.relief==='string'?d.relief:n)}_${p}_${c}.webp`,c==='c'))"),
('heros.js',"...(phone||window.CZ_PRUDENT>0?{resizeWidth:1024,resizeHeight:1024,resizeQuality:'high'}:{})","...(k=>k?{resizeWidth:k,resizeHeight:k,resizeQuality:'high'}:{})(phone||window.CZ_PRUDENT>0?1024:(navigator.deviceMemory??8)<8||gl.capabilities.maxTextureSize<8192?2048:0)"),
('heros.js',"t.flipY=false;t.anisotropy=phone?4:8;if(color)","t.flipY=false;/* once the card has it, the opened picture (64 MB) is given back */t.onUpdate=()=>{t.onUpdate=null;setTimeout(()=>b.close?.(),0)};t.anisotropy=phone?4:8;if(color)"),
('heros.js',",mq.x);diffuseColor.rgb=mix(diffuseColor.rgb,min(c",",mq.x*step(.95,vP.y));diffuseColor.rgb=mix(diffuseColor.rgb,min(c"),
('heros.js',"soldat:[-.060,1.307,.030],soldat2:[-.060,1.307,.030],raid:[-.072,1.285,.031]","soldat:[-.072,1.285,.031],soldat2:[-.072,1.285,.031],raid:[-.072,1.285,.031]"),
# ---------- vue3.js: the body of the player, on the same bones ----------
('vue3.js',"import {TENUES} from './vitrine.js';","import {TENUES} from './vitrine.js';\nimport {VERS,mere,partage,poignetDe} from './corps.js';\nimport {auBras} from './montre3.js';"),
('vue3.js',"const os=H.map(p=>{","const os=[...H,H[0],...VERS.map(i=>H[i])].map(p=>{"),
('vue3.js',"new T.Skeleton(os,H.map(p=>","new T.Skeleton(os,os.map(({position:p})=>"),
('vue3.js',"const b=A.os.array[i*2],e=L[A.os.array[i*2+1]],g=A.poids.array[i*2+1]/255,","const J=k=>mere(A.os.array[i*4+k]),b=J(0),e=[0,1,2,3].map(k=>[L[J(k)],A.poids.array[i*4+k]/255]),"),
('vue3.js',"B.elements[j]=L[b][j]*(1-g)+e[j]*g;","B.elements[j]=e.reduce((s,[m,w])=>s+m[j]*w,0);"),
('vue3.js',"for(let j=0;j<2;j++){os[i*4+j]=A.os.array[i*2+j];w[i*4+j]=A.poids.array[i*2+j]}","for(let j=0;j<4;j++){os[i*4+j]=A.os.array[i*4+j];w[i*4+j]=A.poids.array[i*4+j]}"),
('vue3.js',"r[i*4+3]=x>=.5||k==='raid'&&b>6&&(b%8===1?x<.26:(b+2)%8>4&&x>.4)?0:32767-A.peau.array[i]*128}","r[i*4+3]=A.peau.array[i]?0:32767}"),
('vue3.js',"...(k==='raid'?[-.070,1.297]:[-.066,1.284]),","-.070,1.297,"),
('vue3.js',"const[bas,z]=CHEZ[k],","const[bas,z]=CHEZ[k]??CHEZ.soldat,"),
('vue3.js',"CHEZ={soldat:[.012,1.0495],soldat2:[.012,1.0586],raid:[.0465,1.0784]}","CHEZ={soldat:[0,1.078],soldat2:[0,1.078],raid:[0,1.078]}"),
('vue3.js',"ton.value.set(...t.c);dessin(k);","ton.value.set(...t.c);dessin(k);{/* the pictures of a rare outfit come a little later */PP.charge(k);const o=PP.corps(k).lod[0].o.material,m=tissu(k);if(m.map!==o.map||m.normalMap!==o.normalMap){m.map=o.map;m.normalMap=o.normalMap;m.needsUpdate=true}}"),
('vue3.js',"let peau=null,ombre=null,quiQui='';","let peau=null,ombre=null,quiQui='';const MO3=auBras(M);"),
('vue3.js',"// Half of the turn of the wrist is made by the forearm.","// The turn of the wrist runs along the forearm, bone after bone (corps.js)."),
('vue3.js',"q2.premultiply(q1.identity().slerp(q4,.5))","q2.premultiply(q1.identity())"),
('vue3.js',"os[i].quaternion.copy(R[i]);Rb[i].copy(R[i])}","os[i].quaternion.copy(R[i]);Rb[i].copy(R[i])}partage(R,X,os);/* his watch, on his sleeve */MO3.met(c.C.a.montre);MO3.nid.matrix.compose(os[24].position,os[24].quaternion,un).multiply(m1.makeTranslation(-H[8].x,-H[8].y,-H[8].z)).multiply(poignetDe(PP.base(quiQui)));MO3.nid.matrixWorldNeedsUpdate=true;MO3.tick(c.BR.G.on?c.BR.G.t:null);"),
]
T={}
for f,o,n in L:
    t=T.setdefault(f,open(B+f,encoding='utf8').read()); k=t.count(o); assert k==1,(f,k,o[:100]); T[f]=t.replace(o,n)
json.dump([list(x) for x in L],open(D+'/corr.json.x','w',encoding='utf8'),ensure_ascii=False,indent=0); os.replace(D+'/corr.json.x',D+'/corr.json'); print(len(L),'corrections')
