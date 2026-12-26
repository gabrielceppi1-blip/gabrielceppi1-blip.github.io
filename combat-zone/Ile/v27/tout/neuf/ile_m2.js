// MONTAMBRE 2 in the game: the whole island put in place of the great map. The world (monde.js) lends its tools; the ground, the ways, the waters and the far houses come from ile27.js; the crowds of true models (foule.js) come and go with the eye; the walls one bumps into are all there from the start.
import * as T from 'three';
import * as IL from './ile27.js';
import * as FO from './foule.js';
import {eau} from './eau.js';
import {kit} from './kit.js';
import {Solid} from './solide.js';
import {habille} from './air.js';
import {garnir} from './dedans.js';
import {M2,DEMI,COTE} from './m2j_base.js';
import {RN} from './rendu.js';
import {decode} from './autos_lieux.js';
import {teinte as peinte} from './autos2.js';
import {couche} from './lac.js';
const F=window.FICHIERS,N=COTE,js=b=>JSON.parse(new TextDecoder().decode(b)),pause=()=>new Promise(r=>setTimeout(r,0));
let I=null,IM=null,PAQ=null,NIV=null;
/** The coordinates in the shaders of the game were written for the first map (897 points): said once here for all of them. */
export function cadre(gl){if(!M2)return;const c=gl.getContext(),f=c.shaderSource.bind(c);c.shaderSource=(s,t)=>f(s,t.replace(/\b448\.5\b/g,'768.5').replace(/\b897\.(?!\d)/g,'1537.').replace(/\+448\.\)/g,'+768.)').replace(/448\.,390\./g,'768.,715.'))}
/** The files of models of this map: said as the others are (monde.js, files). */
export function modeles(lit){if(!M2)return[];PAQ=lit('m2_modeles.json');const L=Object.entries(PAQ.paquets).map(([n,D])=>({n,D}));L[0].D.mats=PAQ.mats;return L}
/** The ground, once: heights, pictures, ways. */
export async function sol({la,bytes}){await la(['m2_sol.bin.gz','m2_carte.json','m2_reseau.json','m2_voies.json','m2_voies.bin.gz']);I=await IL.lis(async n=>bytes(n));IM=IL.images(I);eaux2();return{H:I.H,...IM}}
/** How high the water stands, a number every two metres: lakes, river. The frozen lake is a floor. */
function eaux2(){const n=DEMI+1;NIV=new Float32Array(n*n);const met=(x,y,v)=>{const i=Math.round((DEMI-y)/2),j=Math.round((x+DEMI)/2);if(i>=0&&j>=0&&i<n&&j<n)NIV[i*n+j]=v};GEL.length=0;
 for(const l of I.carte.lacs){const c=l.contour,X=c.map(p=>p[0]),Y=c.map(p=>p[1]),b=[Math.min(...X)-4,Math.min(...Y)-4,Math.max(...X)+4,Math.max(...Y)+4];if(l.gele){GEL.push({b,c,z:l.niveau+.03});continue}for(let x=b[0]-b[0]%2;x<b[2];x+=2)for(let y=b[1]-b[1]%2;y<b[3];y+=2)if(dans(c,x,y)||c.some(p=>Math.hypot(p[0]-x,p[1]-y)<5))met(x,y,l.niveau)}
 const L=I.carte.riviere;for(let i=1;i<L.length;i++){const a=L[i-1],b=L[i],l=Math.hypot(b[0]-a[0],b[1]-a[1]);for(let t=0;t<l;t+=1.5){const k=t/l,x=a[0]+(b[0]-a[0])*k,y=a[1]+(b[1]-a[1])*k,z=a[2]+(b[2]-a[2])*k,u=-(b[1]-a[1])/l,v=(b[0]-a[0])/l;if(z<.02)continue;for(const s of[-1,1])for(let d=0;d<26;d+=1.5){const X=x+u*d*s,Y=y+v*d*s;if(d>1&&lit(X,-Y)>z+.25)break;met(X,Y,z)}}}
 couche((x,z)=>{const i=Math.round((z+DEMI)/2),j=Math.round((x+DEMI)/2);return i<0||j<0||i>=n||j>=n?0:NIV[i*n+j]})}
