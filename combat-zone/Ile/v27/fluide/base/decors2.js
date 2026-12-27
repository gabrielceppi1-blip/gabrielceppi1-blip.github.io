// The skin of the places of 2.5 (playground, railway, petrol stations, garage, streets): paint that chips on true rust, smooth things (plastic, rubber, steel, enamel), canvas, soft ground, sand, ballast, signs, small objects, leaves. Everything is reckoned in the frame of the OBJECT, so that a wagon can roll without its rust sliding on it.
// Points: attribute `color`, 4 numbers: red wear, green dirt and streaks, blue shade baked in the corners, alpha number of the tint (n/255, table TEINTES).
import * as T from 'three';
import {US} from './murs.js';
/** [red, green, blue, roughness, metal] : linear colours. */
export const TEINTES=[[.80,.79,.75,.46,0],[.040,.112,.074,.42,0],[.43,.042,.028,.42,0],[.80,.45,.035,.42,0],[.045,.150,.37,.42,0],[.74,.63,.42,.46,0],[.018,.018,.020,.45,0],[.090,.095,.100,.50,0],[.42,.43,.43,.50,0],[.255,.080,.050,.58,0],[.72,.19,.025,.42,0],[.22,.42,.55,.45,0],[.115,.32,.075,.45,0],[.100,.105,.055,.62,0],[.60,.40,.055,.52,0],[.065,.31,.29,.45,0],
[.013,.013,.014,.90,0],[.60,.59,.57,.26,1],[.33,.33,.34,.52,1],[.47,.49,.50,.56,.8],[.020,.020,.022,.38,0],[.78,.77,.73,.34,0],[.86,.85,.80,.22,0],[.020,.017,.013,.30,0],[.40,.27,.14,.60,0],[.150,.065,.030,.48,0],[.050,.078,.165,.94,0],[.21,.034,.034,.94,0],[.55,.47,.34,.40,0],[.55,.26,.15,.34,1],[.78,.78,.78,.12,1],[.66,.20,.28,.42,0]];
const GENRE={dec_peint:'PEINT',dec_lisse:'LISSE',dec_toile:'TOILE',dec_souple:'TEINTE',dec_sable:'BRUT',dec_ballast:'BRUT',dec_dalle:'BRUT',dec_bitume:'BITUME',dec_terre:'BRUT',dec_objets:'OBJET',dec_panneaux:'IMAGE',dec_feuilles:'FEUILLE',dec_lampe:'LAMPE',dec_planches:'BOIS',dec_poutre:'BOIS',dec_zinc:'ZINC'};
/** How much the lamps give: 0 by day, 1 at night (uniform shared by all the lamps of these places). temps: seconds, for the leaves and the canvas. */
export const VIE={lampes:{value:0},temps:{value:0},vent:{value:1}};
const uT={value:TEINTES.map(c=>new T.Vector4(c[0],c[1],c[2],c[3]))},uM={value:TEINTES.map(c=>c[4])};
const HV=`varying mat3 vRo;varying vec3 vL,vNl;varying vec4 vK;varying float vH;attribute vec4 color;uniform float temps,vent;\n`;
const V=G=>`#include <project_vertex>
 {vL=position;vNl=objectNormal;vK=color;vH=0.;vRo=normalMatrix;
 #if defined(USE_INSTANCING)&&!defined(MOBILE)
 vH=fract(instanceMatrix[3].x*.137+instanceMatrix[3].z*.291);
 #endif
 #ifdef USE_INSTANCING
 vRo=normalMatrix*mat3(instanceMatrix);
 #endif
 }`;
const SOUFFLE=`#include <begin_vertex>
 {float a=0.;
 #ifdef USE_INSTANCING
 a=instanceMatrix[3].x+instanceMatrix[3].z;
 #endif
 float k=vent*color.r*.06;transformed.x+=k*sin(temps*1.9+a+position.x*2.3+position.z*1.7);transformed.z+=k*.8*cos(temps*1.6+a+position.z*2.1);}`;
