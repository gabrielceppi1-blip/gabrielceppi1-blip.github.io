// The piece of Montambre 2 that one can play: 150 m, a cobbled lane, six houses, a hill, a wood, a lake. Its heights and its ways (lieu26.js, voirie.js), what one sees of it (kit.js, rendu.js), what one bumps into, where one walks.
import * as T from 'three';
import {la} from './avant.js';
import {prepare} from './reserve.js';
import {Solid} from './solide.js';
import {habille} from './air.js';
import {garnir} from './dedans.js';
import {N,terrain26,VOIES26,MAISONS26,ARBRES26} from './lieu26.js';
import {voirie} from './voirie.js';
import {ouvrages,controle} from './ouvrages.js';
import * as VS from './voirie_scene.js';
import {kit} from './kit.js';
/** Files that the link does not have yet, laid beside the others by outils/lien.py: name → file. */const EN_PLUS=/*EN_PLUS*/{};
const apporte=()=>Promise.all(Object.entries(EN_PLUS).map(async([n,f])=>{if(!window.FICHIERS[n])window.FICHIERS[n]=new Uint8Array(await(await fetch(new URL('f/'+f,document.baseURI))).arrayBuffer())}));
export const LIM=[[-78,-80],[78,-80],[78,82],[-78,82]];
/** What the game must know of this place, as for its other small maps (cartes.js). */
export const CARTE={id:'m2',t:'Montambre 2',s:'Lieu d’essai',n:12,lim:LIM,autour:'village',A:[-56,-2.5],B:[56,8.5],grand:1,neuf:1,o:'',semis:[]};
const paquet=n=>/^maison/.test(n)?'plus_'+n:/^sapin|mort/.test(n)?'plus_nature_a':/^arbre/.test(n)?'plus_nature_b':/^souche|buisson_(or|roux|nu)/.test(n)?'plus_nature_c':'objets';
/** W: the world; R: the picture (rendu.js); dome(d): the game is told which sky it has. Gives what W.enter takes as a place of its own. */
export async function lieuM2({W,R,dome,dit=()=>{},souffle=()=>new Promise(r=>setTimeout(r))}){const A=W.A,NAT=W.nat,TE=terrain26();await dit('Relief et rues',.05);await apporte();
const G=ouvrages(voirie({H:TE.H,N,pas:1,eau:TE.eau},VOIES26,{libre:TE.libre})),Hh=TE.H,sol=G.sol;
const half=new Uint16Array(N*N);for(let i=0;i<half.length;i++)half[i]=T.DataUtils.toHalfFloat(Hh[i]);const haut=new T.DataTexture(half,N,N,T.RedFormat,T.HalfFloatType);haut.minFilter=haut.magFilter=T.LinearFilter;haut.needsUpdate=true;const img=(D)=>{const t=new T.DataTexture(D,N,N);t.minFilter=t.magFilter=T.LinearFilter;t.needsUpdate=true;return t},SO=new Uint8Array(N*N*4),OM=new Uint8Array(N*N*4);
for(let k=0;k<N*N;k++){const j=k%N,i=(k-j)/N,p=Math.hypot(Hh[Math.min(k+1,N*N-1)]-Hh[Math.max(k-1,0)],Hh[Math.min(k+N,N*N-1)]-Hh[Math.max(k-N,0)])/2,m=G.masque,ta=m[k*4+2],y=Hh[k];/* bare earth, sand of the shore, rock */SO.set([Math.max(m[k*4]*.75,ta*.55*(p>.45?1:.35),TE.nu(j-448,i-448)*255),Math.max(0,Math.min(255,(1.15-(y-TE.eau))*230)),Math.max(0,Math.min(255,(p-.74)*620)),255],k*4);OM.set([255,Math.min(255,TE.bois(j-448,i-448)*250),0,255],k*4)}
const uSol={value:img(SO)},uOmbre={value:img(OM)},uHaut={value:haut};
const ground=new T.MeshStandardMaterial({roughness:.96});NAT.sol(ground);const plaque=(a,b,pas,trou,bas)=>{if(pas===1&&b-a>60){for(let i=0;i<4;i++)for(let j=0;j<4;j++)plaque.un(a+j*(b-a)/4,a+(j+1)*(b-a)/4,a+i*(b-a)/4,a+(i+1)*(b-a)/4,pas,trou,bas);return}plaque.un(a,b,a,b,pas,trou,bas)};plaque.un=(a,b,a2,b2,pas,trou,bas)=>{const n=Math.round((b-a)/pas),P=[],Q=[],X=[];for(let i=0;i<=n;i++)for(let j=0;j<=n;j++){const x=a+j*pas,z=a2+i*pas,k=(z+448)*N+x+448,e=pas>1?4:1,hx=(Hh[Math.min(k+e,N*N-1)]-Hh[Math.max(k-e,0)])/2/e,hz=(Hh[Math.min(k+N*e,N*N-1)]-Hh[Math.max(k-N*e,0)])/2/e,l=Math.hypot(hx,1,hz);P.push(x,Hh[k]-bas,z);Q.push(-hx/l,1/l,-hz/l)}for(let i=0;i<n;i++)for(let j=0;j<n;j++){const x=a+(j+.5)*pas,z=a2+(i+.5)*pas;if(trou&&Math.abs(x)<trou&&Math.abs(z)<trou)continue;const k=i*(n+1)+j;X.push(k,k+n+1,k+1,k+1,k+n+1,k+n+2)}const g=new T.BufferGeometry;g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('normal',new T.Float32BufferAttribute(Q,3));g.setIndex(X);const o=new T.Mesh(g,ground);o.receiveShadow=true;o.castShadow=pas===1;o.userData.terre=1;R.G.add(o)};plaque(-104,104,1,0,0);plaque(-448,448,8,96,.35);
// ---------- what stands there ----------
const inst={},arbres=ARBRES26(sol,G);for(const[n,x,y,d]of MAISONS26)inst[n]=[[x,y,TE.dalle(n),d,1,0]];for(const n in arbres)inst[n]=arbres[n];for(const o of G.objets)if(/^rocher/.test(o.n))(inst[o.n]??=[]).push([o.x,-o.z,o.y,o.cap,o.s*.55,0]);
const noms=Object.keys(inst),P=[...new Set([...noms.map(paquet),'plus_dedans_meubles'])];await dit('Maisons et arbres',.12);await la(P.map(p=>p+'.bin'));await prepare(P);
for(const[n]of MAISONS26){const a=A[n];if(a.garni&&!a.garnie){a.garnie=1;a.parts={...a.parts,meuble:[...(a.parts.meuble??[]),...garnir(a,k=>A[k])]}}await souffle()}
const K=kit({W,FOULE:R.FOULE,NIV:R.niv,uOmbre});let k=0;for(const n of noms){const pk=paquet(n);if(/^maison/.test(n)){await K.maison(pk,n,inst[n]);await K.portes(pk,n,inst[n])}else await K.peuple(pk,n,inst[n],/^rocher/.test(n)?'rochers':/^(buisson|souche)/.test(n)?'buissons':'arbres');await dit('Maisons et arbres ('+n+')',.15+.35*++k/noms.length)}
// ---------- what one bumps into, what stops a bullet ----------
await dit('Murs et marches',.52);await W.formes(...noms);const solides=[],met=(n,c,[x,y,z,d=0,s=1])=>{const a=d*Math.PI/180,e={o:c.o,x2:c.x2,nv:c.nv,mou:c.mou,x,y:z,z:-y,c:Math.cos(a),s:Math.sin(a),k:s,r:c.r*s,lo:z+c.lo*s,hi:z+c.hi*s,n,b:c.box};e.R=Math.hypot(e.r,(e.hi-e.lo)/2);solides.push(e);return e};
for(const n of noms){const c=W.octree(A[n]);if(!c)continue;for(const m of inst[n])if(Math.hypot(m[0],m[1])<130)met(n,c,m);await souffle()}
/* the shapes that bullets meet: made here, never in the middle of a fight */for(const n of noms){W.skinOf(n);await souffle()}
const brut=(n,g)=>{A[n]??={name:n,vue:null,parts:{near:[]},col:{n:0}};const f=new Float32Array((g.index?g.toNonIndexed():g).attributes.position.array),b=new T.Box3;let r=0;for(let i=0;i<f.length;i+=3){b.expandByPoint(new T.Vector3(f[i],f[i+1],f[i+2]));r=Math.max(r,Math.hypot(f[i],f[i+2]))}return{o:new Solid(f,true),r,lo:b.min.y,hi:b.max.y,box:b}};
{const c=brut('m2_lampe',new T.CylinderGeometry(.07,.09,4.1,7).translate(0,2.05,0));for(const[x,y]of TE.lampes)met('m2_lampe',c,[x,y,sol(x,-y)]);/* low walls of the ways, when there are some */G.solides.forEach(([ax,az,bx,bz,bas,ht],i)=>{const l=Math.hypot(bx-ax,bz-az);if(l<.1)return;met('m2_mur',brut('m2_mur',new T.BoxGeometry(l+.1,ht-bas,.34)),[(ax+bx)/2,-(az+bz)/2,(bas+ht)/2,Math.atan2(-(bz-az),bx-ax)*180/Math.PI])})}
// ---------- grass, ways ----------
await dit('Herbe et chemins',.62);await la(['sol_boue','sol_gravier'].flatMap(n=>['_col','_nor','_arm'].map(s=>n+s+'.webp')));
{for(const[n,x,y,d]of MAISONS26)inst[n]=[[x,y,0,d,1,0]];const mt=NAT.masque(Hh,inst,A,G.PL.routes,/^maison/,null),D=mt.image.data;/* the grass comes up to the walls, not before the doors */for(const[n,X,Y,d]of MAISONS26){const c=Math.cos(d*Math.PI/180),s=Math.sin(d*Math.PI/180);for(let i=-9;i<10;i++)for(let j=-9;j<10;j++){const x=Math.round(X)+j,y=Math.round(Y)+i,u=(x-X)*c+(y-Y)*s,v=-(x-X)*s+(y-Y)*c;if(Math.abs(u)<4.9&&v>-5.2&&v<5.4||(A[n].battants??[]).some(b=>Math.abs(u-b.x)<1.5&&Math.abs(v-b.y)<3.4))continue;const k=((448-y)*N+x+448)*4;if(D[k]<200&&G.pres(x,-y).every(q=>q.d>q.w.l/2+1))D[k]=200}}mt.needsUpdate=true}
const VOI=await VS.monte(G,{tex:(n,s,o)=>W.tex(n,!!s,o)});R.G.add(VOI.groupe);VOI.groupe.traverse(o=>{if(o.name==='talus'){/* the bank lay in the ground itself: the two fought point by point */const P=o.geometry.attributes.position,Q=o.geometry.attributes.normal;for(let i=0;i<P.count;i++){P.setXYZ(i,P.getX(i)+Q.getX(i)*.035,P.getY(i)+Q.getY(i)*.035,P.getZ(i)+Q.getZ(i)*.035)}o.material.polygonOffsetFactor=-3;o.material.polygonOffsetUnits=-24}});for(const k in VOI.mats){const m=await VOI.mats[k];if(/gravier/.test(k))m.color.setRGB(.70,.63,.52)}
R.G.traverse(habille);const edge=(x,z)=>{const[a,b]=LIM[0],[c,d]=LIM[2];return Math.max(a-x,x-c,b+z,-z-d)};
R.monte({uSol,uOmbre,uHaut,eau:TE.eau,boite:[0,0,208],pas:{value:Array.from({length:8},()=>new T.Vector4(0,-99,0,0))},solh:(x,z)=>Hh[Math.min(N-1,Math.max(0,z+448.5|0))*N+Math.min(N-1,Math.max(0,x+448.5|0))],lampes:TE.lampes.map(([x,y])=>[x,sol(x,-y),-y]),/* the lamps of the rooms */dedans:MAISONS26.flatMap(([n,x,y,d])=>{const a=d*Math.PI/180,c=Math.cos(a),s=Math.sin(a);return(A[n].lamps??[]).map(([u,v,z])=>[x+u*c-v*s,TE.dalle(n)+z-.25,-(y+u*s+v*c)])}),dome:()=>dome(R.dome()),choisis:cam=>VOI.choisis(cam.position)});
await dit('Lumière',.75);
return{id:'m2',K:CARTE,H:Hh,inst,half:80,shops:[],routes:[],dalles:[],lim:LIM,edge,sol:uSol.value,ombre:uOmbre.value,haut,/** feet: the deck of a way, a kerb, or the ground */R:{hauteur:(x,z)=>G.debout(x,z)},o:R.G,solides,gardes:[],G,VUES:TE.vues(sol,G),controle:()=>controle(G),sort(){}}}
