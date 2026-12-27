// Army pick-ups that drive in along a road, one behind the other, soldiers in the back. They stop, stay there as cover, and the dead can tear them apart.
import * as T from 'three';
import {v3} from './monde.js';
const R=(a,b)=>a+Math.random()*(b-a),clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),WHEELS=[[-.865,-1.449],[.865,-1.449],[-.865,1.288],[.865,1.288]];
/** The road: corners rounded, one point every half metre. P: [[x east, y north]…]. at(s): where one is after s metres. */
export function chemin(P){const K=P.map(([x,y])=>[x,-y]),n=K.length,Q=[],k0=i=>K[clamp(i,0,n-1)];
 for(let i=0;i<n-1;i++){const a=k0(i-1),b=k0(i),c=k0(i+1),d=k0(i+2),m=Math.max(2,Math.ceil(Math.hypot(c[0]-b[0],c[1]-b[1])*2));for(let k=0;k<m;k++){const t=k/m;Q.push([0,1].map(j=>.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t*t*t)))}}Q.push(K[n-1]);
 const S=[0];for(let i=1;i<Q.length;i++)S.push(S[i-1]+Math.hypot(Q[i][0]-Q[i-1][0],Q[i][1]-Q[i-1][1]));const L=S.at(-1);
 return{L,at(s){let lo=0,hi=S.length-1;while(hi-lo>1){const m=(lo+hi)>>1;if(S[m]<=s)lo=m;else hi=m}const a=Q[lo],b=Q[hi],d=S[hi]-S[lo]||1,u=(s-S[lo])/d;return[a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,Math.atan2(-(b[0]-a[0]),-(b[1]-a[1]))]}}}
