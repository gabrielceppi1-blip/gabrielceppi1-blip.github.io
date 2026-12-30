// The skin of the new houses: plaster that falls and shows the stone or the brick, damp and moss at the feet, streaks under the sills, shade in the corners. What the maker of a house paints on its points says where; the place in the world says how, so that no picture is seen twice.
import * as T from 'three';
import {US} from './murs.js';
/** Metres covered by one picture. */
export const COTE={kit_moellon:2,kit_pierre_taille:2,kit_brique:2,kit_brique_claire:2,kit_crepi:3,kit_crepi_use:3,kit_planches:2,kit_poutre:1.5,kit_tuile:2,kit_tuile_vieille:2,kit_ardoise:2,kit_zinc:2,kit_bois_peint:1,kit_fer:1,kit_pierre_seuil:1,sol_paves:2,sol_paves_place:3,sol_asphalte:4,sol_trottoir:2,sol_bordure:1,sol_gravier:2,sol_boue:3,sol_beton:4};
const GENRE={kit_crepi:'CREPI',kit_crepi_use:'CREPI',kit_tuile:'TOIT',kit_tuile_vieille:'TOIT',kit_ardoise:'TOIT',kit_planches:'BOIS',kit_poutre:'BOIS',kit_bois_peint:'PEINT',kit_zinc:'METAL',kit_fer:'METAL'};
/** The number of a tint is written in the alpha of the points (number/255). 0 to 15: as it is, then the plasters; the same numbers give the paints of the woodwork. 255 (no colour on the points): as it is. */
const ENDUITS=[[1,1,1],[.93,.85,.70],[.86,.71,.52],[.80,.60,.48],[.88,.72,.62],[.72,.76,.70],[.66,.74,.80],[.82,.80,.74],[.92,.88,.76],[.74,.62,.48],[.64,.44,.34],[.78,.80,.66],[.90,.80,.60],[.70,.68,.64],[.86,.84,.86],[.62,.56,.50]];
const PEINTURES=[[1,1,1],[.115,.20,.145],[.16,.25,.36],[.34,.075,.055],[.40,.47,.44],[.52,.40,.24],[.09,.12,.16],[.30,.36,.22],[.62,.60,.52],[.20,.115,.07],[.26,.40,.42],[.50,.16,.09],[.70,.62,.40],[.13,.15,.12],[.42,.44,.46],[.33,.24,.30]];
const uE={value:ENDUITS.map(c=>new T.Vector3(...c))},uP={value:PEINTURES.map(c=>new T.Vector3(...c))};
/** On the island the wine-red shutters turned purple under the blue of the sky: a warmer red there, the old one elsewhere. */
let ici_=false;export function peintIle(v){if(v===ici_)return;ici_=v;uP.value[3].set(...(v?[.43,.105,.032]:PEINTURES[3]))}
const HV=`varying vec3 vW,vLoc,vNm;varying vec4 vK;varying float vH;attribute vec4 color;\n`,V=`#include <project_vertex>
 {vec4 w=vec4(transformed,1.);vec3 q=objectNormal;vLoc=transformed;vK=color;vH=0.;
 #ifdef USE_INSTANCING
 w=instanceMatrix*w;q=mat3(instanceMatrix)*q;vH=fract(instanceMatrix[3].x*.137+instanceMatrix[3].z*.291);
 #endif
 vH+=fract(modelMatrix[3].x*.137+modelMatrix[3].z*.291);vW=(modelMatrix*w).xyz;vNm=mat3(modelMatrix)*q;}`;
