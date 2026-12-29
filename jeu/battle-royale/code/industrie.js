// The skin of the factory, the port, the hangars and the bases. It stands on murs2.js (damp, streaks, shade painted on the points); it adds our paints, the light of the lamps kept on each point, the dirty wired glass and the snow of the heights.
import * as T from 'three';
import {US} from './murs.js';
import {mur2} from './murs2.js';
/** The number written in the alpha of the points: paint of the sheets, of the machines, colour of the cloths. */
export const PALETTE=[[1,1,1],[.80,.47,.05],[.10,.19,.13],[.36,.075,.05],[.13,.23,.36],[.50,.52,.50],[.13,.14,.145],[.19,.205,.115],[.76,.69,.53],[.62,.22,.05],[.36,.47,.50],[.30,.42,.34],[.20,.12,.075],[.035,.036,.04],[.50,.39,.23],[.24,.05,.06],[.74,.43,.37],[.86,.68,.33],[.42,.58,.70],[.50,.63,.44],[.90,.88,.82],[.84,.52,.32],[.48,.60,.70],[.72,.60,.44],[.58,.38,.20],[.26,.16,.09],[.92,.95,.99],[.22,.42,.12],[.62,.09,.05],[.05,.11,.26],[.72,.52,.20],[.16,.46,.48],[.17,.22,.25]];
const uP={value:PALETTE.map(c=>new T.Vector3(...c))};
/** Which skin of murs2.js each of our materials wears, and how old it is. */
const COMME={ind_tole:['kit_bois_peint'],ind_peint:['kit_bois_peint'],ind_toile:['kit_bois_peint'],ind_bois:['kit_bois_peint'],ind_enduit:['kit_bois_peint'],ind_ondulee:['kit_fer',.30],ind_plaques:['kit_fer',.35],ind_larmee:['kit_fer',.25],ind_fer:['kit_fer',.30],ind_zinc:['kit_zinc',.30],ind_beton:['kit_pierre_taille'],ind_beton_use:['kit_pierre_taille'],ind_dalle:['kit_pierre_taille'],ind_brique:['kit_brique'],ind_brique_claire:['kit_brique_claire'],ind_planches:['kit_planches'],ind_poutre:['kit_poutre']};
/** Materials without a picture of their own. */
export const SANS_IMAGE=/^ind_(verre|lampe|noir|braise)/;
const NEIGE=`{float q=monts*smoothstep(.40,.75,texture2D(blanc,(vW.xz+448.5)/897.).b)*smoothstep(.42,.72,inverseTransformDirection(normal,viewMatrix).y)*(1.-smoothstep(.35,.7,gO));vec3 u=vec3(.37,.415,.49)/max(diffuseColor.rgb,vec3(.004));reflectedLight.directDiffuse*=mix(vec3(1.),u,q);reflectedLight.indirectDiffuse*=mix(vec3(1.),u,q);}`;
const LAMPES=`{reflectedLight.indirectDiffuse*=1.-.30*smoothstep(.62,1.,gO);vec3 l=vE.rgb;l*=l*4.;reflectedLight.indirectDiffuse+=diffuseColor.rgb*l*mix(1.,gA,.6);}`;
/** Under a roof the light of the lamps is kept on the points (attribute eclat, square root of the light). */
function lampes(m,neige){const f=m.onBeforeCompile,k=m.customProgramCacheKey();m.onBeforeCompile=(s,g)=>{f.call(m,s,g);if(neige){s.uniforms.blanc=neige.blanc;s.uniforms.monts=neige.monts}s.uniforms.teintes=uP;
  s.vertexShader='attribute vec4 eclat;varying vec4 vE;\n'+s.vertexShader.replace('vK=color;','vK=color;vE=eclat;');s.fragmentShader='varying vec4 vE;\n'+(neige?'uniform sampler2D blanc;uniform float monts;\n':'')+s.fragmentShader};
 m.customProgramCacheKey=()=>'ind'+k+(neige?'n':'');return m}
/**
 * Dresses a material whose name starts with ind_. m: a MeshStandardMaterial with its pictures already in place (map, normalMap, roughnessMap), n: its name.
 * neige: {blanc:{value:texture},monts:{value}} of the big valley, to lay the snow (optional).
 */
