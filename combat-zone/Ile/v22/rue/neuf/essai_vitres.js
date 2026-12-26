import * as T from 'three';import {vitre,miroirDeRue,VU,chiffres} from './vitres.js';
/** A wall of windows in the middle of the square, to look at the glass. */
export function essai(X){const g=new T.Group;const P=[],N=[],U=[],C=[],I=[];let k=0;const add=(x,y,w,h,n,genre=0)=>{const c=chiffres(n,w,h,genre).map(v=>v/255);P.push(x,y,0,x+w,y,0,x+w,y+h,0,x,y+h,0);U.push(0,0,w,0,w,h,0,h);for(let i=0;i<4;i++){N.push(0,0,1);C.push(...c)}I.push(k,k+1,k+2,k,k+2,k+3);k+=4};
 let n=3;for(let r=0;r<3;r++)for(let i=0;i<7;i++)add(-5.6+i*1.6,.9+r*2.1,1.05,1.55,n+=11);add(6.2,.6,2.6,2.2,77,40);add(6.2,3.3,2.6,2.2,140,40);
 const b=new T.BufferGeometry;b.setAttribute('position',new T.Float32BufferAttribute(P,3));b.setAttribute('normal',new T.Float32BufferAttribute(N,3));b.setAttribute('uv',new T.Float32BufferAttribute(U,2));b.setAttribute('color',new T.Float32BufferAttribute(C,4));b.setIndex(I);const o=new T.Mesh(b,vitre());o.receiveShadow=true;g.add(o);
 const w=new T.Mesh(new T.BoxGeometry(16,7.4,.2),new T.MeshStandardMaterial({color:0x8a7f6c,roughness:.9}));w.position.set(1.4,3.7,-.12);g.add(w);
 g.position.set(-1.4,X.W.terrain(0,5),5);X.scene.add(g);g.updateMatrixWorld(true);X.CAST.clear?.();miroirDeRue(X.gl,X.scene,new T.Vector3(-2,X.W.terrain(-2,0)+2.6,2),new T.Vector3(16,8,16));return g}
