// What the two hands do besides shooting: a plate slid into the vest, a bandage rolled around the arm, a grenade thrown, a thing picked up.
import * as T from 'three';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ease=k=>k*k*(3-2*k),ramp=(t,a,b)=>ease(clamp((t-a)/(b-a)));
/** Value of a list of keys [t, …numbers] at time t. */
const at=(K,t)=>{let i=0;while(i<K.length-2&&t>K[i+1][0])i++;const k=ease(clamp((t-K[i][0])/(K[i+1][0]-K[i][0])));return K[i].slice(1).map((v,j)=>v+(K[i+1][j+1]-v)*k)};
export function gestures({GUNS,W,hands,ready,play}){
 const all=new T.Group,M=new T.Matrix4,M2=new T.Matrix4,Q=new T.Quaternion,E=new T.Euler,q=new T.Quaternion,p=V(),f=V(),n=V(),e=V();hands.add(all);
 const own=o=>{o.visible=false;all.add(o);return o},one=k=>own(W.single(k));
 const plaque=one('plaque_balle'),poche=own(new T.Group),rabat=new T.Group,rouleau=one('bandage_rouleau'),bras=own(new T.Group);
 poche.add(W.single('pochette'));rabat.add(W.single('pochette_rabat'));poche.add(rabat);
 // The bandage grows turn by turn: its triangles are put in the order of the hand that goes round.
 let wrap;{const s=W.single('bandage_bras').children[0],g=s.geometry.index?s.geometry.toNonIndexed():s.geometry.clone(),P=g.attributes.position,c=P.count/3,L=[];for(let i=0;i<c;i++){const m=k=>(P.array[i*9+k]+P.array[i*9+3+k]+P.array[i*9+6+k])/3,z=m(2),a=(Math.atan2(m(1),m(0))/6.2832+1)%1;L.push([z+a*.052,i])}
  L.sort((a,b)=>a[0]-b[0]);for(const k in g.attributes){const A=g.attributes[k],s=A.itemSize*3,o=A.array.slice();L.forEach(([,i],j)=>A.array.set(o.subarray(i*s,i*s+s),j*s))}s.material.side=T.DoubleSide;wrap=new T.Mesh(g,s.material);wrap.userData.n=c;bras.add(wrap)}
 const under=new T.Mesh(new T.CylinderGeometry(.0655,.0595,1,22,1,true).rotateX(Math.PI/2),wrap.material);bras.add(under);
 const bande=own(new T.Mesh(new T.BoxGeometry(1,1,.0022),wrap.material));ready(all);
 /** From the axes of the eye to those of the weapon, which moves. */
 function eye(y=0,z=0){hands.updateMatrix();M.copy(hands.matrix).invert();Q.setFromRotationMatrix(M);M.multiply(M2.makeTranslation(0,y,z))}
 const put=(o,x,y,z,a=0,b=0,c=0)=>{o.visible=true;o.position.set(x,y,z).applyMatrix4(M);o.quaternion.setFromEuler(E.set(a,b,c,'YXZ')).premultiply(Q)};
 const hand=(side,P,F,N,off,c,k,elbow)=>GUNS.free(p.copy(P).applyMatrix4(M),f.copy(F).applyQuaternion(Q),n.copy(N).applyQuaternion(Q),off,c,side,k,elbow&&e.copy(elbow).applyMatrix4(M));
 function down(a,k){if(!a.o||!k&&a.two)return;a.o.position.y-=.55*k;a.o.position.z=.10*k;a.o.rotation.x=-.7*k;if(k>.97)a.o.visible=false}
 let was=null,step=0;const cue=(b,i,t,T0,...L)=>{if(was!==b){was=b;step=0}if(step===i&&t>=T0){step++;for(const[s,v,r]of L)play(s,v,r)}};
 /** The plate alone: shown for a moment, then pushed down into the vest, against the chest. */
 function plate(b,t){const g=(b.next?1:ramp(t,0,.14))*(1-ramp(t,.84,1)),[x,y,z,rx,rz]=at([[0,-.17,-.62,-.40,.7,.35],[.26,-.02,-.205,-.56,-.10,.07],[.40,0,-.215,-.54,-.16,0],[.52,0,-.270,-.46,-.38,0],[.74,0,-.520,-.36,-.34,0],[1,0,-.62,-.24,-.34,0]],t),hit=t>.74&&t<.84?Math.sin((t-.74)/.10*Math.PI)*.020:0,C=V(x,y-hit,z);
  put(plaque,C.x,C.y,C.z,rx,0,rz);plaque.visible=t<.82;const w=q.setFromEuler(E.set(rx,0,rz,'YXZ')).clone(),r=(i,j,k)=>V(i,j,k).applyQuaternion(w),push=ramp(t,.40,.54),off=ramp(t,.80,1);
  // Left: carries it by the side, then both palms push on its upper edge.
  const L=r(-.108,-.03,.006).lerp(r(-.062,.150,.012),push).add(C).add(V(-.05*off,-.10*off,0));hand(-1,L,r(.50,.74,-.35).lerp(r(.52,-.10,-.82),push),r(.62,-.05,-.78).lerp(V(0,-1,-.05),push),.028,'appui',g,V(-.40,-.66,-.12));
  const o=ramp(t,.20,.48),P=V(.24,-.52,-.30).lerp(r(.066,.152,.012).add(C),o).add(V(.05*off,-.10*off,0));hand(1,P,V(-.40,.10,-.9),V(-.15,-.98,-.1),.030,'appui',g,V(.42,-.66,-.12));
  cue(b,0,t,.04,['pas1',.3,1.8]);cue(b,1,t,.46,['herbe0',.55,1.6]);cue(b,2,t,.60,['recharge',.4,.85]);cue(b,3,t,.74,['recharge0',.95,.55],['pas1',.6,1.4]);return g}
 const POIGNET=V(.02,-.125,-.43),COUDE=V(-.415,-.44,-.15),LONG=COUDE.clone().sub(POIGNET).normalize(),UP=V(0,1,0).addScaledVector(LONG,-LONG.y).normalize(),SIDE=V().crossVectors(LONG,UP).normalize();
 function heal(b,t){const g=ramp(t,0,.10)*(1-ramp(t,.93,1)),open=ramp(t,.155,.235),[x,y,z,a]=at([[0,-.12,-.66,-.32,.3],[.11,-.035,-.215,-.40,-.42],[.36,-.035,-.215,-.40,-.42],[.46,-.16,-.72,-.30,.2]],t);
  poche.visible=t<.46;if(poche.visible){put(poche,x,y,z,a,.12,.03);rabat.rotation.x=open*2.05}const w=q.setFromEuler(E.set(a,.12,.03,'YXZ')).clone(),r=(i,j,k)=>V(i,j,k).applyQuaternion(w),O=V(x,y,z);
  // Turns of the bandage: from the wrist to the elbow.
  const u=clamp((t-.47)/(.85-.47)),turn=u*3.6*Math.PI*2-.9,tight=ramp(t,.85,.89)*(1-ramp(t,.905,.94)),shake=Math.sin(u*3.6*Math.PI*2)*.006,up=ramp(t,.36,.46),off=ramp(t,.93,1);
  const bob=V(0,shake-.04*tight*0,shake*.5),P=POIGNET.clone().add(bob),C=COUDE.clone().add(bob),along=P.clone().addScaledVector(LONG,.075+.135*u),ring=V().addScaledVector(UP,Math.sin(turn)).addScaledVector(SIDE,Math.cos(turn));
  // Left hand: holds the pouch, then the arm comes across, fist closed.
  const F=LONG.clone().negate(),N=V(-.25,.15,.95),fist=P.clone().addScaledVector(F,.093).addScaledVector(N.clone().addScaledVector(F,-N.dot(F)).normalize(),.03);
  const hold=r(-.058,.070,.030).add(O),dx=V(-.24,-.56,-.26);hand(-1,hold.lerp(fist,up),r(.30,.62,-.72).lerp(F,up),r(.95,.05,.05).lerp(N,up),.028,up>.5?'poing':'appui',g,dx.lerp(C,up));
  bras.visible=u>0&&off<1;if(bras.visible){const h=GUNS.G[-1],d=h.bones[1].position.clone().normalize();bras.quaternion.setFromUnitVectors(V(0,0,1),d).premultiply(h.o.quaternion);bras.position.copy(d.multiplyScalar(.138)).add(V(-.009,-.019,0)).applyQuaternion(h.o.quaternion).add(h.o.position);const s=1.22-.05*tight,l=.150*clamp(u*1.04);under.scale.z=l;under.position.z=-.078+l/2;bras.scale.set(s,s,1);wrap.geometry.setDrawRange(0,Math.floor(wrap.userData.n*clamp(u*1.04))*3)}
  // Right hand: unzips, takes the roll, goes round the arm, pulls hard, pats.
  const zip=r(.045-.09*ramp(t,.11,.16),.172,-.0).add(O),flap=V(0,.16,.030).applyAxisAngle(V(1,0,0),open*2.05).applyQuaternion(w).add(O),inside=r(.012,.115,.028).add(O),far=V(.17,-.12,-.40),circle=along.clone().addScaledVector(ring,.118+.015*Math.cos(turn*2)),pulled=V(.24,-.02,-.36);
  const R=V(.16,-.45,-.30).lerp(zip,ramp(t,.05,.11)).lerp(flap,ramp(t,.155,.175)).lerp(inside,ramp(t,.235,.285)).lerp(far,ramp(t,.31,.39)).lerp(circle,ramp(t,.42,.475)).lerp(pulled,ramp(t,.85,.89)).lerp(along.clone().addScaledVector(UP,.09),ramp(t,.905,.94));
  const wrapF=V(-.62,.12-.22*ring.y,-.72),wrapN=V(-.55-.25*ring.x,-.55*ring.y-.15,-.25),k=ramp(t,.42,.475),last=ramp(t,.905,.94);hand(1,R,V(-.50,-.05,-.86).lerp(V(-.25,-.80,-.52),ramp(t,.235,.285)*(1-ramp(t,.31,.39))).lerp(wrapF,k).lerp(V(-.8,.1,-.55),last),V(-.55,-.82,.0).lerp(wrapN,k).lerp(V(0,-1,-.2),last),.036,k>0&&last<.5?'charg':'charg',g);
  rouleau.visible=t>.235&&t<.905;if(rouleau.visible){const s=ramp(t,.27,.30),h=inside.clone().lerp(R,s);put(rouleau,h.x,h.y,h.z);const ax=LONG.clone().lerp(V(1,0,0),1-k).normalize();rouleau.quaternion.setFromUnitVectors(V(0,0,1),ax).multiply(q.setFromAxisAngle(V(0,0,1),-turn*2.4*k)).premultiply(Q);rouleau.scale.set(1-.42*u,1-.42*u,.92)}
  bande.visible=t>.475&&t<.905;if(bande.visible){const A=along.clone().addScaledVector(ring,.078).lerp(along.clone().addScaledVector(UP,.05),ramp(t,.85,.89)),d=R.clone().sub(A),l=d.length();d.normalize();const n_=V().crossVectors(d,LONG).normalize(),y_=V().crossVectors(n_,d);bande.position.copy(A).addScaledVector(d,l/2).applyMatrix4(M);bande.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(d,y_,n_)).premultiply(Q);bande.scale.set(l,.052,1)}
  cue(b,0,t,.03,['pas1',.3,1.8]);cue(b,1,t,.12,['herbe1',.7,2]);cue(b,2,t,.18,['herbe0',.8,1.5]);cue(b,3,t,.30,['pas1',.3,1.9]);for(let i=0;i<4;i++)cue(b,4+i,t,.49+i*.095,['herbe'+i%2,.55,1.25+i*.08]);cue(b,8,t,.86,['herbe1',.9,1.8]);cue(b,9,t,.92,['pas1',.4,1.6]);return g}
 /** Both hands at work on something in front: a terminal, a bomb, a friend on the ground. */
 function work(b,t){const g=ramp(t,0,.10)*(1-ramp(t,.94,1)),s=(1-t)*b.T;if(b.k==='tag'){const k=Math.max(0,Math.sin(s*7.5))*.055;hand(-1,V(-.015,-.215-k,-.43),V(.62,-.18,-.76),V(.05,-1,-.1),.03,'appui',g);hand(1,V(.02,-.185-k,-.42),V(-.62,-.18,-.76),V(-.05,-1,-.1),.03,'appui',g);cue(b,Math.floor(((1-s/b.T)*b.T)*1.19),t,0,['pas1',.3,.8])}
  else{const k=i=>Math.max(0,Math.sin(s*9+i*2.2)*Math.sin(s*2.3+i))*.035;hand(-1,V(-.075+Math.sin(s*2.1)*.02,-.165-k(0),-.44-k(0)),V(.28,.10,-.95),V(.15,-.95,-.2),.03,'charg',g);hand(1,V(.085+Math.sin(s*1.7+1)*.02,-.160-k(1),-.44-k(1)),V(-.28,.10,-.95),V(-.15,-.95,-.2),.03,'charg',g)}return g}
 /** On one's back, a dog on the chest: both hands hold its neck away, then turn it at once. */
 function dogs(b){const s=(1-b.t),w=k=>Math.sin(s*k*6.283),K=clamp(b.kill),tw=ramp(K,.25,.6),g=b.on,jx=w(3)*.012,jy=w(5)*.014;const L=V(-.085+jx+.09*tw,-.055+jy+.10*tw,-.52),R_=V(.085+jx-.10*tw,-.065+jy-.04*tw,-.52);
  hand(-1,L,V(.25+.5*tw,.72,-.60),V(.90,-.1,-.25+.4*tw),.03,'appui',g,V(-.36,-.42,-.12));hand(1,R_,V(-.25-.4*tw,.72-.5*tw,-.60),V(-.90,-.1,-.25),.03,'appui',g,V(.36,-.42,-.12));cue(b,0,K,.3,['herbe1',.9,1.6]);return g}
 // ---------- In the air ----------
 const toggle=s=>{const g=own(new T.Group),web=new T.MeshStandardMaterial({color:0x33362a,roughness:.95}),grip=new T.MeshStandardMaterial({color:0x9a3a14,roughness:.8}),b=new T.Mesh(new T.CapsuleGeometry(.013,.115,4,10).rotateZ(Math.PI/2),grip);g.add(b);const line=(a,c,w)=>{const o=new T.Mesh(new T.BoxGeometry(w,a.distanceTo(c),.005),web);o.position.copy(a).add(c).multiplyScalar(.5);o.quaternion.setFromUnitVectors(V(0,1,0),c.clone().sub(a).normalize());g.add(o)};for(const i of[-1,1])line(V(i*.056,0,0),V(0,.105,.004),.016);line(V(0,.10,.004),V(-s*.05,1.5,.22),.022);return g},TG={1:toggle(1),[-1]:toggle(-1)};ready(TG[1]);ready(TG[-1]);
 /** Free fall: arms open in the wind. Under the canopy: both hands on the handles, the one that pulls makes it turn. */
 function fly(veil,{now,pitch,s,f:push,g}){for(const o of all.children)o.visible=false;eye(0,veil?-.13:-.08);const B=q.setFromAxisAngle(V(1,0,0),-pitch*(veil?.72:.35)).clone(),r=(x,y,z)=>V(x,y,z).applyQuaternion(B);
  for(const k of[-1,1]){if(!veil){const j=(a,b)=>Math.sin(now*a+k*1.7)*b;hand(k,r(k*(.36+j(9,.006))-s*.03,-.13+j(23,.004)+j(7,.007)-s*k*.05,-.50+j(11,.005)-push*-.05),r(k*.22,.16+j(17,.03),-1),r(k*-.12,-1,-.12),.02,'ouvert',1,r(k*.60,-.34,-.02));continue}
   T_[k]+=((Math.max(0,s*k)*.17+Math.max(0,-push)*.15-Math.max(0,push)*.03)-T_[k])*.12;const w=Math.sin(now*1.7+k)*.005+Math.sin(now*5.1+k*2)*.002,P=r(k*.265,.115-T_[k]+w-.5*(1-g),-.43),o=TG[k];o.visible=true;o.position.copy(P).applyMatrix4(M);o.quaternion.copy(Q).multiply(B);
   hand(k,P.clone(),r(-k*.06,.94,-.34),r(-k*.05,-.34,-.94),.020,'poing',1,r(k*.36,-.42,-.12))}}
 const T_={1:0,[-1]:0};
 // ---------- In the water: [t, sideways, up, forward], the same way for both arms ----------
 const BRASSE=[[0,.050,-.115,-.56],[.13,.055,-.115,-.60],[.32,.40,-.16,-.47],[.48,.33,-.33,-.29],[.60,.10,-.31,-.27],[.76,.055,-.19,-.42],[1,.050,-.115,-.56]],CRAWL=[[0,.13,-.07,-.58],[.13,.11,-.17,-.60],[.32,.06,-.44,-.36],[.47,.22,-.62,-.02],[.62,.50,-.36,.04],[.80,.40,.00,-.32],[1,.13,-.07,-.58]];
 let na=0,MEM={};
 function nage({k,t,sous,pitch,dt}){for(const o of all.children)o.visible=false;na=Math.min(1,na+dt*2.2);eye(sous?-.02:-.045,.02);const B=q.setFromAxisAngle(V(1,0,0),sous?0:-pitch*.55).clone(),r=(x,y,z)=>V(x,y,z).applyQuaternion(B),b=-.42*(1-ease(na));
  for(const s of[-1,1]){let P,F_,N_,c,e_;if(k==='crawl'){const u=(t+(s>0?0:.5))%1,[x,y,z]=at(CRAWL,u),tire=ramp(u,.08,.22)*(1-ramp(u,.44,.56)),haut=ramp(u,.52,.66)*(1-ramp(u,.86,1));P=r(x*s,y,z);F_=r(-s*.12,.05,-1).lerp(r(-s*.10,-.92,-.40),tire).lerp(r(-s*.30,-.25,-.92),haut);N_=r(-s*.10,-1,-.05).lerp(r(-s*.20,-.35,.92),tire);c='ouvert';e_=r(s*(.42+.22*haut),-.40+.42*haut,-.02)}
   else if(k==='brasse'){const[x,y,z]=at(BRASSE,t),o=ramp(t,.13,.32),i=ramp(t,.36,.54),f=ramp(t,.62,.80);P=r(x*s,y,z);F_=r(-s*.04,.02,-1).lerp(r(s*.42,-.10,-.88),o*(1-i)).lerp(r(-s*.42,-.32,-.86),i*(1-f));N_=r(s*.28,-.95,0).lerp(r(s*.62,-.46,.62),o*(1-i)).lerp(r(-s*.62,.05,.70),i*(1-f));c='ouvert';e_=r(s*(.40+.16*o*(1-f)),-.40,-.04)}
   else if(k==='echelle'){const u=(t+(s>0?0:.5))%1,m=ramp(u,.62,1);P=r(s*.165,.17-.50*Math.min(1,u/.62)+.50*m,-.455+.09*Math.sin(m*3.14));F_=r(-s*.55,.50,-.70);N_=r(-s*.05,-.42,-.90);c='poing';e_=r(s*.40,-.55,-.05)}
   else{const w=t*6.283+(s>0?.5:0),g=Math.sin(w);P=r(s*(.28+.085*g),-.205+.018*Math.cos(2*w),-.45+.03*Math.cos(w));F_=r(s*(.10+.30*g),.10,-1);N_=r(-s*.42*Math.cos(w),-1,.08);c='ouvert';e_=r(s*.50,-.48,-.08)}
   P.y+=b;/* from one stroke to the other the arms do not jump */const m=MEM[s],w=Math.exp(-dt*15);if(m)[P,F_,N_,e_].forEach((v,i)=>m[i].copy(v.lerp(m[i],w)));else MEM[s]=[P,F_,N_,e_].map(v=>v.clone());hand(s,P,F_,N_,.020,c,1,e_)}}
 // ---------- Short gestures of the left hand, over the weapon ----------
 let shot=null;const start=k=>{shot={k,t:0,T:k==='lance'?.62:k==='griffe'?.46:.42}};
 function quick(s){const t=s.t/s.T;if(s.k==='lance'){const g=ramp(t,0,.08)*(1-ramp(t,.62,1)),P=at([[0,-.27,.03,-.20],[.30,-.09,.10,-.60],[.55,-.02,-.10,-.62],[1,-.12,-.40,-.40]],t),k=ramp(t,.05,.30);hand(-1,V(...P),V(.05,.95,-.1).lerp(V(.22,-.10,-1),k),V(.1,.05,-1).lerp(V(.05,-.95,-.4),k),.03,k>.3?'ouvert':'charg',g)}
  else{const g=ramp(t,0,.35)*(1-ramp(t,.6,1)),P=at([[0,-.12,-.34,-.40],[.42,-.05,-.20,-.62],[1,-.12,-.42,-.34]],t);hand(-1,V(...P),V(.15,-.35,-1),V(.15,-1,.1),.03,t>.42?'charg':'ouvert',g)}}
 /** The hands of an infected: held out in front, fingers hooked; each blow is given by the other one. */
 let bras_=1,neuf_=null;function griffes(s){const n=performance.now()/1000,t=s?s.t/s.T:0;if(s&&neuf_!==s){neuf_=s;bras_=-bras_}for(const k of[-1,1]){const w=s&&k===bras_?Math.sin(clamp(t*1.25)*Math.PI):0,up=s&&k===bras_?Math.sin(clamp(t*3)*Math.PI)*.12:0,j=Math.sin(n*1.9+k*1.3)*.012+Math.sin(n*4.7+k)*.005;hand(k,V(k*(.185-.20*w),-.185+j+up-.03*w,-.44+Math.cos(n*1.5+k)*.012-.17*w),V(-k*(.10+.42*w),.42-.62*w,-.90),V(-k*.12,-.55-.25*w,-.62),.03,'charg',1,V(k*.34,-.52,-.10))}}
 /** b: what the player is busy with. Returns true when the weapon is out of sight. */
 function tick(a,b,dt){for(const o of all.children)o.visible=false;if(shot&&(shot.t+=dt)>=shot.T)shot=null;let g=0;if(b){shot=null;eye(...(b.k==='plaque'?[.02,-.02]:b.k==='soin'?[.06,-.14]:[.03,-.06]));const t=clamp(1-b.t/b.T);g=b.k==='plaque'?plate(b,t):b.k==='soin'?heal(b,t):b.k==='chien'?dogs(b):work(b,t)}else{was=null;if(a.mort){eye();griffes(shot)}else if(shot){eye();quick(shot)}}down(a,g);return g>.05}
 return{nage(o){if(!o){na=0;MEM={};return}nage(o)},tick,fly,start,get on(){return!!shot},own:{plaque,poche,rabat,rouleau,bras,bande}}}
