// What is left of the lake behind the dam of Malrive, and the thin sheet that runs down its spillway. Everywhere else the water stays at height 0.

let L=null,NIV2=null;/** The waters of another map: height of the water at x, z. */export const couche=f=>{NIV2=f};
/** q (PL.lac): {x, y: the middle (east, north), z: height of the water, tour: degrees, b: [u0, v0, u1, v1] the box in its own axes, filet: rows [x0, x1, y, z] in the axes of the dam, base: [x, y, z, turn] of the dam}. */
export function lac(q){if(!q){L=null;return}const a=q.tour*Math.PI/180;L={...q,c:Math.cos(a),s:Math.sin(a)}}
/** Height of the water at a point (x, z of the engine). The small maps lie far from this box. */
export const niveau=(x,z)=>{if(NIV2&&!NIV2.non)return NIV2(x,z);if(!L)return 0;const X=x-L.x,Y=-z-L.y,u=X*L.c+Y*L.s,v=-X*L.s+Y*L.c;return u>L.b[0]&&u<L.b[2]&&v>L.b[1]&&v<L.b[3]?L.z:0};
/** No grass under the water: M is the picture of nature.js, four numbers a metre. */
export const sansHerbe=(f,terre)=>(M,N)=>{f?.(M,N);if(!L)return;const r=Math.hypot(Math.max(-L.b[0],L.b[2]),Math.max(-L.b[1],L.b[3]))|0;for(let i=Math.max(0,448-L.y-r|0);i<Math.min(N,448-L.y+r|0);i++)for(let j=Math.max(0,L.x+448-r|0);j<Math.min(N,L.x+448+r|0);j++){const x=j-448,z=i-448,e=niveau(x,z);if(e&&terre(x,z)<e+.12)M[(i*N+j)*4]=0}};

