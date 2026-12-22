// The vest and the rucksack one finds on the island: sewn cloth, pouches, straps. Made here, one geometry for each material.
import * as T from 'three';
import {mergeGeometries} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
function cloth(base,seam){const e=document.createElement('canvas');e.width=e.height=256;const p=e.getContext('2d');p.fillStyle=base;p.fillRect(0,0,256,256);for(let y=0;y<256;y+=2)for(let x=0;x<256;x+=2){const k=((x/2+y/2)%2?5:-5)+(Math.random()-.5)*15;p.fillStyle=k>0?`rgba(255,250,225,${k/150})`:`rgba(0,0,0,${-k/90})`;p.fillRect(x,y,2,2)}
 for(let y=26;y<256;y+=46){p.fillStyle='rgba(0,0,0,.30)';p.fillRect(0,y+13,256,3);p.fillStyle=seam;p.fillRect(0,y,256,13);p.setLineDash([5,4]);p.strokeStyle='rgba(225,215,180,.38)';p.lineWidth=1;p.strokeRect(-2,y+2,260,9)}
 const t=new T.CanvasTexture(e);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=4;return new T.MeshStandardMaterial({map:t,roughness:.95})}
const box=(w,h,d,x,y,z,r=.012,ry=0,rx=0)=>new RoundedBoxGeometry(w,h,d,3,Math.min(r,w/2.1,h/2.1,d/2.1)).rotateX(rx).rotateY(ry).translate(x,y,z);
/** A curved panel, like a chest. */
const panel=(w,h,d,z,s)=>{const g=new RoundedBoxGeometry(w,h,d,8,d*.42),p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),t=Math.max(0,(y-h*.22)/(h*.28));p.setX(i,x*(1-t*.34));p.setZ(i,p.getZ(i)*s+z-s*x*x*2.1)}if(s<0){const I=g.index;if(I)for(let i=0;i<I.count;i+=3){const a=I.getX(i);I.setX(i,I.getX(i+1));I.setX(i+1,a)}else for(const n of['position','uv','normal']){const a=g.attributes[n];for(let i=0;i<a.count;i+=3)for(let k=0;k<a.itemSize;k++){const q=a.getComponent(i,k);a.setComponent(i,k,a.getComponent(i+1,k));a.setComponent(i+1,k,q)}}}g.computeVertexNormals();return g};
const join=L=>mergeGeometries(L.map(g=>g.index?g.toNonIndexed():g));
/** Lists of {g, m}, about half a metre high, centred. */
export function gear(){const kaki=cloth('#4d5139','#3d412d'),dark=cloth('#2c2f28','#1f221d'),clip=new T.MeshStandardMaterial({color:0x141616,roughness:.5});
 const vest=[{g:join([panel(.36,.42,.05,.105,1),panel(.36,.42,.05,-.105,-1),box(.055,.05,.24,-.115,.215,0,.02),box(.055,.05,.24,.115,.215,0,.02)]),m:kaki},
  {g:join([box(.085,.13,.045,-.10,-.09,.135),box(.085,.13,.045,0,-.09,.150),box(.085,.13,.045,.10,-.09,.135),box(.16,.055,.02,0,.095,.140),box(.045,.15,.20,-.185,-.08,0),box(.045,.15,.20,.185,-.08,0)]),m:dark},
  {g:join([box(.03,.018,.012,-.10,-.035,.162,.004),box(.03,.018,.012,0,-.035,.177,.004),box(.03,.018,.012,.10,-.035,.162,.004),box(.035,.03,.06,-.115,.236,.05,.006),box(.035,.03,.06,.115,.236,.05,.006)]),m:clip}];
 const bag=[{g:join([box(.32,.46,.17,0,0,0,.055),box(.25,.20,.07,0,-.09,.115,.03),box(.33,.10,.19,0,.215,.005,.04),new T.CylinderGeometry(.055,.055,.36,18).rotateZ(Math.PI/2).translate(0,-.275,.02)]),m:kaki},
  {g:join([box(.055,.25,.11,-.18,-.08,0,.022),box(.055,.25,.11,.18,-.08,0,.022),box(.22,.09,.05,0,.10,.105,.02),box(.05,.42,.025,-.085,0,-.105,.01),box(.05,.42,.025,.085,0,-.105,.01)]),m:dark},
  {g:join([box(.022,.50,.012,-.09,-.01,.152,.004),box(.022,.50,.012,.09,-.01,.152,.004),box(.035,.022,.016,-.09,-.03,.160,.004),box(.035,.022,.016,.09,-.03,.160,.004)]),m:clip}];
 return{gilet:vest,sac:bag}}
