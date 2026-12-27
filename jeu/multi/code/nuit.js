// A night of rain on a small map: moon instead of sun, mist, floodlights with their beams, falling rain, wet ground.
import * as T from 'three';
import {VU} from './vitres.js';
import {VIE} from './decors2.js';
import {AIR,AIRS,doux} from './air.js';
export function night(c){const{scene,sun,FOG,W,camera,phone,CIEL}=c,g=new T.Group;let on=false,spots=[],pose='';g.visible=false;
// ---------- Rain ----------
const N=phone?700:1800,B=26,P=new Float32Array(N*6),Q=new Float32Array(N*2);for(let i=0;i<N;i++){const x=Math.random()*B,y=Math.random()*B,z=Math.random()*B;P.set([x,y,z,x,y,z],i*6);Q[i*2+1]=1}
const geo=new T.BufferGeometry;geo.setAttribute('position',new T.BufferAttribute(P,3));geo.setAttribute('bout',new T.BufferAttribute(Q,1));
const U={t:{value:0},o:{value:new T.Vector3},a:{value:1}},rain=new T.LineSegments(geo,new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:U,vertexShader:`uniform float t;uniform vec3 o;attribute float bout;varying float k;void main(){vec3 p=position;p.y-=t*(17.+fract(position.x*7.3)*5.);p.x+=t*1.6;p=mod(p-o,${B}.)-${B/2}.;k=(1.-bout)*smoothstep(${B/2}.,4.,length(p));p+=o+vec3(-.05,.62,0.)*bout;gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,fragmentShader:'uniform float a;varying float k;void main(){gl_FragColor=vec4(.52,.60,.72,k*.26*a);}'}));rain.frustumCulled=false;rain.renderOrder=6;g.add(rain);
// ---------- Floodlights ----------
const glass=new T.MeshBasicMaterial({color:new T.Color(9,7.6,5.4)}),beam=new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,blending:T.AdditiveBlending,vertexShader:'varying float y;varying vec3 n,v;void main(){y=uv.y;vec4 p=modelViewMatrix*vec4(position,1.);v=-p.xyz;n=normalMatrix*normal;gl_Position=projectionMatrix*p;}',fragmentShader:'varying float y;varying vec3 n,v;void main(){float f=abs(dot(normalize(n),normalize(v)));gl_FragColor=vec4(vec3(1.,.84,.6)*pow(f,2.2)*y*y*.17,1.);}'});
function lamps(L){for(const s of spots){s.shadow.map?.dispose();g.remove(s,s.target,s.userData.k)}spots=[];const put=phone?L.slice(0,2):L;for(const[x,y,z,tx,tz]of L){const k=new T.Group;k.position.set(x,y,z);const b=new T.Mesh(new T.BoxGeometry(.44,.05,.24),glass);b.position.y=-.03;k.add(b);const h=new T.Mesh(new T.ConeGeometry(3.1,y-.1-c.floor(x,z),28,1,true),beam);h.position.y=-(y-c.floor(x,z))/2;k.add(h);const s=new T.SpotLight(0xffecd2,0,34,1.12,.75,1.5);s.position.set(x,y-.1,z);s.target.position.set(tx,c.floor(tx,tz),tz);const sh=!phone&&!(window.CZ_PRUDENT>1);s.castShadow=sh;if(sh){s.shadow.mapSize.set(1024,1024);s.shadow.camera.near=.5;s.shadow.camera.far=36;s.shadow.bias=-.0012;s.shadow.normalBias=.03;s.shadow.radius=1.6;s.shadow.autoUpdate=false;s.shadow.needsUpdate=true}s.userData.k=k;k.userData.s=s;if(put.includes(L[spots.length])){s.intensity=phone?230:260}else s.visible=false;g.add(s,s.target,k);spots.push(s)}}
scene.add(g);
/** The air of a map: a={brume: colour of the haze, chaud: what the sun adds to it, dens: how thick, soleil: colour, force: of the sun, lum: light of the sky, ciel: 0..1 how high the mist climbs, teinte: colour of the sky, expo, and all that air.js knows}. null: the air of the place where one is. */
let air=null;function mood(a){air=a;const lieu=AIRS[W.here?.id??'ile']??AIRS.ile,p=!a||a===W.here?.K?.air?{...a,...lieu}:a;FOG.setRGB(...p.brume);scene.fog.color.copy(FOG);scene.fog.density=p.dens;sun.color.setRGB(...p.soleil??[1,.9,.75]);sun.intensity=p.force??2;scene.environmentIntensity=p.lum??.7;W.loin=p.loin??(p.dens>.012?2.5/p.dens:1e9);CIEL.regle(p);CIEL.sync(W.loin);{const h=(p.cap??[0,.6,0]),y=h[1]/Math.hypot(...h),f=(p.force??2)*Math.max(.05,y);VU.nuit.value=on||p.lum>6?1:p.nuit??Math.min(1,Math.max(0,(1.9-f)/1.5));if(p.vitres&&!on)VU.nuit.value=p.vitres;VIE.lampes.value=VU.nuit.value}}
/** Plain daylight, for the picture of the map seen from above. */
function clair(){scene.fog.density=.0008;sun.color.setRGB(1,.88,.73);sun.intensity=4.7;scene.environmentIntensity=1.1;W.loin=1e9}
mood(null);
return{CIEL,AIRS,get on(){return on},get air(){return air},mood,clair,
 /** The lamps of a night to come wait in the scene, dark, and nothing of the night is seen: a lamp that comes later makes every matter be built again. */
 attend(L){lamps(L);pose=JSON.stringify(L);for(const s of spots){s.intensity=0;s.userData.k.visible=false}rain.visible=false;g.visible=true},
 /** v: night or not. L: where the lamps hang. */
 set(v,L=[]){if(v){if(pose!==JSON.stringify(L))lamps(L);else for(const s of spots){if(s.visible)s.intensity=phone?230:260;s.userData.k.visible=true;if(s.castShadow)s.shadow.needsUpdate=true}rain.visible=true}else if(pose){lamps([]);g.visible=false;rain.visible=true}pose='';if(v);else if(on)lamps([]);if(v===on)return;on=v;g.visible=v;CIEL.nuit(v);mood(v?AIRS.nuit:null);if(v)CIEL.lumiere();else air=null},
 tick(dt,roof){AIR[3]=(AIR[3]+dt)%1000;doux(sun.shadow);if(!on)return;U.t.value=(U.t.value+dt)%1000;U.o.value.copy(camera.position);U.a.value=roof?.25:1}}}
