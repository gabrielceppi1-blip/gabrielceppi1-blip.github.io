// The air of a place: its sky, the haze that takes the colour of the sun, shadows that soften with distance, water on the ground. Every map has its own.
import * as T from 'three';
import {bytes,picture} from './monde.js';
const F_=window.FICHIERS;
import {ILE,AIR2} from './iles.js';
import {voile,regles,NUAGES} from './beaute_air.js';
import {HEURES} from './petites26.js';
/** Read by every material, without a copy: 0-2 where the sun is, 3 time; 4-6 colour of the haze towards it, 7 where all is hidden; 8 foot of the mist, 9 how fast it thins out above, 10 how much it hugs the ground, 11 wet ground; 12 puddles, 13-15 the least light there is anywhere (nobody hides in pure black). */
export const AIR=new Float32Array(24);
/** The depth of the last picture, half as wide: smoke, dust and fire read it to melt where they touch something. */
export const PROF={t:{value:null},px:{value:new T.Vector2(1,1)}};
export const FONDU='uniform sampler2D prof;uniform vec2 profP;float fondu(float z,float e){vec2 q=gl_FragCoord.xy*profP;if(profP.x>.5)return 1.;return clamp((textureLod(prof,q,0.).g-z)/e,0.,1.);}';
/** The last picture itself, for the puddles: its light, its lens, and whether there is one. */
export const MIR={pic:{value:null},mP:{value:new T.Matrix4},mK:{value:0}};
export const LUEUR=`uniform vec4 airZ[6];
vec3 lueur(vec3 v){float s=max(dot(v,airZ[0].xyz),0.),a=s*s,b=a*a*a*a;return airZ[1].rgb*(a*.20+b*.36+b*b*b*.60);}
/* d: from the eye to the point; oy: height of the eye; f: the cold colour; k: how thick. The colour of the haze, and how much of it. */
vec4 brume(vec3 d,float oy,vec3 f,float k){float L=length(d);
 /* the great map (airZ[5]: how thick, how fast it thins out above, -, 1): a clear haze some hundred metres high, that parts the planes and leaves the summits free, and under it the mist of the morning, that lies on the ground */
 if(airZ[5].w>.5){float y0=max(oy-airZ[2].x,0.),y1=max(oy+d.y-airZ[2].x,0.),e=y1-y0,h1=airZ[5].y,h2=airZ[2].y*.42,m=abs(e)*h1<.01?exp(-y0*h1):(exp(-y0*h1)-exp(-y1*h1))/(e*h1),n=abs(e)*h2<.01?exp(-y0*h2):(exp(-y0*h2)-exp(-y1*h2))/(e*h2),b=k*L*n;return vec4(f+lueur(d/max(L,.001)),1.-exp(-airZ[5].x*L*m-b*b/(.35+b)));}
 float a=max(oy-airZ[2].x,-4.)*airZ[2].y,b=max(oy+d.y-airZ[2].x,-4.)*airZ[2].y,q=b-a,h=abs(q)<.01?exp(-a):(exp(-a)-exp(-b))/q,t=k*L,p=exp(-t*t*mix(1.,h,airZ[2].z));if(airZ[4].z>0.)p*=1.-airZ[4].x*(1.-exp(-L*airZ[4].y))*mix(1.,h,airZ[2].z*.6);return vec4(f+lueur(d/max(L,.001)),max(1.-p,smoothstep(airZ[1].w*.62,airZ[1].w*.97,L)));}
`;
const C=T.ShaderChunk,put=(k,a,b)=>{if(!C[k].includes(a))console.warn('three',k);C[k]=C[k].replace(a,b)};
// ---------- Haze: in place of the plain fog, in every material ----------
C.fog_pars_vertex='#ifdef USE_FOG\nvarying float vFogDepth;varying vec3 vAirD;\n#endif';C.fog_vertex='#ifdef USE_FOG\nvFogDepth=-mvPosition.z;vAirD=mvPosition.xyz*mat3(viewMatrix);\n#endif';
C.fog_pars_fragment=`#ifdef USE_FOG\nuniform vec3 fogColor;varying float vFogDepth;varying vec3 vAirD;uniform float fogDensity;\n${LUEUR}#endif`;
C.fog_fragment='#ifdef USE_FOG\n{vec4 q=brume(vAirD,cameraPosition.y,fogColor,fogDensity);\n#ifdef STANDARD\ngl_FragColor.rgb=max(gl_FragColor.rgb,diffuseColor.rgb*airZ[3].yzw*(.45+.55*max(0.,dot(normal,normalize(vViewPosition)))));\n#endif\ngl_FragColor.rgb=mix(gl_FragColor.rgb,q.rgb,q.a);}\n#endif';
for(const k in T.ShaderLib)if(T.ShaderLib[k].uniforms?.fogColor)T.ShaderLib[k].uniforms.airZ={value:AIR};
// ---------- Shadows: sharp where they are born, soft far from what makes them. Eight looks where all is lit or all is dark, sixteen at the edges, in place of seventeen everywhere ----------
put('shadowmap_pars_fragment','shadowCoord.z += shadowBias;','vec3 sx=dFdx(shadowCoord.xyz),sy=dFdy(shadowCoord.xyz);\nshadowCoord.z += shadowBias;');
{const s=C.shadowmap_pars_fragment,a=s.indexOf('vec2 texelSize = vec2( 1.0 ) / shadowMapSize;'),b=s.indexOf('#elif defined( SHADOWMAP_TYPE_PCF_SOFT )');if(a>0&&b>a)C.shadowmap_pars_fragment=s.slice(0,a)+`
		vec2 px=1./shadowMapSize;float suit=step(shadowRadius,.9);vec2 R=mix(px*4.5,clamp(vec2(shadowRadius*.0145),px*1.5,px*4.5),suit);float det=sx.x*sy.y-sx.y*sy.x,lim=suit*.11/max(shadowRadius,.001),g=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))*6.2831853*suit;
		vec2 pl=abs(det)<1e-16?vec2(0.):clamp(vec2(sy.y*sx.z-sx.y*sy.z,sx.x*sy.z-sy.x*sx.z)/det,-lim,lim);vec3 s=vec3(0.);float D=0.,n=0.;
		for(int i=0;i<16;i++){if(i==8&&(n<.5||n>7.5))break;float w=g+float(i)*1.7952,r=1.;if(i>3&&i<8){w=g+float(i)*1.5708+.4;r=.27;}else if(i>7&&i<13){w=g+float(i)*1.2566+.6;r=.63;}else if(i>12)w=g+.8976+float(i-13)*1.7952;
			vec2 q=vec2(cos(w),sin(w))*R*r;float c=shadowCoord.z+dot(q,pl)-unpackRGBAToDepth(textureLod(shadowMap,shadowCoord.xy+q,0.));if(c>0.){D+=c;n+=1.;}else if(r<.5)s.x+=1.;else if(r<.8)s.y+=1.;else s.z+=1.;}
		float P=mix(shadowRadius/4.5,max(D/max(n,1.)*shadowRadius/R.x,.9*px.x/R.x),suit),w1=smoothstep(.22,.6,P),w2=smoothstep(.55,1.,P);shadow=n<.5?1.:(s.x+w1*s.y+w2*s.z)/(4.+5.*w1+7.*w2);
		`+s.slice(b);else console.warn('three ombres')}