const HF=`varying mat3 vRo;varying vec3 vL,vNl;varying vec4 vK;varying float vH;uniform sampler2D usA,usB;uniform vec4 teintes[32];uniform float metaux[32];uniform float uF,uLampes;float gA=1.,gO=0.;\n`;
const F=`#include <normal_fragment_maps>
{vec3 n0=normalize(vNl)*faceDirection,a0=abs(n0),t0,b0;vec2 w;if(a0.y>.62){w=vL.xz;t0=vec3(1.,0.,0.);b0=vec3(0.,0.,1.);}else if(a0.x>a0.z){w=vL.zy;t0=vec3(0.,0.,1.);b0=vec3(0.,1.,0.);}else{w=vL.xy;t0=vec3(1.,0.,0.);b0=vec3(0.,1.,0.);}w+=vH*vec2(7.3,3.1);
 float debout=1.-smoothstep(.35,.75,a0.y),haut=smoothstep(.3,.9,n0.y),loin=length(vViewPosition),r=roughnessFactor,H=.5;vec2 wx=dFdx(w),wy=dFdy(w);vec3 c=diffuseColor.rgb;vec4 K=vK;gO=K.b;int num=int(K.a*255.+.5);if(num>31)num=0;
 #ifdef USE_ROUGHNESSMAP
 gA=texelRoughness.r;H=clamp((texelRoughness.a-.25)*1.3333,0.,1.);
 #endif
 vec4 m2=texture2D(usA,w*.083+vec2(.37,.11)),m1=texture2D(usA,w*.37);vec4 d2=vec4(.5);float f1=1.-smoothstep(7.,22.,loin);if(uF>.5&&f1>0.)d2=textureGrad(usB,w*1.7,wx*1.7,wy*1.7);float g=(d2.b-.5)*f1;vec2 q=(d2.xy*2.-1.)*f1;float relief=.10;
 vec4 te=teintes[num];
 #ifdef PEINT
 {vec3 rou=c*(.85+.5*m2.r);vec3 p=te.rgb*(.86+.26*m2.r)*(.93+.14*m1.r);
  /* the sun has bleached what looks at the sky */p=mix(p,p*.82+vec3(.11),haut*.45*m2.b);
  float e=m1.b*.46+m2.b*.24+(H-.5)*.34+g*.20+.10,t=1.10-K.r*.86,k=smoothstep(t-.012,t+.012,e);
  float bo=smoothstep(t-.075,t-.012,e)*(1.-k);p=mix(p,mix(p*.62,vec3(.33,.27,.22),.35),bo*.55*step(.03,K.r));
  /* rust that has run down from the chips */float co=clamp((K.g*.9+K.r*.55)*debout*smoothstep(.42,.86,texture2D(usA,vec2(w.x*.9+.13,w.y*.10)).g),0.,1.);p=mix(p,p*vec3(.58,.40,.27),co*.72);
  c=mix(p,rou,k);r=mix(te.w+.10*m1.r+.30*K.g,.90,k);metalnessFactor=0.;normal=normalize(mix(normalize(vNormal)*faceDirection,normal,k));relief=mix(.05,.25,k);
  if(uF>.5&&loin<9.){vec2 h=vec2(1.7/512.,0.);float ex=textureGrad(usA,w*.37+h.xy,wx*.37,wy*.37).b-m1.b,ey=textureGrad(usA,w*.37+h.yx,wx*.37,wy*.37).b-m1.b;q+=clamp(vec2(-ex,-ey)*30.,-1.6,1.6)*(1.-smoothstep(.0,.05,abs(e-t)))*smoothstep(9.,4.,loin)*4.;}}
 #endif
 #ifdef LISSE
 {metalnessFactor=metaux[num];c=te.rgb*(.88+.22*m2.r);r=te.w+(m1.r-.5)*.16+K.r*.30;float ra=smoothstep(.62,.30,m1.a)*smoothstep(.45,.7,m2.g)*(.3+K.r);c=mix(c,c*1.5+.02,ra*.4*(1.-metaux[num]));if(metaux[num]>.4){float ru=smoothstep(1.02-K.r*.8,1.10-K.r*.8,m1.b*.55+m2.b*.35+g*.2+.08);c=mix(c,vec3(.20,.082,.036)*(.6+m1.r),ru);r=mix(r,.92,ru);metalnessFactor*=1.-ru;}}
 #endif
 #ifdef TOILE
 {float l0=dot(c,vec3(.2126,.7152,.0722));c=te.rgb*(.55+.45*l0/.32)*(.80+.36*m2.r);c=mix(c,c*vec3(.52,.47,.38),smoothstep(.35,.9,K.r*.9+m2.b*.35)*.75);r=.93;relief=.03;}
 #endif
 #ifdef TEINTE
 {float l0=dot(c,vec3(.2126,.7152,.0722));vec3 p=te.rgb*(.35+.65*l0/.20)*(.84+.30*m2.r);float e=m1.b*.5+m2.b*.35+g*.35+.08,t=1.12-K.r*.95,k=smoothstep(t-.05,t+.05,e);c=mix(p,vec3(.105,.085,.060)*(.7+.7*m1.r),k*.9);c=mix(c,c*.72+vec3(.022,.018,.011),K.g*m2.b);r=mix(.86,.97,k);relief=.12;}
 #endif
 #ifdef BRUT
 c*=te.rgb/.80*(.72+.50*m2.r)*(.90+.18*m1.r);r=mix(r,.97,.8);{float x=clamp(K.r*(.5+.8*m1.r),0.,1.);c*=mix(vec3(1.),vec3(.50,.47,.42),x*.8);r=mix(r,.62,x*.35);}
 #endif
 #ifdef BITUME
 /* red: oil that has dripped, dark and shining; green: dust */
 c*=(.74+.46*m2.r)*(.90+.18*m1.r);{float x=smoothstep(.30,.62,K.r*(.62+.75*m1.b)+.10*m2.b*K.r);c*=mix(vec3(1.),vec3(.30,.29,.28),x);r=mix(r,.26+.25*m1.r,x);}
 #endif
 #ifdef BOIS
 c*=te.rgb/.80*(.78+.40*m2.r)*(.90+.18*m1.r);c=mix(c,c*vec3(.36,.35,.33),clamp(K.r*(.4+1.*m1.b),0.,1.)*.8);r=mix(r,.93,.4);
 #endif
 #ifdef ZINC
 c*=te.rgb/.80*(.80+.36*m2.r);
 #ifdef USE_ROUGHNESSMAP
 metalnessFactor=metalness*texelRoughness.b;
 #else
 metalnessFactor=metalness*.8;
 #endif
 {float ru=smoothstep(1.04-K.r*.8,1.14-K.r*.8,m1.b*.55+m2.b*.35+g*.2+.08);c=mix(c,vec3(.17,.070,.032)*(.7+.8*m1.r),ru);r=mix(r,.92,ru);metalnessFactor*=1.-ru;}
 #endif
 #ifdef IMAGE
 {/* number 1: only the light ink is laid on the paint (letters of the wagons), 2: only the dark ink */float l0=dot(c,vec3(.2126,.7152,.0722));if(num==1&&l0<.24||num==2&&l0>.055)discard;c*=(.86+.24*m2.r);float e=m1.b*.5+m2.b*.3+g*.25+.08,t=1.12-K.r*.9,k=smoothstep(t-.012,t+.012,e);if(num>0&&k>.5)discard;c=mix(c,vec3(.19,.080,.036)*(.6+.9*m1.r),k);r=mix(.40+.2*m1.r+.3*K.g,.92,k);relief=.05;}
 #endif
 #ifdef OBJET
 c*=.90+.20*m2.r;relief=0.;
 #endif
 #ifdef FEUILLE
 c*=te.rgb/.80*(.80+.45*m2.r);r=.72;normal=normalize(mix(normal,normalize(vRo*vec3(0.,1.,0.)),.55));relief=0.;gO=K.b*.6;
 #endif
 #ifndef FEUILLE
 /* dirt that the rain brings down, then dust and earth near the ground */
 {float s=texture2D(usA,vec2(w.x*.55+.31,w.y*.07)).g*.75+.5*m1.g*m2.r,co=clamp(K.g*debout*(.15+1.15*s),0.,1.);c*=mix(vec3(1.),vec3(.40,.365,.31),co*.80);float pl=clamp(K.g*(1.-debout)*(.4+.9*m1.b),0.,1.);c=mix(c,vec3(.150,.128,.098)*(.7+.6*m1.r),pl*.62);r=mix(r,.90,max(co,pl)*.75);metalnessFactor*=1.-.6*max(co,pl);}
 c*=1.+clamp(g,-.6,.6)*.30;
 #endif
 normal=normalize(normal+vRo*(t0*q.x+b0*q.y)*relief);diffuseColor.rgb=max(c,vec3(0.));roughnessFactor=clamp(r,.05,1.);
 #ifdef LAMPE
 {diffuseColor.rgb=mix(vec3(.62,.60,.55),vec3(.20),smoothstep(.5,.0,uLampes)*.0);roughnessFactor=.22;metalnessFactor=0.;totalEmissiveRadiance+=te.rgb*te.rgb*uLampes*9.;}
 #endif
}`;
const AO=`{float o=mix(1.,gA,.85)*(1.-.80*gO);reflectedLight.indirectDiffuse*=o;reflectedLight.indirectSpecular*=o*(1.-.4*gO);reflectedLight.directDiffuse*=1.-.30*gO;
 #if NUM_DIR_LIGHTS > 0
 /* the ground sends light back to what looks down: undersides of roofs, of wagons, of canopies */
 reflectedLight.indirectDiffuse+=diffuseColor.rgb*directionalLights[0].color*vec3(1.,.95,.84)*(.008+.040*max(0.,-inverseTransformDirection(normal,viewMatrix).y))*(1.-.75*gO);
 #endif
 #ifdef FEUILLE
 reflectedLight.directSpecular*=.25;reflectedLight.indirectSpecular*=.25;
 #if NUM_DIR_LIGHTS > 0
 {float k=max(0.,dot(-directionalLights[0].direction,normal));reflectedLight.directDiffuse+=diffuseColor.rgb*directionalLights[0].color*k*.10*(1.-gO);}
 #endif
 #endif
 #ifdef TOILE
 #if NUM_DIR_LIGHTS > 0
 {float k=max(0.,dot(-directionalLights[0].direction,normal));reflectedLight.directDiffuse+=diffuseColor.rgb*directionalLights[0].color*k*.07;}
 #endif
 #endif
}`;
/** Dresses a material dec_… : m is a MeshStandardMaterial that already has the pictures written in the file of objects (none for dec_lisse and dec_lampe). */
export function peauDecor(m,nom,o={}){m.userData.dec=nom;const G=GENRE[nom]??'OBJET',f=G==='FEUILLE';m.color.setRGB(1,1,1);m.emissive.setRGB(0,0,0);m.normalScale.set(1,-1);m.roughness=m.roughnessMap?1:.8;m.metalnessMap=G==='OBJET'?m.roughnessMap:null;m.metalness=/OBJET|ZINC/.test(G)?1:0;m.vertexColors=false;m.transparent=false;if(f||G==='TOILE')m.side=T.DoubleSide;if(f){m.alphaTest=.42;m.normalMap=null}if(G==='IMAGE')m.normalMap=null;if(nom==='dec_panneaux')Object.assign(m,{polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-1});
 m.onBeforeCompile=s=>{Object.assign(s.uniforms,{usA:US.a,usB:US.b,uF:US.fin,teintes:uT,metaux:uM,uLampes:VIE.lampes,temps:VIE.temps,vent:VIE.vent});
  s.vertexShader=(o.mobile?'#define MOBILE\n':'')+HV+s.vertexShader.replace('#include <project_vertex>',V(G));if(f)s.vertexShader=s.vertexShader.replace('#include <begin_vertex>',SOUFFLE);
  s.fragmentShader=`#define ${G}\n`+HF+s.fragmentShader.replace('#include <metalnessmap_fragment>',G==='OBJET'?'#include <metalnessmap_fragment>':'float metalnessFactor=0.;').replace('#include <normal_fragment_maps>',F).replace('#include <aomap_fragment>',AO)};
 m.customProgramCacheKey=()=>'dec'+G+(m.normalMap?'n':'')+(o.mobile?'m':'');m.needsUpdate=true;return m}
