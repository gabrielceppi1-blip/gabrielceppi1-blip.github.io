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
/* Windows of the town (29 Dec): behind each pane a false room drawn by the eye's own line, with curtains, blinds or shelves. uv: whole part = number of the room and floor (floor 0: a shop), rest = where one is in a room of 4 m by 3.2 m whose middle is the middle of the pane. */
const VITRE_V=`#include <project_vertex>
 {vU=uv;vec4 w=vec4(transformed,1.);vec3 q=objectNormal;
 #ifdef USE_INSTANCING
 w=instanceMatrix*w;q=mat3(instanceMatrix)*q;
 #endif
 vS=(modelMatrix*w).xyz;vQ=mat3(modelMatrix)*q;}`,VITRE_T='varying vec2 vU;varying vec3 vS,vQ;\n';
const PIECE=`{vec3 n0=normalize(vQ),t0=normalize(vec3(n0.z,0.,-n0.x)),d=normalize(vS-cameraPosition);vec3 e=vec3(dot(d,t0),d.y,max(.06,-dot(d,n0)));vec2 c0=floor(vU),q=(vU-c0)*vec2(4.,3.2);
 vec4 h=fract(sin(vec4(dot(c0,vec2(12.9,78.2)),dot(c0,vec2(39.3,11.1)),dot(c0,vec2(73.1,52.2)),dot(c0,vec2(26.6,91.7))))*43758.5);bool shop=c0.y<.5;float D=shop?5.2:3.2+1.6*h.x;vec2 r=q;
 float kx=shop?1e3:(e.x>0.?4.-q.x:-q.x)/(abs(e.x)<1e-3?1e-3:e.x),ky=(e.y>0.?3.1-q.y:.02-q.y)/(abs(e.y)<1e-3?1e-3:e.y),kz=D/e.z,k=min(kx,min(ky,kz));vec3 p=vec3(q,0.)+e*k;float f=p.z/D;
 vec3 mu=h.y<.3?vec3(.62,.55,.42):h.y<.55?vec3(.50,.56,.50):h.y<.8?vec3(.66,.64,.58):vec3(.60,.44,.36),c;
 if(k==ky)c=e.y>0.?vec3(.70,.69,.65):(shop?mix(vec3(.42,.40,.36),vec3(.30,.27,.23),step(.5,fract(floor(p.x*2.)*.5+floor(p.z*2.)*.5))):vec3(.30,.19,.11)*(.8+.2*step(.12,fract(p.x*6.))));
 else if(k==kx){c=mu*.86;c=mix(c,vec3(.25,.18,.12),step(p.y,.12));}
 else{c=mu;if(shop){vec2 g=vec2(p.x/.34,p.y/.46),i=floor(g);g=fract(g);float a=fract(sin(dot(i+c0.x,vec2(41.7,17.3)))*43758.5),b=fract(a*37.7),o=fract(b*51.3);vec3 pr=a<.25?vec3(.55,.16,.10):a<.45?vec3(.62,.50,.20):a<.65?vec3(.20,.36,.24):a<.8?vec3(.20,.30,.46):vec3(.66,.62,.54);float bx=step(.10,g.x)*step(g.x,.62+.3*b)*step(.10,g.y)*step(g.y,.45+.4*o);c=mix(vec3(.17,.11,.07),pr,bx);c=mix(c,vec3(.36,.24,.14),step(g.y,.08));c=mix(c,mu*.8,step(2.35,p.y));}
  else{float px=1.+1.6*h.z;vec2 w=abs(vec2(p.x-px,p.y-1.65));c=mix(c,vec3(.20,.13,.08),step(max(w.x-.38,w.y-.28),0.));c=mix(c,mix(vec3(.30,.38,.42),vec3(.55,.45,.30),h.w)*(.7+.5*p.y*.4),step(max(w.x-.33,w.y-.23),0.));float dx=abs(p.x-(h.z>.5?.7:3.3));c=mix(c,vec3(.34,.24,.16),step(dx,.42)*step(p.y,2.05));c=mix(c,vec3(.24,.17,.13)*(.8+.5*h.w),step(abs(p.x-px),.85)*step(p.y,.82));c=mix(c,vec3(.25,.18,.12),step(p.y,.12));}}
 float lu=mix(1.,.34,smoothstep(0.,1.,f));lu*=k==ky&&e.y>0.?.75:1.;c*=lu*(shop?1.05:.85);
 if(shop){float t_=step(k,ky)*0.+(k==ky&&e.y>0.?1.:0.)*step(abs(fract(p.z/1.7)-.5),.05)*step(abs(fract(p.x/2.6)-.5),.36);feu=vec3(1.,.93,.80)*t_*1.6;c+=vec3(.10,.09,.07);}else if(h.w>.80){float g=length(p-vec3(2.,2.5,D*.6));feu=vec3(1.,.66,.34)*(.20/(1.+g*g*1.3));}
 /* cloth just behind the pane */float x=abs(q.x-2.),y=vU.y-c0.y,w=0.;vec3 et=h.z<.35?vec3(.74,.70,.62):h.z<.6?vec3(.62,.60,.55):h.z<.8?vec3(.58,.47,.36):vec3(.36,.44,.42);
 if(!shop){float pl=.78+.22*sin(q.x*46.+sin(q.x*9.)*2.);if(h.x<.34){w=smoothstep(.0,.012,x-(.16+.22*h.w));et*=pl;}else if(h.x<.64){float b=1.35-1.05*h.w;w=step(b,q.y-.38);et*=.9+.1*step(.5,fract(q.y*9.));}else if(h.x<.80){w=.72;et*=pl;}}
 dr=w;c=mix(c,et*.95,w);vec4 m1=texture2D(usA,vec2(vS.x+vS.z,vS.y)*.33);float s=smoothstep(.45,.95,m1.r*.6+m1.g*.5);c=mix(c*.80,vec3(.34,.33,.29),s*.22);feu*=(1.-w)*.8;diffuseColor.rgb=c;}`;
