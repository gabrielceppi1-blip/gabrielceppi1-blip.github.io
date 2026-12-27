// What is left of the lake behind the dam of Malrive, and the thin sheet that runs down its spillway. Everywhere else the water stays at height 0.
import * as T from 'three';
let L=null,NIV2=null;/** The waters of another map: height of the water at x, z. */export const couche=f=>{NIV2=f};
/** q (PL.lac): {x, y: the middle (east, north), z: height of the water, tour: degrees, b: [u0, v0, u1, v1] the box in its own axes, filet: rows [x0, x1, y, z] in the axes of the dam, base: [x, y, z, turn] of the dam}. */
export function lac(q){if(!q){L=null;return}const a=q.tour*Math.PI/180;L={...q,c:Math.cos(a),s:Math.sin(a)}}
/** Height of the water at a point (x, z of the engine). The small maps lie far from this box. */
export const niveau=(x,z)=>{if(NIV2&&!NIV2.non)return NIV2(x,z);if(!L)return 0;const X=x-L.x,Y=-z-L.y,u=X*L.c+Y*L.s,v=-X*L.s+Y*L.c;return u>L.b[0]&&u<L.b[2]&&v>L.b[1]&&v<L.b[3]?L.z:0};
/** No grass under the water: M is the picture of nature.js, four numbers a metre. */
export const sansHerbe=(f,terre)=>(M,N)=>{f?.(M,N);if(!L)return;const r=Math.hypot(Math.max(-L.b[0],L.b[2]),Math.max(-L.b[1],L.b[3]))|0;for(let i=Math.max(0,448-L.y-r|0);i<Math.min(N,448-L.y+r|0);i++)for(let j=Math.max(0,L.x+448-r|0);j<Math.min(N,L.x+448+r|0);j++){const x=j-448,z=i-448,e=niveau(x,z);if(e&&terre(x,z)<e+.12)M[(i*N+j)*4]=0}};
/** The two sheets of water. eau: the matter of the river, which reads its depth from its own height. */
export function nappes({eau,ondes,temps,ombre}){const g=new T.Group;if(!L)return g;const[a,b,c,d]=L.b,o=new T.Mesh(new T.PlaneGeometry(c-a,d-b).rotateX(-Math.PI/2).translate((a+c)/2,0,-(b+d)/2),eau);o.rotation.y=L.tour*Math.PI/180;o.position.set(L.x,L.z,-L.y);o.receiveShadow=ombre;o.renderOrder=2;o.name='Lac';g.add(o);
 const F=L.filet;if(F){const P=[],U=[],X=[];let l=0;F.forEach(([x0,x1,y,z],i)=>{if(i)l+=Math.hypot(y-F[i-1][2],z-F[i-1][3]);for(let k=0;k<=4;k++){const x=x0+(x1-x0)*k/4;P.push(x,z+.05,-y);U.push(x-x0,l);if(k<4&&i<F.length-1){const n=i*5+k;X.push(n,n+5,n+1,n+1,n+5,n+6)}}});
  const q=new T.BufferGeometry;q.setAttribute('position',new T.Float32BufferAttribute(P,3));q.setAttribute('uv',new T.Float32BufferAttribute(U,2));q.setIndex(X);q.computeVertexNormals();
  const m=new T.MeshStandardMaterial({color:0xffffff,roughness:.16,metalness:0,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2,side:T.DoubleSide});m.name='Filet';m.defines={USE_UV:''};
  m.onBeforeCompile=s=>{s.uniforms.on={value:ondes};s.uniforms.temps=temps;s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform sampler2D on;uniform float temps;').replace('#include <map_fragment>',`{vec2 p=vUv;float a=texture2D(on,vec2(p.x*.17,p.y*.021-temps*.11)).x,b=texture2D(on,vec2(p.x*.43+.3,p.y*.05-temps*.21)).y,f=smoothstep(.50,.72,a*.6+b*.45),e=smoothstep(0.,.9,p.x)*smoothstep(${(F[0][1]-F[0][0]).toFixed(2)},${(F[0][1]-F[0][0]-.9).toFixed(2)},p.x);diffuseColor=vec4(mix(vec3(.10,.17,.16),vec3(.62,.68,.68),f),e*(.42+.45*f));}`)};
  const w=new T.Mesh(q,m);w.position.set(L.base[0],L.base[2],-L.base[1]);w.rotation.y=L.base[3]*Math.PI/180;w.receiveShadow=ombre;w.renderOrder=3;w.name='Filet';g.add(w)}
 return g}
