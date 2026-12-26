// The house alone, to look at it quickly: node banc/banc.cjs
import * as T from 'three';
import {salle,SOL,LIGNES} from '../neuf/stand_salle.js';
import {cible,recu,AMP} from '../neuf/stand_salle.js';
import {Solid} from '../../Base/solide.js';
window.FICHIERS??={};
const J=async n=>(await fetch('/f/'+n)).json(),B=async n=>(await fetch('/f/'+n)).arrayBuffer();
const PACKS=['batiments','objets','rues3','plus_dedans_meubles','plus_murs','plus_finale'],MATS=['plus_dedans','lieux','plus_grenade'];
window.pret=(async()=>{const gl=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});gl.setSize(innerWidth,innerHeight);document.body.append(gl.domElement);gl.toneMapping=T.AgXToneMapping;gl.toneMappingExposure=1.55;gl.debug.checkShaderErrors=true;
 const D={},bins={};for(const n of[...PACKS,...MATS])D[n]=await J(n+'.json');for(const n of PACKS)bins[n]=await B(n+'.bin');const M=Object.assign({},...[...MATS,...PACKS].map(n=>D[n].mats));const base={},tx={};
 const tex=async(n,c)=>tx[n+c]??=(async()=>{const im=await createImageBitmap(await(await fetch('/f/'+encodeURIComponent(n))).blob());const t=new T.Texture(im);t.flipY=false;t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=8;if(c)t.colorSpace=T.SRGBColorSpace;t.needsUpdate=true;return t})();
 const A={};for(const n of PACKS)for(const k in D[n].assets)A[k]={...D[n].assets[k],bin:bins[n],name:k};window.VUS=new Set;
 const besoin=new Set(['Beton','Dalle','Planches grises','Plancher brut','Planches de mur','Peinture verte','Peinture blanche','Tole grise']);for(const k of window.OBJETS)for(const p of A[k]?.parts.near??[])besoin.add(p.m);
 await Promise.all([...besoin].map(async n=>{const d=M[n];if(!d){console.warn('sans',n);return}const m=new T.MeshStandardMaterial;m.name=n;if(d.couleur)m.map=await tex(d.couleur,true);if(d.teinte)m.color.setRGB(...d.teinte);if(d.relief)m.normalMap=await tex(d.relief,false);m.metalness=d.metal??0;base[n]=m}));
 const vuF=new Set,geometry=(p,bin)=>{const g=new T.BufferGeometry(),q=new Uint16Array(bin,p.p,p.n*4),r=new Int8Array(bin,p.r,p.n*4),a=new Float32Array(p.n*3),b=new Int8Array(p.n*3);for(let i=0;i<p.n;i++){const x=q[i*4]/65535*p.sz[0]+p.mn[0],y=q[i*4+1]/65535*p.sz[1]+p.mn[1],z=q[i*4+2]/65535*p.sz[2]+p.mn[2];a[i*3]=x;a[i*3+1]=z;a[i*3+2]=-y;b[i*3]=r[i*4];b[i*3+1]=r[i*4+2];b[i*3+2]=-r[i*4+1]}g.setAttribute('position',new T.BufferAttribute(a,3));g.setAttribute('normal',new T.BufferAttribute(b,3,true));g.setAttribute('uv',new T.BufferAttribute(new Float32Array(bin,p.u,p.n*2),2));g.setIndex(new T.BufferAttribute(p.w?new Uint32Array(bin,p.x,p.i):new Uint16Array(bin,p.x,p.i),1));return g};
 const single=(n,l='near')=>{const o=new T.Group;if(l==='far'&&!vuF.has(n)){vuF.add(n);console.log('LUM loin '+n+' '+(A[n].parts.far??[]).reduce((s,p)=>s+p.n,0))}for(const p of A[n].parts[l]??A[n].parts.near)o.add(new T.Mesh(geometry(p,A[n].bin),base[p.m]??new T.MeshStandardMaterial({color:0x888888})));return o};
 let lum=null;try{const r=await fetch('/f/stand_lum.bin');if(r.ok)lum=new Uint8Array(await r.arrayBuffer())}catch{}
 await document.fonts.load('700 40px Cz').catch(()=>0);
 const W={A,base,single,lumStand:n=>{if(lum&&lum.length===n*2)return lum;console.log('LUM '+(lum?.length/2)+' pour '+n);return null}};const t0=performance.now(),q=salle(W),t1=performance.now()-t0;window.CU={q,T,Solid,recu,AMP};{let h=0;for(const b of q.tas)for(let i=0;i<b.P.length;i+=37)h=(h*31+Math.round(b.P[i]*1000))|0;console.log('LUM somme '+h)}const scene=new T.Scene;scene.add(q.o);const cam=new T.PerspectiveCamera(65,innerWidth/innerHeight,.05,200);
 // the sheets of paper
 for(let i=0;i<5;i++){const c=document.createElement('canvas');c.width=384;c.height=553;cible(c.getContext('2d'),384,553);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;const g=new T.PlaneGeometry(.6,.864),n=g.attributes.position.count,L=new Uint8Array(n*4),U=new Uint8Array(n*4);for(let k=0;k<n;k++){L[k*4]=235;L[k*4+1]=92;U.set([128,128,128,255],k*4)}g.setAttribute('lum',new T.BufferAttribute(L,4,true));g.setAttribute('teinte',new T.BufferAttribute(U,4,true));const m=new T.Mesh(g,q.mat({map:t},{genre:1,rug:.08,moy:1,deux:1}));m.position.set(LIGNES[i],1.52,-[10,25,10,25,50][i]);q.o.add(m)}
 window.voir=(x,y,z,a,b,c,fov=60,ex=1.55)=>{gl.toneMappingExposure=ex;cam.fov=fov;cam.updateProjectionMatrix();cam.position.set(x,y+SOL,z);cam.lookAt(a,b+SOL,c);cam.updateMatrixWorld();gl.render(scene,cam);return[gl.info.render.calls,gl.info.render.triangles]};
 return{ms:t1,nb:q.nb,tri:q.tas.reduce((s,t)=>s+t.X.length/3,0)}})();
