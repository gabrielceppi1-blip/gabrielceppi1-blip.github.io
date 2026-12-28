// What a bullet of the player does to what it meets: each matter has its own noise, its dust, its splinters, its hole. Two pools (one draw each), nothing drawn while they sleep.
import * as T from 'three';
export const MATIERES=['pierre','metal','bois','terre','verre','mou'];
const M_=[/* the first that speaks wins */
 [/vitr|verre|glass|pare_?brise|miroir|ecran/i,4],
 [/pierre|brique|beton|carrel|carreau|crepi|enduit|platre|plafond|papier|marbre|granit|tuile|ardoise|roche|stone|brick|concrete|plaster|(^|_)rock|faience|moellon|ciment/i,0],
 [/feuil|buisson|haie|lierre|herbe|foin|paille|botte|tissu|toile|bache|coussin|canape|matelas|lit_|lit$|rideau|tapis|cuir|sac|pneu|caoutch|fleur|mousse|gazon/i,5],
 [/metal|metall|^fut|acier|tole|fer(?!m)|zinc|alu|cuivre|inox|chrome|grillage|grille|rail|conteneur|container|voiture|auto|camion|pickup|bus|tracteur|bidon|baril|citerne|silo|poteau|lampadaire|panneau|pylone|benne|wagon|train|barriere|radiateur|frigo|machine|tuyau|echafaud|helico|quad|carrosserie|peinture_v|rouille|laiton|bronze|barrel_0|steel|iron|rust/i,1],
 [/bois|planch|parquet|wood|roue|barque|kegs|barrel|poutre|palette|caisse|porte|volet|meuble|table|chaise|armoire|etagere|banc|tronc|arbre|sapin|(^|_)pin_|chene|bouleau|cloture|palissade|cagette|tonneau|buche|ecorce|escalier_b/i,2],
 [/terre|boue|sable|gravier|talus|champ|sol_(?!as|pa|be|ca)/i,3]];
const VU=new Map;/** The matter of a name (of a thing, or of one of its skins); -1 when the name says nothing. */
export function deNom(n){if(!n)return-1;let r=VU.get(n);if(r===undefined){r=-1;for(const[e,k]of M_)if(e.test(n)){r=k;break}VU.set(n,r)}return r}
/** Dust [colour, how long, how big, how fast], jet the same, splinters [how many, colours, how long they are, size, speed], sparks, hole [size, colour]. */
const E=[
 {p:[0xc8c0b2,.62,1.20,1.0],j:[0xd6cfc2,.26,.46,4.2],e:[5,[0xb9b1a4,0x9a9286,0xd0c8ba],1.2,.017,4.2],s:1,t:[1.12,1.30,1.24,1.14]},
 {p:[0x9b9a97,.26,.34,.7],j:[0xffb45a,.075,.42,.5,1],e:[0],s:7,t:[.62,1.5,1.6,1.75]},
 {p:[0xb79c74,.42,.70,.9],j:[0xc9ad80,.24,.32,3.2],e:[6,[0xc49a62,0x9a6f3e,0xe0bd86],4.2,.0105,3.8],s:0,t:[.85,1.55,1.05,.62]},
 {p:[0x86735a,.60,1.30,1.3],j:[0x6b5941,.36,.62,3.6],e:[6,[0x5b4731,0x77603f,0x463626],1,.018,3.6],s:0,t:[0,1,1,1]},
 {p:[0xdfe9ee,.30,.46,.8],j:[0xeef6fa,.20,.28,3],e:[7,[0xd8ecf2,0xf2fbff,0xa8c8d2],2.0,.012,3.4],s:0,t:[.80,2.2,2.3,2.4]},
 {p:[0x9c9a80,.42,.66,.7],j:[0x8a8a6c,.24,.34,2.4],e:[3,[0x77804f,0x8d8a63,0x5e6a3c],1.6,.013,2.2],s:0,t:[.5,1,1,1]}];
