// The bodies near the eye: a true skeleton, computed for each picture. The feet stand on their marks and step, the spine shares the look, the weapon lies on the shoulder and points where the bullets go,
// the hands are on its grips, the elbows hang, the wrists keep within what a wrist can do and their turn runs along the forearm. The far ones stay with the graphics card.
import * as T from 'three';
import {ARMS} from './fusils.js';
const PI=Math.PI,clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ease=t=>(t=clamp(t),t*t*(3-2*t)),ang=a=>Math.atan2(Math.sin(a),Math.cos(a)),mix=(a,b,k)=>a+(b-a)*k,Q=()=>new T.Quaternion,V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),AX=V(1,0,0),AY=V(0,1,0),AZ=V(0,0,1);
/** The skeleton of the matches at rest (as in vue3.js): head of each bone, its parent. 22: the weapon. Then the bones that share the turns, in the order of the new bodies (corps.js): the middle and the end of each forearm, left first, the top of each arm, then the elbows and the knees, which make half of the bend. */
const OS=['Pelvis','Spine','Spine1','Spine2','Neck','Head',...['L','R'].flatMap(s=>['Clavicle','UpperArm','Forearm','Hand','Thigh','Calf','Foot','Toe0'].map(n=>s+' '+n))],PAR=[-1,0,1,2,3,4,3,6,7,8,0,10,11,12,3,14,15,16,0,18,19,20],NB=22,GUN=22,TOUT=33;
const H='0,.8952,0;0,1.0154,.0016;0,1.1685,.0086;0,1.3212,.0197;0,1.5208,.0122;0,1.5871,-.0081;-.0728,1.4594,.0236;-.2104,1.4281,.0254;-.4162,1.2299,.0192;-.5877,1.0456,-.0809;-.0884,.8952,0;-.1095,.497,-.0163;-.117,.1016,.0145;-.1511,.0024,-.1192;.0728,1.4594,.0236;.2104,1.4281,.0254;.4162,1.2299,.0192;.5876,1.0456,-.0809;.0884,.8952,-0;.1095,.497,-.0163;.117,.1016,.0145;.1511,.0024,-.1192'.split(';').map(p=>V(...p.split(',').map(Number)));
const MAIN=[[-.0588,-.06904,-.03033],[.00144,.00854,-.06472]],HAUT=[1,2,3,4,5,6,7,8,9,14,15,16,17],BAS=[0,10,11,12,13,18,19,20,21];
/** Which points follow the bones added here, for a card that reads the ordinary movements: the bone they come from. */
export const VERS=[8,8,16,16,7,15,8,16,11,19];
/** The rows of a near body are in a small picture of their own (f below 0). */
export const ligne=nb=>`uniform sampler2D pres;vec4 ligne(float f,float b,int r){if(f<-.5)return texelFetch(pres,ivec2(int(b)*3+r,int(-f-.5)),0);${nb>23?'':'if(b>22.5)b=b<24.5?8.:b<26.5?16.:b<27.5?7.:b<28.5?15.:b<29.5?8.:b<30.5?16.:b<31.5?11.:19.;'}return texelFetch(anim,ivec2(int(b)*3+r,int(f)),0);}`;
/** How far the hips of somebody far away may turn against his chest: a clothed waist shows no more. The side steps are already turned. */
const COTE=new Set(['gauche','droite','courtg','courtd']);export const limite=a=>{const j=a.jambes??0,l=COTE.has(a.clip)?.20:.61;return j>l?l:j<-l?-l:j};
/** Who has a skeleton of his own near the eye: the living, never the dead. */
export const humain=n=>!/^(zombie|toxique|mutant|gonfle|colosse|behemoth|chien|garde|mort)/.test(n);
/** Gives the points of the arms a second bone: the turn of the hand runs along the forearm, the one of the arm goes out at the shoulder. A new body already has them (corps.js). */
export function tord(g){const A=g.attributes,n=A.position.count,p=A.position.array,o=A.os.array,w=A.poids.array,Z=A.os.itemSize;for(let i=0;i<o.length;i++)if(o[i]>22)return g;const d=[8,16].map(b=>{const v=H[b+1].clone().sub(H[b]),l=v.lengthSq();return{h:H[b],v,l}}),u=[7,15].map(b=>{const v=H[b+1].clone().sub(H[b]),l=v.lengthSq();return{h:H[b],v,l}}),/* across a joint: first the bone of the bend, then the next one */plie=(e,A_,B_,J,k)=>{k/=255;if(k<.5){o[e]=A_;o[e+1]=J;w[e+1]=Math.round(k*510)}else{o[e]=J;o[e+1]=B_;w[e+1]=Math.round((k-.5)*510)}w[e]=255-w[e+1]},t=(q,i)=>((p[i*3]-q.h.x)*q.v.x+(p[i*3+1]-q.h.y)*q.v.y+(p[i*3+2]-q.h.z)*q.v.z)/q.l;
 for(let i=0;i<n;i++){const e=i*Z;if(Z>2&&w[e+2]>2)continue;let a=o[e],b=o[e+1],x=w[e],y=w[e+1];if(y<3)b=-1;if(x<3){a=b;b=-1}for(const s of[0,1]){const F=s?16:8,B=s?25:23,M=F+1,U=F-1,N=s?28:27;
   if((a===F&&b<0)||(b===F&&a<0)){const k=ease((t(d[s],i)-.10)/.86);if(k<.5){o[e]=F;o[e+1]=B;w[e+1]=Math.round(k*510)}else{o[e]=B;o[e+1]=B+1;w[e+1]=Math.round((k-.5)*510)}w[e]=255-w[e+1]}
   else if(a===U&&b===F||a===F&&b===U)plie(e,U,F,s?30:29,a===F?x:y);else if(a===F&&b===M||a===M&&b===F)o[e+(a===F?0:1)]=B+1;
   else if(a===U&&b<0){const k=1-ease(t(u[s],i)/.55);o[e]=U;o[e+1]=N;w[e+1]=Math.round(k*255);w[e]=255-w[e+1]}
   else if(a===U&&b!==F&&b>=0)o[e]=N;else if(b===U&&a!==F&&a>=0)o[e+1]=N;const T_=s?18:10,C_=T_+1;if(a===T_&&b===C_||a===C_&&b===T_)plie(e,T_,C_,s?32:31,a===C_?x:y)}}
 return g}