const HF=`varying vec3 vW,vLoc,vNm;varying vec4 vK;varying float vH;uniform sampler2D usA,usB;uniform vec3 teintes[33];uniform float uF,uChute;uniform vec4 feux[8];uniform vec3 rebond;
#ifdef FOND
uniform sampler2D fdC,fdN,fdA;uniform float fdK;uniform vec3 fdT;
#endif
float gA=1.,gO=0.;\n`;
const F=`#include <normal_fragment_maps>
{vec3 n0=normalize(vNm)*faceDirection,a0=abs(n0),t0,b0;vec2 w;if(a0.y>.62){w=vW.xz;t0=vec3(1.,0.,0.);b0=vec3(0.,0.,1.);}else if(a0.x>a0.z){w=vW.zy;t0=vec3(0.,0.,1.);b0=vec3(0.,1.,0.);}else{w=vW.xy;t0=vec3(1.,0.,0.);b0=vec3(0.,1.,0.);}w.x+=vH*7.3;
 float mur=1.-smoothstep(.35,.75,a0.y),haut=smoothstep(.3,.9,n0.y),loin=length(vViewPosition),H=clamp((texelRoughness.a-.25)*1.3333,0.,1.),r=roughnessFactor;vec2 wx=dFdx(w),wy=dFdy(w);
 vec3 c=diffuseColor.rgb;vec4 K=vK;gA=texelRoughness.r;gO=K.b;float l0=dot(c,vec3(.2126,.7152,.0722));
 vec4 m2=texture2D(usA,w*.041+vec2(.37,.11)),m1=texture2D(usA,w*.25);
 vec4 d2=vec4(.5);float f1=1.-smoothstep(9.,26.,loin);if(uF>.5&&f1>0.)d2=textureGrad(usB,w*1.31,wx*1.31,wy*1.31);float g=(d2.b-.5)*f1;vec2 q=(d2.xy*2.-1.)*f1*.35;
 if(uF>.5&&loin<4.5){float f=1.-smoothstep(1.8,4.5,loin);vec4 e=textureGrad(usB,w*7.7+.21,wx*7.7,wy*7.7);q+=(e.xy*2.-1.)*.40*f;g+=(e.b-.5)*.7*f;}
 int num=int(K.a*255.+.5);float k=0.;
 #ifdef CREPI
 {if(num<33)c=mix(c,c*teintes[num],smoothstep(.10,.40,l0));
  /* an older coat of paint, seen through in large patches; the sun has bleached the rest */
  float vieux=smoothstep(.46,.60,m2.b*.62+m1.r*.38);c=mix(c*(.90+.20*m2.r),c*vec3(.93,.90,.84)*(.74+.16*m1.r),vieux*.62);
  float e=m1.b*.52+m2.b*.40+(H-.5)*.05+g*.05,t=1.02-uChute*(.20+.34*m2.g*m2.r+.26*vH)-.50*K.r*(.35+.9*m2.r)-.10*K.g;k=smoothstep(t-.006,t+.006,e)*mur;
  if(e>t-.09){vec2 p=w*.25;float ex=textureGrad(usA,p+vec2(.0035,0.),wx*.25,wy*.25).b*.52-m1.b*.52,ey=textureGrad(usA,p+vec2(0.,.0035),wx*.25,wy*.25).b*.52-m1.b*.52,bo=smoothstep(t-.020,t-.004,e)*(1.-smoothstep(t+.004,t+.022,e));
   c=mix(c,c*1.12+.03,smoothstep(t-.05,t-.006,e)*(1.-k)*.7);
   #ifdef FOND
   if(k>0.){vec2 u=vMapUv*fdK,ux=dFdx(vMapUv)*fdK,uy=dFdy(vMapUv)*fdK;vec3 o=textureGrad(fdC,u,ux,uy).rgb*fdT;vec4 a=textureGrad(fdA,u,ux,uy);vec3 z=vec3(textureGrad(fdN,u,ux,uy).xy*2.-1.,0.);z.z=sqrt(max(.04,1.-dot(z.xy,z.xy)));z.y=-z.y;
    float creux=1.-.46*(1.-smoothstep(t+.002,t+.030,e+ey*2.2));float hf=clamp((a.a-.25)*1.3333,0.,1.),re=smoothstep(.50,.62,m1.r*.6+(1.-hf)*.45);/* old plaster stays in the joints */
    o=mix(o,vec3(.44,.41,.36)*(.7+.5*m1.r),re*.55);c=mix(c,o*creux*(1.0+.3*m2.r),k);r=mix(r,max(a.g,.72),k);normal=normalize(mix(normal,normalize(tbn*z),k));gA=mix(gA,a.r,k);H=mix(H,hf,k);}
   #else
   c=mix(c,c*vec3(.62,.57,.50),k);
   #endif
   q+=clamp(vec2(-ex,-ey)*34.,-1.1,1.1)*bo;}
  if(uF>.5&&loin<16.){vec2 p=w*.63+.17;float fi=smoothstep(.75,.15,textureGrad(usA,p,wx*.63,wy*.63).a)*smoothstep(.36,.66,m2.b*.5+m2.r*.5)*(1.-k)*mur*smoothstep(16.,9.,loin);c*=1.-.58*fi;r=mix(r,.95,fi);}}
 #else
 c*=mix(vec3(1.02,1.,.97),vec3(.95,1.,1.05),m2.b)*(.80+.38*m2.r)*(.90+.18*m1.r);
 #endif
 #ifdef PEINT
 {float s=max(c.r,max(c.g,c.b)),p=smoothstep(.34,.12,(s-min(c.r,min(c.g,c.b)))/max(s,.01))*smoothstep(.12,.34,l0);if(num<33)c=mix(c,c*teintes[num],p);r=mix(r,.50+.25*m1.r,p*.7);}
 #endif
 #ifdef TOIT
 {/* moss that starts in the hollows and under the trees, pale rounds of lichen */float li=smoothstep(.66,.74,d2.a*.6+m1.r*.42)*(.35+.65*m2.r)*f1;c=mix(c,vec3(.40,.405,.33)*(.8+.5*g),li*.55);K.r=max(K.r,.60*smoothstep(.45,.75,m2.b*.7+m1.r*.3));}
 #endif
 /* streaks, that follow the rain down */
 float co=K.g*mur;if(co>.01){float s=texture2D(usA,vec2(w.x*.31+.13,w.y*.045)).g*.75+.5*m1.g*m2.r;co=clamp(co*(.25+1.15*s),0.,1.);c*=mix(vec3(1.),vec3(.36,.345,.31),co*.80);}
 c*=mix(1.,.86+.22*m1.g,mur*.5);
 #ifdef METAL
 {float e=m1.b*.42+m2.b*.22+.45*K.r+.30*K.g*m1.g+g*.12,ru=smoothstep(.60,.72,e)*uChute*1.6;ru=min(ru,1.);c=mix(c,c*vec3(.78,.60,.46),smoothstep(.50,.62,e)*uChute*(1.-ru));c=mix(c,mix(vec3(.10,.040,.020),vec3(.30,.125,.048),m1.r*.7+m1.g*.3)*(1.+g),ru);r=mix(r,.93,ru);metalnessFactor*=1.-ru;}
 #endif
 {/* damp: darker, a little shining; then moss, first in the joints */float x=K.r*(.55+.75*m1.r),hu=clamp(x,0.,1.);c*=mix(vec3(1.),vec3(.46,.44,.385),hu*.86);r=mix(r,min(r,.62),hu*.7);
  float mo=K.r*.62+.30*m1.r+.17*(1.-H)+.22*haut*step(.02,K.r)+g*.30;if(uF>.5)mo-=.62*smoothstep(.93,.99,n0.y)*(1.-smoothstep(.40,.60,m2.b*.45+m1.b*.55+g*.12));mo=smoothstep(.70,.95,mo);vec3 v=mix(vec3(.052,.070,.022),vec3(.150,.165,.058),clamp(m1.b*.8+g*.8,0.,1.));c=mix(c,v,mo*.86);r=mix(r,.97,mo);q*=1.+1.4*mo;}
 if(feux[0].w>0.){float su=0.;for(int i=0;i<8;i++){vec3 d=vW-feux[i].xyz;d.y*=d.y>0.?.42:1.;su+=exp(-dot(d,d)/(feux[i].w*feux[i].w+.001))*step(.01,feux[i].w);}su=clamp(su*(.55+.75*m1.r),0.,.94);c=mix(c,vec3(.018,.016,.015),su);r=mix(r,.98,su);}

 #ifdef CREPI
 g*=.5;
 #endif
 c*=1.+clamp(g,-.6,.6)*.55;r=clamp(r-g*.18+(m1.r-.5)*.14,.05,1.);
 
 #ifdef PEINT
 q*=.45;
 #endif
if(uF>.5){float a=fract(vH*17.31+.13),b=fract(vH*41.7+.57);c*=mix(vec3(1.05,1.,.93),vec3(.955,1.,1.05),a)*(.93+.14*b)*(.95+.10*m2.g);}
 normal=normalize(normal+mat3(viewMatrix)*(t0*q.x+b0*q.y)*.42);diffuseColor.rgb=max(c,vec3(0.));roughnessFactor=r;}`;
