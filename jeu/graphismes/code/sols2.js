// The ground of the streets: paving with true hollows near the eye, gutters, kerbs of 14 cm made of one stone after the other, pavements in slabs, manholes and grates of our own, puddles that mirror the sky, mud, tyre marks, dead leaves where the wind leaves them, grass in the joints, and an edge that melts into the meadow.
// One drawing of the place says everything: how far each point is from the kerb. Streets that meet, squares and bends come out of it by themselves, with rounded corners.
import * as T from 'three';
import {US} from './murs.js';
import {Solid} from './solide.js';
import {COTE,images} from './murs2.js';
import {JOINTS} from './sols2_points.js';import {uMonts} from './iles.js';
const alea=g=>()=>{g|=0;g=g+0x6D2B79F5|0;let t=Math.imul(g^g>>>15,1|g);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296},lisse=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
const bruit=(x,z)=>{const h=(i,j)=>{const s=Math.sin(i*127.1+j*311.7)*43758.5453;return s-Math.floor(s)},i=Math.floor(x),j=Math.floor(z),u=lisse(0,1,x-i),v=lisse(0,1,z-j);return(h(i,j)*(1-u)+h(i+1,j)*u)*(1-v)+(h(i,j+1)*(1-u)+h(i+1,j+1)*u)*v};
// ---------- The shader ----------
/** Water, mud, moss, relief of each kind of ground (metres of depth). Water: 0 dry, .5 after the rain. */
const VERT=`#include <project_vertex>
 {vec4 w=vec4(transformed,1.);
 #ifdef USE_INSTANCING
 w=instanceMatrix*w;
 #endif
 vW=(modelMatrix*w).xyz;}vLoc=transformed;
 #ifdef LIBRE
 vB=vec4((1.-color.r)*1.6,0.,.8+(1.-color.g)*1.3,1.-.6*color.b);
 #ifdef TROTTOIR
 vB.y=(1.-color.r)*1.2;
 #endif
 #elif defined(FIXE)
 vB=vec4(9.,0.,99.,1.);
 #else
 vB=bord;
 #endif`;
const TETE=`varying vec3 vW,vLoc;varying vec4 vB;uniform sampler2D usA,usB,boC;uniform vec4 uS,uP;uniform float uF,uProf,uBoK;
#ifdef MONTS
uniform sampler2D tMo;uniform float uMt;float oM=1.;
#endif
#ifdef CAMPAGNE
uniform sampler2D grC;
#endif
#ifdef DALLES
uniform vec4 uD;uniform vec2 uD2;vec4 dal,uSl;float cou=99.;
/* the slabs follow each of the three quays (their angles: 27.5, 6.3 and -25.2 degrees); where two quays meet, a drain */
void quais(vec2 w){vec2 e=step(uD.xy,w)*step(w,uD.zw);float s1=dot(w-vec2(379.,187.),vec2(.956,-.292)),s2=dot(w-vec2(440.,184.),vec2(.986,.165)),i=e.x*e.y,a=i<.5?.4:s1<0.?-.48:s2<0.?-.11:.44;cou=i<.5?99.:min(abs(s1),abs(s2));uSl=vec4(cos(a),sin(a),1./uD2.x,0.);}
#define uS uSl
#endif
float humide=0.;vec2 uvP,dxP,dyP;float hP=1.,oP=1.,sP=1.,lP=0.;vec4 aP;
float hz(vec2 u){return clamp((textureGrad(roughnessMap,u,dxP,dyP).a-.25)*1.3333,0.,1.);}`;
/* the great slabs of a quay (o.dalles: x0, z0, x1, z1 of the place where the ground is painted): each one is another piece of the picture, with its own age; oil, wheels, rust, a few painted bays */
const DALLES0=`{vec2 ce=floor(uvP*3.);dal=vec4(fract(sin(vec2(dot(ce,vec2(127.1,311.7)),dot(ce,vec2(269.5,183.3))))*43758.5),uvP*uD2.x);uvP+=floor(dal.xy*2.99)/3.;}`,
DALLES1=`{float k=dal.x,neuf=step(.90,fract(k*7.31+dal.y*3.7)),vx=step(fract(k*5.7+dal.y*9.1),.10);vec2 p=dal.zw;
 c*=1.13*mix(.82,1.15,k)*mix(vec3(1.05,1.,.93),vec3(.95,1.,1.05),dal.y);float l=dot(c,vec3(.33));c=mix(c,mix(vec3(l),c,.35)*1.24,neuf);c=mix(c,c*vec3(.70,.72,.76),vx);
 /* where the lorries turn */vec2 v=p+vec2(3.1*sin(p.y*.11),2.6*sin(p.x*.085+1.));float a=abs(fract(v.y/19.)-.5)*19.,b=abs(fract(v.x/27.+.3)-.5)*27.,t=exp(-pow(abs(a-1.15)/.28,2.))+.8*exp(-pow(abs(b-1.15)/.28,2.));c*=1.-.34*min(t,1.)*smoothstep(.30,.62,m2.r*.6+m1.g*.4);
 /* oil, rust */float o=smoothstep(.63,.74,m1.b*.55+m2.g*.45);c=mix(c,c*vec3(.40,.39,.40),o*.75);r=mix(r,.42,o*.6);float ru=smoothstep(.60,.80,m1.g*.5+m3*.5);c=mix(c,c*vec3(1.08,.76,.50),ru*.55);
 vec2 e0=step(uD.xy,w)*step(w,uD.zw);if(e0.x*e0.y>0.){/* the bays: a thick line around, some of them hatched */vec2 q=p/vec2(29.333,21.333),n=floor(q);vec2 h=fract(sin(vec2(dot(n,vec2(41.3,289.1)),dot(n,vec2(113.5,71.7))))*24634.6);if(h.x<.62){vec2 g=(q-n-.5)*vec2(29.333,21.333),d2=abs(g)-vec2(6.,4.);float f=max(d2.x,d2.y),fw=max(length(vec2(dFdx(f),dFdy(f))),.004),li=smoothstep(.09+fw,.09-fw*.2,abs(f));if(h.y<.42&&f<0.){float z=abs(fract((g.x+g.y)/1.5)-.5)*1.5,fz=max(.02,fw*1.6);li=max(li,smoothstep(.20+fz,.20-fz,z)*step(3.,abs(g.x)));}
  li*=smoothstep(.20,.52,m1.r*.55+m2.b*.30+(H-.5)*.35+.12)*(1.-.5*min(t,1.));c=mix(c,(h.y<.72?vec3(.60,.36,.035):vec3(.56,.55,.51))*(.78+.4*m1.r),li*.86);r=mix(r,.55,li*.6);}
 if(cou<.6){float fc=max(fwidth(cou),.004);c=mix(c,vec3(.40,.39,.37)*(.8+.4*m1.r),smoothstep(.34+fc,.34-fc,cou));c=mix(c,vec3(.030,.030,.032),smoothstep(.16+fc,.16-fc,cou));}}}`;