const V0=V(),off=H.map((p,i)=>PAR[i]<0?p.clone():p.clone().sub(H[PAR[i]]));
/** The four limbs: which bones, how long, how they lie at rest. */
export const K={};for(const[s,k]of[['L',1],['R',-1]]){const i=n=>OS.indexOf(s+' '+n),u=(a,b)=>H[i(b)].clone().sub(H[i(a)]),up=u('UpperArm','Forearm'),lo=u('Forearm','Hand'),th=u('Thigh','Calf'),ca=u('Calf','Foot'),f=V(MAIN[0][0]*k,MAIN[0][1],MAIN[0][2]),t=V(MAIN[1][0]*k,MAIN[1][1],MAIN[1][2]);f.normalize();t.addScaledVector(f,-t.dot(f)).normalize();const p=f.clone().cross(t).multiplyScalar(k);
 // From this hand at rest to the one of the grips: fingers -z, thumb +y, palm +x (left) or -x (right).
 const a=new T.Matrix4().makeBasis(f,t,p),b=new T.Matrix4().makeBasis(V(0,0,-1),V(0,1,0),V(k,0,0));
 K[s]={k,c:Q().setFromRotationMatrix(b.multiply(a.transpose())),l1:up.length(),l2:lo.length(),u0:up.clone().normalize(),l0:lo.clone().normalize(),h0:up.clone().cross(lo).normalize(),f0:f.clone(),t0:t.clone(),p0:p.clone(),e:i('Clavicle'),a:i('UpperArm'),b:i('Forearm'),h:i('Hand'),T:i('Thigh'),C:i('Calf'),F:i('Foot'),O:i('Toe0'),t1:th.length(),t2:ca.length(),td:th.clone().normalize(),cd:ca.clone().normalize(),x1:s==='L'?23:25,x2:s==='L'?24:26,xa:s==='L'?27:28}}
const LK=[K.L,K.R];
const a1=V(),a2=V(),a3=V(),a4=V(),a5=V(),a6=V(),b1=V(),b2=V(),b3=V(),c1=V(),c2=V(),c3=V(),q1=Q(),q2=Q(),q3=Q(),q4=Q(),q5=Q(),q6=Q(),m1=new T.Matrix4,E=new T.Euler(0,0,0,'YXZ');
const tour=(ax,a,o=q4)=>o.setFromAxisAngle(ax,a);
// ---------- Where the hands go on each weapon ----------
/** A grip, as in fusils.js: point in the palm, fingers, palm, distance. */
function grab(k,p,f,n,off){const F=f.clone().normalize(),P=n.clone().addScaledVector(F,-n.dot(F)).normalize(),t=k<0?F.clone().cross(P):P.clone().cross(F),a=new T.Matrix4().makeBasis(F.clone().negate(),t,P),b=new T.Matrix4().makeBasis(V(0,0,1),V(0,1,0),V(k,0,0)).transpose();return{w:p.clone().addScaledVector(F,-.093).addScaledVector(P,-off),q:Q().setFromRotationMatrix(a.multiply(b)).multiply(k>0?K.L.c:K.R.c)}}
/** What a soldier needs to know of a weapon. talon: how far behind its middle the stock goes. */
function prises(a,G){const[gx,gy,gt]=a.grip,s=!!a.small,F=s?V(-.10,.26,-.96):V(0,-Math.sin(gt*.75),-Math.cos(gt*.75)),[how,lx,ly,lr]=a.hand,P={arm:a,small:s,grip:V(0,gy,-gx),r:grab(-1,V(0,gy+(s?-.016:.012),-gx-(s?0:.006)),F,V(-1,0,0),a.gros?.035:.030)};
 /* the palm comes from the lower left: flat under the weapon the forearm would have to turn more than an arm can */P.l=how==='garde'?grab(1,V(-lr*.64,ly-lr*.77,-lx),V(.62,-.34,-.70),V(.64,.77,.10),.013):how==='poing'?grab(1,V(0,ly,-lx+.008),V(.05,-.05,-1),V(1,0,.05),lr+.014):grab(1,V(0,ly-.026,-lx-.006),V(.24,.16,-.95),V(1,0,.22),.040);
 P.m=grab(1,V(a.drum?-.045:0,a.well[1]-(s?0:.02),-a.well[0]),V(.05,.10,-1),V(1,.05,.05),a.cal==='556'&&a.size>=100?.05:.030);const bx=a.slide?[-.045,.022]:a.n==='AK-47'?[.13,.10]:[-.02,.03];P.b=grab(1,V(-.012,bx[1]+.012,-bx[0]),V(.55,-.25,-.75),V(.45,-.85,0),.028);
 /* from the shapes of the soldiers' weapons: the end of the stock */let z=.10,z0=0;for(const l of G??[]){const g=l.o.geometry;g.boundingBox??g.computeBoundingBox();z=Math.max(z,g.boundingBox.max.z-.083-a.grip[0]);z0=Math.min(z0,g.boundingBox.min.z-.083-a.grip[0])}P.talon=z;P.bout=z0;P.mire=a.opt?a.rail[1]+.034:(a.iron?.[0]??a.rail[1]+.02);P.pose=a.spin?'hanche':a.obus==='r'?'epaule':s?'poing':'fusil';P.decale=V(0,.055+gy,-.083-gx);P.tient=how;return P}