/** The light of the sky does not reach the hollows of the relief nor the corners painted in blue. */
const AO=`{float o=mix(1.,gA,.85)*(1.-.72*gO);reflectedLight.indirectDiffuse*=o;reflectedLight.indirectSpecular*=o*(1.-.4*gO);reflectedLight.directDiffuse*=1.-.30*gO;
 if(rebond.g>0.){/* sent back by the sunny street: most at the foot and under the balconies, little on what the sun already lights */float d=reflectedLight.directDiffuse.g/max(diffuseColor.g,.02);reflectedLight.indirectDiffuse+=diffuseColor.rgb*rebond*o*clamp(1.-normalize(vNm).y*faceDirection,0.,1.5)*mix(1.,.62,clamp(vLoc.y/11.,0.,1.))*(1.-.8*clamp(d/(rebond.g*5.),0.,1.));}}`;
/**
 * Dresses a material of the kit. m: a MeshStandardMaterial that already has its three pictures (map, normalMap, roughnessMap = arm). nom: kit_….
 * o.fond: the material seen where the plaster has fallen (same three pictures) and o.fondNom its name; o.chute: 0 new, .5 lived in, 1 ruined; o.ao: code of the maker of the world to add after ours.
 */
export function mur2(m,nom,o={}){const G=GENRE[nom]??'PIERRE',nu=!m.roughnessMap||!m.normalMap/* phones and the light version: the colour alone */,fond=G==='CREPI'&&!nu&&o.fond?.normalMap?o.fond:null,fdT=new T.Vector3(1,1,1);m.normalScale.set(1,-1);m.roughness=1;m.metalnessMap=null;m.metalness=/METAL/.test(G)?1:0;m.vertexColors=false;
 /* bois peint de l'ile (fenetres, portes) : la photo ecaillee ressemblait a de la pierre grise */const net=G==='PEINT'&&!!window.ILE_NET;if(net&&m.normalScale)m.normalScale.multiplyScalar(.15);m.onBeforeCompile=s=>{if(net)s.fragmentShader=s.fragmentShader.replace('#include <map_fragment>','#include <map_fragment>\n{float l=dot(diffuseColor.rgb,vec3(.333));diffuseColor.rgb=vec3(.70,.68,.63)*(.86+.14*clamp(l/.5,0.,1.15));}');Object.assign(s.uniforms,{usA:US.a,usB:US.b,uF:US.fin,feux:US.feux,rebond:US.rebond,teintes:(u=>{while(u.value.length<33)u.value.push(u.value[0]);return u})(G==='PEINT'?uP:uE),uChute:{value:o.chute??.5}});if(fond)Object.assign(s.uniforms,{fdC:{value:fond.map},fdN:{value:fond.normalMap},fdA:{value:fond.roughnessMap},fdK:{value:(COTE[nom]??3)/(COTE[o.fondNom]??2)},fdT:{value:fdT}});
  s.vertexShader=HV+s.vertexShader.replace('#include <project_vertex>',V);
  s.fragmentShader=`#define ${G}\n${fond?'#define FOND\n':''}`+HF+(m.roughnessMap?s.fragmentShader:s.fragmentShader.replace('#include <roughnessmap_fragment>','float roughnessFactor=roughness*.86;vec4 texelRoughness=vec4(1.,.86,1.,.62);')).replace('#include <metalnessmap_fragment>',G==='METAL'?'float metalnessFactor=metalness*texelRoughness.b;':'float metalnessFactor=0.;').replace('#include <normal_fragment_maps>',F).replace('#include <aomap_fragment>',AO+(o.ao??''))};
 m.customProgramCacheKey=()=>'mur2'+(net?'n':'')+G+(fond?'f':'')+(o.ao?.length??'');m.needsUpdate=true;return m}