const lampT=(()=>{const e=document.createElement('canvas');e.width=e.height=64;const p=e.getContext('2d'),g=p.createRadialGradient(32,32,1,32,32,31);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.25,'rgba(255,255,255,.42)');g.addColorStop(1,'rgba(255,255,255,0)');p.fillStyle=g;p.fillRect(0,0,64,64);return new T.CanvasTexture(e)})();
const beam=new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,side:T.DoubleSide,vertexShader:'varying vec2 u;varying float f;void main(){u=uv;vec4 p=modelViewMatrix*vec4(position,1.);f=abs(dot(normalize(normalMatrix*normal),normalize(-p.xyz)));gl_Position=projectionMatrix*p;}',fragmentShader:'varying vec2 u;varying float f;void main(){float a=pow(max(u.y,0.),2.2)*pow(max(f,0.),1.6);gl_FragColor=vec4(vec3(1.,.93,.78)*a*.20,1.);}'});
const burnt=new T.MeshStandardMaterial({color:0x14110f,roughness:.95,metalness:.2});
/** Where a soldier rides: x, height, z in the vehicle, which way he looks. The first two are in the cab. */
export const SEATS=[[-.42,.55,-.35,0],[.42,.55,-.35,0],[-.42,.93,.72,.9],[.42,.93,.72,-.9],[0,.93,1.62,3.14]];
export function convoi(c){const{W,AI,scene,puff}=c,L=[],pool=[];
function build(){const o=new T.Group,near=W.single('pickup'),wheels=[];o.rotation.order='YXZ';o.add(near);for(const[x,z]of WHEELS){const g=new T.Group,w=W.single('roue');if(x<0)w.rotation.y=Math.PI;g.add(w);g.position.set(x,.421,z);o.add(g);wheels.push({g,w,x,z})}
 const glow=(h,x,y,z,s)=>{const l=new T.Sprite(new T.SpriteMaterial({map:lampT,color:h,blending:T.AdditiveBlending,transparent:true,depthWrite:false}));l.position.set(x,y,z);l.scale.setScalar(s);o.add(l);return l},lamps=[glow(0xfff0cf,-.62,1.12,-2.12,1.5),glow(0xfff0cf,.62,1.12,-2.12,1.5),glow(0xff2a18,-.80,1.05,2.26,.55),glow(0xff2a18,.80,1.05,2.26,.55)];
 for(const x of[-.62,.62]){const k=new T.Mesh(new T.CylinderGeometry(.09,1.5,9,18,1,true).translate(0,-4.5,0).rotateX(-Math.PI/2+.045).rotateY(Math.PI),beam);k.position.set(x,1.12,-2.1);k.rotation.y=Math.PI;k.renderOrder=2;o.add(k);lamps.push(k)}
 near.traverse(m=>{if(m.isMesh){m.castShadow=m.receiveShadow=true;m.userData.vif=true}});for(const w of wheels)w.g.traverse(m=>{if(m.isMesh){m.castShadow=true;m.userData.vif=true}});return{o,near,wheels,lamps}}
const s0=W.octree(W.A.pickup);
/** n pick-ups on the road, gap metres apart; the first stops at the end. */
function depart(route,n=3,{gap=8.5,v=11,hp=2600}={}){const C=chemin(route);for(let i=0;i<n;i++){const m=pool.pop()??build(),q={...m,C,i,s:-i*(gap+2.5),fin:C.L-i*gap,v,top:v,p:v3(),yaw:0,spin:0,steer:0,hp,max:hp,mort:0,loin:0,biais:[0,.20,-.17,.22][i%4],pitch:0};q.e={o:s0.o,x:0,y:0,z:0,c:1,s:0,k:1,r:s0.r,lo:0,hi:0,R:s0.r+1.3,n:'pickup',b:s0.box};q.cible={x:0,y:0,z:0,vx:0,vz:0,alive:true,eye:1,team:0,auto:q,bord:a=>flanc(q,a)};q.o.visible=true;for(const l of q.lamps)l.visible=true;scene.add(q.o);W.movers.push(q.e);L.push(q);place(q,0,true)}return L}
function place(q,dt,first){let[x,z,w]=q.C.at(q.s);if(q.s<0){const[x0,z0]=q.C.at(0);x=x0+Math.sin(w)*-q.s;z=z0+Math.cos(w)*-q.s}
 const near=clamp(1-(q.fin-q.s)/7,0,1);w+=q.biais*near*near;const Y=q.yaw;q.yaw=w;q.steer+=(clamp(Math.atan2(Math.sin(w-Y),Math.cos(w-Y))/Math.max(dt,.01)*.28,-.5,.5)-q.steer)*Math.min(1,dt*6);const s=Math.sin(w),k=Math.cos(w);if(first)q.p.y=W.terrain(x,z);
 const h=q.wheels.map(o=>W.under(x+o.x*k+o.z*s,q.p.y+1.2,z-o.x*s+o.z*k,3.5,q.e)),y=(h[0]+h[1]+h[2]+h[3])/4;q.p.set(x,first?y:q.p.y+(y-q.p.y)*Math.min(1,dt*12),z);
 q.o.position.copy(q.p);q.o.rotation.set(Math.atan2((h[0]+h[1])/2-(h[2]+h[3])/2,2.74)+q.pitch,w,Math.atan2((h[1]+h[3])/2-(h[0]+h[2])/2,1.73));Object.assign(q.e,{x,y:q.p.y,z,c:k,s,lo:q.p.y+s0.lo,hi:q.p.y+s0.hi});Object.assign(q.cible,{x,y:q.p.y,z})}
/** The point of its side nearest to one of the dead: that is where he strikes. */
function flanc(q,a){const k=Math.cos(q.yaw),s=Math.sin(q.yaw),X=a.x-q.p.x,Z=a.z-q.p.z;let u=X*k-Z*s,v=X*s+Z*k;if(Math.abs(u)<.95&&Math.abs(v)<2.1){if(.95-Math.abs(u)<2.1-Math.abs(v))u=.95*Math.sign(u||1);else v=2.1*Math.sign(v||1)}else{u=clamp(u,-.95,.95);v=clamp(v,-2.1,2.1)}const t=Object.create(q.cible);t.x=q.p.x+u*k+v*s;t.z=q.p.z-u*s+v*k;return t}
let blocked=[];/** Once stopped the dead walk round it. */
function park(q){q.arret=true;for(let a=-1;a<=1;a+=1)for(let b=-2;b<=2;b++){const k=Math.cos(q.yaw),s=Math.sin(q.yaw),i=AI.ix(q.p.x+a*.75*k+b*.95*s,q.p.z-a*.75*s+b*.95*k);if(!AI.wall[i]){AI.wall[i]=1;blocked.push(i)}}}
/** Drives; true when all have stopped. */
function tick(dt){let all=true;for(const q of L){if(!q.arret){const d=q.fin-q.s,want=Math.min(q.top,Math.sqrt(Math.max(0,2*2.9*(d-.05)))),was=q.v;q.v+=clamp(want-q.v,-6*dt,3*dt);q.s=Math.min(q.fin,q.s+q.v*dt);q.pitch+=(clamp((q.v-was)/Math.max(dt,.01)*.006,-.03,.03)-q.pitch)*Math.min(1,dt*5);place(q,dt);q.spin-=q.v*dt/.36;for(const w of q.wheels){w.w.rotation.x=w.x<0?-q.spin:q.spin;w.g.rotation.y=w.z<0?q.steer:0}
   if(q.v>3&&Math.random()<dt*14)puff(v3(q.p.x+Math.sin(q.yaw)*2+R(-.8,.8),q.p.y+.25,q.p.z+Math.cos(q.yaw)*2+R(-.8,.8)),v3(R(-.4,.4),.7,R(-.4,.4)),1.1,2.2,0x8a8172);if(d<.12||q.v<.05&&d<.6){q.v=0;q.pitch=0;place(q,dt);park(q)}else all=false}
  if(q.mort){q.mort+=dt;const l=Math.hypot(q.p.x-c.camera.position.x,q.p.z-c.camera.position.z)<80;if(l&&q.mort<45&&Math.random()<dt*9)puff(v3(q.p.x+R(-.7,.7),q.p.y+1.1,q.p.z+R(-.7,.7)),v3(R(-.2,.3),2.3,R(-.2,.2)),1.7,3.2,0x231f1c);if(l&&q.mort<38&&Math.random()<dt*16)puff(v3(q.p.x+R(-.7,.7),q.p.y+.8,q.p.z+R(-.7,.7)),v3(0,R(1,2),0),.55,1.5,0xff8a30,1)}}return all}
/** A blow of the dead, or a blast. */
function hurt(q,d){if(q.mort||!q.arret)return;q.hp-=d;c.sound('pas1',q.p,.9,.6);if(Math.random()<.4)puff(v3(q.p.x+R(-1,1),q.p.y+1,q.p.z+R(-1,1)),v3(R(-2,2),2,R(-2,2)),.22,.4,0xffb060,1);if(q.hp<=0)saute(q)}
function saute(q,quiet){if(q.mort)return;q.hp=0;q.mort=.01;q.cible.alive=false;for(const l of q.lamps)l.visible=false;q.near.traverse(m=>{if(m.isMesh){m.userData.m??=m.material;m.material=burnt}});if(!quiet){const p=q.p.clone();p.y+=.7;c.boom(p,.1,0,null);c.log?.('Un pick-up de l’armée a sauté')}c.perdu?.(q)}
/** Where the k-th soldier rides now: x, y, z, yaw. */
function siege(q,k){const[a,h,b,g]=SEATS[k%5],s=Math.sin(q.yaw),t=Math.cos(q.yaw);return[q.p.x+a*t+b*s,q.p.y+h,q.p.z-a*s+b*t,q.yaw+g]}
/** The ground beside him, where he jumps. */
function bas(q,k){const s=Math.sin(q.yaw),t=Math.cos(q.yaw),[a,b]=[[-1.9,-.4],[1.9,-.4],[-1.9,.9],[1.9,.9],[.3,3.1]][k%5];const x=q.p.x+a*t+b*s,z=q.p.z-a*s+b*t;return[x,W.under(x,q.p.y+1.6,z,4,q.e),z]}
function stop(){for(const q of L){const i=W.movers.indexOf(q.e);if(i>=0)W.movers.splice(i,1);scene.remove(q.o);q.near.traverse(m=>{if(m.isMesh&&m.userData.m){m.material=m.userData.m;delete m.userData.m}});pool.push({o:q.o,near:q.near,wheels:q.wheels,lamps:q.lamps})}L.length=0;for(const i of blocked)AI.wall[i]=0;blocked=[]}
return{L,depart,tick,hurt,saute,siege,bas,stop,cibles:()=>L.filter(q=>q.arret&&!q.mort).map(q=>q.cible)}}
