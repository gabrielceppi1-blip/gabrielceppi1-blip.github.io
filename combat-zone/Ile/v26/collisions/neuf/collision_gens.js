// Whoever stands where a vehicle goes is moved aside (V2.6): nobody stands inside it. No harm is done here.
import * as T from 'three';
const a1=new T.Vector3,a2=new T.Vector3,cap={start:a1,end:a2,radius:.27};
export function ecarte(c,gens,W){const s=Math.sin(c.yaw),k=Math.cos(c.yaw),[len,,rad]=c.gab??[1.1,1.15,.82],L=len+rad+.27,l=rad+.3;
 for(const a of gens){if(!a.alive||a.hidden||a.veh||Math.abs(a.y-c.p.y)>1.6)continue;const x=a.x-c.p.x,z=a.z-c.p.z;if(x*x+z*z>16)continue;const u=x*s+z*k,v=x*k-z*s;if(Math.abs(u)>L||Math.abs(v)>l)continue;
  for(const sens of[v<0?-1:1,v<0?1:-1]){const d=sens*l-v,X=a.x+k*d,Z=a.z-s*d;a1.set(X,a.y+.62,Z);a2.set(X,a.y+1.35,Z);if(!W.touch(cap,null,c.e)){a.x=X;a.z=Z;break}}}}
