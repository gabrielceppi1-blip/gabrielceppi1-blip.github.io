// Explosions: a flash, a rolling ball of fire, black smoke that climbs, earth thrown up, pieces that fall back.
import * as T from 'three';
import {mou} from './image.js';
const v3=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),R=x=>(Math.random()-.5)*x,ease=t=>1-(1-t)**3;
/** A picture of a rolling cloud: folded noise for the height, light from above, torn edges. */
function cloud(seed,fire){const N=192,c=document.createElement('canvas');c.width=c.height=N;const g=c.getContext('2d'),im=g.createImageData(N,N),D=im.data;
  const G=(x,y)=>{let h=(x*374761393+y*668265263+seed*974711)|0;h=Math.imul(h^h>>>13,1274126177);h^=h>>>16;const a=(h&1023)/1023*6.2832;return[Math.cos(a),Math.sin(a)]};
  const noise=(x,y)=>{const X=Math.floor(x),Y=Math.floor(y),u=x-X,v=y-Y,f=t=>t*t*t*(t*(t*6-15)+10),d=(i,j)=>{const q=G(X+i,Y+j);return q[0]*(u-i)+q[1]*(v-j)},a=f(u),b=f(v);return(d(0,0)*(1-a)+d(1,0)*a)*(1-b)+(d(0,1)*(1-a)+d(1,1)*a)*b};
  const H=new Float32Array(N*N),S=new Float32Array(N*N);
  for(let y=0;y<N;y++)for(let x=0;x<N;x++){let u=x/N*4.2,v=y/N*4.2;const wx=noise(u*.8+9,v*.8)*(fire?.9:.3),wy=noise(u*.8,v*.8+17)*(fire?.9:.3);u+=wx;v+=wy;let h=0,a=.62,k=1,s=0;for(let o=0;o<5;o++){const n=noise(u*k+o*7.3,v*k-o*3.1);h+=a*(Math.abs(n)*2.1);s+=a*n;a*=fire?.52:.46;k*=2.07}
    const d=Math.hypot(x/N-.5,y/N-.5)*2;H[y*N+x]=h*.8+(1-d*d)*.75;S[y*N+x]=(1-d*1.12)*1.9+s*1.5+(h-.4)*.5}
  for(let y=0;y<N;y++)for(let x=0;x<N;x++){const p=y*N+x,i=p*4,q=2,at=(a,b)=>H[Math.min(N-1,Math.max(0,y+b))*N+Math.min(N-1,Math.max(0,x+a))],dx=at(q,0)-at(-q,0),dy=at(0,q)-at(0,-q),l=(dy*1.5+dx*.5)/Math.hypot(dx,dy,fire?.22:.5)*.5+.5,h=Math.min(1,Math.max(0,(H[p]-.15)/1.1)),al=Math.min(1,Math.max(0,S[p]*(fire?1.15:.9)))*Math.min(1,Math.max(0,(1-Math.hypot(x/N-.5,y/N-.5)*2)*7));
    if(fire){const t=Math.min(1,Math.max(0,h*1.12-.06+(al-1)*.45));D[i]=255*Math.min(1,.10+t*1.5);D[i+1]=255*Math.min(1,Math.max(.02,t*t*1.25-.03));D[i+2]=255*Math.min(1,Math.max(.008,t**4*.9))}
    else{const s=255*Math.min(1,.16+l*.52+h*.26);D[i]=D[i+1]=D[i+2]=s}D[i+3]=255*al*al*(3-2*al)}
  g.putImageData(im,0,0);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;return t}