export function peau(m,n,neige){
 /* real free models (28 Dec): paint, glass and chrome as their author made them, no damp and no moss of our walls; only the shade of the points and the light of the lamps are added */
 if(/^ind_tv_/.test(n)){m.vertexColors=false;m.envMapIntensity=1;if(!m.roughnessMap)m.roughness=.5;if(!m.metalnessMap)m.metalness=0;m.onBeforeCompile=s=>{s.vertexShader='attribute vec4 eclat;attribute vec4 color;varying vec4 vE;varying float vO;\n'+s.vertexShader.replace('#include <project_vertex>','vE=eclat;vO=color.b;\n#include <project_vertex>');s.fragmentShader='varying vec4 vE;varying float vO;\n'+s.fragmentShader.replace('#include <aomap_fragment>','{float o=(1.-.62*vO)*(1.-.30*smoothstep(.62,1.,vO));reflectedLight.indirectDiffuse*=o;reflectedLight.indirectSpecular*=o;reflectedLight.directDiffuse*=1.-.2*vO;reflectedLight.indirectDiffuse+=diffuseColor.rgb*vE.rgb*vE.rgb*4.;}')};m.customProgramCacheKey=()=>'ind_tv';return m}
 if(/^ind_lampe/.test(n)){m.color.setRGB(.05,.045,.04);m.emissive.setRGB(1,.74,.42).multiplyScalar(5.5);return m}
 if(/^ind_braise/.test(n)){m.color.setRGB(.06,.02,.01);m.emissive.setRGB(1,.27,.045).multiplyScalar(4.2);return m}
 if(/^ind_noir/.test(n)){m.color.setRGB(.012,.013,.014);m.roughness=.9;m.metalness=0;return m}
 if(/^ind_verre/.test(n)){Object.assign(m,{color:new T.Color(.10,.13,.12),roughness:.10,metalness:0,transparent:true,depthWrite:false,opacity:.42,envMapIntensity:1.5,side:T.DoubleSide});m.onBeforeCompile=s=>{Object.assign(s.uniforms,{usA:US.a});s.vertexShader='varying vec2 vG;varying vec3 vS;\n'+s.vertexShader.replace('#include <project_vertex>',`#include <project_vertex>
 {vG=uv;vec4 w=vec4(transformed,1.);
 #ifdef USE_INSTANCING
 w=instanceMatrix*w;
 #endif
 vS=(modelMatrix*w).xyz;}`);s.fragmentShader='varying vec2 vG;varying vec3 vS;uniform sampler2D usA;\n'+s.fragmentShader.replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
 {vec2 w=vec2(vS.x+vS.z,vS.y);vec4 a=texture2D(usA,w*.21),b=texture2D(usA,w*.9+.3);float co=texture2D(usA,vec2(w.x*.8,w.y*.07)).g,d=clamp(a.b*.75+b.r*.35+co*.45-.42,0.,1.),l=length(vViewPosition);
 diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.33,.31,.25),d*.85);diffuseColor.a=clamp(diffuseColor.a+d*.62,0.,.95);roughnessFactor=mix(roughnessFactor,.72,d);
 float f=1.-smoothstep(1.6,5.,l);if(f>0.){vec2 g=abs(fract(vG*38.)-.5),e=fwidth(vG*38.)*.7+.035;float r=1.-min(smoothstep(e.x*.5,e.x,.5-g.x),smoothstep(e.y*.5,e.y,.5-g.y));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.10,.10,.095),r*f*.42);diffuseColor.a=mix(diffuseColor.a,.8,r*f*.42);}}`)};m.customProgramCacheKey=()=>'ind_verre';return m}
 if(/^ind_(signes|flaque)/.test(n)){Object.assign(m,{transparent:true,depthWrite:false,roughness:.74,metalness:0,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2});const eau=/flaque/.test(n);if(eau){m.roughness=.035;m.envMapIntensity=1.3}
  m.onBeforeCompile=s=>{s.vertexShader='attribute vec4 eclat;attribute vec4 color;varying vec4 vE;varying float vO;\n'+s.vertexShader.replace('#include <project_vertex>','vE=eclat;vO=color.b;\n#include <project_vertex>');s.fragmentShader='varying vec4 vE;varying float vO;\n'+s.fragmentShader.replace('#include <map_fragment>',eau?'#include <map_fragment>\ndiffuseColor.rgb=vec3(.020,.019,.017);diffuseColor.a=smoothstep(.25,.6,diffuseColor.a)*.8;':'#include <map_fragment>\nif(diffuseColor.a<.02)discard;').replace('#include <aomap_fragment>',`{float o=(1.-.72*vO)*(1.-.30*smoothstep(.62,1.,vO));reflectedLight.indirectDiffuse*=o;reflectedLight.indirectSpecular*=${eau?'mix(1.,o,.5)':'o'};reflectedLight.directDiffuse*=1.-.3*vO;reflectedLight.indirectDiffuse+=diffuseColor.rgb*vE.rgb*vE.rgb*4.;}`)};m.customProgramCacheKey=()=>'ind_sig'+(eau?'e':'');return m}
 if(/^ind_(grille|filet)/.test(n)){Object.assign(m,{alphaTest:.42,side:T.DoubleSide,roughness:.72,metalness:/grille/.test(n)?.25:0,envMapIntensity:.7});if(/filet/.test(n))m.color.setRGB(2.1,2.1,1.9);m.onBeforeCompile=s=>{s.vertexShader='attribute vec4 eclat;attribute vec4 color;varying vec4 vE;varying float vO;\n'+s.vertexShader.replace('#include <project_vertex>','vE=eclat;vO=color.b;\n#include <project_vertex>');s.fragmentShader='varying vec4 vE;varying float vO;\n'+s.fragmentShader.replace('#include <alphatest_fragment>',`{/* far away the bars are thinner than a point: keep as much metal as near */vec2 z=vec2(textureSize(map,0))*vMapUv;float l=max(0.,.5*log2(max(dot(dFdx(z),dFdx(z)),dot(dFdy(z),dFdy(z)))));diffuseColor.a*=1.+l*.28;}\n#include <alphatest_fragment>`).replace('#include <aomap_fragment>','{float o=(1.-.72*vO)*(1.-.30*smoothstep(.62,1.,vO));reflectedLight.indirectDiffuse*=o;reflectedLight.indirectSpecular*=o;reflectedLight.indirectDiffuse+=diffuseColor.rgb*vE.rgb*vE.rgb*4.;}')};m.customProgramCacheKey=()=>'ind_aj';return m}
 const[c,chute]=COMME[n]??['kit_brique'];mur2(m,c,{chute:chute??.5,ao:LAMPES+(neige?NEIGE:'')});return lampes(m,neige)}
/** What the maker of the world gives in his list of materials: three pictures by name (some are those of the houses, already on the card). */
export const IMAGES={ind_enduit:'kit_crepi',ind_bois:'kit_bois_peint',ind_fer:'kit_fer',ind_zinc:'kit_zinc',ind_brique:'kit_brique',ind_brique_claire:'kit_brique_claire',ind_planches:'kit_planches',ind_poutre:'kit_poutre',ind_flaque:'ind_signes'};
