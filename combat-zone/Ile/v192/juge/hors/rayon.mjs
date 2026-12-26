import {charge} from './nav.mjs';import {corps} from './corps.mjs';import * as T from 'three';
const[,,id,...LI]=process.argv,L0=console.log;console.log=()=>{};const L=await charge(id);console.log=L0;const{y0,S,E}=L;
/* the matter hit, by the nearest visible part */
for(const s of LI){const[x,y,h]=s.split(',').map(Number);console.log(id,s);for(const g of[.1,.4,1,1.5])console.log('  h+'+g+': '+Array.from({length:12},(_,i)=>{const a=i*.5236,r=new T.Ray(new T.Vector3(x,y0+h+g,-y),new T.Vector3(Math.sin(a),0,Math.cos(a))),q=S.rayIntersect(r,6);let back=S.rayIntersect(new T.Ray(new T.Vector3(x+Math.sin(a)*3,y0+h+g,-y+Math.cos(a)*3),new T.Vector3(-Math.sin(a),0,-Math.cos(a))),3);return(a*57.3).toFixed(0)+'°:'+(q?q.distance.toFixed(1):'-')+'/'+(back?(3-back.distance).toFixed(1):'-')}).join(' '))
 const u=new T.Ray(new T.Vector3(x,y0+h+.5,-y),new T.Vector3(0,1,0)),q=S.rayIntersect(u,20),v=S.rayIntersect(new T.Ray(new T.Vector3(x,y0+h+9,-y),new T.Vector3(0,-1,0)),20);console.log('  plafond',q?(q.distance+.5).toFixed(2):'aucun','dessus vu du ciel',v?(9-v.distance).toFixed(2):'-')}
process.exit(0)