const COULEUR=`{vec2 w=vW.xz;lP=length(vViewPosition);
 #ifdef DALLES
 quais(w);
 #endif

 #if defined(PIERRE)||defined(LIBRE)
 uvP=vMapUv;
 #else
 uvP=vec2(uS.x*w.x+uS.y*w.y,-uS.y*w.x+uS.x*w.y)*uS.z;
 #endif
 dxP=dFdx(uvP);dyP=dFdy(uvP);
 #ifdef DALLES
 ${DALLES0}
 #endif
 mat2 W2=mat2(uS.x,-uS.y,uS.y,uS.x)*uS.z;
 #ifdef LIBRE
 {/* how the picture lies on the ground here */vec2 a=dFdx(w),b=dFdy(w);float e=a.x*b.y-a.y*b.x;if(abs(e)>1e-9)W2=mat2(dxP,dyP)*mat2(b.y,-a.y,-b.x,a.x)/e;}
 #endif
 #ifdef CREUX
 float pf=smoothstep(10.,6.,lP)*step(.5,uF);
 if(pf>0.){vec3 V=normalize(cameraPosition-vW);vec2 v=W2*V.xz/max(V.y,.16)*uProf*pf;float n=floor(mix(20.,8.,V.y)*mix(.55,1.,step(1.5,uF))),z=1.,a=hz(uvP),b=a;vec2 pas=v/n;
  for(int i=0;i<20;i++){if(a>=z||float(i)>=n)break;b=a;uvP-=pas;z-=1./n;a=hz(uvP);}
  float k=clamp((a-z)/max(a-z+(z+1./n)-b,.0001),0.,1.);uvP+=pas*k;
  #if NUM_DIR_LIGHTS > 0
  if(lP<7.&&uF>.5){vec3 L=(vec4(directionalLights[0].direction,0.)*viewMatrix).xyz;if(L.y>.05){float h0=hz(uvP)+.03;vec2 l=W2*L.xz/max(L.y,.18)*uProf*(1.-h0);float o=0.;for(int i=1;i<7;i++){float q=float(i)/6.;o=max(o,(hz(uvP+l*q)-mix(h0,1.,q))*(1.3-.5*q));}sP=1.-smoothstep(0.,.16,o)*smoothstep(7.,4.5,lP)*.85;}}
  #endif
 }
 #endif
 diffuseColor*=textureGrad(map,uvP,dxP,dyP);aP=textureGrad(roughnessMap,uvP,dxP,dyP);hP=clamp((aP.a-.25)*1.3333,0.,1.);
}`;
const RELIEF=`{vec2 w=vW.xz,wx=dFdx(w),wy=dFdy(w);vec3 c=diffuseColor.rgb;float r=aP.g,d=vB.x,H=hP;oP=aP.r;vec4 m2=texture2D(usA,w*.041+vec2(.37,.11)),m1=texture2D(usA,w*.25);float m3=texture2D(usA,w*.0173+vec2(.52,.31)).b;
 #ifdef DALLES
 ${DALLES1}
 #endif

 vec2 nq=textureGrad(normalMap,uvP,dxP,dyP).xy*2.-1.;float nz=sqrt(max(.05,1.-dot(nq,nq)));vec3 N;
 #if defined(PIERRE)||defined(LIBRE)
 N=normalize(tbn*vec3(nq.x,-nq.y,nz));
 #ifdef LIBRE
 oP*=vB.w;
 #else
 c*=vB.w;
 #endif
 #else
 {vec3 g=normalize(vNormal);N=normalize(g*nz+mat3(viewMatrix)*(vec3(uS.x,0.,uS.y)*nq.x-vec3(-uS.y,0.,uS.x)*nq.y));}
 #endif
 vec4 dt=vec4(.5);float f1=1.-smoothstep(6.,20.,lP);if(uF>.5&&f1>0.)dt=textureGrad(usB,w*2.1,wx*2.1,wy*2.1);float g=(dt.b-.5)*f1;vec2 q=(dt.xy*2.-1.)*f1*.22;
 c*=mix(vec3(1.03,1.,.95),vec3(.95,1.,1.04),m2.b)*mix(.76+.42*m2.r,.90+.17*m2.r,smoothstep(18.,70.,lP))*(.90+.18*m1.r)*(1.+g*.35);
 #if defined(MONTS)&&defined(CHAUSSEE)&&!defined(BITUME)
 c*=vec3(.80,.81,.83);
 #endif
 float roue=0.,boue=0.,eau=uP.x,mousse=uP.z;
 #ifdef CHAUSSEE
 /* where the wheels go, the stones shine and nothing grows */
 float la=abs(vB.z);roue=exp(-(la-.80)*(la-.80)*11.)*step(la,8.)*(.55+.45*m2.r);r-=.13*roue;c*=1.-.13*roue;mousse*=1.-.75*exp(-la*la*.10);mousse+=.45*uP.z*exp(-max(d,0.)*1.3);
 boue=uP.y*(smoothstep(.50,.80,m3*.7+m1.r*.3)*.8+vB.y*(1.-smoothstep(.1,1.9,d+(m1.r-.5)*1.2))*1.25)+.10*roue*uP.y;
 float niveau=eau*1.05+(m3-.5)*1.35+(m2.b-.5)*.75+(m1.b-.5)*.30+.30*exp(-max(d,0.)*2.2)*(1.-vB.y)-.97;
 #elif defined(TROTTOIR)
 {float mu=1.-smoothstep(.0,.55,vB.y+(m1.r-.5)*.35);c*=1.-.42*mu;mousse=mousse*.55+.55*uP.z*mu;boue=uP.y*mu*.35;}
 float niveau=eau*.85+(m3-.5)*1.6+(m2.b-.5)*.6+(m1.b-.5)*.2-.98;
 #else
 float niveau=eau*1.0+(m3-.5)*1.5+(m1.b-.5)*.35-.80+vB.y*.62;mousse*=.8;boue=uP.y*vB.y*.35;
 #endif
 #ifdef CAMPAGNE
 {float br=(m1.r-.5)*.75+(dt.a-.5)*.30*f1+(m2.b-.5)*.5,ta=smoothstep(.02,.13,d-.32+br*.62);
  /* the line in the middle, almost gone */
  float li=smoothstep(.075,.055,abs(vB.z))*step(fract(vB.w/7.5),.42)*smoothstep(.30,.62,m1.b*.55+m2.r*.45+(H-.5)*.5)*smoothstep(-.12,.10,H-.42+(m1.r-.5)*.5);c=mix(c,vec3(.50,.485,.42)*(.8+.3*m1.r),li*.80);
  /* holes where the stones show */
  float tr=smoothstep(.69,.75,m1.b*.50+m3*.30+m2.r*.20+smoothstep(1.6,.2,d)*.05);
  float gv=max(1.-ta,tr);if(gv>.01){vec2 u=w*.5;vec3 o=textureGrad(grC,u,wx*.5,wy*.5).rgb;float l=dot(o,vec3(.33));o=mix(o,vec3(.30,.255,.19)*(.45+l*2.),.38)*(.72+.4*m2.r);float k=smoothstep(.35,.65,gv+(l-.22)*.9*gv*(1.-gv)*4.);c=mix(c,o,k);r=mix(r,.93,k);H=mix(H,clamp(l*2.2-.05-.35*tr,0.,1.),k);N=normalize(mix(N,normalize(vNormal)+mat3(viewMatrix)*vec3(nq.x,0.,nq.y)*1.2,k));q*=1.+1.5*k;boue*=1.-.4*k;niveau+=.30*tr;}
  c*=1.-.30*smoothstep(.10,.0,abs(ta-.5)*.2)*step(.05,ta)*step(ta,.95);c=mix(c,c*vec3(.80,.81,.83),ta*(1.-gv));}
 #endif
 #ifdef BITUME
 /* old repairs: rectangles of another black, their edges sealed with tar */
 {vec2 p=vec2(uS.x*w.x+uS.y*w.y,-uS.y*w.x+uS.x*w.y),ce=floor(p/5.2);vec2 h=fract(sin(vec2(dot(ce,vec2(127.1,311.7)),dot(ce,vec2(269.5,183.3))))*43758.5);vec2 e=abs(p-ce*5.2-2.6-(h-.5)*2.)-vec2(.5+h.x*.7,.4+h.y*1.1);float b=max(e.x,e.y)+(m1.r-.5)*.03,o=step(.52,fract(h.x*7.3+h.y*3.1));c=mix(c,c*vec3(.70,.71,.74),o*smoothstep(.01,-.01,b));c=mix(c,vec3(.020),o*smoothstep(.030,.018,abs(b))*.8);r=mix(r,.6,o*smoothstep(.03,.018,abs(b)));mousse*=.35;}
 #endif
 {float mo=mousse*smoothstep(.62,.12,H)*smoothstep(.34,.66,m2.b*.55+m1.r*.45+(dt.a-.5)*.4*f1+mousse*.12);mo=clamp(mo*1.5,0.,1.);c=mix(c,mix(vec3(.050,.066,.020),vec3(.135,.155,.050),clamp(m1.b*.7+g+.1,0.,1.)),mo*.90);r=mix(r,.97,mo);H=mix(H,H+.10,mo);q*=1.+1.6*mo;}
 if(boue>.02){vec2 u=w*uBoK;float bh=clamp((m1.r-.5)*.30+g*.25,-.4,.4),b=smoothstep(-.02,.20,boue*1.15-H*.85+bh+.05);if(b>0.){vec3 o=textureGrad(boC,u,wx*uBoK,wy*uBoK).rgb*(1.05+.5*g);
  #if defined(CHAUSSEE)&&defined(BITUME)
  float tr=smoothstep(.45,.8,roue)*b,pa=abs(fract(vB.w*9.+abs(fract(vB.z*7.)-.5)*1.4)-.5);o*=1.-.24*tr*smoothstep(.20,.30,pa);q.x+=tr*(smoothstep(.18,.26,pa)-smoothstep(.30,.38,pa))*.35*smoothstep(9.,4.,lP);
  #endif
  c=mix(c,o,b*.93);r=mix(r,.86,b);H=mix(H,max(H,boue*.6),b);oP=mix(oP,1.,b*.7);N=normalize(mix(N,normalize(vNormal),b*.75));sP=mix(sP,1.,b*.7);q*=1.+1.2*b;}}
 /* water: first damp, then the joints, then the stones */
 /* temps sec : plus de flaques qui refletent les nuages en taches blanches ; sous la pluie, comme avant */niveau+=uP.w-.24*(1.-smoothstep(.06,.30,uP.x));float hu=smoothstep(-.60,.02,niveau),fl=smoothstep(.0,.07,niveau-H*.34);c*=mix(vec3(1.),vec3(.56,.555,.55),hu);r=mix(r,min(r,.46),hu*.85);c*=mix(vec3(1.),vec3(.50,.49,.45),fl);r=mix(r-g*.10,.035,fl);oP=mix(oP,1.,fl);sP=mix(sP,1.,fl*.8);
 #ifdef BORD_DOUX
 diffuseColor.a*=mix(1.,smoothstep(-.02,.16,d+(m1.r-.5)*.85+(H-.5)*.22+(dt.a-.5)*.25
 #ifdef CAMPAGNE
 /* earth and grass eat the edge of a road, by bites of a metre or two */+.44+(m2.b-.5)*1.15+(m2.r-.5)*.55
 #endif
 ),step(.02,vB.y));
 #endif
 #ifdef MONTS
 {/* the shade kept in the picture of the map, the snow of the heights: packed where the wheels go, thick along the edges */vec3 m=texture2D(tMo,(w+448.5)/897.).rgb;oM=m.r;float ng=uMt*smoothstep(.34,.60,m.b+(m2.b-.5)*.35+(m1.r-.5)*.25);if(ng>.01){float ep=ng*clamp(.80-.95*roue+(m1.b-.5)*1.1+(m2.r-.5)*.5+.35*exp(-max(d,0.)*1.1)-.30*H,0.,1.);ep=smoothstep(.10,.46,ep);
  #ifdef TROTTOIR
  ep=ng*smoothstep(.30,.62,m1.b*.55+m2.r*.30+.30*(1.-smoothstep(0.,.8,vB.y))+.22*(1.-H));
  #endif
  c=mix(c,vec3(.345,.390,.465)*(1.30+.22*m1.r+.10*g),ep);r=mix(r,.62,ep);N=normalize(mix(N,normalize(vNormal),ep*.8));oP=mix(oP,1.,ep*.8);sP=mix(sP,1.,ep);humide=0.;fl*=1.-ep;c*=mix(1.,.80,ng*(1.-ep));}}
 #endif
 N=normalize(N+mat3(viewMatrix)*vec3(q.x,0.,q.y)*.5);normal=normalize(mix(N,normalize(vNormal),fl));diffuseColor.rgb=max(c,vec3(0.));roughnessFactor=clamp(r,.035,1.);humide=fl;}`;
