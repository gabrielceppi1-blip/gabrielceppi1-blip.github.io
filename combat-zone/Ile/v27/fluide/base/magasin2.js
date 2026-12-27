// The skin of the shops: fittings, products, fresh things, lamps, marks, tiled floor. The light of the room is baked; the shine is worked out here: every glossy thing mirrors the true lamps of the ceiling, and the floor also mirrors the shelves.
// In material() of monde.js, first line: if(/^mag_/.test(n))return matiereMag(base[n],n,kind,a,{lum:lumT[a],asset:A[a],temps});
import * as T from 'three';
const M={},NB=16;
const VERT=`varying vec3 vP,vN2,vOeil;varying vec4 vC;attribute vec4 color;
#ifdef PEINT
attribute vec4 eclat;varying vec3 vE;
#endif
#ifdef PIECE
attribute vec2 lumiere;varying vec2 vL;
#endif
`,VERT2=`{vP=transformed;vN2=objectNormal;vC=color;
#ifdef USE_INSTANCING
mat4 I=modelMatrix*instanceMatrix;
#else
mat4 I=modelMatrix;
#endif
vec3 o=cameraPosition-I[3].xyz;float k=dot(I[0].xyz,I[0].xyz);vOeil=vec3(dot(o,I[0].xyz),dot(o,I[1].xyz),dot(o,I[2].xyz))/k;
#ifdef PEINT
vE=eclat.rgb;
#endif
#ifdef PIECE
vL=lumiere;
#endif
}
#include <project_vertex>`;
const FRAG=`varying vec3 vP,vN2,vOeil;varying vec4 vC;uniform float temps;
#ifdef PEINT
varying vec3 vE;
#endif
#ifdef PIECE
varying vec2 vL;uniform sampler2D lum;
#endif
#ifdef LAMPES
uniform vec4 lg,lh;uniform vec2 ln;uniform float etat[LAMPES];uniform vec4 bl[BLOCS];uniform float bh[BLOCS];
#endif
/** A tube that is dying: long moments alight, then a few stutters. */
float vacille(float n){float t=temps+n*7.31,a=fract(sin(floor(t*1.7)*12.99+n*78.2)*43758.5),b=fract(sin(floor(t*17.)*4.1+n*3.7)*9631.7);return a>.62?mix(.12,1.,step(.45,b)):1.;}
#ifdef LAMPES
float pres(float d,float h,float w){return clamp((min(d+w,h)-max(d-w,-h))/(2.*w),0.,1.);}
/** The lamps seen from p along r, blurred by the roughness. */
float neons(vec3 p,vec3 r,float ru){if(r.y<.03)return 0.;float t=(lh.x-p.y)/r.y;if(t<0.||t>40.)return 0.;vec2 q=p.xz+r.xz*t,g=(q-lg.xy)/lg.zw,i=clamp(floor(g+.5),vec2(0.),ln-1.),d=abs(q-lg.xy-i*lg.zw);float w=max(.012,ru*ru*t*1.15);vec2 W=min(vec2(w),abs(lg.zw)*.5);
 float e=etat[int(i.x+i.y*ln.x+.5)];e=e>1.5?vacille(i.x+i.y*5.):e;float s=pres(d.x,lh.y,W.x)*pres(d.y,lh.z,W.y);s*=mix(.55+.95*smoothstep(.06,.0,abs(d.x-.12)),1.,smoothstep(.02,.12,w));return s*e*smoothstep(.03,.12,r.y);}
float pannes(vec3 p){float s=1.;vec2 g=(p.xz-lg.xy)/lg.zw,b=floor(g);for(int k=0;k<4;k++){vec2 i=b+vec2(float(k&1),float(k>>1));if(i.x<0.||i.y<0.||i.x>=ln.x||i.y>=ln.y)continue;if(etat[int(i.x+i.y*ln.x+.5)]>1.5){vec2 d=p.xz-lg.xy-i*lg.zw;s-=(1.-vacille(i.x+i.y*5.))*.42*exp(-dot(d,d)*.22);}}return s;}
#endif
`;
/** What the material needs once: the picture has no other. */
export function matiereMag(base,n,kind,a,{lum,asset,temps}){const key=n+'|'+kind+'|'+a;if(M[key])return M[key];const m=M[key]=base.clone();m.name=key;const L=asset?.neons,sol=n==='mag_sol',lueur=n==='mag_lueur'||n==='mag_vitrail',rais=n==='mag_rais',traces=n==='mag_traces',prod=n==='mag_produits',dedans=kind==='in'||kind==='eclat'||kind==='meuble';
 m.color.setRGB(1,1,1);m.metalness=0;m.roughness=.5;m.roughnessMap=m.metalnessMap=null;m.envMapIntensity=1;const nor=m.normalMap;m.normalMap=null;if(rais){m.transparent=true;m.depthWrite=false;m.blending=T.AdditiveBlending;m.side=T.DoubleSide;m.fog=false}if(traces){m.transparent=true;m.depthWrite=false;m.polygonOffset=true;m.polygonOffsetFactor=-2;m.polygonOffsetUnits=-2}
 const D={};if(kind==='in')D.PIECE='';if(kind==='eclat')D.PEINT='';if(L&&dedans){D.LAMPES=L.nx*L.ny;D.BLOCS=NB}m.defines={...m.defines,...D};
 m.onBeforeCompile=s=>{s.uniforms.temps=temps??{value:0};if(kind==='in')s.uniforms.lum={value:lum};if(sol)s.uniforms.relief={value:nor};
  if(L){const b=L.blocs??[];s.uniforms.lg={value:new T.Vector4(L.x,-L.y,L.dx,-L.dy)};s.uniforms.lh={value:new T.Vector4(L.h,L.l[0],L.l[1],0)};s.uniforms.ln={value:new T.Vector2(L.nx,L.ny)};s.uniforms.etat={value:L.etat};s.uniforms.bl={value:Array.from({length:NB},(_,i)=>b[i]?new T.Vector4(b[i][0],-b[i][3],b[i][2],-b[i][1]):new T.Vector4(9e3,9e3,9e3,9e3))};s.uniforms.bh={value:Array.from({length:NB},(_,i)=>b[i]?b[i][4]:0)}}
  s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\n'+VERT).replace('#include <project_vertex>',VERT2);
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\n'+(sol?'uniform sampler2D relief;\n':'')+FRAG)
   .replace('#include <roughnessmap_fragment>',`float roughnessFactor=${prod?'vC.r>0.?vC.r:.34':'vC.r'};float sale=vC.b;vec3 nL=normalize(vN2)*(gl_FrontFacing?1.:-1.);
   ${lueur||traces||prod?'':`{/* dirt gathers low down and in patches of its own, never twice the same */float b=sin(vP.x*1.9+sin(vP.z*2.7+vP.y)*1.6)*sin(vP.z*1.3+sin(vP.x*3.1)*1.2+vP.y*2.1)*.5+.5,h=smoothstep(.55,.0,vP.y-.15);diffuseColor.rgb*=1.-sale*(.30*b+.55*h);roughnessFactor=mix(roughnessFactor,.85,sale*(.35*b+.5*h));}`}
   ${sol?`{vec2 u=vMapUv;vec4 q=texture2D(relief,u);vec2 v=vP.xz;float a=texture2D(map,v*.031+.37).r*1.35,c=texture2D(map,v.yx*.087+.11).g*1.3,g=smoothstep(.72,1.12,a*.55+c*.55+.10*sin(v.x*.9+sin(v.y*.7)*2.));
     vec4 q2=texture2D(relief,v*.043+.2);float usure=smoothstep(.30,.62,q2.b+.25*sin(v.x*1.1+1.7*sin(v.y*.35)));/* where people walk the wax is gone */
     roughnessFactor=clamp(q.b*.46+.05+.13*usure+.14*g,.07,.95);diffuseColor.rgb*=mix(vec3(1.),vec3(.70,.65,.56),usure*.55)*(1.-.18*g);float f=1.-smoothstep(5.,18.,length(vViewPosition));nL=normalize(vec3((q.r-.5)*-2.*.55*f,1.,(q.g-.5)*-2.*.55*f));}`:''}`)
   .replace('#include <metalnessmap_fragment>','float metalnessFactor=vC.g;')
   .replace('#include <aomap_fragment>',lueur?'':!dedans?'reflectedLight.directDiffuse*=.98;':`{
    vec3 E=${kind==='in'?'texture2D(lum,vL).rgb;E=E*E*11.25+.02':kind==='eclat'?'vE*vE*11.25+.02':'vec3(.60,.53,.44)*(.72+.34*nL.y)'};
    #ifdef LAMPES
    E*=pannes(vP);
    #endif
    vec3 V=normalize(vOeil-vP);float nv=clamp(dot(V,nL),0.,1.),ru=roughnessFactor;vec3 r=reflect(-V,nL),F0=mix(vec3(.045),texture2D(map,vMapUv).rgb*.9,metalnessFactor),F=F0+(max(vec3(1.-ru),F0)-F0)*pow(1.-nv,5.);
    vec3 amb=E*mix(.20,.60,smoothstep(-.3,.8,r.y))*mix(1.,.55,ru);
    #ifdef LAMPES
    float lum_=neons(vP,r,ru);
    ${sol?`if(r.y>.0){float T0=1e9;int K=-1;for(int i=0;i<BLOCS;i++){vec4 b=bl[i];if(b.x>8e3)break;vec2 t0=(b.xy-vP.xz)/r.xz,t1=(b.zw-vP.xz)/r.xz,mi=min(t0,t1),ma=max(t0,t1);float n=max(mi.x,mi.y),f=min(ma.x,ma.y);if(n<f&&n>0.&&n<T0&&vP.y+r.y*n<bh[i]){T0=n;K=i;}}
      if(K>=0){vec3 q=vP+r*T0;float c=fract(sin(floor(q.x*7.)*12.9+floor(q.z*7.)*78.2+floor(q.y*3.)*37.7)*43758.5),bl_=smoothstep(.0,.9,ru*T0);vec3 P=mix(mix(vec3(.75,.30,.20),vec3(.35,.45,.70),c),vec3(.62,.55,.45),.45+.55*bl_);lum_*=smoothstep(.5,1.4,ru*T0)*.4;amb=E*P*.62*smoothstep(-.2,.35,fract((q.y-.12)/.36)-.05);}}`:''}
    vec3 brille=vec3(1.,.97,.90)*lum_*15.;
    #else
    vec3 brille=vec3(0.);
    #endif
    reflectedLight.directDiffuse=vec3(0.);reflectedLight.directSpecular=vec3(0.);reflectedLight.indirectDiffuse=diffuseColor.rgb*(1.-metalnessFactor)*E;reflectedLight.indirectSpecular=F*(amb+brille*min(vec3(1.),E*2.));}`);
  if(rais)s.fragmentShader=s.fragmentShader.replace('#include <opaque_fragment>',`{/* coloured light on the floor (blue 0), or a beam in the air with its dust (blue 1) */vec3 c=texture2D(map,vMapUv).rgb;float f=vC.g*vC.g*(3.-2.*vC.g);if(vC.b>.5){vec3 q=vP*24.+vec3(sin(temps*.21)*3.,-temps*.5,cos(temps*.17)*3.),i=floor(q);float h=fract(sin(dot(i,vec3(12.99,78.2,37.7)))*43758.5),g=smoothstep(.42,.0,length(fract(q)-.5))*step(.985,h);c=mix(vec3(dot(c,vec3(.33))),c,.5)*(1.+g*14.);}outgoingLight=c*vC.r*f;diffuseColor.a=1.;}\n#include <opaque_fragment>`);
  if(n==='mag_vitrail')s.fragmentShader=s.fragmentShader.replace('#include <opaque_fragment>','{float f=vC.g>0.?.88+.12*sin(temps*8.+vP.x*31.+vP.z*17.)+.06*sin(temps*21.+vP.z*9.):1.;outgoingLight=texture2D(map,vMapUv).rgb*vC.r*255./42.*f;}\n#include <opaque_fragment>');
  else if(lueur)s.fragmentShader=s.fragmentShader.replace('#include <opaque_fragment>','{float f=vC.g*255.>.5?vacille(vC.g*255.*3.7+floor(vP.x*.3)+floor(vP.z*.21)):1.;outgoingLight=texture2D(map,vMapUv).rgb*vC.r*255./42.*f+.02;}\n#include <opaque_fragment>')};
 m.customProgramCacheKey=()=>'mag'+n+kind+(L&&dedans?L.nx*L.ny:'');return m}
