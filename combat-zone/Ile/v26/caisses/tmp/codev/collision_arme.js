// The weapon in hand near a wall (V2.6): drawn back, then turned aside, just enough for the end of the barrel to stay out of it. Picture only: the shot still leaves the eye, and aiming puts it back.
import * as T from 'three';
const ray=new T.Ray,d=new T.Vector3,o=new T.Vector3;let k=0;
export function rangeArme(W,camera,hands,aim,dt,skip,a){camera.getWorldPosition(o);camera.getWorldDirection(d);const L=Math.min(1,Math.max(.12,a?.tip?.[0]??.5)),bout=L-hands.position.z;let min=9;
 /* straight ahead, and a little low to the right, where the barrel is */for(const[r,b]of[[0,0],[.16,-.14]]){ray.direction.copy(d);ray.origin.copy(o);ray.origin.x+=-d.z*r;ray.origin.z+=d.x*r;ray.origin.y+=b;const h=W.shot(ray,bout+.1,skip,true);if(h&&h.distance<min)min=h.distance}
 const want=Math.max(0,bout+.04-min)*(1-aim);k+=(want-k)*Math.min(1,(dt||.016)*14);if(!(k>.002)){k=0;return}
 const z=Math.min(.2,k),g=Math.acos(Math.max(.25,1-(k-z)/L));hands.position.z+=z;hands.position.y-=.05*g;hands.position.x+=.06*g;hands.rotation.y+=g*.95;hands.rotation.x-=g*.3}