function vitre(m,clair){Object.assign(m,{color:new T.Color(1,1,1),roughness:.05,metalness:0,envMapIntensity:1.25});if(clair)Object.assign(m,{color:new T.Color(.05,.07,.07),transparent:true,depthWrite:false,opacity:.16,side:T.DoubleSide});
 m.onBeforeCompile=s=>{s.uniforms.usA=US.a;s.vertexShader=VITRE_T+s.vertexShader.replace('#include <project_vertex>',VITRE_V);s.fragmentShader=VITRE_T+'uniform sampler2D usA;vec3 feu=vec3(0.);float dr=0.;\n'+s.fragmentShader.replace('#include <map_fragment>',clair?'':PIECE).replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
 {/* old glass is never quite flat */vec2 g=vec2(vS.x+vS.z,vS.y),i=floor(vU);float a=fract(sin(dot(i,vec2(12.9,78.2)))*43758.5)-.5;normal=normalize(normal+vec3(a*.022+.010*sin(g.y*3.1+a*9.)+.006*sin(g.x*7.3),.012*sin(g.x*2.7+a*7.)+(fract(a*91.)-.5)*.018,0.));}`).replace('#include <lights_physical_fragment>','#include <lights_physical_fragment>\nmaterial.specularColor=vec3('+(clair?'.10':'.085')+');').replace('#include <aomap_fragment>',clair?`{float r=max(max(reflectedLight.indirectSpecular.r,reflectedLight.indirectSpecular.g),reflectedLight.indirectSpecular.b);diffuseColor.a=clamp(.13+r*.9,0.,.9);}`:'{reflectedLight.directDiffuse*=dr*.55;totalEmissiveRadiance+=feu;}')};m.customProgramCacheKey=()=>clair?'ind_vc':'ind_vp';return m}
/**
 * Dresses a material whose name starts with ind_. m: a MeshStandardMaterial with its pictures already in place (map, normalMap, roughnessMap), n: its name.
 * neige: {blanc:{value:texture},monts:{value}} of the big valley, to lay the snow (optional).
 */
export function peau(m,n,neige){
 /* real free models (28 Dec): paint, glass and chrome as their author made them, no damp and no moss of our walls; only the shade of the points and the light of the lamps are added */
 if(/^ind_tv_/.test(n)){m.vertexColors=false;m.envMapIntensity=1;if(!m.roughnessMap)m.roughness=.5;if(!m.metalnessMap)m.metalness=0;m.onBeforeCompile=s=>{s.vertexShader='attribute vec4 eclat;attribute vec4 color;varying vec4 vE;varying float vO;\n'+s.vertexShader.replace('#include <project_vertex>','vE=eclat;vO=color.b;\n#include <project_vertex>');s.fragmentShader='varying vec4 vE;varying float vO;\n'+s.fragmentShader.replace('#include <aomap_fragment>','{float o=(1.-.62*vO)*(1.-.30*smoothstep(.62,1.,vO));reflectedLight.indirectDiffuse*=o;reflectedLight.indirectSpecular*=o;reflectedLight.directDiffuse*=1.-.2*vO;reflectedLight.indirectDiffuse+=diffuseColor.rgb*vE.rgb*vE.rgb*4.;}')};m.customProgramCacheKey=()=>'ind_tv';return m}
 if(n==='ind_verre_piece')return vitre(m,0);if(n==='ind_verre_clair')return vitre(m,1);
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