/** The same skin for many copies that move (axles, bogies): their rust does not slide when they go. */
export function mobile(m){const nom=m.userData.dec;if(!nom)return m;const c=new T.MeshStandardMaterial({map:m.map,normalMap:m.normalMap,roughnessMap:m.roughnessMap});c.name=m.name+' mobile';return peauDecor(c,nom,{mobile:1})}
/** The swings: true pendulums, moved a little by the wind, pushed by whoever walks through them. L: [[x, y (north), z, degrees, scale, , object]] as in the list of places; single(n) gives a copy of an object. tick(dt, seconds, eye, people): people = [{x,y,z}] in the frame of the game (z to the south). */
export function balancoires({scene,single,L}){const S=L.map(([x,y,z,d,,,n='balancoire_siege'],i)=>{const o=single(n),g=new T.Group;o.traverse(m=>{if(m.isMesh){m.castShadow=m.receiveShadow=true;m.userData.vif=true}});g.add(o);g.position.set(x,z,-y);g.rotation.y=d*Math.PI/180;scene.add(g);const c=Math.cos(g.rotation.y),s=Math.sin(g.rotation.y);o.rotation.x=.06*Math.sin(i*2.1);return{o,g,a:.06*Math.sin(i*2.1),v:0,c,s,i}});
 return{L:S,tick(dt,t,eye,gens=[]){dt=Math.min(dt,.05);for(const q of S){const p=q.g.position,loin=(p.x-eye.x)**2+(p.z-eye.z)**2;q.g.visible=loin<120*120;if(loin>60*60)continue;let f=-9.81/1.82*Math.sin(q.a)-.16*q.v+.10*Math.sin(t*.7+q.i*1.9)*Math.sin(t*.23+q.i);
  for(const h of gens){const x=h.x-p.x,z=h.z-p.z,u=x*q.c-z*q.s,w=x*q.s+z*q.c,sy=p.y-1.82*Math.cos(q.a),sz=1.82*Math.sin(-q.a);if(Math.abs(u)<.55&&Math.abs(w-sz)<.45&&h.y<sy+.3&&h.y+1.8>sy)f+=(w-sz>0?1:-1)*14}
  q.v+=f*dt;q.a+=q.v*dt;if(Math.abs(q.a)>1.1){q.a=Math.sign(q.a)*1.1;q.v*=-.3}q.o.rotation.x=q.a}},montre(v){for(const q of S)q.g.visible=v}}}
