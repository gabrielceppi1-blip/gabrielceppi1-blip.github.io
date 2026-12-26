import {charge} from './nav.mjs';import * as T from 'three';
const[,,id,...P]=process.argv;const{S,y0,V}=await charge(id);
for(const q of P){const[x,y,z]=q.split(',').map(Number),o=new T.Vector3(x,y0+z+.3,-y),out=[];for(const h of[.25,.7,1.2,1.7]){const L=[];for(let a=0;a<8;a++){const d=new T.Vector3(Math.cos(a*.785),0,-Math.sin(a*.785)),r=S.rayIntersect(new T.Ray(new T.Vector3(x,y0+z+h,-y),d),9);L.push(r?r.distance.toFixed(1):'-')}out.push('h'+h+' ['+L.join(' ')+']')}console.log(q,'E NE N NO O SO S SE',out.join('  '))}