C.fog_pars_fragment=C.fog_pars_fragment.replace('#endif',NUAGES+'\n#endif');put('lights_fragment_begin','getDirectionalLightInfo( directionalLight, directLight );','getDirectionalLightInfo( directionalLight, directLight );\n#if defined( USE_FOG ) && UNROLLED_LOOP_INDEX == 0\ndirectLight.color*=nuages(vAirD);\n#endif');
/** A second small map follows the eye with all that moves; it fades out at its edge. */
{const k='directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( directionalShadowMap[ i ]',s=C.lights_fragment_begin,i=s.indexOf(k);if(i>0){const e=s.indexOf(';',i)+1;C.lights_fragment_begin=s.slice(0,e)+`
		#if UNROLLED_LOOP_INDEX == 0 && NUM_DIR_LIGHT_SHADOWS > 1
		if ( receiveShadow && directionalLights[ 1 ].color.g == 0. ) { vec2 bo = abs( vDirectionalShadowCoord[ 1 ].xy - .5 ); directLight.color *= mix( getShadow( directionalShadowMap[ 1 ], directionalLightShadows[ 1 ].shadowMapSize, directionalLightShadows[ 1 ].shadowIntensity, directionalLightShadows[ 1 ].shadowBias, directionalLightShadows[ 1 ].shadowRadius, vDirectionalShadowCoord[ 1 ] ), 1., smoothstep( .40, .49, max( bo.x, bo.y ) ) ); }
		#endif`+s.slice(e)}}