/** How much a round of each family tears away. */
const F={fusil:1,pm:.78,mitrailleuse:1.08,pistolet:.80,gros:1.30,pompe:.80,precision:1.45,verrou:1.85,lance:1};
const R=Math.random;
export function impacts({scene,puff,SO,camera,phone,clair}){const N=phone?26:72,K=phone?18:44,t1=new T.Vector3,t2=new T.Vector3,t3=new T.Vector3,q=new T.Quaternion,m=new T.Matrix4,Z=new T.Vector3(0,0,1),col=new T.Color;
 const mets=(o)=>{o.frustumCulled=false;o.count=0;o.castShadow=o.receiveShadow=false;scene.add(o);return o};
 const ecl=mets(new T.InstancedMesh(new T.TetrahedronGeometry(1),new T.MeshLambertMaterial({color:0xffffff}),N)),etc=mets(new T.InstancedMesh(new T.BoxGeometry(.0065,.0065,1).translate(0,0,-.5),new T.MeshBasicMaterial({color:new T.Color(6,3.4,1.2),transparent:true,opacity:.9,blending:T.AdditiveBlending,depthWrite:false,fog:false}),K));ecl.name='eclats impacts';ecl.setColorAt(0,col.set(1,1,1));etc.setColorAt(0,col);
 const neuf=n=>Array.from({length:n},()=>({t:0,T:1,p:new T.Vector3,v:new T.Vector3,w:new T.Vector3,s:1,l:1,c:new T.Color})),A=neuf(N),B=neuf(K);let a=0,b=0,vif=0;const _=x=>(R()*2-1)*x;
 return{/** p: where, n: the way the wall faces, d: the way of the bullet, k: the matter, f: the family, i, nb: which pellet of how many. */
 coup(p,n,d,k,f,i=0,nb=1){const e=E[k]??E[0],g=(F[f]??1),fin=nb>1&&i%2;const[c,T_,g_,v_]=e.p,up=k===3?1.5:.25;t1.copy(n).multiplyScalar(v_);t1.y+=up*(.7+.5*R());if(!fin)puff(p,t1,T_*(.85+.3*R())*Math.sqrt(g),g_*g*(nb>1?.72:1),c);
  {const[c,T_,g_,v_,feu]=e.j;if(nb<2||i%3===0){t1.copy(n).multiplyScalar(v_*Math.sqrt(g)).add(t2.set(_(.5),k===3?1.8:_(.5),_(.5)));puff(p,t1,T_,g_*g,c,feu?1:0)}}
  const dist=p.distanceTo(camera.position);if(dist<42){const[nn,C,l,s,v]=e.e,x=nb>1?(nn?1:0):Math.round(nn*(.6+.4*g)*(dist>18?.5:1));/* they leave with the wall, a little where the bullet was going */const r=d.dot(n);t3.copy(d).addScaledVector(n,-2*r).normalize();for(let j=0;j<x;j++){const o=A[a++%N];o.T=o.t=.42+.40*R();o.p.copy(p);o.v.copy(n).multiplyScalar(v*(.35+.65*R())).addScaledVector(t3,v*.35*R()).add(t2.set(_(v*.42),v*.30*R()+(k===3?1.3:.3),_(v*.42)));o.w.set(_(22),_(22),_(22));o.s=s*(.55+.9*R())*Math.sqrt(g);o.l=l*(.7+.6*R());o.c.setHex(C[R()*C.length|0]).multiplyScalar(clair?.()??1);vif=1}
   const y=k===0?(R()<.38?1+(g>1.3?3:0):0):Math.round(e.s*(nb>1?.45:.7+.45*g));for(let j=0;j<y;j++){const o=B[b++%K];o.T=o.t=.10+.20*R();o.p.copy(p);const z=7+9*R();o.v.copy(t3).multiplyScalar(z*.75).addScaledVector(n,z*.35*R()).add(t2.set(_(z*.38),_(z*.30)+1.2,_(z*.38)));o.c.setScalar(.55+.75*R());vif=1}}
  if(nb<2||i%3===0){t2.copy(p).sub(camera.position);t1.setFromMatrixColumn(camera.matrixWorld,0);SO.choc(MATIERES[k],dist,t2.dot(t1)/(dist+3),Math.abs(d.dot(n))<.42,(nb>1?.7:1)*Math.min(1.35,.75+.32*g))}},
 /** The hole: [size, r, g, b]; size 0: none. */trou:k=>E[k]?.t??E[0].t,
 image(dt){if(!vif)return;let n=0;vif=0;for(const o of A){if(o.t<=0)continue;o.t-=dt;vif=1;o.v.y-=9.8*dt;o.p.addScaledVector(o.v,dt);if(o.p.distanceTo(camera.position)<.8)continue;const u=Math.min(1,o.t/.12);q.setFromEuler(EU.set(o.w.x*o.t,o.w.y*o.t,o.w.z*o.t));ecl.setMatrixAt(n,m.compose(o.p,q,t1.set(o.s*u,o.s*.7*u,o.s*o.l*u)));ecl.setColorAt(n++,o.c)}ecl.count=n;if(n)ecl.instanceMatrix.needsUpdate=ecl.instanceColor.needsUpdate=true;
  n=0;for(const o of B){if(o.t<=0)continue;o.t-=dt;vif=1;o.v.y-=9.8*dt;o.v.multiplyScalar(Math.exp(-dt*3));o.p.addScaledVector(o.v,dt);const l=o.v.length(),z=o.p.distanceTo(camera.position);/* one that comes back at the eye would fill the sights with a white square */if(z<1.5)continue;const u=Math.max(0,o.t/o.T)*Math.min(1,(z-1.5)/1.5);q.setFromUnitVectors(Z,t1.copy(o.v).divideScalar(l||1));etc.setMatrixAt(n,m.compose(o.p,q,t1.set(.6+.6*u,.6+.6*u,Math.min(.42,l*.022))));etc.setColorAt(n++,col.copy(o.c).multiplyScalar(u))}etc.count=n;if(n)etc.instanceMatrix.needsUpdate=etc.instanceColor.needsUpdate=true},
 efface(){for(const o of A)o.t=0;for(const o of B)o.t=0;ecl.count=etc.count=0;vif=0},get vivants(){return[ecl.count,etc.count]}}}
const EU=new T.Euler;
