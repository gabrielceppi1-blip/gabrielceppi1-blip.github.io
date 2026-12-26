import {charge} from './nav.mjs';import * as T from 'three';import {Capsule} from 'three/examples/jsm/math/Capsule.js';
const[,,id,...P]=process.argv;const{S,y0,ETG:E,edge}=await charge(id);
for(const q of P){const[x,y,g]=q.split(',').map(Number);const c=new Capsule(new T.Vector3(x,y0+g+.62,-y),new T.Vector3(x,y0+g+1.36,-y),.27),r=S.capsuleIntersect(c);const L=[];for(let s=0;s<E.NIV;s++){const i=E.ix(x,-y,y0+g)%25600+s*25600;L.push((E.H[i]-y0).toFixed(2))}
 const V=[];let z=y0+8.5;for(let k=0;k<30;k++){const h=S.rayIntersect(new T.Ray(new T.Vector3(x,z,-y),new T.Vector3(0,-1,0)),20);if(!h)break;const n=h.triangle.getNormal(new T.Vector3);V.push((z-h.distance-y0).toFixed(2)+'/'+n.y.toFixed(1));z=z-h.distance-.04}
 console.log(q,'touche',r?r.depth.toFixed(3)+' '+r.normal.toArray().map(v=>v.toFixed(2)):'non','niveaux',L.join(' '),'edge',edge(x,-y).toFixed(1),'rayons',V.join(' '))}