/** How soft: metres of blur for each metre between the shade and what makes it. */
export const doux=(s,k=.022)=>{const c=s.camera;s.radius=Math.min(.89,(c.far-c.near)*k/(c.right-c.left))};
// ---------- Water: puddles in the hollows of a picture of noise, damp ground around them; and the edges of the leaves ----------
const EAU=`\n#ifdef USE_FOG
#define airT airZ[0].w
float h1(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1.,0.)),f.x),mix(h1(i+vec2(0.,1.)),h1(i+vec2(1.,1.)),f.x),f.y);}
vec2 eauDe(vec2 w,float q){if(airZ[2].w<=0.)return vec2(0.);float a=vn(w*.19)*.52+vn(w*.53+7.3)*.29+vn(w*1.7+3.1)*.14+vn(w*6.1)*.05;a=(a-.5)/.15+q+airZ[3].x;float f=min(fwidth(a),.6)*.8;return vec2(smoothstep(1.06-f,1.20+f,a),smoothstep(-.9,1.,a))*airZ[2].w;}
#else
#define airT 0.
vec2 eauDe(vec2 w,float q){return vec2(0.);}
#endif
vec2 ea=vec2(0.);
#if NUM_SPOT_LIGHT_SHADOWS < 3
uniform sampler2D prof,pic;uniform mat4 mP;uniform float mK;
/* What stands behind the puddle, taken from the last picture: longer and longer steps along the ray, then back to the edge. */
vec4 miroir(vec3 p,vec3 n){vec3 r=reflect(normalize(p),n);if(mK<.5||r.z>.3)return vec4(0.);float a=0.,b=.14+.008*length(p);
 for(int i=0;i<18;i++){vec3 q=p+r*b;vec4 c=mP*vec4(q,1.);vec2 u=c.xy/c.w*.5+.5;if(q.z>-.3||u.x<0.||u.x>1.||u.y<0.||u.y>1.)break;float d=-q.z-textureLod(prof,u,0.).g;if(d>0.&&d<max((b-a)*1.3,.4)){for(int j=0;j<4;j++){float m=(a+b)*.5;q=p+r*m;c=mP*vec4(q,1.);vec2 w=c.xy/c.w*.5+.5;if(-q.z>textureLod(prof,w,0.).g){b=m;u=w;}else a=m;}vec2 e=min(u,1.-u);return vec4(min(textureLod(pic,u,0.).rgb,vec3(5.)),smoothstep(0.,.08,min(e.x,e.y))*smoothstep(.3,.05,r.z));}a=b;b*=1.33;}return vec4(0.);}
#define MIROIR if(ea.x>.02){vec4 mi=miroir(-vViewPosition,normal);radiance=mix(radiance,mi.rgb,mi.a*ea.x)*mix(1.,.72+.7*smoothstep(.04,.40,dot(normal,geometryViewDir)),ea.x);}{vec3 e=reflectedLight.directSpecular;float m=max(e.r,max(e.g,e.b)),k=mix(.55,2.6,smoothstep(.75,1.,ea.x));if(m>k)reflectedLight.directSpecular=e*(k/m);}
#else
#define MIROIR {vec3 e=reflectedLight.directSpecular;float m=max(e.r,max(e.g,e.b)),k=mix(.55,2.6,smoothstep(.75,1.,ea.x));if(m>k)reflectedLight.directSpecular=e*(k/m);}
#endif`;
/** Called once for each object before it is drawn: the ground, the roads and the slabs (they all know the picture of earth, d1) can be wet; leaves get soft edges. */
export function habille(o){const m=o.material;if(!o.isMesh||!m||m.length||m.userData.air)return;if(m.alphaTest>.2&&!m.transparent&&m.map&&!/^pousse/.test(m.customProgramCacheKey())){m.userData.air=1;m.alphaToCoverage=true;m.needsUpdate=true;return}
 if(!m.isMeshStandardMaterial||!/\bd1\b|\bhumide\b/.test(String(m.onBeforeCompile)))return;m.userData.air=1;const f=m.onBeforeCompile,k=m.customProgramCacheKey();m.onBeforeCompile=(s,r)=>{f(s,r);Object.assign(s.uniforms,MIR,{prof:PROF.t});const F=s.fragmentShader,sien=/float humide/.test(F);if(!/varying vec3 vW/.test(F)||!sien&&!/sampler2D[^;]*\bd1\b/.test(F))return;
  /* A ground that makes its own puddles (humide) only gets the mirror: where it is as smooth as water. */
  s.fragmentShader=F.replace('#include <fog_pars_fragment>','#include <fog_pars_fragment>'+EAU).replace('#include <lights_fragment_maps>','#include <lights_fragment_maps>\nMIROIR').replace('#include <clearcoat_normal_fragment_begin>',(sien?'ea.x=smoothstep(.55,.14,roughnessFactor)*smoothstep(.96,.99,dot(normalize(vNormal),(viewMatrix*vec4(0.,1.,0.,0.)).xyz));':'')+'{vec3 pn=(viewMatrix*vec4(sin(vW.x*7.+airT*1.3)*.004,1.,cos(vW.z*8.-airT*1.1)*.004,0.)).xyz;normal=normalize(mix(normal,pn,max(smoothstep(0.,.45,ea.x),ea.y*.45)));}\n#include <clearcoat_normal_fragment_begin>');
  if(!sien)s.fragmentShader=s.fragmentShader.replace('#include <color_fragment>',`{float pl=dot(normalize(vNormal),(viewMatrix*vec4(0.,1.,0.,0.)).xyz);ea=eauDe(vW.xz,${/float dirtK/.test(F)?'(dirtK-.55)*1.1':'.15'}-3.*smoothstep(.9985,.985,pl)-1.4*smoothstep(22.,70.,length(vViewPosition)));diffuseColor.rgb*=mix(1.,.62,ea.y)*mix(1.,.58,ea.x);}\n#include <color_fragment>`).replace('#include <roughnessmap_fragment>','#include <roughnessmap_fragment>\nroughnessFactor=mix(mix(roughnessFactor,.58,ea.y*.8),.04,smoothstep(.45,.75,ea.x));')};m.customProgramCacheKey=()=>k+'eau'}