const OMBRE=`{float o=mix(1.,oP,.9);
#ifdef MONTS
o*=mix(.40,1.,oM);reflectedLight.directDiffuse*=mix(.75,1.,oM);
#endif
reflectedLight.indirectDiffuse*=o;reflectedLight.indirectSpecular*=mix(o,1.,humide);reflectedLight.directDiffuse*=sP;reflectedLight.directSpecular*=sP;}`;
/** Dresses a ground. genre: CHAUSSEE, TROTTOIR or PIERRE; o: {angle, eau, boue, mousse, mouille, prof, boueT} */
export function sol2(m,nom,genre,o={}){const k=1/(COTE[nom]??2),a=o.angle??0,P=o.prof??0;m.normalScale.set(1,-1);m.roughness=1;m.metalness=0;m.metalnessMap=null;const u={usA:US.a,usB:US.b,uF:US.fin,boC:{value:o.boueT??m.map},uBoK:{value:1/3},uS:{value:new T.Vector4(Math.cos(a),Math.sin(a),k,0)},uP:{value:new T.Vector4(o.eau??.4,o.boue??.4,o.mousse??.6,o.mouille??0)},uProf:{value:P}},def=`#define ${genre}\n${P>0?'#define CREUX\n':''}${/asphalte/.test(nom)?'#define BITUME\n':''}${o.doux?'#define BORD_DOUX\n':''}${o.libre?'#define LIBRE\n':''}${o.monts?'#define MONTS\n':''}${o.gravier?'#define CAMPAGNE\n':''}${o.fixe?'#define FIXE\n':''}${o.dalles?'#define DALLES\n':''}`;if(o.monts){u.tMo=o.monts;/* the snow of the heights: only on the big map; the picture of shade of a small map is white everywhere */u.uMt=uMonts}if(o.gravier)u.grC={value:o.gravier};if(o.dalles){u.uD={value:new T.Vector4(...o.dalles)};u.uD2={value:new T.Vector2(1/k,0)}}m.userData.sol=u;
 m.onBeforeCompile=s=>{Object.assign(s.uniforms,u);s.vertexShader=def+'varying vec3 vW,vLoc;varying vec4 vB;attribute vec4 '+(o.libre?'color':'bord')+';\n'+s.vertexShader.replace('#include <project_vertex>',VERT);
  s.fragmentShader=def+s.fragmentShader.replace('#include <lights_pars_begin>','#include <lights_pars_begin>\n/* float humide */').replace('#include <common>','#include <common>\nvarying vec3 vW;').replace('#include <clipping_planes_pars_fragment>','#include <clipping_planes_pars_fragment>\n'+TETE.replace('varying vec3 vW,vLoc;','varying vec3 vLoc;')).replace('#include <map_fragment>',COULEUR).replace('#include <roughnessmap_fragment>','float roughnessFactor=aP.g;').replace('#include <metalnessmap_fragment>','float metalnessFactor=0.;').replace('#include <normal_fragment_maps>',RELIEF).replace('#include <aomap_fragment>',OMBRE)};
 m.customProgramCacheKey=()=>'sol2'+def;m.needsUpdate=true;return m}
