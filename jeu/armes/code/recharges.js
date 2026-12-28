// The reloads seen by the player, weapon by weapon: each one has its own timeline for the hands, the magazine, the moving parts, the attitude of the weapon, the look and the sounds.
// Axes of the weapon in metres: x right, y up, z back. « O » is the same frame before the weapon turns: what is fixed to the body (the belt, the elbows) lives there.
import * as T from 'three';
import {OUVRE} from './tir_main.js';
import {PAR,TOUT} from './armes_neuves.js';
import {MATIERES,cartouche as ronde,levres,compte,fenetre,coupe as coupe_,calibre,CALIBRES,FENETRES,flanc,COTE} from './munitions.js';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),ease=t=>t*t*(3-2*t),ramp=(t,a,b)=>ease(clamp((t-a)/(b-a)));
/** More shapes of the fingers, same rule as CURL in fusils.js. */
export const DOIGTS={
 mag:{f:[[16,46,28],[20,50,30],[24,52,30],[28,54,30]],p:[-6,26,-4,12,8]},
 plat:{f:[[4,10,6],[3,8,5],[5,10,6],[8,12,8]],p:[-6,-4,4,4,4]},
 paume:{f:[[24,30,18],[26,32,18],[28,34,18],[30,36,20]],p:[-10,2,4,8,6]},
 crochet:{f:[[22,74,46],[24,78,48],[28,80,48],[32,82,48]],p:[-12,22,-4,18,16]},
 tirp:{f:[[-9,8,6],[40,82,50],[42,84,50],[44,84,50]],p:[-10,38,-8,18,14]},
 pince:{f:[[34,42,20],[38,46,22],[52,62,30],[60,68,34]],p:[-34,36,-30,14,8]},
 sangle:{f:[[30,60,40],[32,62,40],[34,64,40],[36,64,40]],p:[-10,30,-4,14,10]}};
/** What differs from one weapon to the next. bas: lower edge of the magazine well; axe: way the magazine leaves (x, y, z); arm: how it is made ready again; pieces: loose parts cut from the model [name, box in cm: forward, up, right]. */
const FICHE={
 'M4A1':{bas:-.080,axe:[0,-1,.02],fam:'l',arm:'loquet',tirage:[-.024,.022,.066],pt:[-.019,-.018,-.032],cart:'556',objets:{levier:'m4_levier'},long:.085},
 'AK-47':{bas:-.036,axe:[0,-1,-.10],fam:'k',arm:'droite',bascule:1,pivot:[0,-.030,-.150],pt:[.041,.022,-.160],cart:'762',long:.095},
 'SCAR-L':{bas:-.092,axe:[0,-1,-.06],fam:'k',arm:'gauche',pt:[-.030,-.005,-.165],cart:'556',pieces:[['levier',13.4,19.2,-1.4,.4,-2.8,-1.7],['levier',13.4,19.2,-1.4,.4,1.5,2.6]],long:.075},
 'AUG A3':{bas:-.068,axe:[.02,-1,-.10],fam:'l',arm:'gauche',pt:[-.042,.014,-.112],cart:'556',objets:{levier:'ax_levier'},long:.075,T1:[-.125,.165,-.27,.20,.22,-.52]},
 'MP5':{bas:-.064,axe:[0,-1,-.14],fam:'s',arm:'claque',pt:[-.034,.026,-.200],cart:'9',objets:{levier:'kp_levier'},long:.066},
 'UMP45':{bas:-.062,axe:[0,-1,-.22],fam:'s',arm:'gauche',pt:[-.030,.036,-.232],cart:'9',pieces:[['levier',22.4,24,2.8,4.5,-3.3,-.4]],long:.085},
 'Vector':{T1:[-.085,.155,-.095,.18,.12,-.48],bas:-.140,axe:[0,-1,.36],fam:'s',arm:'gauche',pt:[-.030,-.009,-.150],cart:'9',pieces:[['levier',10.8,17.5,-1.4,-.4,-3.6,1]],long:.080},
 'M2010':{bas:-.058,axe:[0,-1,.10],fam:'h',arm:'verrou',cart:'308',knob:[.044,-.046,-.010]},
 'L96A1':{bas:-.062,axe:[0,-1,.10],fam:'h',arm:'verrou',cart:'308',knob:[.047,.001,-.006]},
 'M9':{T1:[-.075,.125,-.030,.34,.20,-.42],bas:-.110,axe:[0,-1,.30],fam:'p',arm:'glisse',cart:'9',pist:1},
 'Desert Eagle':{T1:[-.080,.135,-.035,.34,.20,-.42],bas:-.125,axe:[0,-1,.20],fam:'p',arm:'glisse',cart:'50',pist:1},
 'Magnum 357':{fam:'p',arm:'',cart:'357',objets:{potence:'revolver_potence'}},
 'M870':{fam:'c',arm:'pompe',port:[0,-.046,-.125]},
 'M1014':{fam:'c',arm:'droite',port:[0,-.042,-.112],pt:[.034,-.004,-.138],objets:{levier:'sa_levier'},long:.075},
 'M249':{bas:-.058,axe:[-.12,-1,.05],pivot:[0,.028,-.150],T1:[-.075,.085,-.17,.06,.16,-.30],fam:'m',arm:'gauche',pt:[-.044,-.010,-.058],cart:'556',objets:{couvercle:'mg_couvercle',levier:'mg_levier'},long:.10},
 'Minigun':{fam:'m',arm:'',axe:[-1,-.55,.1],T1:[-.02,.055,-.16,.12,.10,-.24],pieces:[['boite',-7.8,7.2,-6.1,-.5,-10.8,-5.1]]},...PAR('recharge')};
