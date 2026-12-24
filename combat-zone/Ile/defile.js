// What runs past the train. The train stays still in the world; the band of snow, firs and poles (materials « def_* », one piece of L metres whose ends are alike) and the tunnel (materials « tun_* ») slide backwards. Nothing here stops anybody. Movement tried in node; picture not yet seen in the game.
import * as T from 'three';
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
/** E: what poseEsc gave back (E.o holds the meshes, named by their class and their material). L: length of the band; N copies; v: metres a second; TOUR: metres between two tunnels; LT: length of the tunnel. DEF, TUN: where plan.py built them (y). */
export function defile(E,{L=72,N=4,v=22,TOUR=968,LT=84,DEF=300,TUN=600}={}){
 const prends=w=>{const g=new T.Group;for(const m of[...E.o.children])if(m.name.includes(w)){m.castShadow=false;g.add(m)}E.o.add(g);return g};
 const a=prends('def_'),t=prends('tun_'),B=[a];
 for(let i=1;i<N;i++){const g=new T.Group;for(const m of a.children){const c=new T.Mesh(m.geometry,m.material);c.name=m.name;c.receiveShadow=m.receiveShadow;c.renderOrder=m.renderOrder;g.add(c)}E.o.add(g);B.push(g)}
 /* noir: 0 outside … 1 in the tunnel; eclair: a lamp of the tunnel goes by; soleil: what is left of the sun (firs pass before it) */
 const S={s:0,noir:0,eclair:0,soleil:1,choc:0};
 S.tick=(dt,camX=0)=>{S.s+=v*dt;const o=S.s%L;
  B.forEach((g,i)=>g.position.set((i-(N-1)/2)*L+L/2-o,0,DEF));            // always covers more than the train on both sides
  const x=TOUR/2-(S.s+TOUR*.3)%TOUR;t.position.set(x,0,TUN);t.visible=Math.abs(x)<190;
  S.noir=clamp((LT/2+1.5-Math.abs(x-camX))/3);
  S.eclair=S.noir*Math.max(0,Math.cos((x-camX)/14*Math.PI*2))**12;
  const q=S.s*.21;S.soleil=(1-S.noir)*(.62+.38*clamp(.5+.6*Math.sin(q)+.5*Math.sin(q*2.7+1)));
  const k=S.s%18;S.choc=(k<v*dt||k>1.9&&k<1.9+v*dt)?1:0;                  // two knocks for each rail
  return S};
 S.tick(0);return S}
/** Snow that falls, for « toits » and « train » (one draw). vent: [x, z] metres a second; chute: how fast it falls; dedans: boxes [x0,x1,z0,z1,y1] of the world where none is seen (the inside of the cars, the attic). */
export function neige({n=900,vent=[1.2,.4],chute=1.5,dedans=[],taille=.028,force=.75}={}){
 const P=new Float32Array(n*3);for(let i=0;i<n*3;i++)P[i]=Math.random();const g=new T.BufferGeometry;g.setAttribute('position',new T.BufferAttribute(P,3));g.boundingSphere=new T.Sphere(new T.Vector3,1e5);
 const D=[0,1,2,3].map(i=>dedans[i]??[1e6,1e6,1e6,1e6,-1e6]),u={o:{value:new T.Vector3},b:{value:new T.Vector3(44,16,24)},c:{value:new T.Vector3},t:{value:taille},h:{value:720},f:{value:force},d4:{value:D.map(d=>new T.Vector4(d[0],d[1],d[2],d[3]))},dy:{value:D.map(d=>d[4])}};
 const m=new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:u,vertexShader:`uniform vec3 o,b,c;uniform float t,h;uniform vec4 d4[4];uniform float dy[4];varying float a;void main(){vec3 p=mod(position*b+o-c+b*.5,b)-b*.5+c;a=1.;for(int i=0;i<4;i++)if(p.x>d4[i].x&&p.x<d4[i].y&&p.z>d4[i].z&&p.z<d4[i].w&&p.y<dy[i])a=0.;vec4 q=viewMatrix*vec4(p,1.);gl_Position=projectionMatrix*q;gl_PointSize=a*clamp(t*h*projectionMatrix[1][1]*.5/max(.4,-q.z),1.,14.);a*=smoothstep(.5,1.6,-q.z)*smoothstep(22.,12.,length(p-c));}`,
  fragmentShader:`uniform float f;varying float a;void main(){float r=length(gl_PointCoord-.5);if(r>.5||a<=0.)discard;gl_FragColor=vec4(vec3(.80,.86,.96)*f,a*smoothstep(.5,.15,r)*.8);}`});
 const p=new T.Points(g,m);p.frustumCulled=false;p.renderOrder=5;
 return{o:p,tick(dt,cam,haut=720){const o=u.o.value,b=u.b.value;o.x=(o.x+vent[0]*dt)%b.x;o.y=(o.y-chute*dt)%b.y;o.z=(o.z+vent[1]*dt)%b.z;u.c.value.copy(cam);u.h.value=haut}}}