/** The same skins for a ground whose shape was made elsewhere: it keeps its own uv (metres/COTE) and tells with its colours (4 numbers): red wet earth and gutter, green where the wheels go, blue shade. */
export async function matiereRue(nom,tex,o={}){const[m,b]=await Promise.all([images(nom,tex),images('sol_boue',tex)]);if(/asphalte/.test(nom))o={mousse:.3,...o};const g=/trottoir/.test(nom)?'TROTTOIR':/bordure/.test(nom)?'PIERRE':'CHAUSSEE';return sol2(m,nom,g,{prof:PROF2[nom]??0,boueT:b.map,...o,libre:1})}
const PROF2={sol_paves:.034,sol_paves_place:.022};
// ---------- The drawing of the place ----------
/** voies: [{pts:[[x,y]…], l: width between the kerbs, t:[left, right] pavements (0: none, the edge melts into the grass)}]; places: [{pts: the corners, t}]. x to the east, y to the north, as in cartes.js. */
export function dessin(p){const V=(p.voies??[]).map(v=>{if(v.brut){/* points close together, [x,y,height]: taken as they are; tg, td: width of the pavements at each point */const c=v.pts.map(([x,y,h])=>[x,-y,h]);let L=0;return{l:v.l??5.4,t:v.t??[1.6,1.6],tg:v.tg,td:v.td,h:1,c,s:c.map((b,i)=>i?L+=Math.hypot(b[0]-c[i-1][0],b[1]-c[i-1][1]):0)}}const q=v.pts.map(([x,y])=>[x,-y]),c=[];/* bends made round */for(let i=0;i<q.length-1;i++){const a=q[Math.max(0,i-1)],b=q[i],d=q[i+1],e=q[Math.min(q.length-1,i+2)],n=Math.max(1,Math.ceil(Math.hypot(d[0]-b[0],d[1]-b[1])/1.5));for(let j=0;j<n;j++){const t=j/n,t2=t*t,t3=t2*t,f=k=>.5*(2*b[k]+(d[k]-a[k])*t+(2*a[k]-5*b[k]+4*d[k]-e[k])*t2+(3*b[k]-a[k]-3*d[k]+e[k])*t3);c.push(q.length>2?[f(0),f(1)]:[b[0]+(d[0]-b[0])*t,b[1]+(d[1]-b[1])*t])}}c.push(q.at(-1));let L=0;const s=c.map((b,i)=>i?L+=Math.hypot(b[0]-c[i-1][0],b[1]-c[i-1][1]):0);return{l:v.l??5.4,t:v.t??[1.6,1.6],c,s}}),
  P=(p.places??[]).map(q=>({t:q.t??0,c:q.pts.map(([x,y])=>[x,-y])}));
 const poly=(c,x,z)=>{let d=1e9,s=1;for(let i=0,j=c.length-1;i<c.length;j=i++){const ex=c[j][0]-c[i][0],ez=c[j][1]-c[i][1],wx=x-c[i][0],wz=z-c[i][1],t=Math.min(1,Math.max(0,(wx*ex+wz*ez)/(ex*ex+ez*ez||1)));d=Math.min(d,(wx-ex*t)**2+(wz-ez*t)**2);const a=z>=c[i][1],b=z<c[j][1],k=ex*wz>ez*wx;if(a&&b&&k||!a&&!b&&!k)s=-s}return s*Math.sqrt(d)};
 /* nearest point of a street: distance, side, metres along it. Its free ends go on three metres, then everything is cut */
 const voie=(v,x,z)=>{let b=1e9,r=null;const c=v.c;for(let i=1;i<c.length;i++){const A=c[i-1],B=c[i],dx=B[0]-A[0],dz=B[1]-A[1],q=dx*dx+dz*dz||1;let t=((x-A[0])*dx+(z-A[1])*dz)/q;const m=Math.sqrt(q);t=Math.min(i===c.length-1&&v.f1?1+4/m:1,Math.max(i===1&&v.f0?-4/m:0,t));const X=x-A[0]-dx*t,Z=z-A[1]-dz*t,d=X*X+Z*Z;if(d<b){b=d;r={la:(X*-dz+Z*dx)/m,s:v.s[i-1]+m*t,i,q:Math.min(1,Math.max(0,t))}}}r.d=Math.sqrt(b);if(v.h)r.h=c[r.i-1][2]+(c[r.i][2]-c[r.i-1][2])*r.q;const g=r.la<0?v.tg:v.td;r.t=g?g[r.i-1]+(g[r.i]-g[r.i-1])*r.q:v.t[r.la<0?0:1];return r};
 const bouts=[];V.forEach((v,i)=>{for(const f of[0,1]){const e=f?v.c.at(-1):v.c[0],n=f?v.c.at(-2):v.c[1],m=Math.hypot(e[0]-n[0],e[1]-n[1])||1,libre=!P.some(q=>poly(q.c,...e)<.3)&&!V.some((o,j)=>j!==i&&voie(o,...e).d<o.l/2+.3);v['f'+f]=libre;if(libre)bouts.push({x:e[0],z:e[1],dx:(e[0]-n[0])/m,dz:(e[1]-n[1])/m,r:v.l/2+Math.max(...v.t)+1.6})}});
 const smin=(a,b,k)=>{const h=Math.max(k-Math.abs(a-b),0)/k;return Math.min(a,b)-h*h*k*.25},R=p.rayon??2.6;
 /** All that is known of a point: d inside the kerb (+) or out (-), e inside the pavement (+), t width of the pavement here, la and s along the nearest street, fin before the cut (+). */
 const lit=(x,z)=>{let D=1e9,E=1e9,la=99,s=0,best=1e9,tr=0,n=0,hs=0,hw=0;for(const v of V){const r=voie(v,x,z),a=r.d-v.l/2,t=r.t;if(v.h){const w=1/(r.d*r.d+.04)**2;hs+=r.h*w;hw+=w}if(a<best){best=a;la=r.la;s=r.s;tr=t}if(a<.4)n++;D=smin(D,a,R);E=smin(E,t>.05?a-.18-t:a+.0,R)}for(const q of P){const a=poly(q.c,x,z);if(a<best){best=a;tr=q.t;la=99}if(a<1)la=99;D=smin(D,a,R);E=smin(E,q.t>.05?a-.18-q.t:a,R)}if(n>1)la=99;let fin=9;for(const b of bouts){const X=x-b.x,Z=z-b.z,k=X*b.dx+Z*b.dz;if(Math.abs(-X*b.dz+Z*b.dx)<b.r+2&&k>-4&&k<16)fin=Math.min(fin,-k)}return{d:-D,e:-E,t:tr,la,s,fin,h:hw?hs/hw:0}};
 let x0=1e9,x1=-1e9,z0=1e9,z1=-1e9;for(const v of V)for(const[x,z]of v.c){const m=v.l/2+4;x0=Math.min(x0,x-m);x1=Math.max(x1,x+m);z0=Math.min(z0,z-m);z1=Math.max(z1,z+m)}for(const q of P)for(const[x,z]of q.c){x0=Math.min(x0,x-4);x1=Math.max(x1,x+4);z0=Math.min(z0,z-4);z1=Math.max(z1,z+4)}
 return{V,P,lit,boite:[x0,z0,x1,z1]}}
const LOIN={d:-9,e:-9,t:0,la:99,s:0,fin:9,h:0};
/** The drawing read once for all on a grid of half a metre; far from the streets nothing is computed. */
export function trame(D,pas=.5){const[x0,z0,x1,z1]=D.boite,nx=Math.ceil((x1-x0)/pas),nz=Math.ceil((z1-z0)/pas),N=(nx+1)*(nz+1),X=new Float32Array(N),Z=new Float32Array(N),d=new Float32Array(N),e=new Float32Array(N),fin=new Float32Array(N),h=new Float32Array(N),I=new Array(N);let pres=null;
 if(D.V.every(v=>v.h)&&!D.P.length){const w=Math.ceil((x1-x0)/8)+1,m=new Uint8Array(w*(Math.ceil((z1-z0)/8)+1));for(const v of D.V)for(const[x,z]of v.c)for(let a=-1;a<2;a++)for(let b=-1;b<2;b++){const i=((x-x0)/8|0)+a,j=((z-z0)/8|0)+b;if(i>=0&&i<w&&j>=0)m[j*w+i]=1}pres=(x,z)=>m[((z-z0)/8|0)*w+((x-x0)/8|0)]}
 for(let j=0,k=0;j<=nz;j++)for(let i=0;i<=nx;i++,k++){X[k]=x0+i*pas;Z[k]=z0+j*pas;const r=I[k]=!pres||pres(X[k],Z[k])?D.lit(X[k],Z[k]):LOIN;d[k]=r.d;e[k]=r.e;fin[k]=r.fin;h[k]=r.h}
 /** The same as lit, read on the grid: a hundred times faster, exact to a centimetre. */
 const vl=(x,z)=>{const u=Math.min(nx-.001,Math.max(0,(x-x0)/pas)),v=Math.min(nz-.001,Math.max(0,(z-z0)/pas)),i=u|0,j=v|0,a=u-i,b=v-j,k=j*(nx+1)+i,m=f=>(f[k]*(1-a)+f[k+1]*a)*(1-b)+(f[k+nx+1]*(1-a)+f[k+nx+2]*a)*b,q=I[k+(a>.5?1:0)+(b>.5?nx+1:0)],o=x<x0||x>x1||z<z0||z>z1;if(o)return LOIN;return{d:m(d),e:m(e),fin:m(fin),t:q.t,la:q.la,s:q.s,h:m(h)}};
 return{D,pas,nx,nz,N,X,Z,d,e,fin,h,I,vl}}
