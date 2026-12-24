// The skin of the weapons seen from near (V2.5): bare metal on the edges, fine scratches, grain of the polymer, oil, grime in the corners, engraved marks of our own.
// Everything is computed here, from the shape of the piece: no picture is added to the game. beau(o,n) dresses what W.single(n) gives; the paints (camos.js, forge.js) are laid under the wear.
import * as T from 'three';
const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v));
/** Steel and polymer of each material of the game: [steel, polymer, how much the picture is replaced (0..1), least share of metal]. Never black: the darkest polymer stays readable in the shade. */
const GRIS=[.168,.160,.150],SOMBRE=[.124,.120,.114],SABLE=[.205,.166,.088],OLIVE=[.125,.140,.078],ARDOISE=[.112,.114,.115],POLY=[.064,.064,.062],BRUN=[.17,.105,.06];
export const TEINTES={
 defaut:[GRIS,POLY,.72],
 'Arme M1911 set2':[GRIS,BRUN,.40],'Arme PKM':[GRIS,BRUN,.42],'Arme M4 crosse':[GRIS,SABLE,.25],'Arme M4 pieces':[GRIS,SABLE,.25],'Arme M4 garde':[[.175,.148,.110],[.175,.148,.110],.60],'Arme M4 corps':[GRIS,[.088,.092,.096],.45],'Arme MP5 corps':[GRIS,[.088,.093,.100],.85],'Arme MP5 chargeur':[GRIS,[.088,.093,.100],.85],'Arme AK47':[GRIS,[.105,.108,.112],.40],'Arme 357':[[.40,.41,.43],[.10,.10,.10],.25],'Arme 357 chargette':[GRIS,POLY,.8],'Arme 870 acier':[[.150,.158,.170],[.11,.115,.122],.55],'Arme 870 crosse':[GRIS,SABLE,.30],'Arme AUG':[GRIS,[.215,.200,.125],.28],'Arme M1014 a':[[.20,.203,.205],[.095,.098,.100],.35],'Arme M1014 b':[[.20,.203,.205],[.095,.098,.100],.35],'Arme M249':[GRIS,[.094,.098,.088],.65],'Arme M2010 corps':[GRIS,OLIVE,.35],'Arme M2010 chargeur':[GRIS,POLY,.6],'Arme L96':[GRIS,OLIVE,.20],
'Arme material.001':[GRIS,POLY,.55],'Arme CR4 a':[GRIS,POLY,.8],'Arme CR4 b':[GRIS,SABLE,.8],'Arme CR4 c':[GRIS,SABLE,.8],'Arme VK7':[GRIS,[.085,.088,.092],.7],'Arme LR50':[SOMBRE,OLIVE,.75],'Arme SL7':[SABLE,SABLE,.8],'Arme VP45':[ARDOISE,ARDOISE,.7],'Arme AX3':[GRIS,OLIVE,.85],'Arme G36C':[ARDOISE,[.088,.098,.092],.8],'Arme KP9':[GRIS,[.082,.086,.092],.85],'Arme UR45':[GRIS,[.105,.108,.112],.6],'Arme BL30':[GRIS,OLIVE,.4],'Arme FAMAS':[GRIS,[.092,.100,.092],.8],'Arme HK416':[GRIS,SABLE,.72],'Arme M16':[GRIS,POLY,.55],'Arme AK12':[GRIS,[.095,.100,.104],.75],'Arme AK12 garde':[GRIS,[.095,.100,.104],.75],'Arme AK12 poignee':[GRIS,[.095,.100,.104],.75],'Arme AK12 crosse':[GRIS,[.095,.100,.104],.75],'Arme AK12 chargeur':[GRIS,[.120,.085,.062],.75],'Arme RPK':[GRIS,[.105,.062,.050],.8],'Arme MP9':[GRIS,OLIVE,.45],'Arme EVO3':[ARDOISE,POLY,.7],'Arme EVO3 b':[GRIS,[.095,.100,.104],.75],'Arme VKS':[ARDOISE,[.098,.104,.090],.7],'Arme Glock':[GRIS,[.092,.095,.098],.5],'Arme M60a':[GRIS,[.080,.085,.074],.6],'Arme M60b':[GRIS,[.080,.085,.074],.6]};
/** What a workshop adds for its own models. */
export const teinte=(n,v)=>{TEINTES[n]=v};
const EXCLUS=/optique|holo|lunette|verre|glass|point|balles|lampe|douille|Laiton|cartouche|Default|grenade|toile|Noir$|barillet$|pieces$/i;
// ---------- The fine picture: 512 × 512, laid from three sides ----------
/** red: scratches (0.5 flat), green: grain of the polymer, blue: slow clouds (oil, dust), alpha: chips of the edges. */
let fin_=null;function fine(){if(fin_)return fin_;const n=512,d=new Uint8Array(n*n*4);let s=77;const r=()=>(s=Math.imul(s^s>>>15,2246822507)+0x9e3779b9|0,((s^s>>>13)>>>0)/4294967296);
 const nuage=(c,o)=>{const f=new Float32Array(n*n);let a=1,t=0;for(let q=0;q<o;q++){const g=Float32Array.from({length:c*c},r);for(let y=0;y<n;y++){const v=y/n*c,j=v|0,b=v-j,w=b*b*(3-2*b),j1=(j+1)%c;for(let x=0;x<n;x++){const u=x/n*c,i=u|0,e=u-i,z=e*e*(3-2*e),i1=(i+1)%c;f[y*n+x]+=a*((g[j*c+i]*(1-z)+g[j*c+i1]*z)*(1-w)+(g[j1*c+i]*(1-z)+g[j1*c+i1]*z)*w)}}t+=a;a*=.55;c*=2}for(let i=0;i<f.length;i++)f[i]=clamp((f[i]/t-.5)*1.9+.5);return f};
 const R=new Float32Array(n*n).fill(.5),G=nuage(96,2),B=nuage(3,5),A=nuage(14,4);
 const raie=(x,y,a,l,p,w)=>{const cx=Math.cos(a),sy=Math.sin(a);for(let k=0;k<l;k++){const e=Math.sin(k/l*Math.PI)*p;for(let q=-w;q<=w;q++){const X=Math.round(x+cx*k-sy*q+n*4)%n,Y=Math.round(y+sy*k+cx*q+n*4)%n,i=Y*n+X;R[i]=clamp(R[i]+(q===0?e:-e*.35))}}};
 for(let i=0;i<340;i++){const a=(r()<.8?(r()-.5)*.35:r()*6.283);raie(r()*n,r()*n,a,20+r()*r()*230,.10+r()*r()*.42,r()<.12?1:0)}for(let i=0;i<260;i++){raie(r()*n,r()*n,r()*6.283,2+r()*5,.3+r()*.3,r()<.4?1:0)}
 for(let i=0;i<n*n;i++){d[i*4]=R[i]*255;d[i*4+1]=G[i]*255;d[i*4+2]=B[i]*255;d[i*4+3]=A[i]*255}
 const t=fin_=new T.DataTexture(d,n,n);t.wrapS=t.wrapT=T.RepeatWrapping;t.magFilter=T.LinearFilter;t.minFilter=T.LinearMipmapLinearFilter;t.generateMipmaps=true;t.anisotropy=8;t.needsUpdate=true;return t}