const CART={'556':[.0048,.045,.0125],'762':[.0056,.039,.018],'308':[.0060,.051,.020],'9':[.0049,.019,.010],'50':[.0066,.031,.013],'357':[.0059,.041,.007],...TOUT('cartouches')};
/** Smooth curve through keys [t, …]: no bump beyond a key, a stop where two keys are equal. sec: arrives at full speed (a knock). */
const pente=(a,b,c,f)=>{if(!a||!c)return 0;const d=(f(b)-f(a))/(b[0]-a[0]),e=(f(c)-f(b))/(c[0]-b[0]);return d*e<=0?0:2*d*e/(d+e)};
const seg=(K,t)=>{let i=0;while(i<K.length-2&&t>K[i+1][0])i++;return i};
function courbe(K,t,f){if(t<=K[0][0])return f(K[0]);const n=K.length;if(t>=K[n-1][0])return f(K[n-1]);const i=seg(K,t),a=K[i],b=K[i+1],h=b[0]-a[0],u=(t-a[0])/h,p=f(a),q=f(b),m=a.sec?0:pente(K[i-1],a,b,f),w=b.sec?1.7*(q-p)/h:pente(a,b,K[i+2],f),u2=u*u,u3=u2*u;return(2*u3-3*u2+1)*p+(u3-2*u2+u)*h*m+(-2*u3+3*u2)*q+(u3-u2)*h*w}
const sec=k=>(k.sec=1,k);
/** A copy of a piece with its notes kept as they are: the plain copy of three.js turns them into text, and the paint is lost. */
const jumeau=o=>{const U=[];o.traverse(m=>{U.push(m.userData);m.userData={}});const c=o.clone(true);let i=0,j=0;o.traverse(m=>{m.userData=U[i++]});c.traverse(m=>{m.userData={...U[j++]}});return c};
export function recharges({group,single,grab,own}){
 if(!own)return{jumeau,FICHE,coupe(a){for(const k of a.autour??[])a.o.add(single(k))},poigne(){},tick(){},bouge(){},coude(){}};
 // ---------- Loose parts ----------
 /** Cuts the moving parts out of the model: same vertices, two lists of triangles. */
 function coupe(a){const F=FICHE[a.n];if(COTE[a.n])a.o.add(flanc(COTE[a.n]));if(F?.objets){a.pc={};for(const k in F.objets){const o=a.pc[k]=single(F.objets[k]);a.o.add(o)}}if(F?.objet){const o=single(F.objet);a.pc={levier:o};a.o.add(o)}if(!F?.pieces)return;a.pc={};for(const m of a.core.children.slice()){const g=m.geometry,P=g.attributes.position,I=g.index.array,out={},rest=[];let n=0;
   for(let i=0;i<I.length;i+=3){let k='';for(const[name,z0,z1,y0,y1,x0,x1]of F.pieces){let ok=true;for(let j=0;j<3&&ok;j++){const v=I[i+j],x=P.getX(v)*100,y=P.getY(v)*100,z=-P.getZ(v)*100;ok=z>=z0-.05&&z<=z1+.05&&y>=y0-.05&&y<=y1+.05&&x>=x0-.05&&x<=x1+.05}if(ok){k=name;break}}if(k){(out[k]??=[]).push(I[i],I[i+1],I[i+2]);n++}else rest.push(I[i],I[i+1],I[i+2])}
   if(!n)continue;const copy=L=>{const h=new T.BufferGeometry;for(const k in g.attributes)h.setAttribute(k,g.attributes[k]);h.setIndex(L);h.boundingSphere=g.boundingSphere;return h};m.geometry=copy(rest);
   for(const k in out){if(k==='perdu')continue;const p=a.pc[k]??=(()=>{const o=new T.Group;a.o.add(o);return o})();p.add(new T.Mesh(copy(out[k]),m.material))}}}
 
 const brass=new T.MeshStandardMaterial({name:'Laiton',color:0xb08a3c,metalness:.95,roughness:.34}),copper=new T.MeshStandardMaterial({name:'Laiton rouge',color:0x9a5a34,metalness:.9,roughness:.40}),steel=new T.MeshStandardMaterial({color:0x1b1d1f,metalness:.7,roughness:.45}),red=new T.MeshStandardMaterial({color:0x7a1512,roughness:.6}),CG={};
 /** One cartridge lying along -z, its base at z=0. */
 function balle(k,vide){return ronde(k,vide)}
 const frais=o=>{group.userData.fresh?.(o);return o};
 // ---------- Shape of the magazine ----------
 const pts=o=>{const L=[],p=V();/* measured by itself, whatever the eye that carries it is doing */const pere=o.parent;o.parent=null;o.updateMatrixWorld(true);o.parent=pere;const I=o.matrixWorld.clone().invert(),M=new T.Matrix4;o.traverse(m=>{if(!m.isMesh)return;M.multiplyMatrices(I,m.matrixWorld);const q=m.geometry.attributes.position;for(let i=0;i<q.count;i++)L.push(p.fromBufferAttribute(q,i).applyMatrix4(M).clone())});return L};
 const ch=a=>a.mo??a.pc?.boite;
 function mesure(a){if(a.forme)return a.forme;const L=pts(ch(a));let y0=9,y1=-9;for(const p of L){y0=Math.min(y0,p.y);y1=Math.max(y1,p.y)}const at=(y,e=.012)=>{let a0=9,a1=-9,x0=9,x1=-9;for(const p of L)if(Math.abs(p.y-y)<e){a0=Math.min(a0,p.z);a1=Math.max(a1,p.z);x0=Math.min(x0,p.x);x1=Math.max(x1,p.x)}if(a1<a0)return e>4?{z:0,x:0,hx:.02,hz:.02}:at(y,e*1.8);return{z:(a0+a1)/2,x:(x0+x1)/2,hx:(x1-x0)/2,hz:(a1-a0)/2}};return a.forme={y0,y1,at}}
 /** The first cartridges, at the lips. */
 function garnis(a,F){if(a.garni||!F.cart||a.n==='M249'||a.n==='M9')return;const f=mesure(a),k=calibre(a),c=f.at(f.y1-.012),[r,l,b]=CALIBRES[k],d=!F.pist&&k!=='127',g=a.garni=levres(k,d,F.fam==='k'?.10:F.pist?-.06:0);g.scale.setScalar(Math.min(1,c.hz*1.96/(l+b),(c.hx*1.9)/(r*(d?3:2))));g.position.set(c.x,f.y1-r*.30,c.z);a.mo.add(g);frais(g);g.visible=false}
 /** The window of the magazine, once, on its true shape. */
 function vitre(a){const F=FICHE[a.n],W=FENETRES[a.n];if(a.fen!==undefined||!a.mo||a.obus)return;a.fen=null;if(!W||F?.bas===undefined)return;const f=mesure(a),C=coupe_(a.mo),k=calibre(a),haut=F.pist?f.y1-.028:Math.min(F.bas-.010,f.y1-.026),bas=f.y0+(F.pist?.016:.020);if(haut-bas<.03)return;const w=a.fen=fenetre({at:y=>C(y,W[0]/2,W[1])??f.at(y,.006),haut,bas,sommet:f.y1,r:CALIBRES[k][0],double:!F.pist||a.size>12,sorte:CALIBRES[k][4],balle:CALIBRES[k][5]||'cuivre',large:W[0],dec:W[1],trous:W[2]??0});a.mo.add(w.o);frais(w.o)}
 // ---------- Places of the hands ----------
 const clef=a=>JSON.stringify(a.set)+a.size;
 function prises(a){if(a.rk)return a.rk;const k=clef(a),F=FICHE[a.n],K=a.rk={k,F,left:a.left,right:a.right};
  autres(a,K,F);
  if(a.mo&&a.n!=='M249'){garnis(a,F);const f=mesure(a),sy=a.mo.scale.y,sx=a.mo.scale.x,y0=f.y0*sy,g=F.pist?y0+.014:Math.max(y0+.030,Math.min((y0+F.bas)/2,F.bas-.035)),c=f.at(clamp(g/sy,f.y0+.005,f.y1-.02));K.c=c;K.y0=y0;K.g=g;
   if(F.pist)K.mag=grab(-1,V(c.x,y0-.002,c.z-.004),V(.42,.30,-.86),V(.42,.90,.10),.022,'pince');
   else if(a.hand2)K.mag=grab(-1,V(c.x-c.hx*sx,y0+.012,c.z+.012),V(.34,.34,-.88),V(.86,.50,.05),.020,'mag');
   else K.mag=grab(-1,V(c.x-c.hx*sx,g,c.z+.010),V(.20,.24,-.95),V(1,.04,.10),.018,'mag');
   const b=f.at(f.y0+.006);K.claque=grab(-1,V(b.x,y0,b.z+.012),V(.50,.10,-.86),V(.10,1,.05),.020,'plat')}
  if(F.arm==='loquet')K.tirage=grab(-1,V(...(F.tirage??[-.024,.034,.098])),V(.66,.02,-.75),V(.44,-.89,-.05),.020,'crochet');
  if(F.pt){const[x,y,z]=F.pt;K.pt=F.arm==='droite'?grab(-1,V(x+.016,y-.046,z-.004),V(.10,.97,-.20),V(-.25,.16,.95),.024,'crochet'):F.arm==='loquet'?grab(-1,V(x-.012,y-.026,z+.020),V(.12,.02,-1),V(1,-.10,.05),.018,'plat'):F.arm==='claque'?grab(-1,V(x,y,z+.022),V(.38,.30,-.88),V(.92,-.30,-.10),.022,'crochet'):grab(-1,V(x+.004,y,z+.026),V(.30,.22,-.93),V(.95,-.15,-.25),.026,'crochet')}
  return K}
 /** Places of the weapons that take no plain magazine. */
 function autres(a,K,F){
  if(a.hand2){const[x,y,z]=F.knob;const f=V(-.22,.30,-.93).normalize(),n=V(-.93,.22,.05).normalize();K.knob=grab(1,V(x,y,z).addScaledVector(f,-.046).addScaledVector(n,-.022).addScaledVector(V().crossVectors(f,n),-.018),f,n,.020,'pince')}
  if(a.slide)K.glisse=grab(-1,V(-.010,.020,.040),V(.62,.02,-.78),V(.42,-.90,.05),.020,'sangle');
  if(F.port){const f=V(.26,.34,-.90).normalize(),[x,y,z]=F.port;const n=V(.16,.90,.34).normalize();K.port=grab(-1,V(x,y,z).addScaledVector(f,-.052).addScaledVector(n,-.020).addScaledVector(V().crossVectors(n,f),-.024),f,n,.020,'pince')}
  if(a.n==='Magnum 357'){K.baril=grab(-1,V(-.024,.010,-.012),V(.30,.45,-.84),V(.95,.10,.2),.016,'mag');K.tige=grab(-1,V(-.050,-.006,-.070),V(.55,.45,-.70),V(-.25,.25,.93),.026,'plat');const f=V(.30,.40,-.86).normalize(),n=V(.62,.72,.28).normalize();K.six=grab(-1,V(-.047,-.0087,.018).addScaledVector(f,-.050).addScaledVector(n,-.022).addScaledVector(V().crossVectors(n,f),-.030),f,n,.020,'pince')}
  if(a.n==='M249'){const f=mesure(a);K.c=f.at((f.y0+f.y1)/2);K.mag=grab(-1,V(-.044,-.130,-.095),V(.25,.18,-.95),V(.97,.2,.1),.020,'mag');K.claque=K.mag;K.couv=grab(-1,V(-.034,.036,.060),V(.72,.10,-.68),V(.55,-.83,0),.024,'sangle');K.tape=grab(-1,V(.0,.064,.060),V(.62,-.05,-.78),V(.10,-1,0),.020,'plat');K.bande=grab(-1,V(-.062,.010,-.080),V(.52,.12,-.85),V(.60,.75,0),.022,'pince')}
  if(a.n==='Minigun'){const f=mesure(a);K.c=f.at((f.y0+f.y1)/2);K.mag=grab(-1,V(-.106,-.030,.010),V(.12,.30,-.95),V(.96,-.05,.1),.020,'mag');K.claque=grab(-1,V(-.108,-.030,.010),V(.10,.30,-.95),V(1,0,.1),.018,'plat')}}
 // ---------- Attitude ----------
 const PIV=V(0,-.05,-.03),B=new T.Matrix4,Bi=new T.Matrix4,Bq=new T.Quaternion,Biq=new T.Quaternion,E=new T.Euler,m=new T.Matrix4,m2=new T.Matrix4,q=new T.Quaternion,q2=new T.Quaternion,p=V(),p2=V(),un=V(1,1,1);
 const corps=[0,0,0,0,0,0],oeil=[0,0,0];
 function pose(c){Bq.setFromEuler(E.set(c[3],c[4],c[5],'YXZ'));p.copy(PIV).applyQuaternion(Bq);B.compose(p2.set(c[0]+PIV.x-p.x,c[1]+PIV.y-p.y,c[2]+PIV.z-p.z),Bq,un);Bi.copy(B).invert();Biq.copy(Bq).invert()}
 /** Where a hand must be for one key. d: pulled along the magazine well, r: swung around its front lug, dz: slid back. */
 const G0={w:V(),q:new T.Quaternion,c:''};
 function place(a,K,k,out){const o=k[2]??{},g=typeof k[1]==='string'?K[k[1]]??ceinture(k[1]):k[1];out.w.copy(g.w);out.q.copy(g.q);out.c=o.c??g.c;if(g.O){out.w.applyMatrix4(Bi);out.q.premultiply(Biq);return out}
  if(o.r){const L=V(...K.F.pivot??[0,-.010,-.165]);q.setFromAxisAngle(p.set(1,0,0),o.r);out.w.sub(L).applyQuaternion(q).add(L);out.q.premultiply(q)}
  if(o.t&&!a.droit){const k=V(...K.F.knob),n=k.clone().applyAxisAngle(p.set(0,0,1),o.t);out.w.sub(k);q.setFromAxisAngle(p.set(0,0,1),o.t*.35);out.w.applyQuaternion(q).add(n);out.q.premultiply(q)}if(o.b){const L=V(-.052,-.016,0);q.setFromAxisAngle(p.set(0,0,1),o.b);out.w.sub(L).applyQuaternion(q).add(L)}
  if(o.d)out.w.addScaledVector(p.set(...K.F.axe).normalize(),o.d);if(o.x)out.w.x+=o.x;if(o.y)out.w.y+=o.y;if(o.z)out.w.z+=o.z;return out}
 const BELT={},MAILLON=MATIERES.maillon;
 /** Places fixed to the body. */
 function ceinture(n){return BELT[n]??=Object.assign({bas:grab(-1,V(-.20,-.46,-.02),V(.20,.35,-.92),V(.95,.10,.2),.02,'mag'),basd:grab(1,V(.10,-.50,.02),V(-.1,.35,-.93),V(-.95,.1,.2),.02,'mag'),large:grab(-1,V(-.30,-.40,-.06),V(.30,.30,-.90),V(.80,.55,.1),.02,'mag')}[n]??grab(-1,V(-.20,-.46,-.02),V(.20,.35,-.92),V(.95,.10,.2),.02,'mag'),{O:1})}
 const kP=[0,1,2,3].map(()=>({w:V(),q:new T.Quaternion,c:''}));
 /** The hand along its keys. */
 function suit(a,K,L,t,h){const i=seg(L,t),n=L.length,A=[L[i-1],L[i],L[i+1],L[i+2]],P=A.map((k,j)=>k&&place(a,K,k,kP[j])),D=A.map((k,j)=>k&&Object.assign([k[0],P[j].w.x,P[j].w.y,P[j].w.z,j],k.sec?{sec:1}:0)).filter(Boolean),f=c=>courbe(D,t,k=>k[c]);const k=clamp((t-L[i][0])/(L[i+1][0]-L[i][0])),kk=L[i+1].sec?k*k:ease(k);h.w.set(f(1),f(2),f(3));h.q.copy(P[1].q).slerp(P[2].q,kk);h.a=P[1].c;h.b=P[2].c;h.k=kk;return h}
 // ---------- Timelines ----------
 /** B: attitude [t, x, y, z, up, left, lean]. L, R: hands. P: parts. S: sounds. C: knocks [t, x, y, z, up, left, lean]. O: the look. mag: when the old one leaves the hand or falls, when the new one is there. */
 const TL={};
 function ligne(a,vide){const K=prises(a),id=a.n+vide+K.k;if(TL[id])return TL[id];const F=K.F,l=F.fam;let t;
  if(a.mo&&a.n!=='M249'&&!F.pist)t=fusil(a,K,F,vide);else if(F.pist)t=pistolet(a,K,F,vide);else t=a.dr?barillet(a,K,F):a.n==='M249'?bande(a,K,F,vide):a.spin?boite(a,K,F):{B:[rest(0),rest(1)],L:[[0,'left'],[1,'left']],P:{},S:[],C:[]};
  return TL[id]=t}
 const rest=t=>[t,0,0,0,0,0,0];
 function fusil(a,K,F,vide){const h=F.long??.08,l=F.fam,D=.30;const T1=F.T1??[-.085,.098,-.045,.20,.14,-.50],mv=(o,t,...d)=>[t,...o.map((v,i)=>v+(d[i]??0))];
  if(!vide){const o=F.bascule;return{B:[rest(0),mv(T1,.15),mv(T1,.30,.004,-.006,.004,.02,.0,.05),mv(T1,.50,0,.004,0,-.02,.02,.03),mv(T1,.68),mv(T1,.80,.004,.002),rest(1)],
    L:[[0,'left'],[.11,'mag'],[.155,'mag'],...o?[[.21,'mag',{r:.42,d:.004}],[.30,'mag',{r:.55,d:.14,x:-.02}]]:[[.20,'mag',{d:.035}],[.29,'mag',{d:.17,x:-.02}]],[.38,'bas'],[.44,'bas'],[.555,'mag',{d:.115,x:-.012,z:.012,r:o?.50:.10}],...o?[[.62,'mag',{d:.012,r:.46}],[.655,'mag',{d:.004,r:.42}],sec([.70,'mag'])]:[[.62,'mag',{d:.055}],sec([.675,'mag'])],[.74,'mag'],...o?[]:[[.785,'claque',{d:.045}],sec([.82,'claque'])],[.86,o?'mag':'claque'],[1,'left']],
    P:{},S:[[.13,'poignee'],[.165,'sort'],[.40,'etui'],[.60,'touche'],[o?.695:.67,'entre'],...o?[]:[[.815,'claque']],[.95,'garde']],C:[[.16,0,-.002,0,-.010,0,.01],[o?.70:.675,0,.007,.002,.030,.004,-.025],...o?[]:[[.82,0,.009,0,.035,0,.0]]],mag:{main:.14,neuf:.41,fin:o?.70:.675}}}
  const arm=armer(a,K,F,.665,.93,h),o=F.bascule;
  return{B:[rest(0),mv(T1,.09,.01,0,0,.06,-.06,.62),mv(T1,.15,.0,.01,0,.02,0,-.12),mv(T1,.30),mv(T1,.44,0,.004,0,-.02,.02,.03),mv(T1,.52),mv(T1,.60,.003,.002),...arm.B,rest(1)],
   L:[[0,'left'],...o?[[.07,'mag'],[.10,'mag'],[.145,'mag',{r:.42,d:.004}],[.215,'mag',{r:.55,d:.16,x:-.03}]]:[[.10,'left',{x:-.03,y:-.05,z:.05,c:'ouvert'}]],[o?.29:.23,'bas'],[o?.33:.27,'bas'],[.40,'mag',{d:.115,x:-.012,z:.012,r:o?.50:.10}],...o?[[.45,'mag',{d:.012,r:.46}],[.475,'mag',{d:.004,r:.42}],sec([.515,'mag'])]:[[.445,'mag',{d:.055}],sec([.485,'mag'])],[.53,'mag'],...o?[]:[[.565,'claque',{d:.045}],sec([.595,'claque'])],[.62,o?'mag':'claque'],...arm.L,[1,'left']],
   R:arm.R,P:arm.P,S:[...o?[[.095,'sort']]:[[.075,'sort']],[.25,'etui'],[.435,'touche'],[o?.51:.48,'entre'],...o?[]:[[.59,'claque']],...arm.S,[.965,'garde']],C:[[o?.515:.485,0,.007,.002,.030,.004,-.025],...o?[]:[[.595,0,.009,0,.035,0,0]],...arm.C],mag:{...o?{main:.09}:{chute:.085},neuf:.29,fin:o?.515:.485}}}
 /** Making the weapon ready between two moments: its own gesture. */
 function armer(a,K,F,s,e,h,w=F.arm){const at=k=>s+(e-s)*k;
  if(w==='tirage')return{B:[[at(.32),-.035,-.05,-.235,.10,.15,-.30],[at(.60),-.035,-.055,-.215,.15,.16,-.32],[at(.82),-.035,-.05,-.235,.10,.15,-.30]],L:[[at(.36),'tirage'],[at(.43),'tirage'],[at(.62),'tirage',{z:.070}],[at(.66),'tirage',{z:.071}],[at(.78),'tirage',{z:.09,x:-.06,y:.01,c:'ouvert'}]],P:{levier:[[at(.43),0],[at(.62),.070],[at(.66),.070],sec([at(.72),0])]},S:[[at(.52),'tire'],[at(.72),'culasse']],C:[[at(.62),0,-.002,.006,-.01,0,0],[at(.72),0,.002,-.010,.020,0,0]]};
  if(w==='loquet')return{B:[[at(.35),-.04,.055,-.01,.16,.10,-.34],[at(.75),-.035,.05,0,.15,.08,-.28]],L:[[at(.40),'pt',{x:-.045}],sec([at(.55),'pt',{x:.002}]),[at(.72),'pt']],P:{levier:[[0,0],[1,0]]},S:[[at(.55),'culasse']],C:[[at(.55),.008,.002,.004,.012,-.02,.03],[at(.60),0,0,.008,.012,0,0]]};
  if(w==='droite'){const b=a.shell?[-.03,.075,-.05,.14,-.06,.50]:[-.045,.115,-.05,.16,-.10,.55];return{B:[[at(.28),...b],[at(.55),b[0],b[1],b[2]+.018,b[3]+.03,b[4],b[5]+.03],[at(.80),...b]],L:[[at(.10),'bas'],[at(.34),'pt',{z:-.012}],[at(.42),'pt'],[at(.62),'pt',{z:h}],[at(.67),'pt',{z:h+.004}],[at(.80),'pt',{z:h+.03,y:-.05,x:.02,c:'ouvert'}],[at(1.05),'bas']],P:{[a.bo?'bolt':'levier']:[[at(.42),0],[at(.62),h],[at(.67),h],sec([at(.73),0])]},S:[[at(.55),'tire'],[at(.73),'culasse']],C:[[at(.62),0,-.002,.006,-.01,0,.01],[at(.73),0,.002,-.010,.020,0,-.02]]}}
  if(w==='gauche'||w==='claque'){const b=[-.045,.05,-.01,.10,.02,-.30];return{B:[[at(.30),...b],[at(.58),b[0],b[1]-.004,b[2]+.016,b[3]+.05,b[4]+.02,b[5]-.03],[at(.80),...b]],L:[[at(.34),'pt',{z:-.012,x:-.012}],[at(.42),'pt'],[at(.62),'pt',{z:h}],[at(.67),'pt',{z:h+.003}],[at(.80),'pt',{z:h+.02,x:-.05,c:'ouvert'}]],P:{levier:[[at(.42),0],[at(.62),h],[at(.67),h],sec([at(.73),0])]},S:[[at(.55),'tire'],[at(.73),'culasse']],C:[[at(.62),0,-.002,.006,-.01,0,0],[at(.73),0,.002,-.010,.020,0,-.015]]}}
  if(w==='verrou'){const v=verrou(.46,at);return{...v,B:[[at(.10),-.02,.045,-.01,.06,.02,.10],[at(.46),-.02,.043,.004,.09,.02,.15],[at(.78),-.02,.045,-.01,.05,.02,.08]],L:[[at(.12),'left']]}}
  if(w==='pompe')return{B:[[at(.3),-.02,.04,0,.10,.04,-.10],[at(.7),-.02,.04,.01,.13,.04,-.12]],L:[[at(.28),'left'],[at(.50),'left',{z:.085}],[at(.56),'left',{z:.085}],sec([at(.72),'left'])],P:{pump:[[at(.28),0],[at(.50),.085],[at(.56),.085],sec([at(.72),0])]},S:[[at(.42),'pompe_ar'],[at(.70),'pompe_av']],C:[[at(.50),0,0,.008,.012,0,0],[at(.72),0,0,-.010,.02,0,0]]};
  if(w==='glisse')return{B:[[at(.3),-.045,.0,-.10,.10,.12,-.30],[at(.58),-.045,-.004,-.085,.14,.12,-.32],[at(.75),-.045,.0,-.10,.10,.12,-.30]],L:[[at(.34),'glisse'],[at(.42),'glisse'],[at(.58),'glisse',{z:.030}],[at(.62),'glisse',{z:.031}],[at(.74),'glisse',{z:.05,y:.02,x:-.04,c:'ouvert'}]],P:{slide:[[at(.42),0],[at(.58),.030],[at(.62),.030],sec([at(.67),0])]},S:[[at(.50),'tire'],[at(.67),'culasse']],C:[[at(.67),0,.002,-.006,.04,0,0]]};
  return{B:[],L:[],P:{},S:[],C:[]}}
 /** The bolt: up, back, forward, down. m: from the time of the gesture to that of the line, e: when it is all the way back. */
 function verrou(e,m){const k=o=>({t:.95,...o});return{R:[[m(0),'right'],[m(e*.30),'knob'],[m(e*.38),'knob'],[m(e*.62),'knob',k()],[m(e),'knob',k({z:.075})],[m(e+.04),'knob',k({z:.076})],sec([m(e+.20),'knob',k()]),[m(e+.30),'knob'],[m(e+.34),'knob'],[m(Math.min(1,e+.52)),'right']],
  P:{tourne:[[m(e*.38),0],[m(e*.62),.95],[m(e+.21),.95],[m(e+.30),0]],bolt:[[m(e*.62),0],[m(e),.075],[m(e+.04),.075],sec([m(e+.20),0])]},S:[[m(e*.45),'verrou_ouvre'],[m(e*.92),'verrou_ar'],[m(e+.18),'verrou_av'],[m(e+.29),'verrou_ferme']],C:[[m(e),0,-.001,.006,-.008,0,.006],[m(e+.20),0,.001,-.006,.010,0,-.006]]}}
 function barillet(a,K,F){const o=1.5;return{B:[rest(0),[.10,-.085,.055,-.08,.14,.16,-.22],[.19,-.085,.060,-.08,.55,.14,-.10],[.27,-.085,.058,-.08,.90,.10,-.06],[.33,-.085,.055,-.08,.86,.10,-.06],[.46,-.080,.035,-.10,-.30,.20,-.20],[.68,-.080,.033,-.10,-.28,.20,-.18],[.77,-.075,.04,-.08,.06,.14,-.30],[.84,-.055,.075,-.03,.16,.05,.22],[.90,-.03,.035,-.01,.06,.02,.04],rest(1)],
   L:[[0,'left'],[.085,'baril'],[.11,'baril'],[.18,'baril',{x:-.040,y:-.006,c:'plat'}],[.235,'tige',{z:-.035}],sec([.27,'tige']),[.30,'tige'],[.40,'bas'],[.45,'bas'],[.54,'six',{z:.085,y:-.045,x:-.03}],[.595,'six',{z:.046}],[.645,'six'],[.68,'six'],[.74,'six',{z:.06,y:-.04,c:'ouvert'}],[.80,'bas'],[1,'left']],
   P:{ouvre:[[.095,0],[.165,o],[.80,o],sec([.845,0])]},S:[[.10,'bar_ouvre'],[.265,'douilles'],[.42,'etui'],[.625,'bar_entre'],[.835,'bar_ferme'],[.955,'garde']],C:[[.27,0,-.004,.006,.03,0,0],[.645,0,0,-.006,.02,0,0],[.845,.004,0,0,.01,.01,-.05]],six:{tombe:.272,neuf:.42,plein:.645,lache:.69}}}
 function bande(a,K,F,vide){const T1=F.T1,mv=(o,t,...d)=>[t,...o.map((v,i)=>v+(d[i]??0))],O=-.95;const E=vide?armer(a,K,F,.80,.985,.10):null,x=vide?.90:1;const q_=t=>t*x;
  return{E:[.02,.80,-.40,-.34,.24],B:[rest(0),mv(T1,q_(.08)),mv(T1,q_(.16),0,-.01,0,.02,0,.03),mv(T1,q_(.30),0,.012,0,-.02,0,-.06),mv(T1,q_(.50),0,.012,0,-.02,0,-.06),mv(T1,q_(.62)),mv(T1,q_(.74),0,-.004),mv(T1,q_(.84)),...E?E.B:[],rest(1)],
   L:[[0,'left'],[q_(.06),'couv'],[q_(.085),'couv'],[q_(.15),'couv',{r:O}],[q_(.17),'couv',{r:O}],[q_(.24),'mag'],[q_(.265),'mag'],[q_(.34),'mag',{d:.20,x:-.03}],[q_(.41),'large'],[q_(.46),'large'],[q_(.545),'mag',{d:.10,x:-.012}],sec([q_(.59),'mag']),[q_(.615),'mag'],[q_(.66),'bande',{b:2.7}],[q_(.68),'bande',{b:2.7}],[q_(.75),'bande'],[q_(.77),'bande'],[q_(.83),'couv',{r:O}],[q_(.845),'couv',{r:O}],sec([q_(.885),'tape']),[q_(.90),'tape'],...E?E.L.slice(1):[],[1,'left']],
   P:{couvercle:[[q_(.085),0],[q_(.15),O],[q_(.845),O],sec([q_(.885),0])],belt:[[0,0],[q_(.20),0],[q_(.262),2.7],[q_(.68),2.7],[q_(.75),0]],...E?E.P:{}},S:[[q_(.09),'couvre'],[q_(.255),'sort'],[q_(.42),'etui'],[q_(.585),'entre'],[q_(.70),'bande'],[q_(.88),'couvercle'],...E?E.S:[],[.975,'garde']],C:[[q_(.59),0,.006,0,.02,0,-.02],[q_(.885),0,-.010,0,-.03,0,0],...E?E.C:[]],mag:{main:q_(.262),neuf:q_(.44),fin:q_(.59)}}}
 function boite(a,K,F){const T1=F.T1,mv=(o,t,...d)=>[t,...o.map((v,i)=>v+(d[i]??0))];return{B:[rest(0),mv(T1,.12),mv(T1,.24,.01,0,0,0,0,.03),mv(T1,.50,0,.006,0,.02),mv(T1,.70),mv(T1,.86),rest(1)],
   L:[[0,'left'],[.10,'mag'],[.13,'mag'],[.18,'mag',{d:.025}],[.28,'mag',{d:.17,y:-.05}],[.38,'large'],[.45,'large'],[.58,'mag',{d:.13,y:-.02}],[.66,'mag',{d:.03}],sec([.70,'mag']),[.73,'mag'],[.78,'claque',{x:-.05}],sec([.81,'claque']),[.85,'claque'],[1,'left']],
   P:{},S:[[.14,'verrou_ouvre'],[.17,'sort'],[.40,'etui'],[.64,'touche'],[.695,'entre'],[.805,'couvercle'],[.96,'garde']],C:[[.70,.008,0,0,.004,-.02,.02],[.81,.008,0,0,.004,-.02,.02]],mag:{main:.13,neuf:.42,fin:.70}}}
 function pistolet(a,K,F,vide){const T1=F.T1,mv=(o,t,...d)=>[t,...o.map((v,i)=>v+(d[i]??0))],n=vide?[.12,.36,.45,.53,.60]:[.16,.44,.54,.64,.72];
  return{B:[rest(0),mv(T1,n[0],0,.01,0,.10,-.05,.10),mv(T1,n[1]),mv(T1,n[3]),mv(T1,n[4],0,-.004),...vide?[mv(T1,.70,.02,-.01,0,-.14,-.12,.16),mv(T1,.82,.02,-.01,0,-.12,-.12,.16)]:[],rest(1)],
   L:[[0,'left'],[n[0]*.8,'left',{x:-.05,y:-.05,c:'ouvert'}],[n[0]+.10,'bas'],[n[0]+.14,'bas'],[n[1],'mag',{d:.13}],[n[2],'mag',{d:.075}],sec([n[3],'mag',{c:'paume'}]),[n[4],'mag',{c:'paume'}],[vide?.76:.92,'left',{x:-.02,y:-.01,c:'ouvert'}],[1,'left']],
   P:{slide:vide?[[0,.030],[.775,.030],sec([.80,0])]:[[0,0],[1,0]]},S:[[n[0]*.7,'sort'],[n[0]+.12,'etui'],[n[2],'touche'],[n[3]-.004,'entre'],...vide?[[.785,'culasse']]:[],[.95,'garde']],C:[[n[3],0,.010,0,.05,0,0],...vide?[[.80,0,.002,-.006,.045,0,.01]]:[]],mag:{chute:n[0]*.75,neuf:n[0]+.13,fin:n[3]}}}
 /** A longer or wider magazine grows below the weapon only: the top must still go in. */
 function allonge(a){const o=a.mo,F=FICHE[a.n];if(!o||a.obus||F?.bas===undefined||a.n==='M249')return;const x=o.scale.x,y=o.scale.y,k=x+'_'+y;o.scale.set(1,1,1);if(o.userData.k===k&&!a.twin)return;o.userData.k=k;a.forme=a.rk=null;if(a.garni){o.remove(a.garni);a.garni=null}const b=F.bas,C=x>1.01?mesure(a).at(b-.06).x:0;a.forme=null;
  for(const m of o.children){if(!m.isMesh)continue;const g=m.userData.g??=m.geometry;if(k==='1_1'){m.geometry=g;continue}const L=m.userData.L??={};m.geometry=L[k]??=(()=>{const h=g.clone(),P=h.attributes.position;for(let i=0;i<P.count;i++){const v=P.getY(i),u=ease(clamp((b-.004-v)/.030));if(v<b)P.setY(i,b+(v-b)*y*(y>1?1.12:1));P.setX(i,C+(P.getX(i)-C)*(1+(x-1)*u))}h.computeBoundingSphere();h.computeBoundingBox();return h})()}const c=a.twin&&a.pairs.find(k=>k[0]===o)?.[1];if(c)o.children.forEach((m,i)=>{if(m.isMesh&&c.children[i]?.isMesh)c.children[i].geometry=m.geometry})}
 /** The trigger hand, closer to a thick grip. */
 const MAIN={'M4A1':[.011,.003],'SCAR-L':[.003,.001],'AUG A3':[.008,.003],'MP5':[.008,.003],'M2010':[.013,.004],'M1014':[.008,.002],'M249':[.015,.005],'L96A1':[.002,.001],'M9':[.004,.002],'Desert Eagle':[.011,.003],'M870':[.006,.002],...PAR('main')};
 function poigne(a){a.rk=null;vitre(a);allonge(a);if(a.right.ok)return;if(a.small){a.right.c='tirp';if(a.two)a.left.c='tirp'}if(a.spin){a.right.c=a.rightPull.c='poing';a.left=grab(-1,V(-.012,.133,-.138),V(.42,-.12,-.90),V(-.05,-.96,-.25),.016,'poing')}a.right.ok=1;const m=MAIN[a.n];if(!m)return;for(const[h,s]of[[a.right,1],[a.rightPull,1],...a.two?[[a.left,-1],[a.leftPull,-1]]:[]])h.w=h.w.clone().add(p.set(m[1]*s,0,-m[0]))}
 // ---------- Every picture ----------
 const POMPE=[[.36,'pompe_ar'],[.68,'pompe_av']],SON=[];let act=null,fin=null,geste=null,av=-1,avb=-1,arme=null;const vues=new Set;
 const vis=(o,v)=>{if(o)o.visible=v},mat=(h,o)=>o.compose(h.w,h.q,un);
 function secousses(C,t,T_,c){for(const k of C){const s=(t-k[0])*T_;if(s<=0||s>.6)continue;const e=Math.exp(-s*13)*Math.sin(s*34)*1.9;for(let j=0;j<6;j++)c[j]+=k[j+1]*e}}
 const sons=(L,a,t0,t)=>{for(const[e,n]of L??[])if(t0<e&&t>=e)SON.push([n,FICHE[a.n].fam,a.n])};
 /** Where everything is now, kept in the frame of the body: what follows starts from there. */
 const prend=h=>({w:h.w.clone().applyMatrix4(B),q:h.q.clone().premultiply(Bq),a:h.a,b:h.b,k:h.k,c:h.k>.5?h.b:h.a,O:1});
 const garde=(a,l,r)=>{fin={t:0,c:corps.slice(),l:prend(l),r:{...prend(r),w:r.w.clone(),q:r.q.clone(),O:0},P:{...etats},K:act?.kr&&[act.kr,act.kl],creux:l.w.x>.012?.13:0,nu:!!act?.nu};const o=ch(a);if(o&&!a.two&&act&&(!o.visible||o.position.lengthSq()>1e-8))fin.m=o.visible?{p:o.position.clone().applyMatrix4(B),q:o.quaternion.clone().premultiply(Bq)}:{p:V(...prises(a).F.axe??[0,-1,0]).normalize().multiplyScalar(.30).applyMatrix4(B),q:Bq.clone()}};
 /** One moving part to its place; what is open is remembered, so that an interrupted gesture closes it again. */
 let etats={};const part=(a,k,v)=>{etats[k]=v;if(k==='slide')a.so.position.z=v;else if(k==='bolt')a.bo.position.z=v;else if(k==='tourne')a.bo.rotation.z=a.droit?0:v;else if(k==='pump')a.po.position.z=v;else if(k==='couvercle')couvercle(a,v);else if(k==='ouvre'){a.ouvert=v;barre(a)}else if(k==='belt'){if(a.belt)a.belt.rotation.z=v}else if(a.pc?.[k])a.pc[k].position.z=v};
 function tick(a,s,l,r){corps.fill(0);oeil.fill(0);
  if(!a||a.obus){if(arme&&arme!==a)range(arme);act=fin=geste=null;av=avb=-1;arme=a;pose(corps);if(a&&s.swap>0)leve(a,s,l);return}
  const dt=s.dt??1/60,T_=s.T??a.load*(s.empty?1.2:1),t=s.busy?-1:s.reload,K=prises(a);
  if(arme!==a){if(arme)range(arme);arme=a;act=fin=geste=null;av=avb=-1;if(s.swap>.5&&!vues.has(a.n)){vues.add(a.n);geste={t:-.12,T:a.hand2?1.15:K.F.fam==='m'?1.3:.95,tl:sortie(a,K)}}}
  if(t>=0){geste=null;const neuf=!act||t<av-.3&&!a.shell;if(neuf){if(act)nettoie(a);act={n:s.n??0,vide:!!s.empty,s:0,tour:0,de:fin,avs:t>.1?t:-1};fin=null;av=-1;prepare(a)}else if(t<av-.3){act.tour++;av=-1}act.s+=dt;
   if(a.two)paire(a,s,t,T_,l,r);else if(a.shell)cartouche(a,s,t,T_,K,l,r);else{const tl=act.tl??=ligne(a,act.vide);joue(a,tl,t,T_,K,l,r);magasin(a,tl,t,T_,K,l);chambre(a,t);if(a.dr)revolver(a,tl.six,t,T_,K,l)}
   // A reload that begins while the hands were still busy.
   if(act.de&&act.s<.2){const k=1-ease(act.s/.2);mele(l,r,act.de,k)}av=t;garde(a,l,r)}
  else{if(act){const vide=act.vide,sh=a.shell;act=null;nettoie(a);repos(a);av=-1;if(sh&&vide&&!s.pull&&s.n>0)geste={t:0,T:.62,tl:suite(a,K,fin),vif:1},fin=null}
   if(geste&&((s.pull&&!s.swap)||s.aim>.2||s.bolt>0&&!geste.vif||s.kick>.4||s.busy)){if(geste.t>0){fin=geste.f;}geste=null;repos(a)}
   if(geste){const g=geste;g.t+=dt;if(g.t>=g.T){geste=null;repos(a);pose(corps)}else if(g.t>0){const u=g.t/g.T;repos(a);joue(a,g.tl,u,g.T,K,l,r);sons(g.tl.S,a,(g.t-dt)/g.T,u);const f=fin;garde(a,l,r);g.f=fin;fin=f}else pose(corps)}
   else if(fin){fin.t+=dt;const k=1-ease(clamp(fin.t/.24));repos(a);if(k<=0){fin=null;pose(corps)}else if(fin.K){pose(corps);deux(a,fin.K[0].map(v=>v*k),fin.K[1].map(v=>v*k),l,r)}else{mele(l,r,fin,k,1);if(fin.nu)culots(a,false);for(const n in fin.P)if(n!=='slide'||fin.P[n]>.001&&s.n>0)part(a,n,fin.P[n]*k);if(fin.m){const o=ch(a);m.compose(fin.m.p,fin.m.q,un).premultiply(Bi).decompose(p2,q2,p);o.position.copy(p2).multiplyScalar(k);o.quaternion.slerpQuaternions(q.identity(),q2,k)}}}
   else{repos(a);if(a.hand2&&s.bolt>0){const rb=OUVRE(a)/a.wait,tl=TL['v'+a.n]??={...verrou(rb,x=>x),B:[rest(0),[rb*.6,0,.004,0,.012,0,.05],[rb,0,.002,.004,.030,0,.09],[rb+.14,0,.003,0,.012,0,.04],[Math.min(1,rb+.5),0,0,0,0,0,0]]};const f=1-.75*(s.aim??0);tl.L=[[0,'left'],[1,'left']];joue(a,tl,s.bolt,a.wait,K,l,r,f);/* the next round, pushed home by the bolt */chambre(a,0,s.n>0&&s.bolt>rb+.03);sons(tl.S,a,avb,s.bolt);avb=s.bolt}else if(a.pump&&s.bolt>0){const k=ramp(s.bolt,.28,.50)*(1-ramp(s.bolt,.56,.80));a.po.position.z=k*.085;corps[2]=k*.006;corps[3]=k*.030;corps[5]=k*.05;pose(corps);sons(POMPE,a,avb,s.bolt);avb=s.bolt}else{if(a.cham?.visible)vis(a.cham,false);avb=-1;pose(corps)}}}
  if(act)sons(act.tl?.S??act.S,a,act.avs,t),act.avs=t;
  if(s.swap>0)leve(a,s,l)}
 /** Put away in the middle of a gesture: whole again. */
 const range=a=>{nettoie(a);if(!a.obus){avb=-1;etats={};repos(a)}};
 /** Blends what the hands were doing into what they do now. alone: the attitude too. */
 function mele(l,r,f,k,alone){if(alone){for(let j=0;j<6;j++)corps[j]=f.c[j]*k;pose(corps)}for(const[h,g]of[[l,f.l],[r,f.r]]){p.copy(g.w);q.copy(g.q);if(g.O){p.applyMatrix4(Bi);q.premultiply(Biq)}h.w.lerp(p,k);h.q.slerp(q,k);if(alone&&g.O&&f.creux)h.w.y-=f.creux*Math.sin(k*Math.PI);if(k>.5){h.a=g.a;h.b=g.b;h.k=g.k}else if(k>.02){const c=h.k>.5?h.b:h.a;h.a=c;h.b=g.c;h.k=k}}}
 /** The weapon comes up: from the left hip, the front hand joins it last. */
 function leve(a,s,l){const k=ease(clamp(s.swap));corps[0]+=.03*k;corps[1]-=.10*k;corps[3]-=.12*k;corps[4]+=.16*k;corps[5]-=.42*k;pose(corps);const h=ease(clamp(s.swap*1.5-.1));if(a.two||a.spin||!h)return;const b=ceinture('bas');p.copy(b.w).applyMatrix4(Bi);q.copy(b.q).premultiply(Biq);l.w.lerp(p,h);l.q.slerp(q,h)}
 function repos(a){vis(a.cham,false);if(!act)a.fen?.niveau((a.ammo??a.size)/(a.size||1));a.o.rotation.set(0,0,0);if(a.o.position.x)a.o.position.x=0;if(a.twin){a.twin.position.set(-GAP,0,0);a.twin.quaternion.identity()}if(a.o.position.z)a.o.position.z=0;const c=ch(a);if(c){c.visible=true;c.position.set(0,0,0);c.quaternion.identity();vis(a.garni,false)}if(a.pc)for(const k in a.pc)if(a.pc[k]!==c||k==='boite'){a.pc[k].position.set(0,0,0);a.pc[k].rotation.set(0,0,0)}if(a.n==='M249')couvercle(a,0);if(a.belt){a.belt.rotation.z=0;a.belt.visible=a.ammo>0;a.belt.children.forEach((o,i)=>{o.visible=8-i<a.ammo})}if(a.dr)culots(a,true);if(a.pump&&!(avb>=0))a.po.position.z=0}
 /** The same pieces in another object, without what is written on them (three.js would turn it into text). */
 const copie=(c,a)=>{const o=new T.Group;for(const m of c.children)if(m.isMesh){const n=new T.Mesh(m.geometry,m.userData.fen?a.fen.vieux:m.material);n.frustumCulled=false;o.add(n)}return o};
 function prepare(a){const c=ch(a);if(c&&!a.shell){for(const k of a.two?['mo2','mo3']:['mo2']){const o=a[k]=copie(c,a);o.visible=false;group.add(o);if(a.garni){const g=a[k+'g']??=frais(levres(calibre(a),a.garni.userData.deux,a.garni.userData.penche));g.position.copy(a.garni.position);g.scale.copy(a.garni.scale);g.visible=true;compte(g,act?.n??0);o.add(g)}}a.fen?.niveau((act?.n??0)/a.size,a.fen.vieux)}
  if(a.dr){culots(a,true);const f=a.sixg??=(()=>{const g=new T.Group,d=new T.Mesh(new T.CylinderGeometry(.0185,.0185,.007,20).rotateX(Math.PI/2),steel),n=new T.Mesh(new T.CylinderGeometry(.0075,.009,.016,14).rotateX(Math.PI/2),steel);d.position.z=.0055;n.position.z=.016;g.add(...[0,1,2,3,4,5].map(i=>{const k=i*Math.PI/3+Math.PI/6,o=balle('357');o.position.set(Math.cos(k)*.0128,Math.sin(k)*.0128,.0046);return o}),...(q=>q.children.length?[q]:[d,n])(((q)=>{q.position.z=.0175;return q})(single('revolver_charge'))));return frais(g)})();f.visible=false;group.add(f);a.cases??=Array.from({length:6},()=>frais(balle('357',1)));for(const o of a.cases){o.visible=false;group.add(o)}}
  if(a.shell){const o=a.cart??=(()=>{const g=new T.Group,d=ronde('12');d.position.z=.029;g.add(d);return frais(g)})();o.visible=false;group.add(o)}}
 function nettoie(a){for(const k of['mo2','mo3','sixg','cart'])if(a[k]){group.remove(a[k]);if(k[0]==='m')a[k]=null}for(const o of a.cases??[])group.remove(o)}
 const mH=new T.Matrix4,mG=new T.Matrix4;
 /** The object follows the hand that holds it, whole. g: the grip, z0: where the object is when the hand is there. */
 function tenu(o,g,l,z0){mat(l,mH);mG.compose(g.w,g.q,un).invert();mH.multiply(mG);if(z0)mH.multiply(z0);mH.decompose(o.position,o.quaternion,p)}
 /** Attitude, hands and parts of a timeline. */
 function joue(a,tl,t,T_,K,l,r,f=1){for(let j=0;j<6;j++)corps[j]=courbe(tl.B,t,k=>k[j+1])*f;secousses(tl.C,t,T_,corps);{const u=t*T_,e=Math.min(1,t*7,(1-t)*7)*f;for(let j=0;j<6;j++)corps[j]+=(Math.sin(u*(2.3+j*.41)+j*1.7)+.5*Math.sin(u*(5.1+j*.3)+j))*(j<3?.0019:.0085)*e}pose(corps);suit(a,K,tl.L,t,l);if(tl.R&&tl.R.length)suit(a,K,tl.R,t,r);
  oeil[0]=corps[3]*.022-corps[1]*.05;oeil[1]=corps[4]*.03;oeil[2]=corps[5]*.018;
  etats={};for(const k in tl.P)part(a,k,courbe(tl.P[k],t,k=>k[1]))}
 /** Falls out of the weapon: it keeps its place in the world, not in the weapon. f: the start, u: seconds. */
 function chute(o,f,u,c,ax,w){const g=V().copy(f.p).addScaledVector(f.v,u);g.y-=4.9*u*u;q2.setFromAxisAngle(p.copy(ax).normalize(),w*u);const cc=c.clone().applyQuaternion(f.q);g.add(cc.clone().sub(cc.clone().applyQuaternion(q2)));m.compose(g,q2.clone().multiply(f.q),un).premultiply(Bi).decompose(o.position,o.quaternion,p)}
 function magasin(a,tl,t,T_,K,l){const M=tl.mag,o=ch(a);if(!M||!o)return;const o2=a.mo2,zero=()=>{o.position.set(0,0,0);o.quaternion.identity()};o.visible=true;vis(a.garni,false);vis(o2,false);vis(a.belt,!act.vide);a.fen?.niveau(t>=M.neuf?1:act.n/a.size);if(a.garni)compte(a.garni,t>=M.neuf?a.size:act.n);
  if(t>=M.neuf){vis(a.belt,true);vis(a.garni,t<M.fin);if(t<M.fin)tenu(o,K.mag,l);else zero()}
  else if(M.chute!==undefined&&t>=M.chute){o.visible=false;o2.visible=true;act.f??={p:V().setFromMatrixPosition(B),q:Bq.clone(),v:V(...K.F.axe).normalize().applyQuaternion(Bq).multiplyScalar(.55)};chute(o2,act.f,(t-M.chute)*T_,p2.set(0,(a.forme.y0+a.forme.y1)/2,K.c.z).clone(),V(.8,.1,.5),-1.6)}
  else if(M.main!==undefined&&t>=M.main){tenu(o,K.mag,l);vis(a.garni,true)}else zero()}
 /** The round that goes home when the weapon was empty: seen for a moment in the open port. */
 function chambre(a,t,pousse){const F=FICHE[a.n],M=act?.tl?.mag,v=Math.max(etats.bolt??0,etats.levier??0,etats.slide??0),on=pousse?v>.006:!!(act?.vide&&M&&!a.two&&F.cart&&t>M.fin&&v>.006);if(!on){vis(a.cham,false);return}const k=calibre(a),[r,l]=CALIBRES[k],o=a.cham??=(()=>{const o=balle(k);let x=0;a.core.updateMatrixWorld(true);const p=V(),I=a.core.matrixWorld.clone().invert();a.core.traverse(m=>{if(!m.isMesh)return;const q=m.geometry.attributes.position;for(let i=0;i<q.count;i++){p.fromBufferAttribute(q,i);if(Math.abs(p.z+a.port[0])<.018&&Math.abs(p.y-a.port[1])<.010)x=Math.max(x,p.x)}});o.userData.x=a.hand2||a.small?0:Math.max(0,x-r*1.15);a.o.add(o);return frais(o)})();o.visible=true;const h=F.long??(a.slide?.030:.075),u=1-Math.min(1,v/h);o.position.set(o.userData.x,(a.small||a.hand2?Math.max(a.port[1]-.004,.002):a.port[1])-.004*(1-u),-a.port[0]+l*.5-u*.022);o.rotation.x=.10*(1-u)}
 /** The feed cover of the machine gun, with the sight that is on it. */
 function couvercle(a,v){const o=a.pc?.couvercle;if(!o)return;const L=V(...FICHE[a.n].pivot),turn=(x,at)=>{x.quaternion.setFromAxisAngle(p.set(1,0,0),v);x.position.copy(at).sub(L).applyQuaternion(x.quaternion).add(L)};turn(o,V());const s=a.set.optique&&a.fit[a.set.optique];if(s)turn(s,V(0,a.rail[1],-a.rail[0]));a.leve=v<-.01;
  if(!a.belt){const g=a.belt=new T.Group;for(let i=0;i<9;i++){const u=i/8,x=balle('556');/* its link of black steel */for(const z of[-.010,-.028]){const y=new T.Mesh(new T.TorusGeometry(.0053,.0009,6,14),MAILLON);y.position.z=z;y.scale.z=3.2;x.add(y)}x.position.set(2*u*(1-u)*-.016+u*u*.040,2*u*(1-u)*.034+u*u*.052,.022);x.rotation.z=.6*(1-u);g.add(x)}g.position.set(-.040,-.052,-.098);a.mo.add(g);frais(g)}}
 // ---------- Shells, one at a time ----------
 const SH=[-.070,.105,-.050,.24,.20,-.62];
 function cartouche(a,s,t,T_,K,l,r){const f=!act.tour,b=ease(clamp(act.s/.30)),first=act.lg??=[[0,'left'],[.12,'left',{x:-.03,y:-.03,c:'ouvert'}],[.42,'bas'],[.50,'bas'],[.76,'port',{y:-.050,z:.040,x:-.010}],[.84,'port',{y:-.016,z:.020}],sec([.93,'port',{z:-.012}]),[1,'port',{z:-.012}]],loop=act.lb??=[[0,'port',{z:-.012}],[.05,'port',{z:-.004,y:-.004}],[.30,'bas'],[.36,'bas'],[.70,'port',{y:-.050,z:.040,x:-.010}],[.80,'port',{y:-.016,z:.020}],sec([.92,'port',{z:-.012}]),[1,'port',{z:-.012}]];
  for(let j=0;j<6;j++)corps[j]=SH[j]*b+Math.sin(act.s*(2.1+j*.37)+j)*(j<3?.0016:.010)*b;secousses([[.92,.002,.008,-.004,.035,.0,.02]],t,T_,corps);if(!f)secousses([[-.08,.002,.008,-.004,.035,.0,.02]],t,T_,corps);pose(corps);oeil[0]=corps[3]*.022-corps[1]*.05;oeil[1]=corps[4]*.03;oeil[2]=corps[5]*.018;suit(a,K,f?first:loop,t,l);
  if(act.vide&&a.pc?.levier)a.pc.levier.position.z=.075;act.S=[[f?.46:.32,'etui'],[.80,'cartouche']];if(act.avs>t)act.avs=-1;
  const o=a.cart;o.visible=t>(f?.46:.33)&&t<.925;if(o.visible)tenu(o,K.port,l,m2.makeTranslation(...K.F.port))}
 /** After the last shell, when it was empty: the pump, or the bolt that goes home. */
 function suite(a,K,f){const A=a.pump?armer(a,K,K.F,.18,.95):{B:[[.35,-.03,.05,-.01,.10,.06,-.20]],L:[[.30,'left'],[.9,'left']],P:{levier:[[0,.075],[.26,.075],sec([.36,0])]},S:[[.35,'culasse']],C:[[.36,0,.002,-.010,.02,0,-.02]]};return{...A,B:[[0,...f.c],...A.B,rest(1)],L:[[0,f.l],...A.L,[1,'left']]}}
 /** First time in hand: made ready. */
 function sortie(a,K){const F=K.F,w=F.arm;if(a.two||!w)return{B:[rest(0),rest(1)],L:[[0,'left'],[1,'left']],P:{},S:[],C:[]};const A=armer(a,K,F,.05,.90,F.long??.075,w==='loquet'?'tirage':w);if(w==='droite'&&a.shell)A.L=A.L.filter(k=>k[1]!=='bas');return{...A,E:w==='glisse'?[.05,.80,-.46,-.20,.20]:w==='loquet'?[.05,.80,-.40,-.30,.24]:0,B:[rest(0),...A.B,rest(1)],L:[[0,'left'],...A.L,[1,'left']]}}
 // ---------- Cylinder ----------
 const BR=.012,HA=.036;
 /** The six heads at the back of the cylinder, or six empty holes. */
 const noir=new T.MeshBasicMaterial({name:'Laiton noir',color:0x050505}),tete=new T.CylinderGeometry(.0058,.0058,.0012,14).rotateX(Math.PI/2),amorce=new T.CylinderGeometry(.0021,.0021,.0016,10).rotateX(Math.PI/2);
 function culots(a,plein){if(!a.culots){const g=a.culots=new T.Group;for(let i=0;i<6;i++){const k=i*Math.PI/3+Math.PI/6,h=balle('357');h.position.set(Math.cos(k)*.0128,Math.sin(k)*.0128,.0046);g.add(h)}a.dr.add(g);frais(g)}const tires=act?0:Math.max(0,6-(a.ammo??6));a.culots.children.forEach((o,i)=>{o.visible=plein;/* one that has been fired: no bullet, a struck primer */const q=(i*5+7)%6<tires,C=o.children;if(C.length>2)C[1].visible=!q;C[C.length-1].material=q?MATIERES.frappee:MATIERES.amorce})}
 function barre(a){const o=a.ouvert??0,c=V(BR*Math.cos(o)-HA*Math.sin(o),BR*Math.sin(o)+HA*Math.cos(o),0).add(p.set(-BR,a.axis-HA,0));a.dr.position.copy(c);a.dr.rotation.z=(a.tourne??0)+o;const w=a.pc?.potence;if(w){w.rotation.z=o;w.position.set(-BR,a.axis-HA,0).sub(p.set(-BR,a.axis-HA,0).applyAxisAngle(p2.set(0,0,1),o))}return c}
 function revolver(a,M,t,T_,K,l){const c=barre(a);act.nu=t>=M.tombe&&t<M.plein;culots(a,!act.nu);
  if(t>=M.tombe&&t<M.tombe+.42){const u=(t-M.tombe)*T_;act.fc??=a.cases.map((x,i)=>{const g=i*Math.PI/3+Math.PI/6+a.dr.rotation.z;const at=V(Math.cos(g)*.0128,Math.sin(g)*.0128,.0046).add(c).applyMatrix4(B);return{p:at,q:Bq.clone(),v:V((i%3-1)*.05,.02*(i%2),.55+.09*(i%4)).applyQuaternion(Bq),w:(i%2?1:-1)*(7+i*2.3),ax:V(1,.3*(i%3-1),.2)}});a.cases.forEach((x,i)=>{x.visible=true;const f=act.fc[i];chute(x,f,u,V(0,0,-.02),f.ax,f.w)})}else for(const x of a.cases)x.visible=false;
  const s=a.sixg;s.visible=t>=M.neuf&&t<.80;if(s.visible){for(let i=0;i<6;i++)s.children[i].visible=t<M.plein;m2.compose(c,q2.setFromAxisAngle(p.set(0,0,1),a.dr.rotation.z),un);tenu(s,K.six,l,m2)}}
 // ---------- One in each hand ----------
 const mR=new T.Matrix4,mL=new T.Matrix4,GAP=.27;
 function autour(o,k,x){const P=V(x,-.05,.05);q.setFromEuler(E.set(k[3],k[4],k[5],'YXZ'));p.copy(P).applyQuaternion(q);return o.compose(V(k[0],k[1],k[2]).add(P).sub(p),q,un)}
 /** Moves each pistol on its own, with its hand. */
 function deux(a,kr,kl,l,r){autour(mR,kr,0);autour(mL,kl,-GAP);r.w.applyMatrix4(mR);r.q.premultiply(q.setFromRotationMatrix(mR));l.w.applyMatrix4(mL);l.q.premultiply(q.setFromRotationMatrix(mL));
  mR.decompose(a.o.position,a.o.quaternion,p);m.copy(mR).invert().multiply(mL).multiply(m2.makeTranslation(-GAP,0,0)).decompose(a.twin.position,a.twin.quaternion,p);}
 function paire(a,s,t,T_,l,r){const v=act.vide,R=act.R??=[rest(0),[.09,-.01,.085,-.05,.30,.12,-.26],[.19,-.01,.092,-.05,.27,.12,-.28],[.33,.02,-.42,.10,-.35,.05,-.25],[.40,.02,-.43,.12,-.30,.05,-.25],[.57,-.005,.044,-.03,.26,.06,-.18],[.63,-.003,.036,-.02,.20,.05,-.12],[.74,0,0,0,0,0,0],rest(1)],Lk=act.L??=[rest(0),[.08,.01,.080,-.05,.28,-.12,.26],[.21,.01,.092,-.05,.29,-.12,.30],[.36,-.02,-.42,.10,-.35,-.05,.25],[.52,-.02,-.44,.12,-.30,-.05,.25],[.72,.005,.044,-.03,.26,-.06,.18],[.79,.003,.036,-.02,.20,-.05,.12],[.93,0,0,0,0,0,0],rest(1)];
  const kr=[0,1,2,3,4,5].map(j=>courbe(R,t,k=>k[j+1])),kl=[0,1,2,3,4,5].map(j=>courbe(Lk,t,k=>k[j+1]));secousses(v?[[.63,0,.004,-.004,.05,0,0]]:[],t,T_,kr);secousses(v?[[.79,0,.004,-.004,.05,0,0]]:[],t,T_,kl);pose(corps);
  act.kr=kr;act.kl=kl;deux(a,kr,kl,l,r);  const out=t>.10&&t<.38,out2=t>.115&&t<.50,pr=x=>a.pairs.find(k=>k[0]===x)?.[1];if(a.mo){a.mo.visible=!out;pr(a.mo).visible=!out2;for(const[o,f,t0,M,x]of[[a.mo2,'f1',.10,mR,0],[a.mo3,'f2',.115,mL,-GAP]]){o.visible=t>t0&&t<.5;if(o.visible){act[f]??=(()=>{const N=M.clone().multiply(m2.makeTranslation(x,0,0)),g={p:V(),q:new T.Quaternion,v:V()};N.decompose(g.p,g.q,p);g.v.set(0,-.95,.28).applyQuaternion(g.q).multiplyScalar(.55);return g})();chute(o,act[f],(t-t0)*T_,V(0,-.06,.045),V(1,.2,.3),x?2.6:-2.2)}}}
  if(a.so){a.so.position.z=v&&t<.63?.030:0;pr(a.so).position.z=v&&t<.79?.030:0}if(a.dr)a.ouvert=0;
  act.S=[[.095,'sort'],[.33,'etui'],[.385,'entre'],[.505,'entre'],...v?[[.625,'culasse'],[.785,'culasse']]:[],[.95,'garde']]}
 // ---------- Sounds ----------
 /** For each gesture: [file, volume, speed], by family: l light, k and h heavy, s small, p pistol, c shells, m machine gun. */
 const son=(n,v,r=1)=>[n,v,r],tissu=son('herbe1',.30,1.7),BRUIT={sort:{l:son('r_l_sort',.50),k:son('r_k_sort',.60),h:son('r_k_sort',.60,.92),s:son('r_s_sort',.55),p:son('r_p_sort',.55),m:son('r_l_sort',.60,.80)},entre:{l:son('r_l_entre',.62),k:son('r_k_entre',.72),h:son('r_k_entre',.70,.90),s:son('r_s_entre',.60),p:son('r_p_entre',.55),m:son('r_m_entre',.70,.92)},
  touche:{'':son('r_s_sort',.16,1.35)},claque:{'':son('r_l_claque',.60),h:son('r_l_claque',.6,.85)},tire:{l:son('r_l_tire',.55),k:son('r_k_tire',.65),s:son('r_s_tire',.55),p:son('r_p_tire',.50),c:son('r_l_tire',.55,.9),m:son('r_m_tire',.68)},culasse:{l:son('r_l_culasse',.68),k:son('r_k_culasse',.75),s:son('r_s_culasse',.65),p:son('r_p_culasse',.60),c:son('r_l_culasse',.7,.86),m:son('r_m_culasse',.78)},
  etui:{'':tissu},poignee:{'':son('pas1',.18,1.9)},garde:{'':son('pas1',.24,1.6)},pompe_ar:{'':son('r_pompe_ar',.62)},pompe_av:{'':son('r_pompe_av',.66)},verrou_ouvre:{'':son('r_verrou_ouvre',.55)},verrou_ar:{'':son('r_verrou_ar',.55)},verrou_av:{'':son('r_verrou_av',.60)},verrou_ferme:{'':son('r_verrou_ferme',.60)},
  bar_ouvre:{'':son('r_bar_ouvre',.55)},bar_ferme:{'':son('r_bar_ferme',.75)},bar_entre:{'':son('r_p_entre',.5,1.2)},douilles:{'':son('r_douilles',.50)},couvre:{'':son('r_m_ouvre',.60)},couvercle:{'':son('r_m_couvercle',.72)},bande:{'':son('r_m_bande',.55)}};
 const bruit=(n,f)=>n==='cartouche'?son('r_cart'+(Math.random()*3|0),.60):BRUIT[n]?.[f]??BRUIT[n]?.['']??BRUIT[n]?.l;
 /** In the scene from the start, unseen: their materials are made ready with the others, not in the middle of a fight. */
 {const o=new T.Group,g=new T.PlaneGeometry(.001,.001);for(const m of[brass,copper,steel,red,noir])o.add(new T.Mesh(g,m));o.visible=false;group.add(o);frais(o)}
 // ---------- For jeu.js ----------
 const bq=new T.Quaternion;
 /** Turns the whole weapon, and the look by a hair. */
 function bouge(hands,camera,play){if(corps.some(v=>v)){hands.position.add(p.setFromMatrixPosition(B).applyQuaternion(hands.quaternion));hands.quaternion.multiply(Bq)}camera.rotation.x+=oeil[0];camera.rotation.y+=oeil[1];camera.rotation.z+=oeil[2];
  for(const[n,f,k]of SON.splice(0)){const b=bruit(n,f);if(b)play?.(b[0],b[1],b[2]*(k==='Desert Eagle'?.86:1))}}
 /** The elbows stay with the body when the weapon turns: from the frame O to that of the weapon. */
 const bas_=V(.34,-.52,.30);const coude=(v,side)=>{if(side>0&&arme?.spin&&act)v.lerp(bas_,ease(clamp(Math.min(act.s*3,(1-av)*8))));const E=(act?.tl??geste?.tl)?.E;if(side<0&&E){const u=act?av:geste.t/geste.T,k=Math.min(ramp(u,E[0],E[0]+.10),1-ramp(u,E[1],E[1]+.10));v.lerp(p.set(E[2],E[3],E[4]),k)}return v.applyMatrix4(Bi)};
 return{jumeau,neuf:()=>vues.clear(),coupe,poigne,tick,bouge,coude,FICHE,prises,ligne:a=>{for(const k in TL)delete TL[k]},get B(){return B}}}
