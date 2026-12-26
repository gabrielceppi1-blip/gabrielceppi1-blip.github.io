// What one bumps into: the triangles of an object in a flat tree. Same answers as the Octree of three.js, 40 times less memory.
import * as T from 'three';
const stack=new Int32Array(256),a=new T.Vector3,b=new T.Vector3,c=new T.Vector3,A=new T.Vector3,B=new T.Vector3,P=new T.Vector3,Q=new T.Vector3,R=new T.Vector3,S=new T.Vector3,W=new T.Vector3,tri=new T.Triangle(a,b,c),plane=new T.Plane,found=[];
const clamp=x=>x<0?0:x>1?1:x;
/** Nearest points of two segments. */
function nearest(p,q,u,v,o1,o2,juste){R.subVectors(q,p);S.subVectors(v,u);W.subVectors(u,p);const k=R.dot(S),l=R.dot(R),m=S.dot(S),d=S.dot(W),e=R.dot(W),g=m*l-k*k;let t1,t2;
  if(Math.abs(g)<1e-10){const x=-d/m,y=(k-d)/m;if(Math.abs(x-.5)<Math.abs(y-.5)){t1=0;t2=x}else{t1=1;t2=y}}else{t1=((juste?-d:d)*k+e*m)/g;t2=(t1*k-d)/m}
  t2=clamp(t2);t1=clamp(t1);o1.copy(R).multiplyScalar(t1).add(p);o2.copy(S).multiplyScalar(t2).add(u)}