// ---------- Engraved marks, invented ----------
const ATELIERS=['ATELIERS DU COL','FORGE VAL-CENDRÉ','ARMURERIE DE MONTAMBRE','MANUFACTURE DU LAC'],LIGNES=32;let marq=null,rangs=new Map;
const hash=t=>[...t].reduce((a,c)=>Math.imul(a^c.charCodeAt(0),16777619)>>>0,2166136261);
function marques(){if(marq)return marq;const e=document.createElement('canvas');e.width=1024;e.height=2048;const p=e.getContext('2d',{willReadFrequently:true});p.fillStyle='#000';p.fillRect(0,0,1024,2048);const t=marq=new T.CanvasTexture(e);t.generateMipmaps=true;t.minFilter=T.LinearMipmapLinearFilter;t.anisotropy=8;t.p=p;return t}
/** One line of the picture: a small mountain in a ring, the workshop, the calibre, a number. */
function ligne(nom,cal){if(rangs.has(nom))return rangs.get(nom);const t=marques(),k=rangs.size%LIGNES,p=t.p,y=k*64,h=hash(nom);rangs.set(nom,k);p.save();p.fillStyle=p.strokeStyle='#fff';p.lineWidth=3;p.beginPath();p.arc(34,y+32,24,0,7);p.stroke();p.beginPath();p.moveTo(16,y+44);p.lineTo(30,y+20);p.lineTo(37,y+32);p.lineTo(42,y+25);p.lineTo(52,y+44);p.closePath();p.fill();p.textBaseline='middle';p.font='600 25px "Arial Narrow","Barlow Condensed",Arial,sans-serif';p.letterSpacing='2px';p.fillText(ATELIERS[h%4],74,y+20);p.font='500 21px "Arial Narrow","Barlow Condensed",Arial,sans-serif';p.fillText(`CAL. ${cal}   N° ${String(h%899999+100000).replace(/(\d{3})(\d{3})/,'$1 $2')}   ÉPREUVE ${1+h%9}`,74,y+47);p.beginPath();p.moveTo(560,y+32);p.lineTo(620,y+32);p.stroke();p.font='600 30px "Arial Narrow","Barlow Condensed",Arial,sans-serif';p.fillText('SÛR.',640,y+34);p.beginPath();p.arc(735,y+33,8,0,7);p.fill();p.fillText('FEU',770,y+34);p.restore();t.needsUpdate=true;return k}
const CAL={'556':'5,56','762':'7,62','9':'9 mm','12':'12','40':'40 mm','85':'85 mm'};
// ---------- The shape: how far each point is from a sharp edge ----------
const PLEIN=.25,formes=new Map,file=[];let tourne=false;
/** One vertex for each corner of each triangle, so that a triangle knows the distance to its three sides. */
function ouvre(g){const I=g.index?.array;if(!I)return g;const n=I.length,h=new T.BufferGeometry;for(const k in g.attributes){const a=g.attributes[k],s=a.itemSize,b=new a.array.constructor(n*s);for(let i=0;i<n;i++)for(let j=0;j<s;j++)b[i*s+j]=a.array[I[i]*s+j];h.setAttribute(k,new T.BufferAttribute(b,s,a.normalized))}const b=new Uint16Array(n*4);for(let i=3;i<b.length;i+=4)b[i]=65535;h.setAttribute('bord',new T.BufferAttribute(b,4,true));const x=n>65535?new Uint32Array(n):new Uint16Array(n);for(let i=0;i<n;i++)x[i]=i;h.setIndex(new T.BufferAttribute(x,1));h.boundingSphere=g.boundingSphere?.clone()??null;if(!h.boundingSphere)h.computeBoundingSphere();return h}
/** x, y, z: distance to the side facing each corner when that side is a sharp convex edge (1 = 25 cm, or no edge). w: how hollow the place is (0..0.9). */
function mesure(g){const P=g.attributes.position.array,o=g.attributes.bord.array,n=P.length/9|0,K=new Map,id=new Int32Array(n*3),N=new Float32Array(n*3),q=v=>Math.round(v*50000);let c=0;
 for(let i=0;i<n*3;i++){const k=(q(P[i*3])+60000)*14411518807+(q(P[i*3+1])+60000)*120011+q(P[i*3+2])+60000;let v=K.get(k);if(v===undefined)K.set(k,v=c++);id[i]=v}
 for(let t=0;t<n;t++){const a=t*9,x=P[a+3]-P[a],y=P[a+4]-P[a+1],z=P[a+5]-P[a+2],u=P[a+6]-P[a],v=P[a+7]-P[a+1],w=P[a+8]-P[a+2];let X=y*w-z*v,Y=z*u-x*w,Z=x*v-y*u;const l=Math.hypot(X,Y,Z)||1;N[t*3]=X/l;N[t*3+1]=Y/l;N[t*3+2]=Z/l}
 const E=new Map,cote=new Int32Array(n*3).fill(-1);for(let t=0;t<n;t++)for(let k=0;k<3;k++){const a=id[t*3+(k+1)%3],b=id[t*3+(k+2)%3];if(a===b)continue;const e=a<b?a*4194304+b:b*4194304+a,f=E.get(e);if(f===undefined)E.set(e,t*3+k);else if(f>=0){cote[t*3+k]=f;cote[f]=t*3+k;E.set(e,-1)}}
 const creux=new Float32Array(c),nb=new Float32Array(c);
 for(let t=0;t<n;t++){const a=t*9,lx=[0,1,2].map(k=>{const i=t*9+((k+1)%3)*3,j=t*9+((k+2)%3)*3;return Math.hypot(P[i]-P[j],P[i+1]-P[j+1],P[i+2]-P[j+2])});const s=(lx[0]+lx[1]+lx[2])/2,A=Math.sqrt(Math.max(0,s*(s-lx[0])*(s-lx[1])*(s-lx[2])));
  for(let k=0;k<3;k++){const f=cote[t*3+k];let d=1;if(f>=0){const u=f/3|0,co=N[t*3]*N[u*3]+N[t*3+1]*N[u*3+1]+N[t*3+2]*N[u*3+2];/* the corner of the other triangle, seen from this one: behind the plane, the edge stands out */const j=f*3,i=t*9+((k+1)%3)*3,side=(P[j]-P[i])*N[t*3]+(P[j+1]-P[i+1])*N[t*3+1]+(P[j+2]-P[i+2])*N[t*3+2];if(co<.93&&side<0)d=0;if(side>0&&co<.95){const w=1-co;for(const v of[(k+1)%3,(k+2)%3]){const q=id[t*3+v];creux[q]+=w;nb[q]++}}}
   const h=lx[k]>1e-7?2*A/lx[k]:0;for(let v=0;v<3;v++)o[(t*3+v)*4+k]=d===0?(v===k?Math.min(65535,h/PLEIN*65535):0):65535}}
 for(let i=0;i<n*3;i++){const q=id[i];o[i*4+3]=nb[q]?Math.min(.9,creux[q]/nb[q]*1.1)*65535:0}g.attributes.bord.needsUpdate=true}