/** Follows a line of the drawing (where f crosses zero): chains of points, the side f>0 on the left. */
function chaines(X,Z,nx,nz,f,ok){const pts=new Map,suite=new Map;const cle=(i,j,h)=>(j*(nx+1)+i)*2+h,pt=(i,j,h)=>{const k=cle(i,j,h);if(!pts.has(k)){const a=j*(nx+1)+i,b=h?a+nx+1:a+1,t=f[a]/(f[a]-f[b]);pts.set(k,[X[a]+(X[b]-X[a])*t,Z[a]+(Z[b]-Z[a])*t])}return k},sg=(a,b)=>{if(a!==b)suite.set(a,b)};
 for(let j=0;j<nz;j++)for(let i=0;i<nx;i++){const a=j*(nx+1)+i,b=a+1,c=b+nx+1,d=a+nx+1;if(ok&&!ok(a,b,c,d))continue;const m=(f[a]>0?1:0)|(f[b]>0?2:0)|(f[c]>0?4:0)|(f[d]>0?8:0);if(!m||m===15)continue;const B=()=>pt(i,j,0),D=()=>pt(i+1,j,1),H=()=>pt(i,j+1,0),G=()=>pt(i,j,1);
  ({1:()=>sg(B(),G()),2:()=>sg(D(),B()),3:()=>sg(D(),G()),4:()=>sg(H(),D()),5:()=>{sg(B(),G());sg(H(),D())},6:()=>sg(H(),B()),7:()=>sg(H(),G()),8:()=>sg(G(),H()),9:()=>sg(B(),H()),10:()=>{sg(D(),B());sg(G(),H())},11:()=>sg(D(),H()),12:()=>sg(G(),D()),13:()=>sg(B(),D()),14:()=>sg(G(),B())})[m]()}
 const but=new Set(suite.values()),L=[],vus=new Set;const va=k=>{const l=[];let q=k;while(q!==undefined&&!vus.has(q)){vus.add(q);l.push(pts.get(q));q=suite.get(q)}if(q===k&&l.length>2)l.push(l[0]);if(l.length>1)L.push(l)};for(const k of suite.keys())if(!but.has(k))va(k);for(const k of suite.keys())if(!vus.has(k))va(k);
 // The small steps of the grid are smoothed twice.
 return L.map(l=>{for(let q=0;q<2;q++)l=l.map((p,i)=>i&&i<l.length-1?[(l[i-1][0]+2*p[0]+l[i+1][0])/4,(l[i-1][1]+2*p[1]+l[i+1][1])/4]:p);return l})}