const GEL=[],dans=(c,x,y)=>{let k=false;for(let i=0,j=c.length-1;i<c.length;j=i++){const a=c[i],b=c[j];if(a[1]>y!==b[1]>y&&x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0])k=!k}return k},lit=(x,z)=>I.H[Math.min(N-1,Math.max(0,z+DEMI+.5|0))*N+Math.min(N-1,Math.max(0,x+DEMI+.5|0))];
/** Under somebody whose feet are at y. */
export function plancher(x,z,y){let h=I.G.debout(x,z,y??1e9);for(const g of GEL)if(x>g.b[0]&&x<g.b[2]&&-z>g.b[1]&&-z<g.b[3]&&h<g.z&&(y===undefined||y>g.z-1.2)&&dans(g.c,x,-z))h=g.z;return h}
/** The masks of the small maps, made for 897 points, laid in the middle of ours. */
export function elargit(m){if(!M2||m.H.length===N*N)return m;const n=Math.round(Math.sqrt(m.H.length)),d=(N-n)/2,H=new Float32Array(N*N);for(let i=0;i<N;i++){const a=Math.min(n-1,Math.max(0,i-d))*n;for(let j=0;j<N;j++)H[i*N+j]=m.H[a+Math.min(n-1,Math.max(0,j-d))]}m.H=H;for(const k of['sol','ombre']){const c=m[k];if(!c?.getContext)continue;const o=document.createElement('canvas'),w=o.width=o.height=Math.round(c.width*N/n),x=o.getContext('2d');x.drawImage(c,0,0,w,w);x.drawImage(c,Math.round((w-c.width)/2),Math.round((w-c.height)/2));m[k]=o}return m}
/** What one waits for before the jump. */
export const avant=()=>['m2p_objets.bin','m2p_nature.bin','m2_loin.json','m2_loin.bin.gz',...(F['m2_murs.bin']?['m2_murs.bin','m2_murs.json']:[]),'usure_a.webp','usure_b.webp'].filter(n=>F[n]);
const GROS=/^(immeuble|chateau|cargo|navire|barrage|stade|usine|hall_|hotel|grue|cheminee|mat_|phare|entrepot|maison_man)/,NATURE=/^(sapin|arbre|buisson|souche|rocher)/;
export const ILE={get I(){return I},murs:null,portes:[],charge:new Map,rate:{},temps:{},lit};
/** o: what the world lends. Gives what choose() needs. */
export async function batis(o){const{scene,W,A,DE,NAT,tex,la,bytes,uSol,uOmbre,uHaut,temps,nail,leaf,PL,octree,ouvre,avance,gl}=o,t0=performance.now(),dit=(k)=>{ILE.temps[k]=Math.round(performance.now()-t0)};
 const R=RN.fabrique(),G0=R.G,NIV_=()=>R.niv;await pause();
 // ---------- the ground, the ways, the waters
 const h=[];h.pret=I.masque;NAT.masque(h);{const f=NAT.teinte;if(!f.m2){const g=NAT.teinte=(n,x,y)=>IL.teinte27(n,x,y,f?.(n,x,y)??[1,1,1]);g.m2=1}}
 const ground=new T.MeshStandardMaterial({roughness:.96});NAT.sol(ground);const TER=IL.terrain({H:I.H,mat:ground,tranchees:I.carte.tranchees});G0.add(TER.groupe);dit('relief');avance(.12);await pause();
 const VOI=await IL.voies(I,{tex,terre:ground});G0.add(VOI.groupe);dit('voies');avance(.28);await pause();
 const EAUX=IL.eaux(I,{eau,haut:uHaut.value,temps,pluie:R.pluie});G0.add(...EAUX,...IL.champs(I));await la(['m2_loin.json','m2_loin.bin.gz']);
 const gun=async b=>new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()),LJ=js(bytes('m2_loin.json')),LOINT=IL.lointain(I,LJ,await gun(bytes('m2_loin.bin.gz'))),PONTS=IL.pontsLoin(I);G0.add(LOINT.groupe,PONTS.o,IL.panneaux(I));dit('lointain');avance(.36);await pause();
 // ---------- what one bumps into: everything, at once
 const inst=PL.inst;if(F['m2_murs.bin']){await la(['m2_murs.bin','m2_murs.json']);ILE.murs??=lisMurs(js(bytes('m2_murs.json')),bytes('m2_murs.bin'))}
 const formes={};let nb=0;const noms=Object.keys(inst).filter(n=>A[n]);let t=performance.now();for(const n of noms){let c=ILE.murs?.[n];if(c===undefined){if(!A[n].col?.n&&!window.M2_MESURE)continue;await la([DE[n]+'.bin']);await ouvre([n]);const t1=performance.now();try{c=await octree(A[n])}catch(e){console.warn('mur',n,e.message,(e.stack??'').split('\n').slice(1,4).join('<').slice(0,160),JSON.stringify(A[n].col));c=null}if(performance.now()-t1>3e3)console.warn('mur long',n,Math.round(performance.now()-t1))}else if(c)c=await murDe(c);formes[n]=c;if(c)for(const[x,y,z,d=0,s=1]of inst[n]){const a=d*Math.PI/180,e={o:c.o,x2:c.x2,nv:c.nv,mou:c.mou,x,y:z,z:-y,c:Math.cos(a),s:Math.sin(a),k:s,r:c.r*s,lo:z+c.lo*s,hi:z+c.hi*s,n,b:c.box};e.R=Math.hypot(e.r,(e.hi-e.lo)/2);if(!(e.R<400)){console.warn('mur sans mesure',n,e.r,e.lo,e.hi,s,JSON.stringify(A[n].col));continue}nail(e,true)}if(performance.now()-t>12){avance(.36+.2*++nb/60>.55?.55:.36+.2*nb/60);await pause();t=performance.now()}}
 ILE.formes=formes;dit('murs');
 for(const n of noms)if(A[n].battants?.length)for(const m of inst[n])for(const q of A[n].battants)if(A[q.m])ILE.portes.push(leaf(q,m,n));
 {A.m2_mur??={name:'m2_mur',vue:null,parts:{near:[]},col:{n:0}};for(const[ax,az,bx,bz,bas,ht]of I.G.solides){const l=Math.hypot(bx-ax,bz-az);if(l<.1||!(ht>bas))continue;const g=new T.BoxGeometry(l+.1,ht-bas,.34).toNonIndexed(),q=Math.atan2(-(bz-az),bx-ax),r=Math.hypot(l/2+.05,.17),H=(ht-bas)/2,e={o:new Solid(new Float32Array(g.attributes.position.array),true),x:(ax+bx)/2,y:(bas+ht)/2,z:(az+bz)/2,c:Math.cos(q),s:Math.sin(q),k:1,r,lo:bas,hi:ht,n:'m2_mur',b:new T.Box3(new T.Vector3(-l/2,-H,-.17),new T.Vector3(l/2,H,.17))};e.R=Math.hypot(r,H);nail(e,true)}}
 avance(.56);await pause();
 // ---------- crowds
 const K=kit({W,FOULE:R.FOULE,NIV:NIV_(),uOmbre,PEAUX:o.PEAUX}),BO=o.BOITES,om=P=>P.filter(p=>p.ombre),rang=(n,L,t)=>L.map(([x,y,z,d=0,s=1,k=0,mur])=>{const c=mur?mur:/^auto2/.test(n)?peinte(...decode(k)):/^conteneur/.test(n)?BO[Math.abs(Math.round(x*7+y*13+z*3))%7]:t&&NAT.teinte?NAT.teinte(n,x,y)??[1,1,1]:null;return[new T.Matrix4().compose(new T.Vector3(x,z,-y),new T.Quaternion().setFromAxisAngle(new T.Vector3(0,1,0),d*Math.PI/180),new T.Vector3(s,s,s)),c]});
 const lot=async(n,l)=>{const O=[];for(const p of A[n].parts[l]??[]){O.push({geo:K.geometry(p,A[n].bin),mat:await K.skin(p.m,l==='in'&&p.l!==undefined?'in':l==='meuble'&&p.k!==undefined?'meuble':'air',n),col:/^Feuilles|^Loin/.test(p.m)||/^(auto2|conteneur)/.test(n)||/enduit|crepi|platre/.test(p.m)&&l!=='in',feuille:/^Feuilles/.test(p.m),ombre:!/vitre|Vitrage/.test(p.m)});if(performance.now()-t>7){await pause();t=performance.now()}}return O},ouvr=async n=>{await la([DE[n]+'.bin']);await ouvre([n])};
 const objet=async n=>{await ouvr(n);const L=inst[n];if(NATURE.test(n)){const k=/^(sapin|arbre)/.test(n)?'arbres':/^rocher/.test(n)?'rochers':'buissons',P=await lot(n,'near'),Q=await lot(n,'far'),Z=await lot(n,'loin'),m=P.map(p=>p.geo.index.count<240?p:{...p,geo:p.feuille?FO.allege(p.geo,.36,1.62):FO.allege(p.geo,.6,1.04)}),f=Q.length?Q:m,ta=K.taille(n),V=NIV_();return[R.FOULE.ajoute({nom:n,genre:k,niv:k==='arbres'?[P,m,f,Z.length?Z:f]:k==='rochers'?[P,f]:[P,m,f],seuils:k==='arbres'?[...V.arbres.slice(0,3),2600]:k==='rochers'?[...V.rochers.slice(0,1),330]:V[k],ombres:k==='rochers'?[om(f)]:[om(m),om(f)],legere:k==='arbres'?[{geo:IL.ombreArbre27(n,ta.haut,ta.ray),mat:MOMB}]:undefined,L:rang(n,L,P.some(p=>p.col)),...ta,arbre:k!=='rochers'})]}
  const P=await lot(n,'near');if(!P.length)return[];const Q=A[n].parts.far?await lot(n,'far'):P,M=A[n].parts.moyen?await lot(n,'moyen'):Q,ta=K.taille(n),g=Math.max(1,Math.min(3.2,ta.ray*.55));return[R.FOULE.ajoute({nom:n,niv:[P,M,Q],seuils:[16*g,48*g,130*g],ombres:[om(P),om(Q)],L:rang(n,L),...ta})]},MOMB=new T.MeshLambertMaterial({side:T.DoubleSide});
 const seuilsDe=n=>GROS.test(n)?[60,140,420]:[...NIV_().maisons.slice(0,2),250],POSES={};for(const b of I.carte.bat)(POSES[b.n]??=[]).push([b.x,b.y,b.z,b.tour,1,0,b.mur]);const ETAGES={};for(const e of I.carte.etages)(ETAGES[e.n]??=[]).push([e.x,e.y,e.z,e.tour]);
 const maison=async n=>{await ouvr(n);const a=A[n],L=POSES[n];if(a.garni&&!a.garnie){const P=[...new Set(a.garni.l.map(i=>i[0]))].filter(k=>A[k]);await la([...new Set(P.map(k=>DE[k]+'.bin'))]);await ouvre(P);a.garnie=1;a.parts={...a.parts,meuble:[...(a.parts.meuble??[]),...garnir(a,k=>A[k])]}}const P=await lot(n,'near'),M=a.parts.moyen?await lot(n,'moyen'):P,Q=a.parts.far?await lot(n,'far'):M,D=a.parts.in?await lot(n,'in'):[],J=[],ta=K.taille(n),V=NIV_();for(const p of a.parts.meuble??[])J.push(p.geo?{geo:p.geo,garde:1,mat:await K.skin(p.m,'meuble',n),ombre:true}:{geo:K.geometry(p,a.bin),mat:await K.skin(p.m,p.k!==undefined?'meuble':'air',n),ombre:true});
  const E=[R.FOULE.ajoute({nom:n,niv:[P,M,Q],seuils:seuilsDe(n),ombres:[om(P),om(M)],L:rang(n,L),...ta})];if(D.length)E.push(R.FOULE.ajoute({nom:n+'_dedans',genre:'dedans',niv:[D],seuils:V.dedans,ombres:[D],L:rang(n,L),...ta}));if(J.length)E.push(R.FOULE.ajoute({nom:n+'_meubles',genre:'meubles',niv:[J],seuils:V.meubles,ombres:[J],pres:V.meubles[0]*.7,L:rang(n,L),...ta}));return E};
 const etage=async n=>{await ouvr(n);const a=A[n],J=[...await lot(n,'near'),...await lot(n,'meuble')],l=a.parts.near?.length?'near':'meuble';return[R.FOULE.ajoute({nom:n,niv:[J],seuils:[NIV_().dedans[0]*.62],ombres:[J],pres:9,L:rang(n,ETAGES[n]),...K.taille(n,l)})]};
 const mets=async(n,f)=>{const c={n,E:[],la:0};ILE.charge.set(n,c);try{c.E=await f(n);c.la=1;for(const e of c.E)for(const m of[...e.V.flat(),...e.O])habille(m);await o.peaux([n],true)}catch(e){ILE.rate[n]=String(e?.message??e).slice(0,160);console.warn('m2',n,e)}},ote=c=>{ILE.charge.delete(c.n);A[c.n].vue=undefined;R.FOULE.ote?.(c.E)};
 const OBJ=noms.filter(n=>!POSES[n]&&!ETAGES[n]);let k=0;t=performance.now();if(!window.M2_VIDE)for(const n of OBJ.sort((a,b)=>NATURE.test(b)-NATURE.test(a))){await mets(n,objet);avance(.56+.30*++k/OBJ.length)}dit('arbres et objets');await pause();
 // ---------- light
 const feux=[];for(const[n,z]of[['lampadaire_rue',5.2],['lampadaire_route',5.2],['lampadaire_square',3.2]])for(const p of inst[n]??[])feux.push([p[0],p[2]+z,-p[1]]);const dedans=[];for(const n in{...POSES,...ETAGES})for(const[x,y,z,d]of POSES[n]??ETAGES[n]){const a=d*Math.PI/180,c=Math.cos(a),s=Math.sin(a);for(const[u,v,w]of A[n]?.lamps??[])dedans.push([x+u*c-v*s,z+w-.25,-(y+u*s+v*c)])}
 R.monte({uSol,uOmbre,uHaut,eau:0,eaux:EAUX,boite:[0,0,208],ombre:105,pas:{value:Array.from({length:8},()=>new T.Vector4(0,-99,0,0))},solh:lit,lampes:[],feux,dedans,dome:()=>{scene.userData.dome=R.dome()},suit:1,choisis(cam){TER.choisis(cam);VOI.choisis(cam);PONTS.choisis(cam);LOINT.choisis(cam,n=>ILE.charge.get(n)?.la?seuilsDe(n)[2]:0)}});dit('lumière');avance(.92);await pause();
 // ---------- the houses, from the nearest to the farthest, for as long as one plays; those left far behind go
 const TOUS=[...Object.keys(POSES).filter(n=>LJ[n]&&A[n]).map(n=>({n,L:POSES[n],f:maison,r:GROS.test(n)?460:290})),...Object.keys(ETAGES).filter(n=>A[n]).map(n=>({n,L:ETAGES[n],f:etage,r:70}))],loin=(e,x,y)=>{let d=1e9;for(const p of e.L)d=Math.min(d,Math.hypot(p[0]-x,p[1]-y));return d};
 ILE.approche=async(x,z,tout=false)=>{const L=TOUS.map(e=>({e,d:loin(e,x,-z)})).sort((a,b)=>a.d-b.d);for(const{e,d}of L){const c=ILE.charge.get(e.n);if(d<e.r&&!c){t=performance.now();await mets(e.n,e.f);if(!tout)return true}else if(d>e.r*1.9+60&&c?.la)ote(c)}return false};
 ILE.TOUS=TOUS;let tourne=false;const suivi=async()=>{if(tourne||!RN.ici||window.M2_VIDE||document.hidden)return;tourne=true;try{const p=ILE.oeil??o.eye.value;/* from the plane: what lies under it */while(await ILE.approche(p.x,p.z))await pause()}finally{tourne=false}};setInterval(suivi,400);
 ILE.R=R;ILE.TER=TER;ILE.VOI=VOI;ILE.EAUX=EAUX;dit('fini');return R}
/** The walls, measured once (outils/etapes/mesure.cjs): six bytes a point in the box of the model. */
function lisMurs(J,b){const O={};for(const n in J){const e=J[n];if(!e){O[n]=null;continue}O[n]={e,b}}return O}
async function murDe({e,b,fait}){const ouvre=([p,n])=>{const q=new Uint16Array(b.buffer.slice(b.byteOffset+p,b.byteOffset+p+n*2)),f=new Float32Array(n);for(let i=0;i<n;i++)f[i]=q[i]/65535*e.s[i%3]+e.m[i%3];return f},fais=async f=>{const g=Solid.doux(f,!!e.t);for(;;){const r=g.next();if(r.done)return r.value}},v=(a)=>new T.Vector3(...a);return{o:await fais(ouvre(e.o)),x2:e.x?await fais(ouvre(e.x)):null,nv:e.nv,mou:e.mou,r:e.r,lo:e.lo,hi:e.hi,box:new T.Box3(v(e.b0),v(e.b1))}}
if(window)window.ILE2=ILE;
