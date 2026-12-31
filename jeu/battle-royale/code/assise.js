// What lies on the ground really lies on it. Far from the player the ground is only known by the metre: a chest opened by a bot
// on top of a container left its weapons in the air above the lane (photos of the player, 28 Dec). When one comes near, the walls are there: each thing is laid again.
import * as T from 'three';
export function assise({W,G,CH,start,capsule,AI}){
 const ray=new T.Ray(new T.Vector3,new T.Vector3(0,-1,0)),q=capsule.clone();q.radius=.28;let w=0,tombe=[];
 const sol=(x,y,z)=>{ray.origin.set(x,y+.55,z);const h=W.shot(ray,40,null,true),t=W.terrain(x,z);return h&&h.normal.y>.2?Math.max(t,y+.55-h.distance):t};
 const libre=(x,y,z)=>{q.start.set(x,y+.42,z);q.end.set(x,y+1.4,z);return!W.touch(q)};
 const prenable=(x,y,z)=>{for(let k=0;k<8;k++){const g=k*Math.PI/4,X=x+Math.sin(g)*1.05,Z=z+Math.cos(g)*1.05,h=sol(X,y+.3,Z);if(Math.abs(h-y)<.9&&libre(X,h,Z))return true}return false};
 return{sol,prenable,tick(dt){for(const i of tombe){i.vt=(i.vt??0)+16*dt;i.y=Math.max(i.bas,i.y-i.vt*dt);if(i.y<=i.bas){delete i.bas;delete i.vt}}if(tombe.length)tombe=tombe.filter(i=>i.bas!==undefined);
  if((w-=dt)>0)return;w=.3;const p=start(),pres=(o,r)=>Math.abs(o.x-p.x)<r&&Math.abs(o.z-p.z)<r;
  for(const i of G.items)if(!i.on&&!i.f&&i.bas===undefined&&pres(i,22)){const r=sol(i.x,i.y,i.z);if(i.y-r>.06){i.bas=r;tombe.push(i)}}
  for(const c of CH.all)if(!c.open&&!c.assis&&pres(c,24)){c.assis=1;c.ou=[c.x,c.y,c.z];const r=sol(c.x,c.y,c.z);if(Math.abs(c.y-r)>.03)c.y=r;if(c.pose||prenable(c.x,c.y,c.z))continue;const j=AI().nearFree?.(c.x,c.z);if(!(j>=0))continue;const X=AI().X(j),Z=AI().Z(j);if(Math.hypot(X-c.x,Z-c.z)>12)continue;const y=sol(X,W.floor(X,Z,c.y+1)+.2,Z);if(prenable(X,y,Z)){c.x=X;c.z=Z;c.y=y}}}}}