// ---------- Light that comes back: the ground in the sun lights what stands above it, a wall in the sun lights the one across the street. Only what is turned away from the sun receives it ----------
put('lights_fragment_end','#if defined( RE_IndirectSpecular )',`#if defined( STANDARD ) && NUM_DIR_LIGHTS > 0
{vec3 rL=directionalLights[0].direction,rU=(viewMatrix*vec4(0.,1.,0.,0.)).xyz;float rh=clamp(dot(rL,rU),0.,1.),rn=dot(geometryNormal,rU);vec3 rH=normalize(rL-rU*dot(rL,rU)+vec3(1e-4));float rs=(.5-.5*rn)*rh,rm=max(0.,-dot(geometryNormal,rH))*(1.-abs(rn))*sqrt(max(0.,1.-rh*rh));
reflectedLight.indirectDiffuse+=BRDF_Lambert(diffuseColor.rgb)*directionalLights[0].color*(rs*vec3(.34,.29,.215)+rm*vec3(.165,.137,.10));}
#endif
#if defined( RE_IndirectSpecular )`);
put('lights_physical_fragment','vec3 dxy = max( abs( dFdx( nonPerturbedNormal ) ), abs( dFdy( nonPerturbedNormal ) ) );','vec3 dxy = min( max( abs( dFdx( normal ) ), abs( dFdy( normal ) ) ), vec3( .42 ) );');
// ---------- The sky ----------
const DOME=`uniform sampler2D t;uniform vec3 f,teinte,sous,disque,haut;uniform float nuit,tour,force,vrai;uniform vec2 mont;varying vec3 d;
${LUEUR}void main(){vec3 n=normalize(d);float e=asin(clamp(n.y,-1.,1.))*57.29578;e=e<mont.x?e*mont.y/mont.x:mont.y+(e-mont.x)*(90.-mont.y)/(90.-mont.x);
 vec3 c=textureLod(t,vec2(atan(n.z,n.x)*.15915494+tour,1.-(90.-max(e,-5.))/95.625),0.).rgb;c*=c*8.*force;if(nuit>.5){float g=dot(c,vec3(.33));c=vec3(.10,.15,.25)*g*.16+vec3(.005,.008,.015);}
 float s=max(dot(n,airZ[0].xyz),0.);vec3 c0=c*teinte;c=c*teinte+disque*vrai*(smoothstep(.99990,.99996,s)*30.+pow(s,1400.)*1.4+pow(s,120.)*.16);
 if(vrai*airZ[4].z>0.&&nuit<.5){/* one rule that only climbs with the light, so that no cloud gets a rim: what is dark in a sky comes up, the blue goes to azure, the clouds stay. Four looks around soften the squares of the picture */vec2 y=vec2(atan(n.z,n.x)*.15915494+tour,1.-(90.-max(e,-5.))/95.625);vec3 g=c0/max(teinte,vec3(1e-3));for(int i=0;i<4;i++){vec3 k=textureLod(t,y+vec2(i%2==0?1.:-1.,i<2?1.:-1.)*vec2(.000244,.00092),0.).rgb;g+=k*k*8.*force;}g*=teinte*.2;float l=dot(g,vec3(.3333))/.17;vec3 p=g*(1.+1.25/(1.+l*l));c=p+max(p.b-p.r,0.)*vec3(.0,.095,.05)+c-c0;}
 vec3 h=f+lueur(normalize(vec3(n.x,max(n.y,0.),n.z)));c=mix(c,h,(1.-smoothstep(haut.x,haut.y,n.y))*haut.z);c=mix(mix(h,sous,(1.-vrai)*smoothstep(.02,-.10,n.y)),c,smoothstep(-.03,.0,n.y));
 gl_FragColor=vec4(c,1.);
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
}`;
const NOMS={jour:['ciel_kloofendal_48d_partly_cloudy.webp',48],aube:['ciel_kloppenheim_07.webp',7],feu:['ciel_belfast_sunset.webp',5],doux:['ciel_evening_road_01.webp',9.3],gris:['ciel_overcast_soil.webp',34.6]};
/** The grade of the film. expo; bal: white balance; froid: what goes into the shadows; chaud: what the lights are multiplied by; ct: contrast; pied: how much the deep shadows open (0: the pure curve of the film, blacks that swallow the dead); sat; vig: corners. */
const FILM={expo:1,bal:[1,1,1],froid:[-.006,.001,.012],chaud:[1.03,1,.955],ct:.24,pied:.18,sat:1.08,vig:.5};
/** The maps. cap: where the light comes from [east, up, south]; image: which sky; force, soleil: the sun; lum: light of the sky; brume: the haze away from the sun, chaud: what the sun adds to it; dens: how thick; base, fonte, rase: foot of the mist, how fast it thins out, how much it hugs the ground; haut: [from, to (sine of the height), how much] it hides of the sky; sous: the ground seen from below; mouille, flaques: water; rais: shafts; plancher: the least light in the darkest corner; lampes: [x, y, height, colour, strength, reach, 'fixe' or 'clignote']. */
export const AIRS={
 moulin:{image:'jour',cap:[.62,.44,.52],soleil:[1,.80,.54],force:5.6,lum:2.45,teinte:[1.16,1.08,.98],brume:[.50,.58,.70],chaud:[.80,.58,.36],dens:.0034,base:5,fonte:.09,rase:.6,haut:[-.02,.20,.92],sous:[.17,.145,.10],rais:.6,plancher:[.15,.145,.14],film:{expo:1.3,ct:.16,sat:1.11,chaud:[1.04,1,.94],froid:[-.004,.001,.010]}},
 fonderie:{image:'jour',cap:[-.55,.58,.42],soleil:[1,.86,.64],force:6.4,lum:2.35,teinte:[1.18,1.10,1.0],brume:[.50,.57,.66],chaud:[.80,.60,.38],dens:.0036,base:5,fonte:.07,rase:.6,haut:[-.02,.20,.92],sous:[.18,.15,.105],rais:.7,plancher:[.15,.14,.125],film:{expo:1.34,ct:.15,sat:1.09,chaud:[1.04,1,.94],froid:[-.004,.001,.009]}},
 ile:{image:'jour',cap:[-.696,.616,.37],soleil:[1,.83,.61],force:6.6,lum:2.05,teinte:[1.18,1.14,1.02],brume:[.40,.50,.66],chaud:[.55,.42,.27],dens:.00135,base:0,fonte:.020,rase:.65,haut:[-.02,.16,.94],sous:[.17,.155,.115],rais:.35,plancher:[.075,.080,.090],film:{expo:1.32,ct:.17,sat:1.09,froid:[-.004,.001,.010]}},
 ligne:{image:'aube',cap:[.62,.36,-.66],soleil:[1,.74,.50],force:5.4,lum:1.65,brume:[.30,.345,.40],chaud:[1.0,.66,.40],dens:.0238,loin:94,base:4.2,fonte:.085,rase:.55,haut:[.16,.98,1],sous:[.075,.075,.068],teinte:[.84,.94,1.08],ciel:.97,mouille:1,flaques:0,rais:1,plancher:[.075,.085,.100],lampes:[[0,-78,4.9,0xffb066,70,19,'fixe'],[0,86.2,2.7,0xffc890,26,12,'clignote']],film:{expo:1.27,froid:[-.008,.002,.014],chaud:[1.05,1,.93],ct:.24,pied:.24,sat:1.07}},
 valbrune:{image:'feu',cap:[-.86,.27,-.20],soleil:[1,.68,.40],force:6.2,lum:3.5,vitres:1.7,brume:[.33,.265,.235],chaud:[.50,.27,.12],dens:.0058,base:2,fonte:.075,rase:.6,haut:[-.02,.30,.86],sous:[.050,.045,.045],teinte:[.88,.69,.59],ciel:.6,mouille:.45,flaques:-.6,rais:.8,plancher:[.145,.126,.112],film:{expo:1.55,froid:[.010,.007,.010],chaud:[1.08,1,.88],ct:.22,pied:.42,sat:1.10}},
 /* The ship at night, in the rain: used by nuit.js. */
 nuit:{brume:[.022,.031,.048],chaud:[.035,.052,.085],dens:.0085,soleil:[.52,.68,1],force:1.5,lum:10,base:4,fonte:.08,rase:.5,haut:[-.02,.25,.9],sous:[.012,.014,.018],plancher:[.050,.068,.105],mouille:1,flaques:.25,rais:.25,film:{expo:1.45,froid:[-.006,.000,.018],chaud:[1.06,1,.90],ct:.24,pied:.28,sat:1.05}},
};
const JOUR=AIRS.ile,PETITE={dens:.0042,fonte:.05,rase:.5};
const DE={quai7:['jour',{cap:[-.62,.46,.52],soleil:[1,.84,.63],force:6.9,mouille:.7,flaques:-.2,brume:[.38,.49,.64]}],bourg:['doux',{cap:[-.70,.40,.55],soleil:[1,.76,.48],force:5.4,film:{chaud:[1.05,1,.92]}}],depot9:['jour',{cap:[.74,.36,.46],soleil:[1,.76,.49],force:7.2,mouille:.8,flaques:-.15,brume:[.42,.48,.57],film:{chaud:[1.05,1,.93]}}],gare:['doux',{cap:[.72,.38,.50],soleil:[1,.74,.46],force:5.2}],scierie:['jour',{cap:[-.62,.50,.55],brume:[.34,.44,.52],film:{sat:1.12}}],hameau:['jour',{cap:[.60,.46,.60],brume:[.40,.52,.70]}],usine:['jour',{cap:[-.66,.44,.52],soleil:[1,.82,.59],force:6.8,mouille:.6,flaques:-.3,brume:[.40,.47,.58]}],marche:['jour',{cap:[.66,.62,.42]}],chantier:['jour',{cap:[-.80,.40,.36],soleil:[1,.78,.52],force:7,brume:[.42,.48,.57]}],base:['jour',{cap:[.58,.46,.60],soleil:[1,.87,.69],force:6.7,brume:[.40,.51,.68],film:{bal:[.985,1,1.02]}}],port:['aube',{cap:[.70,.34,.58],soleil:[1,.78,.55],force:4.6,lum:1.7,brume:[.32,.38,.44],chaud:[.55,.40,.26],dens:.0085,film:{bal:[.98,1,1.03]}}],cite:['jour',{cap:[-.50,.60,.62]}],ferme:['doux',{cap:[-.78,.34,.48],soleil:[1,.70,.40],force:5.4,chaud:[.70,.46,.24]}],ruines:['feu',{cap:[.72,.27,.50],soleil:[1,.66,.39],force:7,lum:2.6,teinte:[1.05,.88,.80],brume:[.46,.36,.36],chaud:[.80,.42,.17],dens:.0052,haut:[-.02,.17,.93],sous:[.20,.16,.13],rais:.7,plancher:[.115,.105,.115],film:{expo:1.26,ct:.20,sat:1.10,froid:[-.005,.000,.014],chaud:[1.06,1,.91]}}],casse:['jour',{cap:[.76,.40,.42],soleil:[1,.78,.53],force:7,mouille:.5,flaques:-.3,brume:[.42,.48,.56]}],lilas:['jour',{cap:[-.55,.52,.62]}]};
Object.assign(DE,HEURES);for(const k in DE)AIRS[k]={...JOUR,...PETITE,image:DE[k][0],...DE[k][1],film:{...JOUR.film,...DE[k][1].film}};
if(ILE===2)AIRS.ile={...JOUR,...AIR2};regles(AIRS);
/** The sky, its light, its haze. set.sky(id): the pictures of a map; set.mood(a): its air. */
export function atmosphere({gl,scene,sun,phone}){
 const cache={},U={t:{value:null},brume:{value:0},f:{value:scene.fog.color},nuit:{value:0},tour:{value:0},force:{value:1},vrai:{value:1},mont:{value:new T.Vector2(38,48)},teinte:{value:new T.Vector3(1,1,1)},sous:{value:new T.Vector3(.1,.1,.1)},disque:{value:new T.Vector3(1,.8,.6)},haut:{value:new T.Vector3(-.02,.16,.94)},airZ:{value:AIR}};
 const mat=new T.ShaderMaterial({side:T.BackSide,depthWrite:false,uniforms:U,vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:DOME}),dome=new T.Mesh(new T.SphereGeometry(1200,48,24),mat);dome.frustumCulled=false;dome.renderOrder=-1;const V=new T.Vector3;
 const load=n=>cache[n]??=(async()=>{await F_[n]?.attend;const t=new T.Texture(await picture(bytes(n)));t.wrapS=T.RepeatWrapping;t.wrapT=T.ClampToEdgeWrapping;t.generateMipmaps=false;t.minFilter=T.LinearFilter;t.needsUpdate=true;return t})().catch(e=>{console.warn(e);delete cache[n];return U.t.value});
 let env=null,film={...FILM},lieu=JOUR;const pm=new T.PMREMGenerator(gl);
 const F={dome,lieu:()=>lieu,get film(){return film},load,
  /** What the shaders read, once a frame. */
  sync(loin){V.copy(sun.position).sub(sun.target.position).normalize().toArray(AIR,0);AIR[7]=Math.min(loin,1e6)},
  /** The colours of the haze and of the ground, from the words of a map. */
  regle(a){const s=a.soleil??[1,.9,.75],k=(a.force??2)*.13,c=a.chaud??s.map((v,i)=>v*v*k*[1,.9,.75][i]);AIR.set(c,4);AIR[8]=a.base??lieu.base??0;AIR[9]=a.fonte??lieu.fonte??.03;AIR[10]=a.rase??.5;AIR[11]=phone?0:a.mouille??0;{const v=phone?[0,1,0]:voile(a);AIR[16]=v[0];AIR[17]=v[1];AIR[19]=v[2]}AIR[12]=a.flaques??0;AIR.set(a.plancher??lieu.plancher??[.03,.034,.042],13);U.disque.value.set(...s).multiplyScalar(Math.min(1,(a.force??2)*.3));U.teinte.value.set(...a.teinte??[1,1,1]);U.force.value=a.eclat??1;U.brume.value=a.ciel??0;U.sous.value.set(...a.sous??[.10,.095,.08]);const h=a.haut??(a.ciel!==undefined?[-.01,.13+1.37*a.ciel,1-.6*a.ciel]:[-.02,.16,.94]);U.haut.value.set(...h);const f=a.film??lieu.film??{};film={...FILM,...f}},
  /** Goes to a map (null: the island): the right picture, turned so that its sun is ours, and the light it gives. */
  async va(id){const a=lieu=AIRS[id??'ile']??JOUR,[n,p]=NOMS[a.image];sun.position.set(...a.cap).normalize().multiplyScalar(630);U.t.value=await load(n);for(const k in cache)if(k!==n)cache[k].then(t=>t!==U.t.value&&t?.dispose());const c=V.set(...a.cap).normalize(),e=Math.asin(c.y)*180/Math.PI;U.mont.value.set(e,p);U.tour.value=.5-Math.atan2(c.z,c.x)/6.28318530718;scene.fog.color.setRGB(...a.brume);F.regle(a);F.sync(1e6);F.lumiere()},
  /** The light of the sky on everything, and in what shines. */
  lumiere(){const s=new T.Scene,o=new T.Mesh(dome.geometry,mat),t=gl.toneMapping,v=U.vrai.value;s.add(o);U.vrai.value=0;gl.toneMapping=T.NoToneMapping;const e=pm.fromScene(s,0,1,1500);gl.toneMapping=t;U.vrai.value=v;scene.environment=e.texture;env?.dispose();env=e},
  nuit(v){U.nuit.value=v?1:0;U.disque.value.setScalar(v?0:1)}};
 return F}