/** A wrist put by hand: fingers towards f, palm towards n. */
const paume=(L,f,n)=>{const F=V(...f).normalize(),N=V(...n).addScaledVector(F,-(n[0]*F.x+n[1]*F.y+n[2]*F.z)).normalize(),t=N.clone().cross(F).multiplyScalar(L.k),a=new T.Matrix4().makeBasis(F.negate(),t,N),b=new T.Matrix4().makeBasis(V(0,0,1),V(0,1,0),V(L.k,0,0)).transpose();return Q().setFromRotationMatrix(a.multiply(b)).multiply(L.c)};
const POCHE=paume(K.L,[.30,-.90,-.25],[.85,.10,-.25]),PEND={L:paume(K.L,[.05,-1,-.16],[1,0,-.20]),R:paume(K.R,[-.05,-1,-.16],[-1,0,-.20])};
/** The way of the left hand while one reloads: l its place, m the magazine, x the belt, b the handle. */
const CHARGE=[[0,'l'],[.15,'m'],[.22,'m'],[.38,'x'],[.48,'x'],[.64,'m'],[.73,'m'],[.83,'b'],[.90,'b'],[1,'l']],COUPS=[[0,'l'],[.25,'x'],[.40,'x'],[.75,'m'],[.88,'m'],[1,'l']];
// ---------- Arms ----------
/** The skeleton one works on: the turns of its 22 bones against rest, the places of their heads. */
let R=null,X=null;export const avec=(r,x)=>{R=r;X=x};const chaine=i=>X[i].copy(off[i]).applyQuaternion(R[PAR[i]]).add(X[PAR[i]]);
const charniere=(d,h,o)=>{a5.copy(h).addScaledVector(d,-h.dot(d)).normalize();return o.setFromRotationMatrix(m1.makeBasis(d,a5,a6.crossVectors(d,a5)))};
/** The part of a turn that is around an axis. */
const autour=(q,x)=>{const s=q.x*x.x+q.y*x.y+q.z*x.z,t=2*Math.atan2(s,q.w);return t>PI?t-2*PI:t<-PI?t+2*PI:t};
/** An arm: the wrist at w, the hand turned as q. The elbow is looked for around the line from the shoulder to the wrist: near the natural side (pole), where the wrist bends least, never above the shoulder nor inside the chest. st.j: its place at the last picture. */
function bras(L,w,q,pole,st,dt,force=1){const haut=L.k>0?.18:.165;const r=a1.copy(X[L.a]).sub(X[L.e]),d0=a2.copy(w).sub(X[L.a]),loin=clamp((d0.length()-(L.l1+L.l2)*.72)*.9,0,.10);if(loin>0){const t=a3.copy(r).addScaledVector(d0.normalize(),loin).normalize();q1.setFromUnitVectors(r.normalize(),t);R[L.e].premultiply(q1);chaine(L.a)}
 const a=X[L.a],v=b1.copy(w).sub(a),l=clamp(v.length(),.14,(L.l1+L.l2)*.9985),x=(L.l1*L.l1-L.l2*L.l2+l*l)/(2*l),y=Math.sqrt(Math.max(0,L.l1*L.l1-x*x));v.normalize();const p=b2.copy(pole).addScaledVector(v,-pole.dot(v)).normalize(),s=b3.crossVectors(v,p),W0=c1.copy(a).addScaledVector(v,l);
 let g=0;if(q){/* the hand's own axes: where the forearm should come from, the palm, the thumb */const f=a1.copy(L.l0).applyQuaternion(q),n=a2.copy(L.p0).applyQuaternion(q),t=a3.copy(L.t0).applyQuaternion(q),cx=X[3].x,cz=X[3].z;let best=1e9;const last=st[L.k>0?'jl':'jr'];
  for(let i=-5;i<=5;i++){const h=i*.21,c=Math.cos(h),z=Math.sin(h),ex=p.x*c+s.x*z,ey=p.y*c+s.y*z,ez=p.z*c+s.z*z,X_=a.x+v.x*x+ex*y,Y_=a.y+v.y*x+ey*y,Z_=a.z+v.z*x+ez*y;let fx=W0.x-X_,fy=W0.y-Y_,fz=W0.z-Z_;const m=1/L.l2;fx*=m;fy*=m;fz*=m;const pl=(fx*n.x+fy*n.y+fz*n.z)/.80,de=(fx*t.x+fy*t.y+fz*t.z)/.42,av=fx*f.x+fy*f.y+fz*f.z,cote=(X_-cx)*-L.k;
   const e=pl*pl+de*de+(av<.2?(.2-av)*3:0)+h*h*.75+(last!==undefined?(h-last)*(h-last)*.22:0)+Math.max(0,Y_-a.y+haut)*14+Math.max(0,.215-cote)*(Math.abs(Z_-cz)<.17?16:3);if(e<best){best=e;g=h}}}
 const cle=L.k>0?'jl':'jr';if(st[cle]===undefined||dt<=0&&st.neuf)st[cle]=g;else st[cle]+=(g-st[cle])*(1-Math.exp(-dt*11));g=st[cle];const c=Math.cos(g),z=Math.sin(g),e=c2.copy(a).addScaledVector(v,x).addScaledVector(p,c*y).addScaledVector(s,z*y),u=a4.copy(e).sub(a).normalize(),lo=c3.copy(W0).sub(e).normalize(),h=a3.crossVectors(u,lo);if(h.lengthSq()<1e-6)h.crossVectors(p,v);h.normalize();b1.copy(h);
 charniere(L.u0,L.h0,q1).invert();charniere(u,h,q2).multiply(q1);if(force<1)R[L.a].slerp(q2,force);else R[L.a].copy(q2);charniere(L.l0,L.h0,q1).invert();charniere(lo,b1,q2).multiply(q1);
 // The wrist: first what turns around the forearm, then what bends. Each within what a man can do; the rest is given up by the hand.
 let tw=0;if(q){q3.copy(q2).invert().premultiply(q);/* world: hand against forearm */tw=autour(q3,lo);const t2=clamp(tw,-1.62,1.62);q4.setFromAxisAngle(lo,tw);q5.copy(q4).invert().premultiply(q3);/* the bend alone */const n=a2.copy(L.p0).applyQuaternion(q),t=a1.copy(L.t0).applyQuaternion(q),an=2*Math.acos(clamp(Math.abs(q5.w),0,1)),sg=q5.w<0?-1:1,sn=Math.sqrt(Math.max(1e-9,1-q5.w*q5.w)),bx=q5.x/sn*sg*an,by=q5.y/sn*sg*an,bz=q5.z/sn*sg*an;
   /* around the thumb: up and down of the palm; around the palm: sideways */const fl=bx*t.x+by*t.y+bz*t.z,dv=bx*n.x+by*n.y+bz*n.z,f2=clamp(fl,-1.0,1.0),d2=clamp(dv,-.46,.46);L.fl=fl;L.dv=dv;L.tw=tw;if(f2!==fl||d2!==dv||t2!==tw){a4.copy(t).multiplyScalar(f2).addScaledVector(n,d2);const l=a4.length();q5.setFromAxisAngle(l>1e-6?a4.multiplyScalar(1/l):AX,l);q4.setFromAxisAngle(lo,t2);q6.copy(q2).premultiply(q4).premultiply(q5);tw=t2}else q6.copy(q)}else q6.copy(q2);
 if(force<1){R[L.b].slerp(q2,force);R[L.h].slerp(q6,force)}else{R[L.b].copy(q2);R[L.h].copy(q6)}chaine(L.b);chaine(L.h);st.tw=tw}
/** The hand slides around what it holds, as far as a real one would (s: around the grip, sideways), so that the wrist bends less. The palm stays where it is. */
export function tient(L,w,q,pole,st,dt,s,la,lb,force){const w0=c1_.copy(w),q0=q0_.copy(q);for(let i=st.neuf||dt<=0?3:1;i--;){w.copy(w0);q.copy(q0);if(s[0]||s[1]){const t=a1.copy(L.t0).applyQuaternion(q),n=a2.copy(L.p0).applyQuaternion(q),g=a4.copy(L.f0).applyQuaternion(q).multiplyScalar(.093).addScaledVector(n,.03).add(w);q1.setFromAxisAngle(t,-s[0]).premultiply(q2.setFromAxisAngle(n,-s[1]));w.sub(g).applyQuaternion(q1).add(g);q.premultiply(q1)}
  bras(L,w,q,pole,st,dt,force);const k=i?1:1-Math.exp(-dt*9);s[0]+=(clamp((s[0]+L.fl)*.55,-la,la)-s[0])*k;s[1]+=(clamp((s[1]+L.dv)*.55,-lb,lb)-s[1])*k}}
const c1_=V(),q0_=Q();
/** The bones that share the turns, from the arms as they are, and those of the elbows and the knees: ten turns, in the order 23 to 32. */
export function torsions(R,o){for(const L of LK){const A=R[L.a],B=R[L.b],h=R[L.h];/* the forearm: half of the turn in the middle, all of it at the wrist */const lo=a1.copy(L.l0).applyQuaternion(B);q3.copy(B).invert().premultiply(h);const tw=clamp(autour(q3,lo),-1.9,1.9);o[L.x1-23].copy(B).premultiply(tour(lo,tw*.5,q4));o[L.x2-23].copy(B).premultiply(tour(lo,tw,q4));
  /* the top of the arm keeps half of its turn against the shoulder */const u=a2.copy(L.u0).applyQuaternion(A);q3.copy(R[L.e]).invert().premultiply(A);const ta=clamp(autour(q3,u),-1.9,1.9);o[L.xa-23].copy(A).premultiply(tour(u,-ta*.5,q4));const i=L.k>0?0:1;o[6+i].copy(A).slerp(B,.5);o[8+i].copy(R[L.T]).slerp(R[L.C],.5)}return o}
