// Builds Le Moulin and La Fonderie once in the world: what is drawn, what stops bodies and bullets, what moves. Nothing to download: our table and the pictures of the game.
import * as T from 'three';
import {Solid} from './solide.js';
import {DEUX} from './deux_data.js';
const Y0=5,TAU=Math.PI*2,D2R=Math.PI/180;
// name: [picture of the game, tint, pictures a metre, roughness, metal, glow]
const MATS={sol_fonte:['Beton',[.52,.47,.43],.33],brique:['Brique rouge',[.92,.82,.76],.5],brique_noire:['Brique brune',[.62,.55,.52],.5],pierre:['Pierre de mur',[.95,.92,.86],.45],pierre_taille:['Pierre de taille',[1,.97,.90],.5],
 fer:['Acier sombre',[.62,.62,.64],.8,.55,.55],fer_clair:['Acier galvanise',[.85,.85,.85],1,.45,.6],fer_rouille:['Metal rouille',[.9,.8,.72],.8,.8,.3],sable:['Terreau',[.55,.48,.42],1],tole:['Tole ondulee',[.75,.72,.70],.6,.6,.4],
 planches:['Planches',[1,.93,.82],.5],planches_claires:['Planches',[1.45,1.25,.95],.5],planches_mouillees:['Planches grises',[.55,.50,.45],.5,.45],bois_sombre:['Bois sombre',[.9,.82,.74],.6],plancher:['Plancher',[1,.92,.82],.45],tuiles:['Tuiles',[1,.85,.78],.5],
 toile:['Rideau lin',[1.05,.95,.74],1.4],ecorce:['Bois sombre',[.75,.62,.50],1.4],paves:['Paves',[.95,.92,.86],.42],sciure:['Planches',[1.6,1.35,.9],.25],lit:['Pierre de mur',[.30,.32,.26],.4],herbe_terre:null,
 fonte_vive:[null,[.25,.06,.01],1,1,0,[5.5,1.7,.28]],vitre_soir:[null,[.2,.14,.08],1,.3,0,[2.1,1.25,.55]]};
const V=new T.Vector3,Q=new T.Quaternion,M=new T.Matrix4,X=new T.Vector3(1,0,0),UP=new T.Vector3(0,1,0);
/** A soup of triangles for each matter (p: positions, n: normals), and one for what stops. */
const sac=()=>({m:{},col:[]});
/** g: a shape of three round its own middle; P: where and how it turns. */
function pose(S,mat,g,P,f){const G=g.index?g.toNonIndexed():g;G.applyMatrix4(P);const p=G.attributes.position.array,n=G.attributes.normal.array;if(f&1)for(let i=0;i<p.length;i++)S.col.push(p[i]);if(f&2){const s=S.m[mat]??={p:[],n:[]};for(let i=0;i<p.length;i++){s.p.push(p[i]);s.n.push(n[i])}}}
const place=(x,y,z,q)=>M.compose(V.set(x,y,z),q??Q.identity(),new T.Vector3(1,1,1));
const coupe=(v,fin)=>fin?Math.max(1,Math.min(6,Math.ceil(v/1.6))):1;
/** One line of the table. o: where the middle of the group stands (moving things are built round their own middle). */
function forme(S,a,o,fin){const k=a[0];
 if(k==='b'){const[,m,x,y,z,w,h,t,yaw,f]=a;if(w<=0||h<=0||t<=0)return;pose(S,m,new T.BoxGeometry(w,t,h,coupe(w,fin),coupe(t,fin),coupe(h,fin)),place(x-o[0],z-o[2],-(y-o[1]),Q.setFromAxisAngle(UP,yaw*D2R)),f)}
 else if(k==='c'){const[,m,x,y,z,r,r2,h,n,ax,f]=a,g=new T.CylinderGeometry(r2,r,h,n,1);let dz=0;if(ax==='x')g.rotateZ(-Math.PI/2);else if(ax==='y')g.rotateX(-Math.PI/2);else dz=h/2;pose(S,m,g,place(x-o[0],z+dz-o[2],-(y-o[1])),f)}
 else if(k==='a'){const[,m,x,ang,r,rad,ax,tg,f]=a,g=new T.BoxGeometry(ax,tg,rad).translate(0,0,-r).rotateX(ang);pose(S,m,g,place(x,0,0),f)}
 else if(k==='w'){const[,m,x0,x1,y0,y1,z0,z1,up,f]=a,/* the four corners of the foot, those of the low side first */C={e:[[x0,y0],[x0,y1],[x1,y1],[x1,y0]],w:[[x1,y1],[x1,y0],[x0,y0],[x0,y1]],n:[[x1,y0],[x0,y0],[x0,y1],[x1,y1]],s:[[x0,y1],[x1,y1],[x1,y0],[x0,y0]]}[up],v=(i,z)=>[C[i][0]-o[0],z-o[2],-(C[i][1]-o[1])],
  b=[0,1,2,3].map(i=>v(i,z0-.02)),h=[v(0,z0),v(1,z0),v(2,z1),v(3,z1)],L=[],tri=(p,q,r)=>L.push(...p,...q,...r),quad=(p,q,r,s)=>{tri(p,q,r);tri(p,r,s)};
  quad(h[0],h[1],h[2],h[3]);quad(b[3],b[2],b[1],b[0]);quad(b[1],b[2],h[2],h[1]);quad(b[3],b[0],h[0],h[3]);quad(b[2],b[3],h[3],h[2]);quad(b[0],b[1],h[1],h[0]);
  /* turned outwards whatever the side it rises to */const c=[0,0,0];for(let i=0;i<L.length;i++)c[i%3]+=L[i]/(L.length/3);for(let i=0;i<L.length;i+=9){const u=new T.Vector3(L[i+3]-L[i],L[i+4]-L[i+1],L[i+5]-L[i+2]),w=new T.Vector3(L[i+6]-L[i],L[i+7]-L[i+1],L[i+8]-L[i+2]),n=u.cross(w);if(n.x*(L[i]-c[0])+n.y*(L[i+1]-c[1])+n.z*(L[i+2]-c[2])<0)for(let j=0;j<3;j++){const t=L[i+3+j];L[i+3+j]=L[i+6+j];L[i+6+j]=t}}
  const g=new T.BufferGeometry;g.setAttribute('position',new T.Float32BufferAttribute(L,3));g.computeVertexNormals();pose(S,m,g,place(0,0,0),f)}}