export{cloud};
export function fires({scene,phone,floor,nuees}){
  const smokeT=nuees?.slice(0,4)??[1,2,3,4].map(s=>cloud(s,false)),fireT=nuees?.slice(4)??[5,6,7].map(s=>cloud(s,true)),glowT=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const p=c.getContext('2d'),g=p.createRadialGradient(32,32,1,32,32,31);for(let i=0;i<=10;i++){const e=(1-i/10)**3.2;g.addColorStop(i/10,`rgba(255,${200+55*e|0},${130+125*e|0},${e})`)};p.fillStyle=g;p.fillRect(0,0,64,64);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;return t})();
  const L=Array.from({length:phone?70:150},()=>{const o=new T.Sprite(mou(new T.SpriteMaterial({map:smokeT[0],transparent:true,depthWrite:false})));o.visible=false;scene.add(o);return{o,t:0,w:0,v:v3(),c:new T.Color}});let at=0;
  const add=(kind,p,v,wait,T0,a,b,color,o={})=>{const d=L[at++%L.length],m=d.o.material;Object.assign(d,{kind,w:wait,t:T0,T:T0,a,b,g:o.g??0,drag:o.drag??1.5,op:o.op??1,hot:o.hot??1,spin:R(o.spin??.8)});m.map=kind==='feu'?fireT[Math.random()*3|0]:kind==='flash'?glowT:smokeT[Math.random()*4|0];m.blending=kind==='flash'?T.AdditiveBlending:T.NormalBlending;m.rotation=Math.random()*6.283;d.c.setHex(color);d.o.position.copy(p);d.v.copy(v);d.o.renderOrder=kind==='feu'?6:kind==='flash'?7:5;d.o.visible=false};
  const N=phone?30:70,bits=new T.InstancedMesh(new T.DodecahedronGeometry(1,0),new T.MeshStandardMaterial({color:0x2e261e,roughness:1}),N),P=Array.from({length:N},()=>({t:0,p:v3(),v:v3(),r:v3(),s:.05}));let bitAt=0;bits.frustumCulled=false;bits.visible=false;scene.add(bits);const M=new T.Matrix4,Q=new T.Quaternion,E=new T.Euler,S=v3(),none=new T.Matrix4().makeScale(0,0,0);
  function blast(p,k){const f=floor(p),low=p.y-f<2.5*k,t=v3(),at2=(a,b,c)=>t.set(p.x+a,p.y+b,p.z+c);
    add('flash',at2(0,.8*k,0),v3(),0,.13,9*k,12*k,0xffffff,{hot:5});
    for(let i=0;i<13;i++){const v=v3(R(11*k),2.2*k+Math.random()*5*k,R(11*k));add('feu',at2(R(1.3*k),.5*k+Math.random()*.9*k,R(1.3*k)),v,Math.random()*.05,.5+Math.random()*.42,1.1*k,4.1*k,0xffffff,{drag:3.6,hot:3.4,spin:1.6})}
    for(let i=0;i<5;i++)add('feu',at2(R(k),1.5*k,R(k)),v3(R(2*k),6*k,R(2*k)),.1+i*.05,.6+Math.random()*.4,1.2*k,3.4*k,0xffd9b0,{drag:2.2,hot:2.2,spin:1.6});
    for(let i=0;i<14;i++)add('fumee',at2(R(2.6*k),.7*k+Math.random()*1.4*k,R(2.6*k)),v3(R(4*k),2.4*k+Math.random()*3.2*k,R(4*k)),.16+Math.random()*.3,2.4+Math.random()*2.2,2.3*k,6.4*k,[0x3a3531,0x4c453e,0x2b2826][i%3],{drag:1.25,op:.85});
    if(low){for(let i=0;i<12;i++){const a=i/12*6.283+R(.4);add('fumee',v3(p.x+Math.cos(a)*k,f+.4*k,p.z+Math.sin(a)*k),v3(Math.cos(a)*9*k,.7*k,Math.sin(a)*9*k),0,1.1+Math.random()*.9,1.*k,4.*k,0x9a8766,{drag:3,op:.6})}
      for(let i=0;i<9;i++)add('fumee',at2(R(k),.2,R(k)),v3(R(7*k),8*k+Math.random()*7*k,R(7*k)),0,.9+Math.random()*.5,.5*k,1.9*k,0x4a3a28,{g:15,drag:.6,op:.95})}
    for(let i=0;i<(phone?14:32);i++){const b=P[bitAt++%N];b.t=2.6;b.p.copy(at2(R(k),.4*k,R(k)));b.v.set(R(17*k),5+Math.random()*12*k,R(17*k));b.r.set(R(18),R(18),R(18));b.s=(.03+Math.random()*.09)*Math.min(1.6,k+.3)}}
  function tick(dt){for(const d of L)if(d.t>0){if(d.w>0){d.w-=dt;continue}const o=d.o,m=o.material;o.visible=true;d.t-=dt;if(d.t<=0){o.visible=false;continue}const x=1-d.t/d.T;d.v.multiplyScalar(Math.exp(-dt*d.drag));d.v.y-=d.g*dt;o.position.addScaledVector(d.v,dt);o.scale.setScalar(d.a+(d.b-d.a)*ease(x));m.rotation+=d.spin*dt*(1-x);
      if(d.kind==='feu'){const h=d.hot*(1-x)**1.6+.22;m.color.copy(d.c).multiplyScalar(h);m.opacity=Math.min(1,(1-x)*2.6)}else if(d.kind==='flash'){m.color.copy(d.c).multiplyScalar(d.hot);m.opacity=1-x}else{m.color.copy(d.c);m.opacity=d.op*Math.min(1,x*9)*Math.min(1,(1-x)*1.7)}}
    let live=false;P.forEach((b,i)=>{if(b.t<=0){bits.setMatrixAt(i,none);return}live=true;b.t-=dt;b.v.y-=15*dt;b.p.addScaledVector(b.v,dt);const f=b.f??=0;if(b.v.y<0){const g=floor(b.p);if(b.p.y<g+.03){b.p.y=g+.03;b.v.set(b.v.x*.35,-b.v.y*.25,b.v.z*.35);b.r.multiplyScalar(.4);if(b.v.y<.8)b.v.set(0,0,0)}}E.set(b.r.x*b.t,b.r.y*b.t,b.r.z*b.t);M.compose(b.p,Q.setFromEuler(E),S.setScalar(b.s*Math.min(1,b.t*3)));bits.setMatrixAt(i,M)});if(live||bits.visible)bits.instanceMatrix.needsUpdate=true;bits.visible=live}
  return{blast,tick,smokeT}}