/** The movements where the weapon is in the hands: the pose is made here. All the others stay as they were drawn, with better wrists. */
const ARME=new Set(['vise','marche','recule','gauche','droite','court','sprint','courtg','courtd','accroupi','repos','recharge','saut','glisse']),BASSE=new Set(['repos','sprint']);
/** The natural pace of each movement, in metres a second. */
const ALLURES=[['marche',1.4],['trot',2.41],['court',3.07],['vite',5.84]],NOMS={trot:'court',court:'sprint',vite:'z_sprint'},PART={1:[.10,.45,.62],2:[.26,.75,.30],3:[.46,1,0],4:[.66,.62,0],5:[.92,.20,0]};
export function squelette({raw,NB:NR,D,kinds,guns,monde,MAX=20}){
const HF=T.DataUtils.fromHalfFloat,IM=[],LARG=TOUT*3,data=new Float32Array(LARG*4*MAX),tex=new T.DataTexture(data,LARG,MAX,T.RGBAFormat,T.FloatType);tex.needsUpdate=true;
const RN=Array.from({length:TOUT},Q),XN=H.map(p=>p.clone()),R6=RN.slice(23),W={o:V(),q:Q()},S={tex,n:0,loin:42,max:18,ms:0,poses:0};
/** One picture of the movements, opened once: the matrices as the card reads them, and the turns. */
function image(f){let c=IM[f];if(c)return c;const m=new Float32Array(NR*12),q=new Float32Array(NR*4),o=f*NR*12,e=m1.elements;for(let i=0;i<m.length;i++)m[i]=HF(raw[o+i]);for(let b=0;b<NR;b++){for(let r=0;r<3;r++)for(let x=0;x<4;x++)e[x*4+r]=m[b*12+r*4+x];e[3]=e[7]=e[11]=0;e[15]=1;q1.setFromRotationMatrix(m1).normalize().toArray(q,b*4)}return IM[f]={m,q}}
// ---------- The movements of the legs, as in vue3.js ----------
const CL={};function mouv(k){const n=NOMS[k]??k,[s,N,v,loop]=D.clips[n]??D.clips.vise,q=new Float32Array(N*NB*4),p=new Float32Array(N*9),at=[0,12,20];let k0=0;const pt=(i,b,o)=>{const m=image(s+i).m,h=H[b],j=b*12;return o.set(m[j]*h.x+m[j+1]*h.y+m[j+2]*h.z+m[j+3],m[j+4]*h.x+m[j+5]*h.y+m[j+6]*h.z+m[j+7],m[j+8]*h.x+m[j+9]*h.y+m[j+10]*h.z+m[j+11])};
 if(v){let z=9;for(let i=0;i<N;i++){pt(i,12,a1);if(a1.z<z){z=a1.z;k0=i}}}for(let i=0;i<N;i++){const f=(i+k0)%N;q.set(image(s+f).q.subarray(0,NB*4),i*NB*4);at.forEach((b,j)=>{pt(f,b,a1).sub(H[b]).toArray(p,i*9+j*3)})}return CL[k]={n:N,v:Math.abs(v),loop,q,p}}
const mv=k=>CL[k]??mouv(k),aq=new Float64Array(NB*4),ap=new Float64Array(9),vide=()=>{aq.fill(0);ap.fill(0)};
function ajoute(n,t,w,L){if(w<=.002)return;const C=mv(n),N=C.n,q=C.q,f=C.loop?(t-Math.floor(t))*N:clamp(t)*(N-1),i=Math.min(N-1,f|0),j=C.loop?(i+1)%N:Math.min(N-1,i+1),k=f-i;
 for(const b of L){const a=(i*NB+b)*4,e=(j*NB+b)*4,o=b*4,s=q[a]*q[e]+q[a+1]*q[e+1]+q[a+2]*q[e+2]+q[a+3]*q[e+3]<0?-k:k,r=1-k,x=q[a]*r+q[e]*s,y=q[a+1]*r+q[e+1]*s,z=q[a+2]*r+q[e+2]*s,W=q[a+3]*r+q[e+3]*s,g=aq[o]*x+aq[o+1]*y+aq[o+2]*z+aq[o+3]*W<0?-w:w;aq[o]+=x*g;aq[o+1]+=y*g;aq[o+2]+=z*g;aq[o+3]+=W*g}
 if(L!==HAUT)for(let m=0;m<9;m++)ap[m]+=(C.p[i*9+m]*(1-k)+C.p[j*9+m]*k)*w}
const pris=(b,o)=>o.set(aq[b*4],aq[b*4+1],aq[b*4+2],aq[b*4+3]).normalize(),tout=()=>{for(let i=1;i<NB;i++)chaine(i)};
const J1={q:BAS.map(Q),y:0,x:0,z:0,f:[V(),V()]},J2={q:BAS.map(Q),y:0,x:0,z:0,f:[V(),V()]},FF=[V(),V()];
/** Legs: standing (the feet stay on their marks and step when the chest has turned too far), walking and running in every direction, crouched, in the air. */
function jambes(a,st,dt,mx,mz,v){const go=v>.35&&!st.vol;st.mv+=((go?1:0)-st.mv)*(1-Math.exp(-dt*11));if(st.mv<.004)st.mv=0;if(st.mv>.996)st.mv=1;const low=st.low;
 if(go){const th=st.va=Math.atan2(mx,-mz),A=Math.abs(th);if(!st.dos&&A>1.95)st.dos=true;else if(st.dos&&A<1.72)st.dos=false;const t2=st.dos?ang(th-PI):th;st.th=t2;const w=clamp(t2*.60,-.95,.95),ku=st.mv<.1?1:1-Math.exp(-dt*13);st.ux+=(Math.sin(t2)-st.ux)*ku;st.uz+=(Math.cos(t2)-st.uz)*ku;if(st.mv<.1)st.psi=w;else st.psi+=ang(w-st.psi)*(1-Math.exp(-dt*11));
  const va=low>.5?Math.min(v,2.6):v;let i=0;while(i<ALLURES.length-2&&va>ALLURES[i+1][1])i++;const[n1,v1]=ALLURES[i],[n2,v2]=ALLURES[i+1],w2=clamp((va-v1)/(v2-v1)),d=(v1*mv(n1).n/30*(1-w2)+v2*mv(n2).n/30*w2)*(a.size??1);st.phase+=dt*v/d*(st.dos?-1:1);st.phase-=Math.floor(st.phase);st.n1=n1;st.n2=n2;st.w2=w2}
 if(st.mv>0){const n1=st.n1??'marche',n2=st.n2??'trot',w2=st.w2??0;vide();ajoute(n1,st.phase,1-w2,BAS);ajoute(n2,st.phase,w2,BAS);const th=st.th??0,re=ang(th-st.psi),J=J2;tour(AY,-st.psi,q1);tour(AY,-st.psi-re*.5,q2);BAS.forEach((b,i)=>pris(b,J.q[i]).premultiply(i===3||i===4||i===7||i===8?q2:q1));J.x=ap[0];J.y=ap[1]-low*.27;J.z=ap[2];
  LK.forEach((L,i)=>{const r=H[L.F],f=J.f[i].set(r.x*(1+.45*low)+ap[3+i*3],0,r.z).applyAxisAngle(AY,-st.psi),dz=ap[5+i*3];f.x-=st.ux*dz;f.z+=st.uz*dz;f.y=r.y+ap[4+i*3]*(1-.25*low)})}
 if(st.mv<1){const I=st.t/2.7;vide();ajoute('vise',I,1-low,BAS);ajoute('accroupi',I*.7,low,BAS);const J=J1;
  // The marks of the feet, in the world; never more than a little further than the hips can turn.
  if(st.mv>.6){st.pl[0]=st.pl[1]=a.yaw;st.pasT=1}const o=st.o;for(const i of[0,1]){o[i]=ang(st.pl[i]-a.yaw);if(Math.abs(o[i])>1.15){o[i]=clamp(o[i],-1.15,1.15);st.pl[i]=a.yaw+o[i]}}const m=Math.max(Math.abs(o[0]),Math.abs(o[1]));st.calme=m>.30?st.calme+dt:0;
  if(st.pasT>=1&&(m>.80||st.calme>.45)){st.pasT=0;st.calme=0;st.pasD[0]=st.pl[0];st.pasD[1]=st.pl[1];st.pas1=o[0]<0?0:1}let l0=0,l1=0;
  if(st.pasT<1){st.pasT=Math.min(1,st.pasT+dt/(m>1?.26:.40));for(const i of[0,1]){const u=clamp(i===st.pas1?st.pasT/.55:(st.pasT-.45)/.55);st.pl[i]=st.pasD[i]+ang(a.yaw-st.pasD[i])*ease(u);o[i]=clamp(ang(st.pl[i]-a.yaw),-1.15,1.15);if(i)l1=Math.sin(PI*u)*.075;else l0=Math.sin(PI*u)*.075}}
  const mid=clamp((o[0]+o[1])*.42,-.95,.95),pose=1-low;tour(AY,mid,q1);BAS.forEach((b,i)=>{pris(b,J.q[i]);J.q[i].premultiply(i===3||i===4?tour(AY,o[0],q2):i===7||i===8?tour(AY,o[1],q2):q1)});J.x=ap[0];J.y=ap[1]-.022*pose;J.z=ap[2];LK.forEach((L,i)=>{const r=H[L.F];J.f[i].set(r.x*(1.12+.22*pose)+ap[3+i*3],0,r.z+ap[5+i*3]+(i?.105:-.125)*pose).applyAxisAngle(AY,o[i]);J.f[i].y=r.y+ap[4+i*3]+(i?l1:l0)});st.mid=mid}
 const A=st.mv>=1?J2:J1,k2=st.mv>0&&st.mv<1?ease(st.mv):0;BAS.forEach((b,i)=>{R[b].copy(A.q[i]);if(k2)R[b].slerp(J2.q[i],k2)});const g=n=>A[n]+(J2[n]-A[n])*k2;X[0].set(g('x'),H[0].y+g('y'),g('z'));for(const i of[0,1]){FF[i].copy(A.f[i]);if(k2)FF[i].lerp(J2.f[i],k2)}
 // In the air the knees come up, then the legs reach for the ground.
 if(st.air>0){const u=clamp(((a.vy??0)+3)/8),k=st.air,y=X[0].y-H[0].y;FF[0].lerp(a1.set(-.12,mix(.17,.42,u)+y*.5,mix(-.10,-.26,u)),k);FF[1].lerp(a1.set(.13,mix(.12,.22,u)+y*.5,mix(.14,.22,u)),k);for(const L of LK)R[L.F].premultiply(tour(AX,-.35*k))}
 // Sliding: down on the right hip, the left leg ahead, the other folded under.
 if(st.gl>0){const k=ease(st.gl);st.gd=st.gl<.12?st.va??0:st.gd+ang((st.va??0)-st.gd)*(1-Math.exp(-dt*9));const th=-st.gd;X[0].lerp(a1.set(.02,.33,.10).applyAxisAngle(AY,th),k);FF[0].lerp(a1.set(-.12,.10,-.72).applyAxisAngle(AY,th),k);FF[1].lerp(a1.set(.20,.11,-.16).applyAxisAngle(AY,th),k);tour(AY,-st.psi,q1);R[0].slerp(tour(AX,.30,q2).premultiply(q1),k);tour(AY,th,q1);R[12].slerp(tour(AX,.75,q2).premultiply(q1),k);R[13].slerp(q2,k);R[20].slerp(tour(AX,-1.0,q2).premultiply(q1),k);R[21].slerp(q2,k)}}
/** Each foot on its own ground: stairs, slopes, kerbs. One foot a picture is enough. */
function sol(a,st,dt,v,cy,sy,film){const ici=!film&&monde?.under&&a.sol!==undefined&&!st.vol&&v<4.4&&a.sqd<16,s=a.size||1,k=1-Math.exp(-dt*16);let bas=0;for(const i of[0,1]){if(!ici)st.g[i]=0;else if((S.n+i&1)===0||st.neuf){const x=FF[i].x*s,z=FF[i].z*s,g=(monde.under(a.x+x*cy+z*sy,a.y+.42,a.z-x*sy+z*cy,.9)-a.y)/s;st.g[i]=g>-.34&&g<.42?g:0}st.sol[i]+=(st.g[i]-st.sol[i])*(st.neuf?1:k);FF[i].y+=st.sol[i];bas=Math.min(bas,st.sol[i])}X[0].y+=bas}
/** The pelvis comes down when a leg is too short. */
function assied(F){let bas=0;LK.forEach((L,i)=>{const a=a1.copy(off[L.T]).applyQuaternion(R[0]).add(X[0]),dx=a.x-F[i].x,dz=a.z-F[i].z,r=(L.t1+L.t2)*.996,m=Math.sqrt(Math.max(0,r*r-dx*dx-dz*dz));bas=Math.max(bas,a.y-F[i].y-m)});X[0].y-=bas}
/** A leg: the ankle at w, the knee on its side. */
function jambe(L,w){const a=X[L.T],k0=a2.copy(L.td).applyQuaternion(R[L.T]).multiplyScalar(L.t1),e0=a3.copy(L.cd).applyQuaternion(R[L.C]).multiplyScalar(L.t2).add(k0).normalize(),v=a1.copy(w).sub(a),l=clamp(v.length(),.16,(L.t1+L.t2)*.9992);v.normalize();
 const p=a4.copy(k0).addScaledVector(e0,-k0.dot(e0)).add(b1.set(0,0,-.05).applyQuaternion(R[L.T]));p.addScaledVector(v,-p.dot(v)).normalize();const x=(L.t1*L.t1-L.t2*L.t2+l*l)/(2*l),y=Math.sqrt(Math.max(0,L.t1*L.t1-x*x)),u=b1.copy(v).multiplyScalar(x).addScaledVector(p,y),lo=b2.copy(v).multiplyScalar(l).sub(u).normalize();u.normalize();
 q1.setFromUnitVectors(k0.normalize(),u);R[L.T].premultiply(q1);q1.setFromUnitVectors(a5.copy(L.cd).applyQuaternion(R[L.C]),lo);R[L.C].premultiply(q1);chaine(L.C);chaine(L.F);chaine(L.O)}
/** The chest between the hips and the look. pit: up, pen: leaning forward, bal: shoulders against the legs. */
function buste(pit,pen,yb,bal,roul){for(const b of HAUT){const p=PART[b]??PART[3];pris(b,R[b]);R[b].premultiply(tour(AX,pit*p[0]-pen*p[1]));if(b<4)R[b].premultiply(tour(AY,yb*p[2]+bal*(b===1?.3:b===2?.7:1)));else if(b>5)R[b].premultiply(tour(AY,bal));if(roul)R[b].premultiply(tour(AZ,roul*(b>3&&b<6?.35:1)))}}
// ---------- The weapon ----------
const PR={},prise=n=>PR[n]??=(()=>{const a=ARMS.find(b=>b.n===n);return a?prises(a,guns[n]):null})(),oe=V(),po=V(),wq=Q(),wp=V(),lq=Q(),lp=V(),gA=V(),gB=V();
/** From the shoulder: where the weapon lies and which way it points. b: hanging low, vis: the eye in the sights. */
function porte(a,st,P,pit){const b=st.arme,vis=st.vis,rl=st.rl,c=R[3];oe.set(.030,.092,-.085).applyQuaternion(R[5]).add(X[5]);wq.setFromAxisAngle(AX,pit);q1.copy(wq).invert();
 const e=a1.copy(oe).applyQuaternion(q1),s=po.set(P.pose==='epaule'?-.045:-.062,-.012,-.030).applyQuaternion(c).add(X[15]).applyQuaternion(q1);
 if(P.pose==='poing')wp.set(e.x*.6+.012,e.y-P.mire-mix(.075,.028,vis),e.z-mix(.40,.46,vis));else if(P.pose==='hanche')wp.set(s.x+.02,s.y-.36,s.z-.20);else if(P.pose==='epaule')wp.set(s.x+.01,s.y+.095,s.z-.10);else wp.set(mix(s.x,s.x*.72+e.x*.28,vis),e.y-P.mire-mix(.070,.018,vis),s.z-P.talon);
 /* the shot: back and a little up */if(st.rec>0){wp.z+=.030*st.rec;wq.premultiply(tour(AX,.035*st.rec,q2))}
 if(rl>0){/* reloading: closer, the well towards the left hand */wp.x-=.045*rl;wp.y-=(P.small?.03:.085)*rl;wp.z+=(P.small?.10:.02)*rl}
 wp.applyQuaternion(tour(AX,pit,q2));if(rl>0)wq.multiply(q2.setFromEuler(E.set((P.small?.28:.20)*rl,.16*rl,(P.small?.10:-.30)*rl,'YXZ')));
 if(b>.002){/* it hangs: across the belly, the muzzle down on the left */const g=gA.copy(P.grip).applyQuaternion(wq).add(wp),bal=st.bal_??0;if(P.small)lq.setFromEuler(E.set(-.85+pit*.2,.12,0,'YXZ'));else lq.setFromEuler(E.set(-.60+pit*.25+.05*Math.abs(bal),.66+bal*.5,-.10,'YXZ'));lp.set(P.small?.045:P.pose==='hanche'?.15:.120+bal*.05,P.small?-.215:-.185+.012*Math.abs(bal),P.small?-.36:-.255-.03*Math.abs(bal)).applyQuaternion(tour(AY,-(st.bl??0)*.5,q2).multiply(c)).add(X[3]);const k=ease(b);g.lerp(lp,k);wq.slerp(lq,k);wp.copy(P.grip).applyQuaternion(wq).negate().add(g)}
 W.q.copy(wq);W.o.copy(wp)}
const tr=V(),tl=V(),qr=Q(),ql=Q(),tb=V(),qb=Q(),pole=V(),surArme=(g,w,q)=>{w.copy(g.w).applyQuaternion(W.q).add(W.o);q.copy(W.q).multiply(g.q)},point=(P,k,w,q)=>{if(k==='x'){w.set(-.185,.075,-.135).applyQuaternion(R[1]).add(X[0]);q.copy(R[1]).multiply(POCHE)}else surArme(P[k],w,q)};
function mains(a,st,P,dt){surArme(P.r,tr,qr);const rl=st.rl;
 if(rl>.001&&P.pose!=='hanche'){const S_=P.arm.shell,Kf=S_?COUPS:CHARGE,u=S_?(st.rt*3)%1:clamp(st.rt);let i=0;while(i<Kf.length-2&&u>Kf[i+1][0])i++;const k=ease((u-Kf[i][0])/(Kf[i+1][0]-Kf[i][0]));point(P,Kf[i][1],tl,ql);point(P,Kf[i+1][1],tb,qb);tl.lerp(tb,k);ql.slerp(qb,k);if(rl<1){surArme(P.l,tb,qb);tl.lerp(tb,1-ease(rl));ql.slerp(qb,1-ease(rl))}}else surArme(P.l,tl,ql);
 const b=st.arme;pole.set(mix(.60,.62,b),mix(-.90,-.62,b),mix(.12,.55,b)).applyQuaternion(R[3]);tient(K.R,tr,qr,pole,st,dt,st.sr,P.small?.30:.46,.20);pole.set(mix(-.46,-.72,b),mix(-.86,-.62,b),mix(.02,.36,b)).applyQuaternion(R[3]);tient(K.L,tl,ql,pole,st,dt,st.sl,P.tient==='garde'?.62:.42,P.tient==='garde'?.55:.20)}
// ---------- Each body ----------
const LQ=Q(),Rs=V();
function neuf(a){return{gd:0,phase:a.t||0,ux:0,uz:1,psi:0,mv:(a.v??0)>.35?1:0,dos:false,pl:[a.yaw,a.yaw],o:[0,0],pasT:1,pasD:[0,0],pas1:0,calme:0,t:Math.random()*9,arme:BASSE.has(a.clip)?1:0,vis:a.target?1:0,low:a.low||a.clip==='accroupi'?1:0,rec:0,rl:0,rt:0,rT:1,air:0,gl:0,pit:a.pitch||0,pen:0,mid:0,bl:0,neuf:1,vu:0,mode:0,fd:1,R:null,x0:V(),sr:[0,0],sl:[0,0],sol:[0,0],g:[0,0]}}
/** The pose of one body for this picture, in its row. 1: everything is in the bones. 2: the movement as it is, only the turns of the arms are shared. */
function pose(a,ligne){avec(RN,XN);let st=a.sq;const libre=!ARME.has(a.clip)||!a.gun&&!a.remote&&(a.puppet||a.state===undefined)/* a figure of the menus or of a film: as it was drawn */;if(!st||S.n-st.vu>20||st.mort&&a.alive!==false){const v=st?.R;st=a.sq=neuf(a);st.R=v}else st.neuf=0;st.vu=S.n;st.mort=a.alive===false;const dt=Math.min(.06,a.sqdt??0);a.sqdt=0;st.t+=dt;const mode=libre?2:1;
 if(st.mode!==mode){if(st.mode&&st.R){for(let i=0;i<NB;i++)st.R[i].copy(st.D[i]);st.x0.copy(st.xD);st.fd=0}st.mode=mode}
 if(mode===2)mouvement(a);else soldat(a,st,dt);
 if(st.fd<1){/* from one kind of pose to the other, softly */st.fd=Math.min(1,st.fd+dt/.16);const k=ease(st.fd);for(let i=0;i<NB;i++){LQ.copy(R[i]);R[i].copy(st.R[i]).slerp(LQ,k)}X[0].lerpVectors(st.x0,X[0],k);tout()}
 if(!st.D){st.D=H.map(Q);st.R=st.R??H.map(Q);st.xD=V()}for(let i=0;i<NB;i++)st.D[i].copy(R[i]);st.xD.copy(X[0]);torsions(R,R6);ecris(ligne);return mode}
/** The movement as the card would draw it. */
function mouvement(a){const A=image(a.f0|0),B=image(a.f1|0),C=image((a.f2??a.f1)|0),m=a.mix,k=a.fr??0,wa=1-m,wb=m*(1-k),wc=m*k;for(let b=0;b<=NB;b++){const i=b*4,o=R[b],qa=A.q,qb=B.q,qc=C.q;let x=qb[i]*wb,y=qb[i+1]*wb,z=qb[i+2]*wb,w=qb[i+3]*wb;let s=qb[i]*qc[i]+qb[i+1]*qc[i+1]+qb[i+2]*qc[i+2]+qb[i+3]*qc[i+3]<0?-wc:wc;x+=qc[i]*s;y+=qc[i+1]*s;z+=qc[i+2]*s;w+=qc[i+3]*s;if(wa>0){s=x*qa[i]+y*qa[i+1]+z*qa[i+2]+w*qa[i+3]<0?-wa:wa;x+=qa[i]*s;y+=qa[i+1]*s;z+=qa[i+2]*s;w+=qa[i+3]*s}o.set(x,y,z,w).normalize();
  const h=b<NB?H[b]:V0,j=b*12,p=n=>A.m[j+n]*wa+B.m[j+n]*wb+C.m[j+n]*wc;(b<NB?X[b]:W.o).set(p(0)*h.x+p(1)*h.y+p(2)*h.z+p(3),p(4)*h.x+p(5)*h.y+p(6)*h.z+p(7),p(8)*h.x+p(9)*h.y+p(10)*h.z+p(11))}W.q.copy(R[GUN]);W.brut=1}
function soldat(a,st,dt){W.brut=0;const cy=Math.cos(a.yaw),sy=Math.sin(a.yaw),vx=a.vx??0,vz=a.vz??0,film=!a.remote&&a.vitx===undefined&&(a.puppet||a.state===undefined),e=k=>1-Math.exp(-dt*k),P=a.gun?prise(a.gun):null,mx=vx*cy-vz*sy,mz=vx*sy+vz*cy,v=Math.hypot(mx,mz);
 st.vol=a.clip==='saut';st.air+=((st.vol?1:0)-st.air)*e(14);if(st.air<.01)st.air=0;st.gl=clamp(st.gl+(a.glisse||a.clip==='glisse'?dt*6.5:-dt*5));st.low+=((a.low||a.clip==='accroupi'?1:0)-st.low)*e(9);if(st.low<.004)st.low=0;
 const charge=a.clip==='recharge'||a.reload>0;if(charge&&!st.ch){st.rt=0;st.rT=a.reload>1.02?a.reload:(P?.arm.load??2.2)}st.ch=charge;if(charge)st.rt=Math.min(.995,st.rt+dt/st.rT);st.rl+=((charge&&P&&st.rt<.97?1:0)-st.rl)*e(12);if(st.rl<.004)st.rl=0;
 const bas=BASSE.has(a.clip)&&!charge&&!(a.recul>.05)&&!a.glisse,vise=!bas&&!charge&&(a.target||a.recul>.05||a.glisse||a.state==='combat')?1:0;st.arme+=((bas?1:0)-st.arme)*e(bas?5:12);if(st.arme<.004)st.arme=0;st.vis+=(vise*(v>3.2?.35:1)-st.vis)*e(9);st.rec=a.recul??0;const pit=st.pit=clamp(a.pitch??0,-1.25,1.25);
 const court=v>4.2||a.clip==='sprint'?1:0,nu=!P,poing=P?.small;st.bl+=((nu||poing||P.pose==='hanche'?0:-.34*(1-.45*st.arme))*(1-.5*court)-st.bl)*e(8);
 if(film){/* a film gives the steps itself */mouvement(a);W.brut=0;const j=clamp(a.jambes??0,-.6,.6);if(j){tour(AY,j,q1);for(const b of BAS)R[b].premultiply(q1);X[0].applyQuaternion(q1)}FF[0].copy(X[12]).applyAxisAngle(AY,j);FF[1].copy(X[20]).applyAxisAngle(AY,j);if(!j){FF[0].copy(X[12]);FF[1].copy(X[20])}st.mid=j;st.mv=0;st.phase=a.t}
 else jambes(a,st,dt,mx,mz,v);
 // Leaning into the run, and as the blows and the stops push.
 const pen=.03+clamp(-mz,0,9)*.024-clamp(mz,0,5)*.012+st.low*(.26+.10*st.mv)+st.air*.10-st.gl*.42;st.pen+=(pen-st.pen)*e(9);vide();
 if(nu){const r=clamp((v-2)/1.4),t=film?a.t:st.phase;ajoute('marche_libre',t,st.mv*(1-r),HAUT);ajoute('court_libre',t,st.mv*r,HAUT);ajoute('vise',st.t/2.7,1-st.mv,HAUT)}else ajoute('vise',st.t/2.7,1,HAUT);
 const yb=mix((st.mid??0),-st.psi,ease(st.mv)),bal=(nu?.03:.05)*st.mv*clamp(v/5)*Math.cos(st.phase*PI*2);st.bal_=2.2*bal*(nu?0:1);buste(pit,st.pen-(a.penZ??0)*1.0,yb,bal+st.bl,-(a.penX??0));/* the head goes to the stock */if(P&&P.pose==='fusil'&&st.vis>.02){const k=st.vis*(1-st.arme)*(1-st.rl);R[4].premultiply(tour(AZ,-.12*k));R[5].premultiply(tour(AZ,-.19*k)).premultiply(tour(AX,-.05*k))}if(st.rl>0)R[5].premultiply(tour(AX,-.24*st.rl)).premultiply(tour(AY,.12*st.rl));
 if(st.rec>0)for(const b of[2,3,6,7,8,9,14,15,16,17,4,5])R[b].premultiply(tour(AX,.030*st.rec*(b===5?.4:1)));
 sol(a,st,dt,v,cy,sy,film);if(st.gl<.02)assied(FF);tout();LK.forEach((L,i)=>jambe(L,FF[i]));
 if(P){porte(a,st,P,pit);mains(a,st,P,dt)}else{/* arms that hang */const k=1-st.mv;if(k>.01)for(const L of LK){const q=-L.k,s=L.k>0?'L':'R';tr.set(q*.262,.83-st.low*.30,-.05-st.low*.22).applyAxisAngle(AY,yb*.4);bras(L,tr,qr.copy(R[3]).multiply(PEND[s]),pole.set(q*.55,-.1,.85),st,dt,k)}W.o.set(0,-50,0);W.q.identity()}
 if(P)W.o.add(a1.copy(P.decale).applyQuaternion(W.q))}
/** The matrices, as the card reads them. */
function ecris(l){let o=l*LARG*4;for(let b=0;b<TOUT;b++){const q=b===GUN?W.q:R[b],h=b<NB?H[b]:b===GUN?V0:H[VERS[b-23]],p=b<NB?X[b]:b===GUN?W.o:X[VERS[b-23]],x=q.x,y=q.y,z=q.z,w=q.w,x2=x+x,y2=y+y,z2=z+z,a=1-(y*y2+z*z2),c=x*y2-w*z2,d=x*z2+w*y2,e=x*y2+w*z2,f=1-(x*x2+z*z2),g=y*z2-w*x2,i=x*z2-w*y2,j=y*z2+w*x2,k=1-(x*x2+y*y2);
  data[o]=a;data[o+1]=c;data[o+2]=d;data[o+3]=p.x-(a*h.x+c*h.y+d*h.z);data[o+4]=e;data[o+5]=f;data[o+6]=g;data[o+7]=p.y-(e*h.x+f*h.y+g*h.z);data[o+8]=i;data[o+9]=j;data[o+10]=k;data[o+11]=p.z-(i*h.x+j*h.y+k*h.z);o+=12}}
const L0=[],sp=new T.Sphere(V(),1.5);
/** Before the picture: the nearest ones that one sees get a skeleton. a.sqS: the row, a.sqM: what the bones already hold. */
function choisit(list,cam,f,zoom=1){S.n++;const t0=performance.now(),e=cam.position,far=S.loin*zoom;L0.length=0;for(const a of list){a.sqS=-1;if(a.hidden||a.gene||!kinds[a.kind]?.hum||a.alive===false&&a.t>.999/* he lies still: the card does it */)continue;const was=S.n-a.sqN<2,d=Math.hypot(a.x-e.x,a.y-e.y,a.z-e.z);if(d>far*(was?1.12:1))continue;sp.center.set(a.x,a.y+.95*a.size,a.z);sp.radius=1.5*a.size;if(!f.intersectsSphere(sp))continue;/* one does not change back and forth */a.sqd=(was?d*.8:d)*(a.alive===false?1.6:1);L0.push(a)}
 if(L0.length>S.max)L0.sort((a,b)=>a.sqd-b.sqd);const n=Math.min(L0.length,S.max,MAX);for(let i=0;i<n;i++){const a=L0[i];try{a.sqM=pose(a,i);a.sqS=i;a.sqN=S.n}catch(x){S.rate=x;a.sq=null;a.sqS=-1}}if(n)tex.needsUpdate=true;S.poses=n;const t=performance.now()-t0;S.ms+=(t-S.ms)*.05;S.der=t}
const by=new T.Matrix4,bm=new T.Matrix4,un=V(1,1,1),HA=[0,.25,.6,1,1,1,1,1,1,1,0,0,0,0,1,1,1,1,0,0,0,0,1];
/** The matrix of a bone as it is drawn, from the place of the body at rest to the world. For the near ones as for the far ones. part: the share of the upper body (haut) of what one looks at. */
S.os=(a,b,M,part)=>{const e=bm.elements,s=a.size*(kinds[a.kind]?.ech??1);let pp=0,tw=0,re=0,px=0,pz=0,h=1;const pres=a.sqS>=0&&S.n-a.sqN<2;if(pres){const o=(a.sqS*LARG+b*3)*4;for(let r=0;r<3;r++)for(let c=0;c<4;c++)e[c*4+r]=data[o+r*4+c]}else{const c=b>22?VERS[b-23]:b,A=image(a.f0|0).m,B=image(a.f1|0).m,C=image((a.f2??a.f1)|0).m,m=a.mix,k=a.fr??0;for(let r=0;r<3;r++)for(let x=0;x<4;x++){const i=c*12+r*4+x;e[x*4+r]=A[i]*(1-m)+(B[i]*(1-k)+C[i]*k)*m}}
 e[3]=e[7]=e[11]=0;e[15]=1;if(!pres||a.sqM===2){h=part??HA[b>22?7:b]??0;if(!(a.pitch>5)){pp=(a.pitch??0)*h+(a.recul??0)*h*.10;px=a.penX??0;pz=a.penZ??0}tw=limite(a)*(1-h*h*(3-2*h));re=a.recul??0;
  if(pp){by.makeRotationX(pp).setPosition(0,1.25-1.25*Math.cos(pp),-1.25*Math.sin(pp));bm.premultiply(by)}if(tw){by.makeRotationY(tw);bm.premultiply(by)}const p=b<22?a1.copy(H[b]).applyMatrix4(bm):a1.set(e[12],e[13],e[14]),y=clamp(p.y,0,2)*(.6+.4*h);e[12]+=px*y;e[13]+=a.bas??0;e[14]+=pz*y+re*h*.035}else e[13]+=a.bas??0;
 return M.copy(by.makeRotationY(a.yaw).scale(a2.set(s,s,s)).setPosition(a.x,a.y,a.z)).multiply(bm)};
/** The muzzle of the weapon of somebody near, where it is drawn: the tracer leaves from there. */
const bo=new T.Matrix4;S.bouche=(a,o)=>{if(!(a.sqS>=0&&S.n-a.sqN<2&&a.sqM===1&&a.gun))return false;const A=prise(a.gun)?.arm;if(!A)return false;S.os(a,GUN,bo);o.set(0,A.muzzle[1]-.055-A.grip[1],.083+A.grip[0]-A.muzzle[0]).applyMatrix4(bo);return true};
/** While the game loads: the movements of the legs, and the grips of every weapon. */
S.prepare=()=>{for(const k of['marche','trot','court','vite','vise','accroupi','marche_libre','court_libre'])if(D.clips[NOMS[k]??k])mv(k);for(const n in guns)prise(n)};
Object.assign(S,{choisit,pose,X:XN,R:RN,H,prise,W,K,data,LARG,image});return S}
