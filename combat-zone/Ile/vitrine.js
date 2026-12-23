// Behind the menus: an airfield at sunset, a soldier in front of a cargo plane, the weapon one is working on; and small pictures of everything that can be bought.
import * as T from 'three';
import {EffectComposer} from 'three/examples/jsm/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/examples/jsm/postprocessing/RenderPass.js';
import {Pass,FullScreenQuad} from 'three/examples/jsm/postprocessing/Pass.js';
import {arsenal,spare} from './fusils.js';
import {heros,portrait} from './heros.js';
import {people} from './perso.js';
import {dress} from './camos.js';
import {Finish} from './image.js';
import {piste,VU} from './piste.js';
const v3=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),D=Math.PI/180;
/** Outfits of the player: which body, which shade. */
export const TENUES={ombre:{t:'Ombre',f:'Unité d’intervention',g:'soldat',c:[1,1,1],r:0,p:0},sable:{t:'Garrigue',f:'Troupes de montagne',g:'soldat2',c:[1,1,1],r:0,p:0},raid:{t:'Corbeau',f:'Contractuels',g:'raid',c:[1,1,1],r:0,p:0},foret:{t:'Sanglier',f:'Troupes de montagne',g:'soldat2',c:[.62,.80,.52],r:1,p:1500},nuit:{t:'Minuit',f:'Unité d’intervention',g:'soldat',c:[.55,.62,.80],r:1,p:1500},neige:{t:'Hermine',f:'Troupes de montagne',g:'soldat2',c:[1.5,1.55,1.6],r:2,p:2600},brique:{t:'Tison',f:'Contractuels',g:'raid',c:[1.25,.72,.58],r:2,p:2600},acier:{t:'Enclume',f:'Unité d’intervention',g:'soldat',c:[1.45,1.45,1.5],r:3,p:4200},ocre:{t:'Vieux loup',f:'Contractuels',g:'raid',c:[1.35,1.12,.72],r:3,p:4200}};
/** The print of the film: what is far goes soft, light rolls off like on film, corners darken. */
export class Tirage extends Pass{constructor(cam,taps=12){super();this.cam=cam;this.z=null;this.q=new FullScreenQuad(new T.ShaderMaterial({depthTest:false,depthWrite:false,defines:{N:taps},uniforms:{t:{value:null},zz:{value:null},nf:{value:new T.Vector2},foc:{value:new T.Vector3(5,.0,1)},px:{value:new T.Vector2},expo:{value:1},tps:{value:0},noir:{value:1},grain:{value:.022},vig:{value:1}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`varying vec2 u;uniform sampler2D t,zz;uniform vec2 nf,px;uniform vec3 foc;uniform float expo,tps,noir,grain,vig;
float Z(vec2 p){float d=textureLod(zz,p,0.).r;return nf.x*nf.y/(nf.y-d*(nf.y-nf.x));}
float C(float z){return z>foc.x?foc.y*(1.-foc.x/z):foc.z*foc.y*(foc.x/z-1.);}
vec3 aces(vec3 c){const mat3 A=mat3(.59719,.07600,.02840,.35458,.90834,.13383,.04823,.01566,.83777),B=mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602);c=A*c;c=(c*(c+.0245786)-.000090537)/(c*(.983729*c+.4329510)+.238081);return clamp(B*c,0.,1.);}
void main(){vec3 c=textureLod(t,u,0.).rgb;if(foc.y>0.){float z=Z(u),r=C(z),g=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))*6.2831853;vec3 s=c;float w=1.;float R=max(r,.35*foc.y);for(int i=0;i<N;i++){float f=sqrt((float(i)+.5)/float(N)),a=g+float(i)*2.3999632;vec2 q=u+vec2(cos(a),sin(a))*f*R*px;float zq=Z(q),rq=C(zq);float k=smoothstep(f*R-.8,f*R+.8,zq>z?min(rq,r+.6):rq);vec3 e=textureLod(t,q,0.).rgb;s+=min(e,vec3(14.))*k;w+=k;}c=s/w;}
 c*=expo;vec2 d=(u-.5)*vec2(1.,.82);c*=mix(1.,smoothstep(.98,.18,length(d)*1.18),.62*vig);c=aces(c);
 // Cold shadows, warm lights, a little more contrast.
 float l=dot(c,vec3(.25,.60,.15));c=mix(c,c*c*(3.-2.*c),.22);c+=(1.-smoothstep(0.,.42,l))*vec3(-.006,.001,.012);c*=mix(vec3(1.),vec3(1.025,1.0,.965),smoothstep(.35,.9,l));c=mix(vec3(l),c,1.06);
 c=mix(c*12.92,1.055*pow(max(c,vec3(0.)),vec3(1./2.4))-.055,step(.0031308,c));float n=fract(sin(dot(gl_FragCoord.xy+fract(tps)*97.,vec2(12.9898,78.233)))*43758.5453);c+=(n-.5)*grain*(1.-.5*l);gl_FragColor=vec4(c*noir,1.);}`}))}
setSize(w,h){this.w=w;this.h=h}
render(gl,out,inp){const U=this.q.material.uniforms;U.t.value=inp.texture;U.zz.value=this.z;U.nf.value.set(this.cam.near,this.cam.far);U.px.value.set(1/this.w,1/this.h);if(!this.z)U.foc.value.y=0;gl.setRenderTarget(this.renderToScreen?null:out);this.q.render(gl)}
dispose(){this.q.material.dispose();this.q.dispose()}}
/** Places of the eye: eye, aim, angle. The soldier stands at zero and looks south. */
const VIEWS={accueil:[.12,1.14,4.75,.0,1.13,0,31],multi:[-.35,1.10,5.15,.05,1.16,0,32],br:[.75,.92,5.0,.02,1.22,0,33],zombies:[1.25,1.02,4.1,.10,1.24,0,31],operateurs:[-.30,1.28,4.35,-.02,1.06,0,29],defis:[-1.75,1.50,5.0,-.65,1.34,-2,33],caserne:[-1.05,1.42,3.05,.06,1.42,0,27],passe:[.55,1.22,4.9,.05,1.08,0,31],boutique:[2.3,1.30,5.0,.95,1.22,-2,33],options:[1.5,1.95,6.6,-.3,1.95,-3,36],arme:[0,.03,31.55,0,0,30,28],musee:[0,.05,31.9,0,-.05,30,28]};
/** Where up to three friends stand: x, z, turn. */
const AMIS=[[-1.12,-.95,.20],[1.18,-1.05,-.22],[-2.15,-1.95,.30]];
export async function showcase({gl,W,scene:island,phone,look,opt}){
const S=new T.Scene,cam=new T.PerspectiveCamera(32,1,.12,5000);
const bas=()=>phone||window.CZ_PRUDENT>0||!!opt&&(opt.ombres===0||opt.rendu===0||opt.rendu===false);
const PI=await piste({gl,S,phone,W});S.environment=PI.env;S.environmentIntensity=1;S.background=new T.Color(0,0,0);PI.sun.shadow.autoUpdate=false;PI.sun.shadow.needsUpdate=true;PI.sun.shadow.autoUpdate=false;PI.sun.shadow.needsUpdate=true;
// Three lamps for the soldier only: they move behind the weapon when it is alone.
const spot=(c)=>{const l=new T.SpotLight(c,1,24,.7,1,1.7);S.add(l,l.target);return l},LAMP=[spot(0xffffff),spot(0xffffff),spot(0xffffff)];
const lamps=(L,b=v3())=>L.forEach(([r,g,bl,p,x,y,z,a,c,d],i)=>{const l=LAMP[i];l.color.setRGB(r,g,bl);l.intensity=p;l.position.set(x,y,z).add(b);l.target.position.set(a,c,d).add(b);l.updateMatrixWorld();l.target.updateMatrixWorld()});
const PLATEAU=[[1,.87,.74,185,2.7,2.7,3.9,0,1.25,0],[.62,.76,1,52,-3.4,1.6,2.8,0,1.0,0],[1,.62,.34,330,-2.5,2.7,-2.9,0,1.35,0]],ETAL=[[1,.92,.82,120,-1.8,2.2,2.4,0,0,0],[1,.66,.38,190,2.4,1.5,-1.9,0,0,0],[.78,.88,1,58,1.3,-1.3,2.6,0,0,0]];lamps(PLATEAU);
// ---------- The soldier ----------
const PP=await people(S,phone,W,['soldat2','raid']),HE=await heros({W,gl,phone}),man=await HE.make('ombre');S.add(man.o);
for(const o of S.children)if(o.userData.vif||o.isInstancedMesh)o.layers.enable(1);
const solid=o=>o.traverse(m=>{if(m.isMesh){m.layers.enable(1);m.castShadow=!phone;m.receiveShadow=!phone}});solid(man.o);
const inner=new T.Group;S.add(inner);inner.userData.fresh=solid;const own=spare(),far=arsenal({single:n=>W.single(n),group:inner,arms:own});solid(inner);man.play('attente',{fondu:0});
// People at work around the plane: one at the ramp, two who talk, one who walks to and fro.
const AUTRES=[[-6.2,-24.2,2.5,'repos','soldat2'],[4.6,-17.9,-1.9,'repos','raid'],[5.7,-18.5,1.2,'repos','soldat2'],[-13,-19,0,'marche','raid']].map(([x,z,yaw,clip,kind],i)=>{const a=PP.make(kind,{x,z,y:0,sol:0,yaw,clip:'',tint:[.8,.82,.8]});PP.play(a,clip,1,true);a.t=i*.27;return a});
/** Friends beside the player. */
let amis=[],quiQui='';
async function equipe(L=[]){L=(L??[]).slice(0,3);const k=JSON.stringify(L);if(k===quiQui)return;quiQui=k;const old=amis;const neufs=await Promise.all(L.map(async(q,i)=>{const h=await HE.make(TENUES[q.tenue]?q.tenue:'ombre'),[x,z,y]=AMIS[i],g=new T.Group;h.o.position.set(x,0,z);h.o.rotation.y=Math.PI+y;h.nom=q.nom??'';h.main=g;const all=spare(),a=all.find(a=>a.n===q.arme)??all[0],A=arsenal({single:n=>W.single(n),group:g,arms:[a]});A.fitOut(a,q.set??{});if(q.camo)dress(a.o,q.camo);a.o.visible=true;solid(h.o);solid(g);h.arme(a);h.o.traverse(m=>m.layers.disable(1));h.play('attente',{fondu:0,vitesse:.94+.05*i});h.step(1.7*(i+1));return h}));
 if(k!==quiQui){for(const h of neufs)h.dispose();return}for(const h of old){S.remove(h.o,h.main);h.dispose()}amis=neufs;for(const h of amis)S.add(h.o,h.main)}
// ---------- The weapon alone, on its stand ----------
const table=new T.Group,turn=new T.Group;table.add(turn);S.add(table);table.position.set(0,0,30);const show=spare(),near=arsenal({single:n=>W.single(n),group:turn,arms:show});
const booth=new T.Group;booth.position.set(0,0,30);S.add(booth);
// Behind it: the airfield itself, very soft and dark, taken once.
const toile=new T.Mesh(new T.PlaneGeometry(16,9),new T.ShaderMaterial({depthWrite:false,fog:false,uniforms:{t:{value:null},k:{value:1}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 u;uniform sampler2D t;uniform float k;void main(){vec2 q=(u-.5)*2.1+.5;vec3 c=vec3(0.);for(int i=0;i<16;i++){float a=float(i)*2.4,r=sqrt(float(i)/16.)*.035;c+=min(textureLod(t,clamp(q+vec2(cos(a)*.56,sin(a))*r,0.,1.),2.6).rgb,vec3(3.));}c/=16.;vec2 d=(u-vec2(.5,.52))*vec2(1.5,1.9);float a=exp(-dot(d,d)*3.2);c=mix(vec3(dot(c,vec3(.33))),c,.8)*(.09+.32*a)+vec3(.006,.007,.009);gl_FragColor=vec4(c*k,1.);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}'}));toile.position.set(0,0,-3);booth.add(toile);
let fondu=null;function fondArme(){if(fondu)return;fondu=new T.WebGLRenderTarget(640,360,{type:T.HalfFloatType,generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter});const c=new T.PerspectiveCamera(34,16/9,.1,5000);c.position.set(.6,1.7,-3.6);c.lookAt(-.6,3.2,-24);c.updateMatrixWorld();const h=[man.o,inner,table,booth],v=h.map(o=>o.visible);h.forEach(o=>o.visible=false);const e0=eclaire;lights(false);man.o.visible=inner.visible=false;PP.draw([],c,1);const o=gl.getRenderTarget();gl.setRenderTarget(fondu);gl.clear();gl.render(S,c);gl.setRenderTarget(o);h.forEach((o,i)=>o.visible=v[i]);eclaire=null;lights(!!e0);toile.material.uniforms.t.value=fondu.texture}
let drag=0,spin=0,tilt=0,view='accueil',cur={p:v3(0,1.3,7),t:v3(0,1.3,0),f:34,s:0,z:1,g:false},side=[0,1],idle=6,composer=null,finish=null,tirage=null,size='',arm=null,part='',loinDe=0;
/** What the soldier wears and carries. */
let habit='',porte='';function wear(t,gun,choice,camo){t=TENUES[t]?t:'ombre';const k=JSON.stringify([t,gun,choice,camo]);if(k===porte)return;porte=k;if(habit!==t){habit=t;Promise.resolve(man.tenue(t)).then(()=>solid(man.o))}arm=own.find(a=>a.n===gun)??own[0];far.fitOut(arm,choice);dress(arm.o,camo);for(const a of own)a.o.visible=a===arm;solid(arm.o);man.arme(arm)}
let shown=null;const box=new T.Box3,sz=v3(),mid=v3();
function weapon(n,choice,camo){const a=show.find(a=>a.n===n);if(!a)return null;near.fitOut(a,choice);dress(a.o,camo);for(const b of show)b.o.visible=b===a;shown=a;a.o.position.set(0,0,0);turn.scale.setScalar(1);const r=turn.rotation.clone();turn.rotation.set(0,0,0);table.updateMatrixWorld(true);bounds(a.o);turn.rotation.copy(r);const l=Math.max(sz.z,.24);turn.userData.k=.98/Math.max(l,.30)*(a.small?.62:1);a.o.position.set(-mid.x+table.position.x,-mid.y+table.position.y,-mid.z+table.position.z);return a}
function bounds(o){box.makeEmpty();o.traverseVisible(m=>{if(!m.isMesh)return;m.geometry.boundingBox??m.geometry.computeBoundingBox();box.union(new T.Box3().copy(m.geometry.boundingBox).applyMatrix4(m.matrixWorld))});box.getSize(sz);box.getCenter(mid)}
/** Places of the attachments on the screen, in parts of its width and height. */
function pins(){if(!shown)return{};const a=shown,P={museau:[a.muzzle[0],a.muzzle[1]],canon:a.tube?[a.muzzle[0]-a.tube*.5,a.muzzle[1]]:null,optique:[a.rail[0],a.rail[1]+.03],laser:[a.side[0],a.side[1]],dessous:a.under?[a.under[0],a.under[1]]:null,chargeur:[a.well[0],a.well[1]-(a.dr?-.12:a.drum?-.02:.05)],balles:[a.port[0],a.port[1]],crosse:a.small?[a.grip[0]-.02,a.port[1]+.04]:[a.grip[0]-.16,a.port[1]-.02],detente:[a.grip[0],a.grip[1]]},o={};a.o.updateWorldMatrix(true,false);for(const k in P)if(P[k]){const q=v3(0,P[k][1],-P[k][0]).applyMatrix4(a.o.matrixWorld).project(cam);o[k]=[q.x*.5+.5,.5-q.y*.5]}return o}
const LEVELS={coins:.85,lueur:.13,seuil:1.7,rayons:.07,soleil:VU};
function fit(){const w=innerWidth,h=innerHeight,p=gl.getPixelRatio(),b=bas(),s=w+'x'+h+'x'+p+b;if(s===size)return;size=s;cam.aspect=w/h;cam.updateProjectionMatrix();composer?.dispose();finish?.dispose();tirage?.dispose();composer=finish=tirage=null;if(!phone){const t=new T.WebGLRenderTarget(w*p,h*p,{type:T.HalfFloatType,samples:b?2:4});t.depthTexture=new T.DepthTexture(w*p,h*p,T.UnsignedIntType);composer=new EffectComposer(gl,t);/* the twin shares its depth, and clears it */composer.renderTarget1.depthTexture=null;composer.setPixelRatio(p);composer.setSize(w,h);composer.addPass(new RenderPass(S,cam));if(!b){finish=new Finish(cam,{levels:()=>LEVELS});composer.addPass(finish)}tirage=new Tirage(cam,b?0:10);tirage.setSize(w*p,h*p);composer.addPass(tirage)}}
const a3=v3(),b3=v3(),vit={p:v3(),t:v3(),f:0,s:0,z:0};
/** Goes to a value like a heavy camera on its rails: starts softly, stops softly. */
const ressort=(o,k,v,to,w,dt)=>{const x=o[k]-to,e=Math.exp(-w*dt),c=v[k]+w*x;o[k]=to+(x+c*dt)*e;v[k]=(v[k]-w*c*dt)*e};
let guns=false,eclaire=null,tour=false;
function lights(g){if(eclaire===g)return;eclaire=g;lamps(g?ETAL:PLATEAU,g?v3(0,0,30):v3());PI.R.visible=!g;booth.visible=table.visible=g;man.o.visible=inner.visible=!g;PI.sun.intensity=g?0:PI.force??(PI.force=PI.sun.intensity);S.environmentIntensity=g?1.5:1;for(const m of[PI.rouge,PI.jaune])m.intensity=g?0:m.userData.k??=m.intensity}
const gens=[];
function draw(dt,now){arret=false;fit();dt=Math.min(dt,.1);const V=VIEWS[view]??VIEWS.accueil;guns=V[5]===30;const n=amis.length&&/^(multi|br|accueil)$/.test(view)?amis.length:0;if(guns)fondArme();lights(guns);
 a3.set(V[0],V[1],V[2]);b3.set(V[3],V[4],V[5]);let fo=V[6];if(n){a3.z+=.15+.13*n;a3.x*=.6;fo+=1}
 if(cur.g!==guns||cur.neuf===undefined){cur.neuf=1;cur.p.copy(a3);cur.t.copy(b3);cur.f=fo;cur.s=side[0]??0;cur.z=side[1]??1;vit.p.set(0,0,0);vit.t.set(0,0,0);vit.f=vit.s=vit.z=0;if(!guns)cur.p.z+=.35}
 else{const w=guns?6:2.7;for(const c of['x','y','z']){ressort(cur.p,c,vit.p,a3[c],w,dt);ressort(cur.t,c,vit.t,b3[c],w*1.12,dt)}ressort(cur,'f',vit,fo,w,dt);ressort(cur,'s',vit,side[0]??0,w*1.2,dt);ressort(cur,'z',vit,side[1]??1,w*1.2,dt)}cur.g=guns;
 const nar=Math.max(1,1.55/cam.aspect);cam.near=guns?.05:.15;cam.far=guns?60:5000;cam.fov=Math.min(75,cur.f*nar*cur.z);cam.setViewOffset(innerWidth,innerHeight,-cur.s*innerWidth,0,innerWidth,innerHeight);cam.position.copy(cur.p);const q=guns?.4:1;cam.position.x+=(Math.sin(now/4300)*.030+Math.sin(now/2650+1)*.010)*q;cam.position.y+=(Math.sin(now/3100)*.014+Math.sin(now/1900)*.004)*q;cam.position.z+=Math.sin(now/5700)*.04*q;cam.lookAt(cur.t);cam.rotation.z+=Math.sin(now/3700)*.0016*q;cam.updateProjectionMatrix();cam.updateMatrixWorld();
 if(!drag){spin*=Math.exp(-dt*(guns?.5:.9));tilt*=Math.exp(-dt*.8)}
 if(guns){turn.rotation.set(tilt,Math.PI/2+Math.sin(now/3400)*.10+spin,0,'YXZ');turn.scale.setScalar(turn.userData.k??1);turn.position.y=Math.sin(now/1700)*.006}
 else{idle-=dt;if(idle<=0){man.play('verif',{fondu:.4});idle=1e9}else if(idle>1e8&&man.fini){man.play('attente',{fondu:.5});idle=16+Math.random()*12}
  man.o.rotation.y=Math.PI+.24+spin;man.step(dt);PI.vit(now/1000,dt);gens.length=0;for(const a of amis){a.o.visible=a.main.visible=!!n;if(n)a.step(dt)}
  for(const a of AUTRES){if(a.clip==='marche'){const u=(now/1000*1.35)%44,r=u>22;a.x=-13.5+(r?44-u:u)*.62;a.z=-19.5-(r?44-u:u)*.10;a.yaw=r?Math.PI/2+.16:-Math.PI/2+.16}PP.step(a,dt);gens.push(a)}
  PI.pieds([man,...n?amis:[]].flatMap(h=>[[h.bones.LeftFoot,h.bones.LeftToeBase],[h.bones.RightFoot,h.bones.RightToeBase]]));
  if(!bas()&&(tour=!tour)){PI.miroir(cam,c=>PP.draw(gens,cam,1))}}
 PP.draw(guns?[]:gens,cam,phone?2:1);PI.echelle(innerHeight*gl.getPixelRatio()*(phone?.6:1),cam);PI.sun.shadow.needsUpdate=!guns;if(amis.length)nommer();const x=gl.toneMappingExposure;
 if(composer){const U=tirage.q.material.uniforms;tirage.z=composer.readBuffer.depthTexture;U.foc.value.set(guns?1.55:cam.position.distanceTo(a3.set(0,1.2,0)),guns||bas()?0:.0032*innerHeight*gl.getPixelRatio(),.6);U.expo.value=guns?1.15:1.12;U.tps.value=now/1000;LEVELS.rayons=guns?0:.07;LEVELS.coins=guns?.5:.85;composer.render()}else{const m=gl.toneMapping;gl.toneMapping=T.ACESFilmicToneMapping;gl.toneMappingExposure=.70;gl.render(S,cam);gl.toneMapping=m;gl.toneMappingExposure=x}}
// ---------- Small pictures ----------
const P=new T.Scene,ortho=new T.OrthographicCamera(-1,1,1,-1,.01,20),pics={},lut=(()=>{const t=new Uint8Array(65536);for(let i=0;i<65536;i++){let v=T.DataUtils.fromHalfFloat(i);v=v>0?v:0;v=Math.min(1,v*1.9/(1+v*.45));t[i]=Math.round(255*(v<=.0031308?v*12.92:1.055*Math.pow(v,1/2.4)-.055))||0}return t})();
P.environment=island.environment;P.environmentIntensity=.55;{const a=new T.DirectionalLight(0xfff0dc,3.2);a.position.set(-1,2,2);const b=new T.DirectionalLight(0xbcd6ff,2.6);b.position.set(1.6,1,-1.4);P.add(a,b)}
const more={};const stock=new T.Group,photo=spare(),shot=arsenal({single:n=>W.single(n),group:stock,arms:photo});
/** One picture, once: a weapon {gun, set, camo} or an object {n}. */
function pic(o,w=512,h=256){const key=JSON.stringify([o,w,h]);if(pics[key])return pics[key];let m;P.add(stock);
 if(o.gun){const a=photo.find(a=>a.n===o.gun);shot.fitOut(a,o.set);dress(a.o,o.camo);for(const b of photo)b.o.visible=b===a;m=a.o;stock.rotation.set(0,Math.PI/2,0)}else{for(const b of photo)b.o.visible=false;m=new T.Group;for(const n of[].concat(o.n))m.add(more[n]?.()??W.single(n,o.l));stock.add(m);stock.rotation.set(.42,-.62,0)}
 for(const c of stock.children)if(c!==m&&!photo.some(b=>b.o===c))c.visible=false;stock.updateMatrixWorld(true);bounds(m);const pad=1.07,hw=Math.max(sz.x/2,sz.y/2*w/h)*pad,hh=hw*h/w;Object.assign(ortho,{left:-hw,right:hw,top:hh,bottom:-hh});ortho.far=sz.length()*2+20;ortho.position.set(mid.x,mid.y,mid.z+sz.length()+4);ortho.lookAt(mid);ortho.updateProjectionMatrix();
 const e=shoot(P,ortho,w,h);if(!o.gun)stock.remove(m);P.remove(stock);return pics[key]=e.toDataURL('image/webp',.9)}
function shoot(sc,ca,w,h){const t=new T.WebGLRenderTarget(w,h,{type:T.HalfFloatType,samples:4}),q=new Uint16Array(w*h*4),old=gl.getClearAlpha(),oc=gl.getClearColor(new T.Color),tm=gl.toneMapping;gl.setClearColor(0,0);gl.toneMapping=T.NoToneMapping;gl.setRenderTarget(t);gl.clear();gl.render(sc,ca);gl.readRenderTargetPixels(t,0,0,w,h,q);gl.setRenderTarget(null);gl.toneMapping=tm;gl.setClearColor(oc,old);t.dispose();
 const e=document.createElement('canvas');e.width=w;e.height=h;const p=e.getContext('2d'),im=p.createImageData(w,h);for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=((h-1-y)*w+x)*4,j=(y*w+x)*4,a=Math.min(1,T.DataUtils.fromHalfFloat(q[i+3]));im.data[j]=lut[q[i]];im.data[j+1]=lut[q[i+1]];im.data[j+2]=lut[q[i+2]];im.data[j+3]=a*255}p.putImageData(im,0,0);return e}
/** The bust of an outfit: the picture made with the fine soldier; other bodies are drawn from those of the match. */
function bust(t){t={soldat:'ombre',soldat2:'sable'}[t]??t;return(TENUES[t]&&portrait(t))||photoDe(t)}
function photoDe(t){const key='c'+t;if(pics[key])return pics[key];const q=TENUES[t]??{g:t,c:[1,1,1]},g=PP.kinds.includes(q.g)?q.g:'soldat2',a=PP.make(g,{x:0,y:0,z:0,yaw:Math.PI+.22,tint:q.c,f1:PP.clips.repos[0]}),bg=S.background,w=300,h=380,m=new T.PerspectiveCamera(20,w/h,.05,9),e0=eclaire;m.position.set(.03,1.62,2.35);m.lookAt(0,1.50,0);m.updateMatrixWorld();lights(false);for(const l of LAMP)l.intensity*=.34;PI.sun.intensity*=.35;const hid=S.children.filter(c=>c.isMesh&&!c.geometry.isInstancedBufferGeometry||c.isGroup||c.isPoints).filter(c=>c.visible);for(const c of hid)c.visible=false;S.background=null;const i=S.environmentIntensity;S.environmentIntensity=.5;PI.sun.shadow.needsUpdate=true;PP.draw([a],m,1);const e=shoot(S,m,w,h);S.environmentIntensity=i;for(const c of hid)c.visible=true;S.background=bg;eclaire=null;lights(!!e0);return pics[key]=e.toDataURL('image/webp',.9)}
/** Everything is made ready while the player reads the first page: one material at a time, so that nothing freezes. */
let arret=false;async function prepare(){const wait=ms=>new Promise(r=>setTimeout(r,ms)),c=document.getElementById('charge');while(c&&c.style.display!=='none')await wait(300);await wait(900);const L=[],vus=new Set;S.traverse(o=>{if(!o.isMesh&&!o.isPoints)return;const k=o.material.uuid+!!o.isInstancedMesh+!!o.isSkinnedMesh;if(!vus.has(k)){vus.add(k);L.push(o)}});
 for(const o of L){if(arret)return;if(document.hidden){await wait(500);continue}try{fit();const r=gl.getRenderTarget();gl.setRenderTarget(composer?composer.renderTarget2:null);const p=gl.compileAsync(o,cam,S);gl.setRenderTarget(r);await p;for(const k in o.material)if(o.material[k]?.isTexture&&!arret){gl.initTexture(o.material[k]);await wait(8)}}catch{}await wait(16)}}
prepare();
/** The names of the friends, behind the pages of the menu. */
const plaques=[];function nommer(){const L=noms();while(plaques.length<L.length){const e=document.createElement('div');e.style.cssText='position:fixed;z-index:4;transform:translate(-50%,-100%);padding:.25em .8em;background:rgba(8,11,13,.62);border-bottom:2px solid #d9a02e;color:#fff;font:700 clamp(11px,1.7vh,16px)/1.2 Cz,"Segoe UI",Roboto,Arial,sans-serif;letter-spacing:.04em;white-space:nowrap;pointer-events:none';document.body.append(e);plaques.push(e)}plaques.forEach((e,i)=>{const q=L[i],on=q&&q.nom&&q.y>.02&&q.y<.95;e.style.display=on?'':'none';if(on){if(e.textContent!==q.nom)e.textContent=q.nom;e.style.left=(q.x*100).toFixed(2)+'%';e.style.top=(q.y*100).toFixed(2)+'%'}})}
/** Above the head of each friend, in parts of the screen, for their names. */
const noms=()=>amis.filter(a=>a.o.visible).map(a=>{a3.set(a.o.position.x,2.0,a.o.position.z).project(cam);return{nom:a.nom,x:a3.x*.5+.5,y:.5-a3.y*.5}});
return{more,set side(v){side=v},draw,wear,weapon,pins,pic,bust,equipe,noms,has:n=>!!W.A[n],scene:S,cam,man,PP,piste:PI,set view(v){view=v},get view(){return view},drag(x,y){drag=1;spin+=x*.006;tilt=Math.max(-.9,Math.min(.9,tilt+y*.004))},drop(){drag=0},rest(){arret=true;composer?.dispose();finish?.dispose();tirage?.dispose();composer=finish=tirage=null;size='';fondu?.dispose();fondu=null;for(const e of plaques)e.style.display='none';
// The body only: the weapon is the one of the match, its squeezed pictures cannot be sent twice.
for(const h of[man,...amis])h.o.traverse(m=>{if(!m.isSkinnedMesh)return;m.geometry.dispose();for(const k of[].concat(m.material))for(const p in k)k[p]?.isTexture&&!k[p].isCompressedTexture&&k[p].image&&k[p].dispose()});PI.libre();PI.sun.shadow.needsUpdate=true}}}