/** A flat place on the side of the weapon, wide enough for the marks: looked for on a map of depths of one millimetre. */
function place(G,cote){const X0=-140,NX=420,Y0=-75,NY=130,D=new Float32Array(NX*NY).fill(-1),F=new Uint8Array(NX*NY);for(const g of G){const P=g.attributes.position.array;for(let i=0;i<P.length;i+=9){const x=[P[i]*cote,P[i+3]*cote,P[i+6]*cote];if(Math.max(...x)<.004)continue;const u=[-P[i+2]*1000-X0,-P[i+5]*1000-X0,-P[i+8]*1000-X0],v=[P[i+1]*1000-Y0,P[i+4]*1000-Y0,P[i+7]*1000-Y0];const a=Math.max(0,Math.ceil(Math.min(...u))),b=Math.min(NX-1,Math.floor(Math.max(...u))),c=Math.max(0,Math.ceil(Math.min(...v))),d=Math.min(NY-1,Math.floor(Math.max(...v)));if(a>b||c>d)continue;const de=(v[1]-v[2])*(u[0]-u[2])+(u[2]-u[1])*(v[0]-v[2]);if(Math.abs(de)<1e-6)continue;const plat=Math.max(...x)-Math.min(...x)<.0009+.02*0;
   for(let y=c;y<=d;y++)for(let z=a;z<=b;z++){const l=((v[1]-v[2])*(z-u[2])+(u[2]-u[1])*(y-v[2]))/de,m=((v[2]-v[0])*(z-u[2])+(u[0]-u[2])*(y-v[2]))/de,n=1-l-m;if(l<-.001||m<-.001||n<-.001)continue;const h=l*x[0]+m*x[1]+n*x[2],i2=y*NX+z;if(h>D[i2]){D[i2]=h;F[i2]=plat?1:0}}}}
 let best=null;for(const[w,h]of[[64,6],[54,5],[44,4],[34,3]]){for(let y=2;y<NY-h-2;y+=1)for(let z=2;z<NX-w-2;z+=3){let lo=9,hi=-9,ok=true;for(let j=0;j<=h&&ok;j++)for(let i=0;i<=w;i+=2){const k=(y+j)*NX+z+i,d=D[k];if(d<.004||!F[k]){ok=false;break}lo=Math.min(lo,d);hi=Math.max(hi,d);if(hi-lo>.0008){ok=false;break}}if(!ok)continue;const cx=z+w/2+X0,cy=y+h/2+Y0,s=-Math.abs(cx-55)*.5-Math.abs(cy+5)*1.4+hi*900;if(!best||s>best.s)best={s,r:[(z+X0+.5)/1000,(y+Y0+.4)/1000,w/1000,h/1000],x:lo}}if(best)return best}return null}