/** The three pictures of a name, by the loader of the game (tex of monde.js): for who makes a material without a file of objects. */
export async function images(nom,tex){const m=new T.MeshStandardMaterial;m.name=nom;[m.map,m.normalMap,m.roughnessMap]=await Promise.all([tex(nom+'_col.webp',true),tex(nom+'_nor.webp',0,{relief:1}),tex(nom+'_arm.webp',0)]);m.normalScale.set(1,-1);return m}
/** Close to the eye (less than 9 m), a picture too coarse for its object (less than about 200 points per metre): its edges are made sharp again and broken by the fine grain of usure_b, held to the object itself so that it never slides on what moves. The skins that have no grain of their own (ind_tv_, ind_im_) also take the grain. Same number of programs: every skin goes through here. */
const FINIR=`vec3 brutP=diffuseColor.rgb;
#include <map_fragment>
vec3 grainP=vec3(0.);float finP=0.;vec2 finX,finY;
#ifdef USE_MAP
{vec2 tz=vec2(textureSize(map,0));vec3 lx=dFdx(vLoc),ly=dFdy(vLoc);float pas=max(max(length(lx),length(ly)),1e-6),pts=length(vec4(dFdx(vMapUv)*tz,dFdy(vMapUv)*tz))/max(length(vec2(length(lx),length(ly))),1e-6);finP=(1.-smoothstep(100.,220.,pts))*(1.-smoothstep(5.,9.,length(vViewPosition)))*step(2.,float(textureSize(usB,0).x));
 if(finP>0.){vec3 a=abs(cross(lx,ly));vec2 w;if(a.y>max(a.x,a.z)){w=vLoc.xz;finX=lx.xz;finY=ly.xz;}else if(a.x>a.z){w=vLoc.zy;finX=lx.zy;finY=ly.zy;}else{w=vLoc.xy;finX=lx.xy;finY=ly.xy;}
  vec3 d=textureLod(usB,w*1.31,log2(pas*1341.)).rgb-.5,e=textureLod(usB,w*7.7+.21,log2(pas*7885.)).rgb-.5;grainP=d*vec3(1.,1.,.45)+e*vec3(.8,.8,.9);
  vec2 u=vMapUv+(d.xy*1.4+e.xy)*1.5/tz;vec3 n=textureLod(map,u,0.).rgb,f=textureLod(map,u,2.).rgb;diffuseColor.rgb=mix(diffuseColor.rgb,brutP*clamp(n+(n-f)*.8,n*.55,n*1.5+.01)*(1.+(d.z*.9+e.z*.35)*(1.-smoothstep(18.,42.,pts))),finP);}}
#endif`,GRAIN=`#include <normal_fragment_maps>
if(finP>0.){float k=finP*mix(.35,1.,smoothstep(.15,.55,roughnessFactor)),g=clamp(grainP.z,-.6,.6)*k;diffuseColor.rgb*=1.+g*.55;roughnessFactor=clamp(roughnessFactor-g*.18,.05,1.);
 vec3 X=dFdx(-vViewPosition),Y=dFdy(-vViewPosition),P=cross(Y,normal),Q=cross(normal,X),t=P*finX.x+Q*finY.x,b=P*finX.y+Q*finY.y;float l=max(dot(t,t),dot(b,b));if(l>0.)normal=normalize(normal+(t*grainP.x+b*grainP.y)*inversesqrt(l)*.35*k);}`;
export function proche(m){if(!m.map||m.alphaTest||m.transparent||!/^ind_(?!d_)/.test(m.name))return m;const f=m.onBeforeCompile,k=m.customProgramCacheKey();
 m.onBeforeCompile=(s,r)=>{f.call(m,s,r);if(!/varying vec3 [\w,]*vLoc/.test(s.vertexShader)){s.vertexShader='varying vec3 vLoc;\n'+s.vertexShader.replace('#include <project_vertex>','vLoc=transformed;\n#include <project_vertex>');s.fragmentShader='varying vec3 vLoc;\n'+s.fragmentShader}
  if(!/uniform sampler2D [\w,]*usB/.test(s.fragmentShader)){s.uniforms.usB=US.b;s.fragmentShader='uniform sampler2D usB;\n'+s.fragmentShader.replace('#include <normal_fragment_maps>',GRAIN)}
  s.fragmentShader=s.fragmentShader.replace('#include <map_fragment>',FINIR)};
 m.customProgramCacheKey=()=>k+'fin';return m}