/** Points every pas metres along a chain, with the way it goes. */
function egrene(l,pas){const s=[0];for(let i=1;i<l.length;i++)s.push(s[i-1]+Math.hypot(l[i][0]-l[i-1][0],l[i][1]-l[i-1][1]));const L=s.at(-1),n=Math.max(1,Math.round(L/pas)),o=[];let i=1;for(let k=0;k<=n;k++){const t=L*k/n;while(i<l.length-1&&s[i]<t)i++;const f=(t-s[i-1])/(s[i]-s[i-1]||1);o.push([l[i-1][0]+(l[i][0]-l[i-1][0])*f,l[i-1][1]+(l[i][1]-l[i-1][1])*f])}return o}
// ---------- Building ----------
/** Leaves and blades take the light of the sky from both sides. */
const plat=m=>{m.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <normal_fragment_begin>','vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;')};m.customProgramCacheKey=()=>'plat'};
class Tas{constructor(){this.p=[];this.n=[];this.u=[];this.b=[];this.i=[]}get k(){return this.p.length/3}pt(x,y,z,nx=0,ny=1,nz=0,u=0,v=0,b=[0,0,0,1]){this.p.push(x,y,z);this.n.push(nx,ny,nz);this.u.push(u,v);this.b.push(...b);return this.k-1}
 geo(){const g=new T.BufferGeometry;g.setAttribute('position',new T.Float32BufferAttribute(this.p,3));g.setAttribute('normal',new T.Float32BufferAttribute(this.n,3));g.setAttribute('uv',new T.Float32BufferAttribute(this.u,2));g.setAttribute('bord',new T.Float32BufferAttribute(this.b,4));g.setIndex(this.i);g.computeBoundingSphere();return g}}
/**
 * Lays the streets. c: {terrain(x,z), tex, images (murs2.js), phone}. p: voies, places (see dessin), sol, solPlace, solTrottoir (names), h height of the kerb (.14), eau 0…1, boue, mousse, feuilles, herbe 0…1, regards [[x,y]…], grilles: metres between two (24), bateaux [[x,y,radius]…] kerbs lowered in front of a gate, graine.
 * Gives {groupe, solide (an entry for the grid of monde.js: W.nail(solide,true), or solids/grid as in lieux_esc.js), hauteur(x,z): what one stands on or null, dans(x,z): true where no grass may grow, mats}.
 */
export async function rue(c,p){const TR=p.trame??trame(dessin(p),p.pas??.5),D=TR.D,{lit}=D,hk=p.h??.14,G=new T.Group,al=alea(p.graine??7),M={},T0=c.terrain,bat=(x,z)=>{let k=c.creux?c.creux(x,z):1;for(const[a,b,r=1.6]of p.bateaux??[])k=Math.min(k,.22+.78*lisse(r-.5,r+.5,Math.hypot(x-a,z+b)));return k};G.name='rue';
 const nS=p.sol??'sol_paves',nP=p.solPlace??nS,nT=p.solTrottoir??'sol_trottoir',PV=p.parvis??[],nV=p.solParvis??'sol_paves_place',noms=[...new Set([nS,nP,nT,'sol_bordure','sol_boue',...(PV.length?[nV]:[])])];const lire=c.images??images;await Promise.all(noms.map(async n=>M[n]=await lire(n,c.tex)));
 const v0=D.V[0],angle=p.angle??(v0?Math.atan2(v0.c.at(-1)[1]-v0.c[0][1],v0.c.at(-1)[0]-v0.c[0][0]):0),opt={angle,eau:p.eau??.4,boue:p.boue??.4,mousse:p.mousse??.6,boueT:M.sol_boue.map,monts:p.monts},fond=c.fond??((x,z)=>T0(x,z)+.045),haut=(x,z,d)=>fond(x,z)+.055*lisse(0,1.6,d),dessus=c.dessus??((x,z,d)=>fond(x,z)+hk*bat(x,z)+Math.min(.03,Math.max(0,-d)*.014));
 // The drawing on a grid of half a metre.
 const{pas,nx,nz,N,X,Z,d,e,fin,I,vl}=TR;
 const dansPlace=(x,z)=>D.P.some(q=>{let s=false;const c=q.c;for(let i=0,j=c.length-1;i<c.length;j=i++)if((c[i][1]>z)!==(c[j][1]>z)&&x<(c[j][0]-c[i][0])*(z-c[i][1])/(c[j][1]-c[i][1])+c[i][0])s=!s;return s});
 /* a square of the grid cut by lines: what is left has f>0 for each f */
 const coupe=(P,f)=>{const o=[];for(let i=0;i<P.length;i++){const a=P[i],b=P[(i+1)%P.length],u=f(a),v=f(b);if(u>=0)o.push(a);if(u>=0!==v>=0){const t=u/(u-v);o.push(a.map((q,k)=>q+(b[k]-q)*t))}}return o};
 const tas={dur:new Tas,doux:new Tas,place:new Tas,trot:new Tas,parvis:new Tas},S=[];/* corner of a square: x, z, d, e, fin, la, s, soft */
 const coin=k=>[X[k],Z[k],d[k],e[k],fin[k],I[k].la,I[k].s,I[k].t>.05?0:1],tri=p.sansSolide?()=>{}:(a,b,c)=>S.push(...a,...b,...c);
 const pose=(t,P,y,b)=>{if(P.length<3)return;const o=P.map(q=>{const h=y(q);return t.pt(q[0],h,q[1],0,1,0,q[0],q[1],b(q))}),p3=i=>t.p.slice(i*3,i*3+3);for(let i=1;i<o.length-1;i++){t.i.push(o[0],o[i+1],o[i]);tri(p3(o[0]),p3(o[i+1]),p3(o[i]))}};
 for(let j=0;j<nz;j++)for(let i=0;i<nx;i++){const a=j*(nx+1)+i,q=[a,a+1,a+nx+2,a+nx+1],mx=Math.max(...q.map(k=>d[k])),fm=Math.min(...q.map(k=>fin[k]));if(Math.max(...q.map(k=>fin[k]))<0)continue;const Q=q.map(coin),doux=Q.some(k=>k[7])&&Q.some(k=>k[2]<2.2)||fm<2.2;
  if(mx>(doux?-.7:.03)){const lm=Q.map(k=>Math.abs(k[5])),jo=Math.max(...lm)<20&&Math.max(...Q.map(k=>k[6]))-Math.min(...Q.map(k=>k[6]))<3;const pl=nP!==nS&&dansPlace(X[a]+pas/2,Z[a]+pas/2)&&!doux;const tt=pl?tas.place:doux?tas.doux:tas.dur,at=k=>[k[4]<k[2]?k[4]:k[2],doux?Math.max(k[7],k[4]<2.2?1:0):0,jo?k[5]:99,k[6]],R0=coupe(Q,k=>k[4]);if(doux)pose(tt,R0,k=>haut(k[0],k[1],k[2])-(k[7]?0:.05*lisse(.30,.08,k[2])),at);else{pose(tt,coupe(R0,k=>k[2]-.285),k=>haut(k[0],k[1],k[2]),at);/* it goes on under the gutter, a little lower */pose(tt,coupe(coupe(R0,k=>.285-k[2]),k=>k[2]-.03),k=>haut(k[0],k[1],k[2])-.05*lisse(.285,.10,k[2]),at)}}
  /* a square: its paving begins behind the kerb and takes the place of the pavement */const pv=PV.find(f=>f(X[a]+pas/2,Z[a]+pas/2)>0||q.some(k=>f(X[k],Z[k])>0));if(pv){const R=coupe(coupe(coupe(Q,k=>-.165-k[2]),k=>k[4]),k=>pv(k[0],k[1]));if(R.length>2)pose(tas.parvis,R,k=>dessus(k[0],k[1],k[2]),k=>[-k[2]-.18,Math.max(.6,pv(k[0],k[1])),0,1])}
  if(Q.some(k=>!k[7])){let R=coupe(coupe(coupe(Q,k=>k[3]),k=>-.165-k[2]),k=>k[4]);if(pv)R=coupe(R,k=>-pv(k[0],k[1]));R=R.filter(k=>1);if(R.length>2)pose(tas.trot,R,k=>dessus(k[0],k[1],k[2]),k=>[-k[2]-.18,k[3],0,1])}}
 // ---------- Stones of the kerb and of the gutter ----------
 const B=new Tas,ligne=chaines(X,Z,nx,nz,d,(a,b,c,q)=>Math.min(fin[a],fin[b],fin[c],fin[q])>-.4),bordes=[];
 const pierre=(a,b,prof,y,L,ton,n1)=>{/* prof: [distance from the line, height, what the water does]; the ends of the stone are cut by a hair */const dx=(b[0]-a[0])/L,dz=(b[1]-a[1])/L,nX=dz,nZ=-dx,cu=.013,sec=[[0,-.016],[cu,0],[L-cu,0],[L,-.016]],o=al()*9,r=[];let s0=0;const sv=prof.map((q,i)=>s0+=i?Math.hypot(q[0]-prof[i-1][0],q[1]-prof[i-1][1]):0);
  for(const[t,h]of sec)for(let i=0;i<prof.length;i++){const q=prof[i],x=a[0]+dx*t+nX*q[0],z=a[1]+dz*t+nZ*q[0],A=prof[Math.max(0,i-1)],C=prof[Math.min(prof.length-1,i+1)],m=Math.hypot(C[0]-A[0],C[1]-A[1])||1,na=-(C[1]-A[1])/m,nb=(C[0]-A[0])/m,k=t===0?-.45:t===L?.45:0;r.push(B.pt(x,y(x,z,q)+h*(q[3]??1),z,nX*na+dx*k,nb,nZ*na+dz*k,(o+t),(o*.7+sv[i]),[0,q[2]??0,0,ton*(h?.30:1)]))}
  const w=prof.length;for(let j=0;j<3;j++)for(let i=0;i<w-1;i++){const k=j*w+i,f=r[k],g=r[k+1],h=r[k+w],l=r[k+w+1];n1?B.i.push(f,g,h,g,l,h):B.i.push(f,h,g,g,h,l)}};
 for(const l of ligne){if(l.length<3)continue;const pt=egrene(l,.98);for(let i=1;i<pt.length;i++){let a=pt[i-1],b=pt[i],L=Math.hypot(b[0]-a[0],b[1]-a[1]);if(L<.2)continue;const mx=(a[0]+b[0])/2,mz=(a[1]+b[1])/2,nX=(b[1]-a[1])/L,nZ=-(b[0]-a[0])/L,R=vl(mx,mz),dh=vl(mx+nX*.3,mz+nZ*.3),s=dh.d<R.d?1:-1,out=s>0?dh:vl(mx-nX*.3,mz-nZ*.3);if(out.e<.05||R.fin<.1)continue;/* s: which side is the pavement */
   const ton=.80+al()*.36,dy=(al()-.5)*.010,q=[[0,-.09],[.004,hk*.55],[.010,hk-.020],[.030,hk-.003],[.182,hk]].map(([u,h])=>[u*s,h]);bordes.push({a,b,s,L,nX:nX*s,nZ:nZ*s});
   pierre(a,b,q,(x,z,k)=>{const f=bat(x,z);return fond(x,z)+(k[1]>0?k[1]*f:k[1])+dy},L,ton,s<0);
   for(const[u,v]of[[0,.5],[.5,1]]){const A=[a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u],C=[a[0]+(b[0]-a[0])*v,a[1]+(b[1]-a[1])*v],t2=.70+al()*.34,d2=(al()-.5)*.006;pierre(A,C,[[-.302,-.015,.2],[-.288,.006,.5],[-.15,-.008,1],[-.02,.004,.8],[.012,-.01,.6]].map(k=>[k[0]*s,...k.slice(1)]),(x,z,k)=>haut(x,z,Math.abs(k[0]))+.012+k[1]+d2,L/2,t2,s<0)}
   // What one walks on: a slope of the height of the kerb, so that nobody has to jump.
   const Y=dessus(mx,mz,0),y=(p,o,h)=>[p[0]+nX*s*o,h,p[1]+nZ*s*o],yb=fond(mx,mz)-.01,q0=y(a,-.17,yb),q1=y(b,-.17,yb),q2=y(b,.01,Y),q3=y(a,.01,Y),q4=y(b,.2,Y),q5=y(a,.2,Y);if(s>0){tri(q0,q1,q2);tri(q0,q2,q3);tri(q3,q2,q4);tri(q3,q4,q5)}else{tri(q0,q2,q1);tri(q0,q3,q2);tri(q3,q4,q2);tri(q3,q5,q4)}}}
 // ---------- Back of the pavement: earth that goes down to the meadow ----------
 const A=new Tas,dos=chaines(X,Z,nx,nz,e,(a,b,c,q)=>Math.min(fin[a],fin[b],fin[c],fin[q])>-.2);
 for(const l of dos){const pt=egrene(l,.8);let pr=null;for(let i=0;i<pt.length;i++){const a=pt[Math.max(0,i-1)],b=pt[Math.min(pt.length-1,i+1)],m=Math.hypot(b[0]-a[0],b[1]-a[1])||1;let nX=(b[1]-a[1])/m,nZ=-(b[0]-a[0])/m;const[x,z]=pt[i],r=vl(x,z);if(vl(x+nX*.2,z+nZ*.2).e>r.e){nX=-nX;nZ=-nZ}if(r.t<.05||r.fin<.05||PV.some(f=>f(x,z)>-.4)){pr=null;continue}const y=dessus(x,z,r.d),la=(c.fond?1.25:.55)+.25*bruit(x*.7,z*.7),o=[[-.04,.006,1.3],[.05,.012,1.0],[la*.55,-.07,.5],[la,-hk-.09,-.25]].map(([u,h,b])=>A.pt(x+nX*u,u>.3?Math.max(y+h,T0(x+nX*u,z+nZ*u)-.03):y+h,z+nZ*u,nX*.35,.93,nZ*.35,x,z,[b,1,99,0]));if(pr){const t=(p,q,r)=>{const f=i=>A.p.slice(i*3,i*3+3),[P,Q,R]=[f(p),f(q),f(r)],up=(Q[2]-P[2])*(R[0]-P[0])-(Q[0]-P[0])*(R[2]-P[2])>0;A.i.push(...(up?[p,q,r]:[p,r,q]));tri(...(up?[P,Q,R]:[P,R,Q]))};for(let k=0;k<3;k++){t(pr[k],pr[k+1],o[k]);t(pr[k+1],o[k+1],o[k])}}pr=o}}
 // ---------- Meshes ----------
 const po={polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2},met=(t,n,g,o,x={},ro=1)=>{if(!t.i.length)return null;const m=Object.assign(M[n].clone(),x);m.name=n;sol2(m,n,g,o);const q=new T.Mesh(t.geo(),m);q.receiveShadow=true;q.renderOrder=ro;q.name=n+' '+g;G.add(q);return q},pr=n=>c.phone?0:PROF2[n]??0;
 met(tas.dur,nS,'CHAUSSEE',{...opt,prof:pr(nS)},po);met(tas.place,nP,'CHAUSSEE',{...opt,prof:pr(nP),eau:opt.eau*.9},po);met(tas.doux,nS,'CHAUSSEE',{...opt,prof:pr(nS),doux:1},{...po,transparent:true,depthWrite:false});met(tas.trot,nT,'TROTTOIR',{...opt,angle:p.angleTrottoir??angle,prof:pr(nT)},po);met(tas.parvis,nV,'TROTTOIR',{...opt,prof:pr(nV)},po);const bo=met(B,'sol_bordure','PIERRE',opt);if(bo)bo.castShadow=false;
 met(A,'sol_boue','CHAUSSEE',{...opt,boue:0,eau:opt.eau*.5,mousse:1,doux:1},{...po,transparent:true,depthWrite:false});
 // ---------- Cast iron: covers in the street, grates in the gutter ----------
 const F=new Tas,carre=(x,z,y,ux,uz,w,h,u0,v0,u1,v1)=>{const vx=-uz,vz=ux,k=[[-1,-1],[1,-1],[1,1],[-1,1]].map(([a,b])=>F.pt(x+ux*a*w/2+vx*b*h/2,y,z+uz*a*w/2+vz*b*h/2,0,1,0,a<0?u0:u1,b<0?v0:v1));F.i.push(k[0],k[2],k[1],k[0],k[3],k[2])};
 const RE=(p.regards??[]).map(([x,y])=>[x,-y]);if(!p.regards)D.V.forEach(v=>{for(let i=6;i<v.c.length-4;i+=14){const[a,b]=v.c[i],[e,f]=v.c[i+1],m=Math.hypot(e-a,f-b)||1,s=al()<.5?1:-1;RE.push([a-(f-b)/m*1.35*s,b+(e-a)/m*1.35*s])}});for(const[i,[x,z]]of RE.entries()){const r=vl(x,z);if(r.d<.6)continue;const a=al()*6.28,w=.72,q=i%3===2?[.5,0,1,.5]:[0,0,.5,.5];carre(x,z,haut(x,z,r.d)+.006,Math.cos(a),Math.sin(a),w,w,...q)}
 {let s=(p.grilles??24)*.4;for(const b of bordes){s+=b.L;if(s>(p.grilles??24)&&b.L>.8){s=0;const x=(b.a[0]+b.b[0])/2-b.nX*.19,z=(b.a[1]+b.b[1])/2-b.nZ*.19;carre(x,z,haut(x,z,.19)+.026,(b.b[0]-b.a[0])/b.L,(b.b[1]-b.a[1])/b.L,.62,.34,0,.5,.62,.84)}}}
 if(F.i.length&&c.fontes!==0){const m=await lire('sol_fontes',c.tex);m.transparent=true;m.depthWrite=false;m.metalnessMap=m.roughnessMap;m.metalness=1;m.roughness=1;Object.assign(m,{polygonOffset:true,polygonOffsetFactor:-5,polygonOffsetUnits:-5});const o=new T.Mesh(F.geo(),m);o.receiveShadow=true;o.renderOrder=2;o.name='fontes';G.add(o)}
 // ---------- Dead leaves: the wind takes them to the gutter and to the foot of the walls ----------
 const PVd=(x,z)=>PV.some(f=>f(x,z)>0),nf=(p.feuilles??.6)*(c.phone?.35:1);if(nf>0){const Q=new Tas,C=[],feuille=(x,z,y,k=1)=>{const a=al()*6.28,t=(.045+al()*.055)*k,co=Math.cos(a),si=Math.sin(a),n=al()*10|0,u=n%4*.25,v=(n>>2)*.25,bx=(al()-.5)*.5,bz=(al()-.5)*.5,pl=al()*.18,g=.62+al()*.5,L=[[-1,-1],[0,-1],[1,-1],[-1,1],[0,1],[1,1]].map(([i,j])=>{const X=i*t,W=j*t;C.push(g,g*(.86+al()*.14),g*.9);return Q.pt(x+co*X-si*W,y+.004+(Math.abs(i)*pl+(i*bx+j*bz)*.4+.14)*t,z+si*X+co*W,-i*pl*co,1,-i*pl*si,u+(i+1)*.125,v+(j+1)*.125)});Q.i.push(L[0],L[3],L[1],L[1],L[3],L[4],L[1],L[4],L[2],L[2],L[4],L[5])};
  for(const b of bordes){const mx=(b.a[0]+b.b[0])/2,mz=(b.a[1]+b.b[1])/2,k=lisse(.42,.80,bruit(mx*.23+3,mz*.23));for(let i=0,n=(1.5+k*46)*nf*b.L;i<n;i++){const t=al(),o=-Math.abs(al()*al())*.62-.03,x=b.a[0]+(b.b[0]-b.a[0])*t+b.nX*o,z=b.a[1]+(b.b[1]-b.a[1])*t+b.nZ*o;feuille(x,z,haut(x,z,-o)+.014+al()*k*.030)}}
  for(const l of dos)for(const[x,z]of egrene(l,.8)){const r=vl(x,z);if(r.t<.05||r.fin<.2)continue;const k=lisse(.45,.8,bruit(x*.27+9,z*.27+4));for(let i=0,n=(.8+k*26)*nf;i<n;i++){const X=x+(al()-.5)*1.1,W=z+(al()-.5)*1.1,q=vl(X,W);if(q.e>0&&q.d<-.2)feuille(X,W,dessus(X,W,q.d)+al()*k*.020)}}
  for(let i=0,n=N*.05*nf;i<n;i++){const k=al()*N|0;if(fin[k]<.2)continue;const x=X[k]+al()*pas,z=Z[k]+al()*pas,r=vl(x,z);if(r.d>.4)feuille(x,z,haut(x,z,r.d));else if(r.d<-.25&&r.e>.1)feuille(x,z,dessus(x,z,r.d))}
  const g=Q.geo();g.deleteAttribute('bord');g.setAttribute('color',new T.Float32BufferAttribute(C,3));const o=new T.Mesh(g,new T.MeshStandardMaterial({map:await c.tex('sol_feuilles_col.webp',true),vertexColors:true,alphaTest:.45,side:T.DoubleSide,roughness:.72}));plat(o.material);o.receiveShadow=true;o.name='feuilles mortes';o.renderOrder=2;G.add(o)}
 // ---------- Grass: in the joints, along the kerbs, at the edge of the meadow ----------
 const nh=(p.herbe??.6)*(c.phone?.4:1);if(nh>0){const Q=new Tas,C=[],touffe=(x,z,y,h,n)=>{const court=h<.075;const ver=.7+al()*.6,sec=al()<.22?1:0;for(let i=0;i<n;i++){const a=al()*6.28,r=al()*.030,k=h*(.35+al()*.75),w=.0016+k*.014,co=Math.cos(a),si=Math.sin(a),pe=k*(.25+al()*.6),X=x+co*r,W=z+si*r,o=Q.k;Q.pt(X-si*w,y-.01,W+co*w,co*.3,.95,si*.3);Q.pt(X+si*w,y-.01,W-co*w,co*.3,.95,si*.3);if(!court){Q.pt(X+co*pe*.4-si*w*.7,y+k*.62,W+si*pe*.4+co*w*.7,co*.3,.95,si*.3);Q.pt(X+co*pe*.4+si*w*.7,y+k*.62,W+si*pe*.4-co*w*.7,co*.3,.95,si*.3);}Q.pt(X+co*pe,y+k*.95,W+si*pe,co*.3,.95,si*.3);court?Q.i.push(o,o+1,o+2):Q.i.push(o,o+1,o+2,o+1,o+3,o+2,o+2,o+3,o+4);const b=sec?[.17,.135,.055]:[.105*ver,.150*ver,.036];for(const f of court?[.45,.45,1.3]:[.4,.4,.95,.95,1.35])C.push(b[0]*f,b[1]*f,b[2]*f)}};
  for(const b of bordes){const mx=(b.a[0]+b.b[0])/2,mz=(b.a[1]+b.b[1])/2,k=lisse(.40,.75,bruit(mx*.31+7,mz*.31+2));for(let i=0,n=(.3+k*4.5)*nh;i<n;i++){const s=al(),t=al()<.45?Math.round(s):s,o=al()<.6?.192:-.006,x=b.a[0]+(b.b[0]-b.a[0])*t+b.nX*o,z=b.a[1]+(b.b[1]-b.a[1])*t+b.nZ*o;touffe(x,z,o>0?dessus(x,z,-.2):haut(x,z,.02)+.01,.035+al()*.07*(1+k),6+al()*5|0)}}
  for(const l of dos)for(const[x,z]of egrene(l,.32)){const r=vl(x,z);if(r.t<.05||r.fin<.1)continue;for(let i=0;i<2.6*nh;i++){const X=x+(al()-.5)*.4,W=z+(al()-.5)*.4,q=vl(X,W),y=q.e>-.05?dessus(X,W,q.d):Math.max(T0(X,W),dessus(X,W,q.d)+(q.e)*.32);touffe(X,W,y,.06+al()*.13,6+al()*5|0)}}
  for(const v of D.V)for(let i=1;i<v.c.length;i++)for(const s of[0,1]){if(v.t[s]>.05)continue;for(let k=0;k<13*nh;k++){const t=al(),a=v.c[i-1],b=v.c[i],m=Math.hypot(b[0]-a[0],b[1]-a[1])||1,q=(s?1:-1)*(v.l/2-.25+al()*.95),x=a[0]+(b[0]-a[0])*t-(b[1]-a[1])/m*q,z=a[1]+(b[1]-a[1])*t+(b[0]-a[0])/m*q,r=vl(x,z);if(r.d>.45||r.e>.05&&r.d<0||r.fin<0)continue;touffe(x,z,r.d>0?haut(x,z,r.d):T0(x,z),.05+al()*.14*lisse(.5,-.4,r.d)+.02,6+al()*5|0)}}
  /* in the joints of the paving: the lowest points of the picture, put back in their place */
  for(const[t,n]of[[tas.dur,nS],[tas.place,nP]]){const J=JOINTS[n];if(!J||!t.i.length)continue;const k=COTE[n],co=Math.cos(angle),si=Math.sin(angle),vu=new Set;for(let i=0;i<t.p.length;i+=12){const x=t.p[i],z=t.p[i+2],u=Math.floor((co*x+si*z)/k),v=Math.floor((-si*x+co*z)/k),q=u+','+v;if(vu.has(q))continue;vu.add(q);for(const[a,b]of J){if(al()>.5*nh)continue;const U=(u+a)*k,W=(v+b)*k,X_=co*U-si*W,Z_=si*U+co*W,m=bruit(X_*.21+5,Z_*.21+8);if(m<.50)continue;const r=vl(X_,Z_);if(r.d<.35||r.fin<.3||Math.abs(Math.abs(r.la)-.8)<.35||(n===nP)!==(nP!==nS&&dansPlace(X_,Z_)))continue;touffe(X_,Z_,haut(X_,Z_,r.d)-.012,.018+al()*.045*(m*1.6),5+al()*4|0)}}}
  const g=Q.geo();g.deleteAttribute('bord');g.deleteAttribute('uv');g.setAttribute('color',new T.Float32BufferAttribute(C,3));const o=new T.Mesh(g,new T.MeshStandardMaterial({vertexColors:true,side:T.DoubleSide,roughness:.8}));plat(o.material);o.receiveShadow=true;o.name='herbe des joints';o.renderOrder=2;G.add(o)}
 // ---------- What one walks on ----------
 if(p.sansSolide)return{groupe:G,mats:M,dessin:D};const f=new Float32Array(S),bx=new T.Box3;for(let i=0;i<f.length;i+=3)bx.expandByPoint(new T.Vector3(f[i],f[i+1],f[i+2]));const ce=bx.getCenter(new T.Vector3),r=Math.hypot(bx.max.x-ce.x,bx.max.z-ce.z)+.1;for(let i=0;i<f.length;i+=3){f[i]-=ce.x;f[i+2]-=ce.z}const solide={o:new Solid(f,true),x:ce.x,y:0,z:ce.z,c:1,s:0,k:1,r,lo:bx.min.y,hi:bx.max.y,n:'rue',b:new T.Box3(new T.Vector3(bx.min.x-ce.x,bx.min.y,bx.min.z-ce.z),new T.Vector3(bx.max.x-ce.x,bx.max.y,bx.max.z-ce.z))};solide.R=Math.hypot(r,(solide.hi-solide.lo)/2);
 return{groupe:G,solide,dessin:D,hauteur:(x,z)=>{const r=vl(x,z);if(r.fin<0)return null;return r.d>0?haut(x,z,r.d):r.t>.05&&r.e>0?dessus(x,z,r.d):null},dans:(x,z,m=0)=>{const r=vl(x,z);return r.fin>0&&(r.d>m||r.t>.05&&r.e>m)},mats:M}}
