// The weapon in hand near a wall (V2.6): drawn back and tipped down, so that it does not go into it. Picture only: the shot still leaves the eye, and aiming puts it back.
import * as T from 'three';
const ray=new T.Ray,d=new T.Vector3,o=new T.Vector3;let k=0;
export function rangeArme(W,camera,hands,aim,dt,skip){camera.getWorldPosition(ray.origin);camera.getWorldDirection(d);o.copy(ray.origin);let min=1;
 /* straight ahead, and a little low to the right, where the barrel is */for(const[r,b]of[[0,0],[.16,-.14]]){ray.direction.copy(d);ray.origin.copy(o);ray.origin.x+=-d.z*r;ray.origin.z+=d.x*r;ray.origin.y+=b;const h=W.shot(ray,1,skip,true);if(h&&h.distance<min)min=h.distance}
 const want=Math.min(1,Math.max(0,(.95-min)/.6))*(1-aim);k+=(want-k)*Math.min(1,(dt||.016)*14);if(k<.002)return;
 hands.position.z+=.2*k;hands.position.y-=.07*k;hands.position.x-=.04*k;hands.rotation.x-=.55*k;hands.rotation.y+=.25*k}