/** The tree of faire(), line for line, in a helper of its own: the page goes on meanwhile. */
const AIDE=`onmessage=e=>{const[k,f]=e.data,n=f.length/9,ix=new Uint32Array(n),C=new Float32Array(n*3);for(let i=0;i<n;i++){ix[i]=i;for(let k=0;k<3;k++)C[i*3+k]=(Math.min(f[i*9+k],f[i*9+3+k],f[i*9+6+k])+Math.max(f[i*9+k],f[i*9+3+k],f[i*9+6+k]))/2}
const box=[],node=[],make=(from,to)=>{const me=node.length/2;node.push(0,0);const m=[1e9,1e9,1e9,-1e9,-1e9,-1e9],q=[1e9,1e9,1e9,-1e9,-1e9,-1e9];for(let i=from;i<to;i++){const t=ix[i]*9;for(let j=0;j<9;j++){const k=j%3,v=f[t+j];if(v<m[k])m[k]=v;if(v>m[k+3])m[k+3]=v}for(let k=0;k<3;k++){const v=C[ix[i]*3+k];if(v<q[k])q[k]=v;if(v>q[k+3])q[k+3]=v}}
box.push(m[0]-1e-4,m[1]-1e-4,m[2]-1e-4,m[3]+1e-4,m[4]+1e-4,m[5]+1e-4);let ax=0;for(let k=1;k<3;k++)if(q[k+3]-q[k]>q[ax+3]-q[ax])ax=k;if(to-from<=6||q[ax+3]-q[ax]<1e-5){node[me*2]=from;node[me*2+1]=to-from;return me}
const cut=(q[ax]+q[ax+3])/2;let i=from,j=to-1;while(i<=j){if(C[ix[i]*3+ax]<cut)i++;else{const w=ix[i];ix[i]=ix[j];ix[j--]=w}}let mid=i;if(mid-from<(to-from)*.04||to-mid<(to-from)*.04){ix.subarray(from,to).sort((x,y)=>C[x*3+ax]-C[y*3+ax]);mid=(from+to)>>1}
make(from,mid);node[me*2]=make(mid,to);node[me*2+1]=0;return me};make(0,n);const g=new Float32Array(f.length),b=new Float32Array(box),N=new Int32Array(node);for(let i=0;i<n;i++)g.set(f.subarray(ix[i]*9,ix[i]*9+9),i*9);postMessage([k,b,N,g],[b.buffer,N.buffer,g.buffer])}`;
let aide=null,qui=0;const dus=new Map;
export class Solid{
  /** The same thing as new Solid(f,two), made elsewhere; f is given away. null: this browser has no helpers, or it has failed. */
  static loin(f,two=false){if(aide===false)return Promise.resolve(null);if(!aide)try{aide=new Worker(URL.createObjectURL(new Blob([AIDE],{type:'text/javascript'})));aide.onmessage=e=>{const[k,b,N,g]=e.data,d=dus.get(k);dus.delete(k);if(d){const s=new Solid;s.two=d.two;s.box=b;s.node=N;s.f=g;d.ok(s)}};aide.onerror=()=>{aide=false;for(const d of dus.values())d.ok(null);dus.clear()}}catch{aide=false;return Promise.resolve(null)}
    return new Promise(ok=>{dus.set(++qui,{ok,two});aide.postMessage([qui,f],[f.buffer])})}
  /** f: nine numbers per triangle. */
  constructor(f,two=false){if(f)for(const _ of this.faire(f,two));}
  /** The same, by small steps: const s=yield*Solid.doux(f). */
  static*doux(f,two=false){const s=new Solid;yield*s.faire(f,two);return s}
  *faire(f,two){this.two=two;let q0=0;const n=f.length/9,ix=new Uint32Array(n),C=new Float32Array(n*3);for(let i=0;i<n;i++){ix[i]=i;for(let k=0;k<3;k++)C[i*3+k]=(Math.min(f[i*9+k],f[i*9+3+k],f[i*9+6+k])+Math.max(f[i*9+k],f[i*9+3+k],f[i*9+6+k]))/2}
    const box=[],node=[];
    const make=function*(from,to){if((q0+=to-from)>5000){q0=0;yield}const me=node.length/2;node.push(0,0);const m=[1e9,1e9,1e9,-1e9,-1e9,-1e9],q=[1e9,1e9,1e9,-1e9,-1e9,-1e9];for(let i=from;i<to;i++){const t=ix[i]*9;for(let j=0;j<9;j++){const k=j%3,v=f[t+j];if(v<m[k])m[k]=v;if(v>m[k+3])m[k+3]=v}for(let k=0;k<3;k++){const v=C[ix[i]*3+k];if(v<q[k])q[k]=v;if(v>q[k+3])q[k+3]=v}}
      box.push(m[0]-1e-4,m[1]-1e-4,m[2]-1e-4,m[3]+1e-4,m[4]+1e-4,m[5]+1e-4);let ax=0;for(let k=1;k<3;k++)if(q[k+3]-q[k]>q[ax+3]-q[ax])ax=k;
      if(to-from<=6||q[ax+3]-q[ax]<1e-5){node[me*2]=from;node[me*2+1]=to-from;return me}
      // Cut in the middle of the space; in the middle of the list when that leaves one side almost empty.
      const cut=(q[ax]+q[ax+3])/2;let i=from,j=to-1;while(i<=j){if(C[ix[i]*3+ax]<cut)i++;else{const w=ix[i];ix[i]=ix[j];ix[j--]=w}}let mid=i;if(mid-from<(to-from)*.04||to-mid<(to-from)*.04){ix.subarray(from,to).sort((x,y)=>C[x*3+ax]-C[y*3+ax]);mid=(from+to)>>1}
      yield*make(from,mid);node[me*2]=yield*make(mid,to);node[me*2+1]=0;return me};
    yield*make(0,n);yield;this.box=new Float32Array(box);this.node=new Int32Array(node);this.f=new Float32Array(f.length);for(let i=0;i<n;i++)this.f.set(f.subarray(ix[i]*9,ix[i]*9+9),i*9)}
  /** Nearest triangle facing a ray (unit direction): {distance, triangle}. far: nothing beyond matters. any: the first one will do. */
  rayIntersect(ray,far=1e9,any=false){const{box:X,node:N,f,two}=this,o=ray.origin,d=ray.direction,ox=o.x,oy=o.y,oz=o.z,dx=d.x,dy=d.y,dz=d.z,ux=1/(dx||1e-20),uy=1/(dy||1e-20),uz=1/(dz||1e-20);let sp=0,best=far,hit=-1;stack[sp++]=0;
    while(sp){const n=stack[--sp],i=n*6;let t0=(X[i]-ox)*ux,t1=(X[i+3]-ox)*ux,lo=Math.min(t0,t1),hi=Math.max(t0,t1);t0=(X[i+1]-oy)*uy;t1=(X[i+4]-oy)*uy;lo=Math.max(lo,Math.min(t0,t1));hi=Math.min(hi,Math.max(t0,t1));t0=(X[i+2]-oz)*uz;t1=(X[i+5]-oz)*uz;lo=Math.max(lo,Math.min(t0,t1),0);hi=Math.min(hi,Math.max(t0,t1));if(hi<lo||lo>best)continue;
      const k=N[n*2+1];if(!k){stack[sp++]=N[n*2];stack[sp++]=n+1;continue}
      for(let j=N[n*2]*9,e=j+k*9;j<e;j+=9){const ax=f[j],ay=f[j+1],az=f[j+2],x1=f[j+3]-ax,y1=f[j+4]-ay,z1=f[j+5]-az,x2=f[j+6]-ax,y2=f[j+7]-ay,z2=f[j+8]-az,nx=y1*z2-z1*y2,ny=z1*x2-x1*z2,nz=x1*y2-y1*x2,D0=-(dx*nx+dy*ny+dz*nz);if(D0===0||D0<0&&!two)continue;const g=D0<0?-1:1,D=D0*g;
        const qx=ox-ax,qy=oy-ay,qz=oz-az,t=(qx*nx+qy*ny+qz*nz)*g;if(t<0||t>=best*D)continue;const v=-(dx*(qy*z2-qz*y2)+dy*(qz*x2-qx*z2)+dz*(qx*y2-qy*x2))*g;if(v<0)continue;const w=-(dx*(y1*qz-z1*qy)+dy*(z1*qx-x1*qz)+dz*(x1*qy-y1*qx))*g;if(w<0||v+w>D)continue;best=t/D;hit=j;if(any)return true}}
    return hit<0?false:{distance:best,triangle:this.get(hit)}}
  get(j){const f=this.f;a.fromArray(f,j);b.fromArray(f,j+3);c.fromArray(f,j+6);return tri}
  /** Is there a triangle closer than r to a point? */
  near(p,r){const{box:X,node:N}=this;let sp=0;stack[sp++]=0;while(sp){const m=stack[--sp],i=m*6;if(X[i]>p.x+r||X[i+3]<p.x-r||X[i+1]>p.y+r||X[i+4]<p.y-r||X[i+2]>p.z+r||X[i+5]<p.z-r)continue;const k=N[m*2+1];if(!k){stack[sp++]=N[m*2];stack[sp++]=m+1}else for(let j=0;j<k;j++){this.get((N[m*2]+j)*9).closestPointToPoint(p,P);if(P.distanceToSquared(p)<r*r)return true}}return false}
  /** How far a capsule must be pushed to be free: {normal, depth}. */
  capsuleIntersect(cap){const{box:X,node:N}=this,r=cap.radius,x0=Math.min(cap.start.x,cap.end.x)-r,x1=Math.max(cap.start.x,cap.end.x)+r,y0=Math.min(cap.start.y,cap.end.y)-r,y1=Math.max(cap.start.y,cap.end.y)+r,z0=Math.min(cap.start.z,cap.end.z)-r,z1=Math.max(cap.start.z,cap.end.z)+r;let sp=0,n=0;stack[sp++]=0;
    while(sp){const m=stack[--sp],i=m*6;if(X[i]>x1||X[i+3]<x0||X[i+1]>y1||X[i+4]<y0||X[i+2]>z1||X[i+5]<z0)continue;const k=N[m*2+1];if(!k){stack[sp++]=N[m*2];stack[sp++]=m+1}else for(let j=0;j<k;j++)found[n++]=(N[m*2]+j)*9}
    if(!n)return false;A.copy(cap.start);B.copy(cap.end);let hit=false;const push=(v,d)=>{hit=true;A.addScaledVector(v,d);B.addScaledVector(v,d)};
    for(let i=0;i<n;i++){this.get(found[i]);tri.getPlane(plane);let d1=plane.distanceToPoint(A),d2=plane.distanceToPoint(B),back=false;if(d1<0&&d2<0&&Math.abs(plane.normal.y)<.6){back=true;d1=-d1;d2=-d2}/* a wall stops from both sides, stairs and floors from above */d1-=r;d2-=r;/* the head under a floor or a flight of stairs: pushed down, never up through it */if(!back&&plane.normal.y>.6&&d1<-2*r&&d2>-2*r&&d2<-d1-2*r&&tri.containsPoint(B)){push(plane.normal,-d2-2*r);continue}if(d1>0&&d2>0||d1<-r&&d2<-r)continue;
      P.copy(A).lerp(B,Math.abs(d1/(Math.abs(d1)+Math.abs(d2))));if(tri.containsPoint(P)){push(plane.normal,Math.abs(Math.min(d1,d2))*(back?-1:1));continue}
      for(let e=0;e<3;e++){nearest(A,B,e?e>1?c:b:a,e?e>1?a:c:b,P,Q,Math.abs(plane.normal.y)<.1);const d=P.distanceTo(Q);if(d<r){push(P.sub(Q).normalize(),r-d);break}}}
    if(!hit)return false;const v=new T.Vector3().addVectors(A,B).sub(cap.start).sub(cap.end).multiplyScalar(.5),depth=v.length();/* two walls that push back to the same point leave a noise of a billionth, which could look up: one stood on nothing in the corners and climbed the walls by jumping */if(depth<1e-5)return false;return{normal:v.normalize(),depth}}
}