/** Meshes of a soup. lueurs: the warm light of the furnaces, laid on the points once and for all. */
function maille(S,mats,dans,lueurs,ombre=true){const out=[];for(const m in S.m){const d=S.m[m],n=d.p.length/3,p=new Float32Array(d.p),uv=new Float32Array(n*2),c=new Float32Array(n*3),k=MATS[m][2]??1;
  for(let i=0;i<n;i++){const x=p[i*3],y=p[i*3+1],z=p[i*3+2],ax=Math.abs(d.n[i*3]),ay=Math.abs(d.n[i*3+1]),az=Math.abs(d.n[i*3+2]);uv[i*2]=(ay>=ax&&ay>=az?x:ax>az?z:x)*k;uv[i*2+1]=(ay>=ax&&ay>=az?z:y)*k;
   let r=1,v=1,b=1;if(lueurs){const h=y-Y0,pied=ay<.5?.80+.20*Math.min(1,Math.max(0,h/.7)):1;r=v=b=pied;for(const[a,q,e,R]of lueurs){const t=Math.max(0,1-Math.hypot(x-a,(h-e)*1.3,z+q)/R),w=t*t;r+=2.6*w;v+=.95*w;b+=.22*w}}c.set([r,v,b],i*3)}
  const g=new T.BufferGeometry;g.setAttribute('position',new T.BufferAttribute(p,3));g.setAttribute('normal',new T.Float32BufferAttribute(d.n,3));g.setAttribute('uv',new T.BufferAttribute(uv,2));g.setAttribute('color',new T.BufferAttribute(c,3));g.computeBoundingSphere();
  const o=new T.Mesh(g,mats[m]);o.name='deux '+m;o.castShadow=ombre&&!MATS[m][5];o.receiveShadow=true;dans.add(o);out.push(o)}return out}