/** All the lamps of the places that stand on the map: [x, height, z, height of the ground under it] in the frame of the game. */
export function lampes(W,noms=/^(lampadaire_(square|rue|route)|halte_|station_corvanne|garage_trevanne|abribus_v|cabine_v|signal_voie|wagon_voyageurs)/){const L=[];for(const n in W.PL.inst){const a=W.A[n];if(!a?.lamps?.length||!noms.test(n))continue;for(const[x,y,z,d,k=1]of W.PL.inst[n]){const g=d*Math.PI/180,c=Math.cos(g),s=Math.sin(g);for(const[u,v,h]of a.lamps){const X=x+(u*c-v*s)*k,Y=y+(u*s+v*c)*k,H=z+h*k;L.push([X,H,-Y,W.floor(X,-Y,H-.4)])}}}return L}
/** The light one sees round a lamp when VIE.lampes is not 0: a halo, and a warm round on the ground. Two draws for all, nothing by day. tick(eye) at each picture. */
export function lueurs({scene,L,n=48,loin=130}){const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d'),r=x.createRadialGradient(32,32,0,32,32,32);r.addColorStop(0,'#fff');r.addColorStop(.18,'rgba(255,255,255,.55)');r.addColorStop(.5,'rgba(255,255,255,.14)');r.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=r;x.fillRect(0,0,64,64);const t=new T.CanvasTexture(c),
 U=VIE.lampes,mat=(v,f)=>new T.ShaderMaterial({uniforms:{t:{value:t},k:U},transparent:true,depthWrite:false,blending:T.AdditiveBlending,polygonOffset:true,polygonOffsetFactor:-4,polygonOffsetUnits:-4,vertexShader:v,fragmentShader:f}),
 H=new T.InstancedMesh(new T.PlaneGeometry(1,1),mat('varying vec2 u;void main(){u=uv;vec4 p=viewMatrix*vec4(instanceMatrix[3].xyz,1.);float d=-p.z;p.xy+=position.xy*(1.1+d*.014);p.z+=.35;gl_Position=projectionMatrix*p;}','uniform sampler2D t;uniform float k;varying vec2 u;void main(){float a=texture2D(t,u).a;gl_FragColor=vec4(vec3(1.,.72,.38)*a*k*1.5,1.);}'),n),
 S=new T.InstancedMesh(new T.PlaneGeometry(1,1).rotateX(-Math.PI/2),mat('varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*viewMatrix*instanceMatrix*vec4(position,1.);}','uniform sampler2D t;uniform float k;varying vec2 u;void main(){float a=texture2D(t,u).a;gl_FragColor=vec4(vec3(1.,.64,.32)*pow(a,1.2)*k*1.1,1.);}'),n);
 for(const o of[H,S]){o.frustumCulled=false;o.renderOrder=3;o.count=0;o.visible=false;scene.add(o)}const m=new T.Matrix4,vu=[];let der=null;
 return{H,S,tick(eye){const on=U.value>.01&&L.length;H.visible=S.visible=!!on;if(!on||der&&der.distanceToSquared(eye)<9)return;(der??=new T.Vector3).copy(eye);vu.length=0;for(const q of L){const d=(q[0]-eye.x)**2+(q[2]-eye.z)**2;if(d<loin*loin)vu.push([d,q])}vu.sort((a,b)=>a[0]-b[0]);let i=0;for(const[,q]of vu.slice(0,n)){H.setMatrixAt(i,m.makeTranslation(q[0],q[1],q[2]));const h=Math.max(1,q[1]-q[3]),s=Math.min(11,h*2.6);S.setMatrixAt(i++,m.makeScale(s,1,s).setPosition(q[0],q[3]+.05,q[2]))}H.count=S.count=i;H.instanceMatrix.needsUpdate=S.instanceMatrix.needsUpdate=true}}}