function pas(){const t0=performance.now();while(file.length&&performance.now()-t0<7)file.shift()();if(file.length)setTimeout(pas,18);else tourne=false}
const plusTard=f=>{file.push(f);if(!tourne){tourne=true;setTimeout(pas,30)}};
/** Everything at once (benches, loading screens). */
export function finit(){while(file.length)file.shift()()}
// ---------- The material ----------
const moyennes=new WeakMap;/** How light a picture is on the whole: what is darker or lighter than that is kept as a nuance. */
function moyenne(t){const i=t?.image;if(!i?.width)return .02;if(moyennes.has(i))return moyennes.get(i);let v=.02;try{const e=document.createElement('canvas');e.width=e.height=48;const p=e.getContext('2d',{willReadFrequently:true});p.drawImage(i,0,0,48,48);const d=p.getImageData(0,0,48,48).data,L=[];for(let k=0;k<d.length;k+=4){const l=(.3*(d[k]/255)**2.2+.59*(d[k+1]/255)**2.2+.11*(d[k+2]/255)**2.2);if(l>.0015)L.push(l)}L.sort((a,b)=>a-b);v=L.length?clamp(L[L.length*.5|0],.004,.35):.02}catch{}moyennes.set(i,v);return v}
const peaux=new Map,VIDE=new T.Vector4(0,0,0,0);
const TETE=`varying vec3 vUp,vUn;varying vec4 vUb;uniform sampler2D uFin,uMq;uniform vec3 uAc,uPo;uniform vec4 uK,uMd,uMg,uMv;float uE,uCr,uH,uMt,uBo,uGr;
vec4 uTri(float k){vec3 w=pow(abs(normalize(vUn)),vec3(6.));w/=w.x+w.y+w.z;return texture2D(uFin,vUp.zy*k)*w.x+texture2D(uFin,vUp.zx*k+.37)*w.y+texture2D(uFin,vUp.xy*k+.71)*w.z;}
float uGrave(vec4 r,float s){if(r.z<=0.||vUn.x*s<.8)return 0.;vec2 q=(vec2(-vUp.z,vUp.y)-r.xy)/r.zw;if(q.x<0.||q.x>1.||q.y<0.||q.y>1.)return 0.;if(s<0.)q.x=1.-q.x;return texture2D(uMq,vec2(q.x*uMv.z+uMv.w,uMv.x-(1.-q.y)*uMv.y)).r;}
`;
const AVANT=`#ifdef USE_MAP
 diffuseColor*=texture2D(map,vMapUv);
#endif
 vec4 uF=uTri(21.),uL=uTri(4.1);uMt=metalness;
#ifdef USE_METALNESSMAP
 uMt*=texture2D(metalnessMap,vMetalnessMapUv).b;
#endif
 uMt=max(uMt,uK.w);{vec3 c=diffuseColor.rgb;float y=dot(c,vec3(.3,.59,.11)),hi=max(c.r,max(c.g,c.b)),lo=min(c.r,min(c.g,c.b)),sa=(hi-lo)/max(hi,.004);
 uBo=smoothstep(1.7,2.6,c.r/max(c.b,.004))*smoothstep(.008,.026,c.r-c.b);float vif=max(max(uBo,smoothstep(.24,.42,y)),smoothstep(.5,.75,sa)*smoothstep(.02,.05,hi));
 vec3 n=mix(uPo,uAc,smoothstep(.30,.62,uMt))*(.40+.60*clamp(y/uK.x,.30,1.9));n*=.93+.14*uL.b;diffuseColor.rgb=mix(max(c,vec3(.028)),n,uK.y*(1.-vif));diffuseColor.rgb*=mix(1.,.86+.28*uF.g,uBo);}
#undef USE_MAP
#include <map_fragment>
`;
const APRES=`{float ok=step(vUb.w,.95),d=min(min(vUb.x,vUb.y),vUb.z)*250.,l=.16+1.15*smoothstep(.44,.72,uL.a)+.42*smoothstep(.40,.70,uF.a);uE=ok*(1.-smoothstep(.35,1.,d/l))*uK.z;uE*=.55+.45*smoothstep(.30,.55,uF.a+uL.b*.3);/* thinner than a dot of the screen: it fades instead of sparkling */vec3 fw=fwidth(vUp);uE*=clamp(l*.00075/max(max(fw.x,max(fw.y,fw.z)),1e-6),0.,1.);
 uCr=ok*smoothstep(.10,.75,vUb.w);float ray=smoothstep(.60,.86,uF.r)*smoothstep(.38,.62,uL.b)*uK.z,me=smoothstep(.30,.62,uMt)*(1.-uBo);uGr=max(uGrave(uMd,1.),uGrave(uMg,-1.));
 vec3 c=diffuseColor.rgb;c=mix(c,mix(c*1.75+.02,vec3(.50,.49,.47),me),uE*mix(.55,.86,me));c=mix(c,c*1.5+vec3(.05),ray*mix(.35,.75,me));c*=1.-.55*uCr;c=mix(c,vec3(.072,.058,.042),uCr*.32*smoothstep(.35,.7,uL.b));c*=mix(1.,.93+.14*uF.g,1.-me);c=mix(c,mix(c*.30,vec3(.55,.54,.50),.0),uGr*.85);diffuseColor.rgb=c;
 uH=(uF.r-.5)*mix(.00003,.00007,me)+(uF.g-.5)*mix(.000085,.000012,me)-uE*.00006-uGr*.00016;}
`;
const RUGUEUX=`#include <roughnessmap_fragment>
{float me=smoothstep(.30,.62,uMt)*(1.-uBo);roughnessFactor=clamp(roughnessFactor,.30,.86);roughnessFactor=mix(roughnessFactor,roughnessFactor*.72,smoothstep(.52,.80,uL.b)*me*.9);roughnessFactor=mix(roughnessFactor,mix(.52,.30,me),uE*.8);roughnessFactor=clamp(roughnessFactor+uCr*.16+(uF.g-.5)*.10,.18,.95);}`;
/** The picture of the paint comes between AVANT and APRES (camos.js puts it right after map_fragment). */
function peau(M,nom,cal){const id=M.uuid+(nom??'');if(peaux.has(id))return peaux.get(id);const m=M.clone(),before=M.onBeforeCompile,cle=M.customProgramCacheKey?.bind(M);m.name=M.name;const b=M.name.split('|')[0],[ac,po,k,me=0]=TEINTES[b]??TEINTES.defaut,U=m.userData.usure={uFin:{value:fine()},uMq:{value:marques()},uAc:{value:new T.Vector3(...ac)},uPo:{value:new T.Vector3(...po)},uK:{value:new T.Vector4(moyenne(M.map),k,1,me)},uMd:{value:VIDE},uMg:{value:VIDE},uMv:{value:VIDE}};
 m.onBeforeCompile=(s,r)=>{before?.call(M,s,r);U.uK.value.x=moyenne(M.map);Object.assign(s.uniforms,U);s.vertexShader='attribute vec4 bord;varying vec3 vUp,vUn;varying vec4 vUb;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvUp=position;vUn=normal;vUb=bord;');
  s.fragmentShader=TETE+s.fragmentShader.replace('#include <map_fragment>',AVANT+APRES).replace('#include <roughnessmap_fragment>',RUGUEUX).replace('#include <metalnessmap_fragment>','#include <metalnessmap_fragment>\nmetalnessFactor=mix(mix(metalnessFactor,min(metalnessFactor,.88),1.-uE),1.,uE*smoothstep(.30,.62,uMt)*(1.-uBo));metalnessFactor*=1.-.6*uCr;metalnessFactor*=1.-uBo;').replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
{vec3 px=dFdx(-vViewPosition),py=dFdy(-vViewPosition);float hx=dFdx(uH),hy=dFdy(uH);vec3 a=cross(py,normal),b=cross(normal,px);float e=dot(px,a);vec3 g=sign(e)*(hx*a+hy*b);if(abs(e)>0.)normal=normalize(abs(e)*normal-g*smoothstep(1.6,.5,-vViewPosition.z*0.+length(vViewPosition)));}`)};
 m.customProgramCacheKey=()=>(cle?.()??'')+'usure';peaux.set(id,m);if(nom){U.k=ligne(nom,cal);U.uMv.value=new T.Vector4(1-U.k*64/2048,64/2048,.42,.0)}return m}
/** Dresses the pieces of one asset. o: what W.single gives, n: its name, x: {nom, cal} when it is the body of a weapon (it gets the marks). */
export function beau(o,n,x){/* the scopes keep their own skin: their glass is in the same picture */if(/lunette|^opt_/.test(n))return o;const G=[];let i=0;o.traverse(m=>{if(!m.isMesh)return;const k=n+'|'+i++,M=m.material;if(!M?.isMeshStandardMaterial||!/^Arme/.test(M.name)||EXCLUS.test(M.name))return;let g=formes.get(k);if(!g){g=ouvre(m.geometry);formes.set(k,g);const h=g;plusTard(()=>mesure(h))}m.geometry=g;m.material=peau(M,x?.nom,CAL[x?.cal]??x?.cal);G.push([g,m.material])});
 if(x&&G.length&&!G[0][1].userData.usure.pose){for(const[,m]of G)m.userData.usure.pose=1;plusTard(()=>{for(const[c,u]of[[1,'uMd'],[-1,'uMg']]){const p=place(G.map(g=>g[0]),c);if(p)for(const[,m]of G)m.userData.usure[u].value=new T.Vector4(...p.r)}})}return o}