export async function poseDeux({m,extra,base,faite,nail,A,souffle}){const D=DEUX[m.id],noms=[...new Set(Object.values(MATS).filter(v=>v&&v[0]).map(v=>v[0]))];
 await Promise.all(noms.map(n=>base[n]?0:Promise.resolve().then(()=>faite(n)).catch(e=>console.warn('deux',n,e.message))));
 const mats={};for(const k in MATS){const v=MATS[k];if(!v)continue;const[n,t,,rug=.92,metal=0,feu]=v,b=n&&base[n],q=mats[k]=new T.MeshStandardMaterial({roughness:rug,metalness:metal,vertexColors:true,color:new T.Color(...t)});q.name='deux '+k;if(b){q.map=b.map;if(b.normalMap){q.normalMap=b.normalMap;q.normalScale.set(1,-1)}}if(feu)q.emissive.setRGB(...feu)}
 const H=new T.Group;H.name='deux_'+m.id;extra.add(H);const S=sac();
 // the floors: what one walks on; where nothing is named the ground of the game shows through
 for(const[x0,x1,y0,y1,z,mat]of D.sol){const nx=Math.ceil((x1-x0)/1.5),ny=Math.ceil((y1-y0)/1.5),P=[];for(let i=0;i<nx;i++)for(let j=0;j<ny;j++){const a=x0+(x1-x0)*i/nx,b=x0+(x1-x0)*(i+1)/nx,c=y0+(y1-y0)*j/ny,d=y0+(y1-y0)*(j+1)/ny;P.push(a,Y0+z,-c,b,Y0+z,-c,b,Y0+z,-d,a,Y0+z,-c,b,Y0+z,-d,a,Y0+z,-d)}
  for(const v of P)S.col.push(v);if(MATS[mat]){const s=S.m[mat]??={p:[],n:[]};for(let i=0;i<P.length;i+=3){s.p.push(P[i],P[i+1],P[i+2]);s.n.push(0,1,0)}}}
 /* laid on the ground, seen only */D.decals.forEach(([x0,x1,y0,y1,mat],i)=>forme(S,['b',mat,(x0+x1)/2,(y0+y1)/2,.006+i*.002-.02,x1-x0,y1-y0,.04,0,2],[0,0,-Y0],true));
 if(D.eau.length)for(const x of[-2.55,2.55])forme(S,['b','paves',x,0,-.022,1.1,34,.05,0,2],[0,0,-Y0],true);
 for(const a of D.P)forme(S,a,[0,0,-Y0],true);await souffle();
 const meshes=maille(S,mats,H,D.glow);
 if(D.eau.length){const q=new T.MeshStandardMaterial({color:0x35564e,roughness:.08,metalness:.1,transparent:true,opacity:.62,depthWrite:false});for(const[x0,x1,y0,y1,z]of D.eau){const o=new T.Mesh(new T.PlaneGeometry(x1-x0,y1-y0).rotateX(-Math.PI/2),q);o.position.set((x0+x1)/2,Y0+z,-(y0+y1)/2);o.renderOrder=2;H.add(o)}}
 // ---------- what stops: one shape for the whole place ----------
 const entree=(nom,o,x,y,z,r,lo,hi,porte=0)=>{A[nom]={name:nom,vue:null,parts:{near:[]},col:{n:0}};const e={o,x,y,z,c:1,s:0,k:1,r:r+porte,lo,hi,n:nom,b:new T.Box3(new T.Vector3(-r,lo-y,-r),new T.Vector3(r,hi-y,r))};e.R=Math.hypot(e.r,(hi-lo)/2)+porte;nail(e,true);/* kept in every square it will cross, then given its own size back */e.r=r;e.R=Math.hypot(r,(hi-lo)/2)+porte;return e};
 const dur=new Solid(new Float32Array(S.col),true),half=Math.hypot(...m.K.lim[2])+1;entree('deux_dur',dur,0,0,0,half,Y0-1,Y0+10);
 // ---------- what moves: driven by the clock of the match, the same for everybody ----------
 const bouge=[];let tris=S.col.length/9;
 for(const g of D.G){const G=new T.Group;H.add(G);await souffle();
  if(g.type==='slide'){const L=sac();for(const a of g.P)forme(L,a,[0,0,0],false);maille(L,mats,G,null);const x=(g.a[0]+g.b[0])/2,z=-(g.a[1]+g.b[1])/2,e=entree('deux_'+g.name,new Solid(new Float32Array(L.col),true),x,Y0,z,1.1,Y0,Y0+2.7,Math.hypot(g.b[0]-g.a[0],g.b[1]-g.a[1])/2);
   const lon=Math.hypot(g.b[0]-g.a[0],g.b[1]-g.a[1]),T2=2*lon/g.v;bouge.push(t=>{const u=((t/T2+g.phase)%1+1)%1,f=u<.5?u*2:2-u*2,px=g.a[0]+(g.b[0]-g.a[0])*f,py=g.a[1]+(g.b[1]-g.a[1])*f;G.position.set(px,Y0,-py);e.x=px;e.z=-py})}
  else{const[cx,cy,cz]=g.c,L=sac();for(const a of g.P)forme(L,a,[0,0,0],false);maille(L,mats,G,null,!g.fixed);G.position.set(cx,Y0+cz,-cy);
   if(g.fixed)bouge.push(t=>{G.rotation.y=(t*g.w)%TAU});
   else{/* the shape bodies and bullets meet, at a few turns of a third of a round: the wheel repeats itself */const F=new Float32Array(L.col),P=TAU/g.fold,S_=[];for(let i=0;i<g.steps;i++){const a=P*i/g.steps,c=Math.cos(a),s=Math.sin(a),R=F.slice();for(let j=0;j<R.length;j+=3){const y=F[j+1],z=F[j+2];R[j+1]=y*c-z*s;R[j+2]=y*s+z*c}S_.push(new Solid(R,true));await souffle()}
    const e=entree('deux_'+g.name,S_[0],cx,Y0+cz,-cy,2.8,Y0+cz-2.8,Y0+cz+2.8);bouge.push(t=>{const a=((t*g.w)%P+P)%P;G.rotation.x=(t*g.w)%TAU;e.o=S_[Math.round(a/P*g.steps)%g.steps]})}}}
 let t=0;const tick=dt=>{t+=dt;const h=globalThis.czT,v=h===undefined||h===null?t:-h;for(const f of bouge)f(v)};globalThis.czT=undefined;tick(0);tick.tris=Math.round(tris);return tick}
