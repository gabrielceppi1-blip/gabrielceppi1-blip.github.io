// From one shape of a thing to the next one (near, middle, far), little by little: over the last seventh of the way each point of the screen shows one or the other, more and more of the new one. Nothing is transparent, nothing is drawn twice at the same point.
// How far each shape goes is written in the fourth row of the matrix of each copy, where there are only zeros: 0 comes from, 1 goes to (metres to the foot of the thing, 0: no limit). For the common far meshes (fond.js) the numbers never change: 0 its own near distance, 1 what it is, 2 its size (more than zero says so).
import * as T from 'three';
/** 0-2 the eye, 3 where the points of the pattern stand this time, 4 how far the middle shape goes, 5 and 6 how far the near shape goes (by itself, by its own number), 7 how much further the far shape goes. All of it follows the angle of view: a scope brings near what it shows. */
export const FONDU=new Float32Array(8);
/** Where the passage begins, as a part of the distance where it is over. */
export const DEBUT=.86;
let actif=true;/** Phones: as before, no point is thrown away there. */
export const sansFondu=()=>{actif=false},fond_=()=>actif;
/* the fourth row is read by nobody else: the place stays right whatever is written there */{const C=T.ShaderChunk,p=(k,a,b)=>{if(!C[k].includes(a))console.warn('fondu',k);C[k]=C[k].replace(a,b)};
p('project_vertex','mvPosition = instanceMatrix * mvPosition;','mvPosition = instanceMatrix * mvPosition; mvPosition.w = 1.;');p('worldpos_vertex','worldPosition = instanceMatrix * worldPosition;','worldPosition = instanceMatrix * worldPosition; worldPosition.w = 1.;')}
const V=`
#ifdef USE_INSTANCING
{vec3 q=vec3(instanceMatrix[0][3],instanceMatrix[1][3],instanceMatrix[2][3]);if(q.z<0.)vFondu.y=q.y;else if(q.x+q.y+q.z>0.){
 if(q.z>0.){float a=q.x>0.?q.x*fondu[6]:fondu[5],m=mod(q.y,2.)>.5?max(a,fondu[4]):a,b=max(a+fondu[7],m);q.xy=vec2(q.y>3.5?b:m,q.y>1.5&&q.y<3.5?b:0.)+q.z*vec2(1.,q.y>1.5&&q.y<3.5?1.:0.);}
 float d=distance(vec3(fondu[0],fondu[1],fondu[2]),instanceMatrix[3].xyz);if(q.x>0.)vFondu.x=clamp((d/q.x-.86)*7.142857,0.,1.);if(q.y>0.)vFondu.y=clamp((d/q.y-.86)*7.142857,0.,1.);}}
#else
{vFondu=vec2(1.-modelMatrix[1][3],modelMatrix[0][3]);mvPosition.w=1.;gl_Position=projectionMatrix*mvPosition;}/* a vehicle: see passe() */
#endif
`,W=`#include <worldpos_vertex>
#if !defined(USE_INSTANCING)&&(defined(USE_ENVMAP)||defined(DISTANCE)||defined(USE_SHADOWMAP)||defined(USE_TRANSMISSION)||NUM_SPOT_LIGHT_COORDS>0)
worldPosition.w=1.;
#endif
`;
const F=`#include <clipping_planes_fragment>
if(vFondu.x<1.||vFondu.y>0.){float n=fract(52.9829189*fract(dot(gl_FragCoord.xy+fondu[3],vec2(.06711056,.00583715))));if(n>=vFondu.x||n<vFondu.y)discard;}
`;
const faits=new WeakSet;
/** This matter knows how to pass from one shape to the next. Once for each; its own changes stay. */
export function fondre(m){if(!actif||!m||faits.has(m)||m.isShaderMaterial)return m;faits.add(m);const f=m.onBeforeCompile,k=m.customProgramCacheKey,cle=k===T.Material.prototype.customProgramCacheKey?(t=>()=>t)(f.toString()):()=>k.call(m);
 m.onBeforeCompile=function(s,g){f.call(m,s,g);s.uniforms.fondu={value:FONDU};s.vertexShader='uniform float fondu[8];varying vec2 vFondu;\n'+s.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\nvFondu=vec2(1.,0.);'+V).replace('#include <worldpos_vertex>',W);s.fragmentShader='uniform float fondu[8];varying vec2 vFondu;\n'+s.fragmentShader.replace('#include <clipping_planes_fragment>',F)};
 m.customProgramCacheKey=()=>cle()+'~f';if(m.version)m.needsUpdate=true;return m}
/** For the time of its drawing the matrix of a mesh says how far it has come (de) or gone (a), 0 to 1. */
const avant=function(){const q=this.userData.passe;if(q&&(q.a||q.de)){const e=this.matrixWorld.elements;e[3]=q.a;e[7]=q.de}},apres=function(){const e=this.matrixWorld.elements;e[3]=e[7]=0};
/** The two shapes of a vehicle: answers passe(d, limit), which shows one, the other, or both on the way. */
export function deux(pres,loin){const P={a:0,de:0},L={a:0,de:0};for(const[o,q]of[[pres,P],[loin,L]])o.traverse(m=>{if(!m.isMesh)return;for(const x of[].concat(m.material))fondre(x);if(m.userData.passe)return;m.userData.passe=q;const f=m.onBeforeRender,g=m.onAfterRender;m.onBeforeRender=function(...x){f.apply(this,x);avant.call(this)};m.onAfterRender=function(...x){g.apply(this,x);apres.call(this)}});
 return(d,l)=>{const t=actif?Math.min(1,Math.max(0,(d/l-DEBUT)/(1-DEBUT))):d<l?0:1;P.a=t;L.de=1-t;pres.visible=t<1;loin.visible=t>0;return t}}
/** What lies on the ground and is not shown beyond l metres: its points go one after the other. */
export function eparpille(m,l){if(!actif||faits.has(m))return m;faits.add(m);const f=m.onBeforeCompile,k=m.customProgramCacheKey,cle=k===T.Material.prototype.customProgramCacheKey?(t=>()=>t)(f.toString()):()=>k.call(m);
 m.onBeforeCompile=function(s,g){f.call(m,s,g);s.fragmentShader=s.fragmentShader.replace('#include <clipping_planes_fragment>',`#include <clipping_planes_fragment>\n{float t=(length(vViewPosition)/${l.toFixed(1)}-.8)*5.;if(t>0.&&fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))<t)discard;}`)};m.customProgramCacheKey=()=>cle()+'~e'+l;if(m.version)m.needsUpdate=true;return m}
