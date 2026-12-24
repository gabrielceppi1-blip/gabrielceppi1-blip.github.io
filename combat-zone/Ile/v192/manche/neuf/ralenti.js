// The replay (« ralenti »). What everybody does on a small map is kept for eight seconds, twenty times a second: place, look, movement, weapon, life, every shot. When somebody falls, the last moments are seen again through the eyes of the one who did it, with the true bodies and his weapon in the hands.
// Nothing is asked of the other computers: each one shows what it has seen itself. Switched off (options), nothing is kept and nothing is counted.
//   tick(dt)      with the match: keeps one line for each body every twentieth of a second
//   tir, boum, mort   what happens between two lines
//   joue(d, o)    shows the death d again; yeux(a) sees with the eyes of a living one; corps() looks at one's own body on the ground
//   image(dt, now, draw)   draws one picture: jeu.js lends the hands, the eye and the weapon for the time of this picture and takes them back (prete)
import {v3} from './monde.js';
const N=172,M=22,F=19,PAS=.05,clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),ang=a=>Math.atan2(Math.sin(a),Math.cos(a)),mix=(a,b,k)=>a+(b-a)*k,lisse=k=>(k=clamp(k),k*k*(3-2*k));
/* one line: number, x, y, z, yaw, pitch, movement, where in it, its pace, flags, weapon, speed x, speed z, life, aiming, reload, height of the eye, run, cuts */
const U=0,X=1,Y=2,Z=3,YAW=4,PIT=5,CLIP=6,OU=7,PACE=8,FL=9,GUN=10,VX=11,VZ=12,PV=13,VISE=14,RECH=15,OEIL=16,COURT=17,COUPE=18,BAS=1,VIF=2,SOL=4,CACHE=8,NADE=16,GRIFFE=32,CIBLE=64,GLISSE=128;
/** c: {W, PP, AI, ARMS, NONE, opt, phone, scene, moi(), prete(o,f), nades, tracer, son(name, place, v), coup(name, v), poussiere(p), sang(p,d), souffle(p,r), glisse(a), marque()}. */
export function ralenti(c){const{W,PP,AI,ARMS,NONE,opt,phone}=c,CL=Object.keys(PP.clips),IC=new Map(CL.map((k,i)=>[k,i]));
const S={on:false,t:0,n:0,vu:'',sourd:false,occupe:false,vise:0,fini:null,d:null};let D=null,TT=null,CT=null,num=0,lu=0,acc=0;
/** Who each number is: name, body, colour, side, weapon… as long as one line speaks of him. */
const QUI=new Map,TIRS=Array.from({length:220},()=>({t:-1,u:0,a:v3(),b:v3(),c:'',s:'',k:''}));let iT=0;const MORTS=[],BOUMS=[];
const actif=()=>!phone&&opt.ralenti!==0,suit=()=>S.on&&actif();
/** My own body: nobody sees it in the first person, so it is made here, for those who look at me. */
const MOI=PP.make('soldat',{puppet:1,clip:'repos',hidden:true});let moiVif=false,moiNum=0;
const neuf=(a,o)=>{const u=++num;QUI.set(u,{u,...o});a.r_id=u;return u};
/** The number of a body: another one for each life. */
function numero(a){if(a.player)return moiNum;if(!a.r_id||a.alive&&!a.r_vif)neuf(a,{nom:a.name,kind:a.kind,tint:a.tint,size:a.size??1,team:a.team,pid:a.pid,bot:!a.remote});a.r_vif=a.alive;return a.r_id}
function commence(){if(!D){D=new Float32Array(N*M*F);TT=new Float64Array(N);CT=new Uint8Array(N)}S.on=true;S.n=lu=acc=0;MORTS.length=BOUMS.length=0;QUI.clear();moiVif=false;moiNum=0;for(const s of TIRS)s.t=-1;for(const a of AI.actors)a.r_id=0}
function arrete(){S.on=false;coupe();for(const p of FILMS.values())p.q.r_id=0;FILMS.clear();QUI.clear();MORTS.length=BOUMS.length=0;for(const o of balles)o.visible=false}
// ---------- Keeping ----------
function ligne(b,k,u,a,fl,g,vise,rech,oeil,court){const o=b+k*F;D[o+U]=u;D[o+X]=a.x;D[o+Y]=a.y;D[o+Z]=a.z;D[o+YAW]=a.yaw;D[o+PIT]=a.pitch??0;D[o+CLIP]=IC.get(a.clip)??0;D[o+OU]=a.t;D[o+PACE]=a.speed??1;D[o+FL]=fl;D[o+GUN]=g;D[o+VX]=a.vx??0;D[o+VZ]=a.vz??0;D[o+PV]=a.hp??0;D[o+VISE]=vise;D[o+RECH]=rech;D[o+OEIL]=oeil;D[o+COURT]=court;D[o+COUPE]=a.cuts??0}
/** How far the reload is, for those who only say that they are at it. */
const avance=(a,L)=>{if(!(a.reload>0)){a.r_rl=0;return-1}a.r_rl||=S.t;return clamp((S.t-a.r_rl)/((L??2)*1.12),0,.999)};
function moi(){const s=c.moi(),m=MOI;if(s.vif&&!moiVif){moiNum=neuf(m,{nom:s.nom,kind:s.kind,tint:s.tint,size:1,team:0,me:1});Object.assign(m,{kind:s.kind,tint:s.tint,alive:true,dead:0,clip:'',cuts:0,fr:0,cx:0,cz2:0,gx:undefined});PP.play(m,'repos')}moiVif=s.vif;if(!moiNum)return null;
 if(s.vif){Object.assign(m,{x:s.x,y:s.y,z:s.z,yaw:s.yaw,pitch:s.pitch,vx:s.vx,vz:s.vz,v:Math.hypot(s.vx,s.vz),low:s.low,reload:s.rech>=0?1:0,target:1,air:s.air,vy:s.vy,hp:s.pv,gun:s.arme>=0?ARMS[s.arme].n:null,glisse:s.glisse?1:0});if(!s.glisse||!c.glisse(m))AI.legs(m);PP.step(m,PAS)}else{m.hp=0;m.vx=m.vz=m.v=0;m.reload=0;{const g=W.under(m.x,m.y+.5,m.z,40);if(m.y>g)m.y=Math.max(g,m.y-.4)}/* seen from outside, he falls at the pace of the pictures */if(S.vu!=='corps')PP.step(m,PAS)}
 return s}
function garde(){const i=S.n%N,b=i*M*F;let k=0;const s=moi();if(s){ligne(b,k++,moiNum,MOI,(MOI.low?BAS:0)|(s.vif?VIF|CIBLE:0)|(s.air?0:SOL)|(s.glisse?GLISSE:0),s.vif?s.arme:MOI.r_arme??-1,s.vise,s.rech,s.oeil,s.court);if(s.vif)MOI.r_arme=s.arme}
 for(const a of AI.actors){if(k>=M-3)break;if(a.hidden&&a.alive||a.y<-900)continue;const u=numero(a),v=a.v??0,rech=avance(a,a.arm?.load),vise=epaule(a,rech,v);ligne(b,k++,u,a,(a.low?BAS:0)|(a.alive?VIF:0)|(a.sol!==undefined?SOL:0)|(a.target?CIBLE:0)|(a.glisse>0?GLISSE:0)|(a.inf_||/^zombie/.test(a.kind)||a.mordu?GRIFFE:0),a.arm?a.arm.i:-1,vise,rech,a.low?1.03:1.63,v>4.55?1:0)}
 /* what flies: the grenades */for(const g of c.nades){if(k>=M)break;const p=g.o.position;g.r_id??=++num;BUF.x=p.x;BUF.y=p.y;BUF.z=p.z;ligne(b,k++,g.r_id,BUF,NADE,-1,0,-1,0,0)}
 TT[i]=S.t;CT[i]=k;S.n++;if(S.n%100===0){const v=new Set;for(let j=0;j<Math.min(S.n,N);j++)for(let q=0;q<CT[j];q++)v.add(D[j*M*F+q*F]);for(const u of QUI.keys())if(!v.has(u)&&u!==moiNum)QUI.delete(u)}}
/** Does he aim? A player says so; a bot as soon as he has seen somebody; one that is only shown here, as long as he shoots. */
const epaule=(a,rech,v)=>a.remote?a.vise?1:0:!a.alive||!a.arm||rech>=0||v>3.6?0:a.puppet?a.noise>.75?1:0:a.target&&a.target!==a&&a.target.alive&&!(a.react>.3)?1:0;
const BUF={x:0,y:0,z:0,yaw:0,clip:'',t:0};
/** With the match, at its own pace. */
function tick(dt){if(!suit()){if(S.on&&S.n)S.n=0;return}S.t+=dt;acc+=dt;/* a window nobody sees draws nothing: the film must not hold the match */if(S.vu==='film'&&S.t-film.t>7.6)coupe();if(acc>=PAS){acc=Math.min(acc-PAS,PAS);garde()}}
const de=a=>a?a.player?moiNum:a.r_id||0:0;
/** A shot: a, from p to q. */
function tir(a,p,q,cal,snd,peau){if(!suit()||!a)return;const s=TIRS[iT++%TIRS.length];s.t=S.t;s.u=de(a);s.a.copy(p);s.b.copy(q);s.c=cal;s.s=snd||'';s.k=peau||''}
function boum(p,r){if(!suit())return;BOUMS.push({t:S.t,p:p.clone(),r});if(BOUMS.length>12)BOUMS.shift()}
/** Somebody falls. by: who did it. */
function mort(a,by,head,boum){if(!suit())return null;if(a.player){garde();const m=MOI;PP.play(m,PP.chute(m,by??undefined,head,boum),1.15,true);m.mix=1;m.alive=false}else numero(a);const k=!by||by===a?0:by.player?moiNum:by.r_id||AI.actors.includes(by)?numero(by):0,d={t:S.t,v:de(a),k,tete:!!head,boum:!!boum,n:S.n,qui:QUI.get(k)??(by&&by!==a&&by.name?{nom:by.name,bot:1}:null),victime:QUI.get(de(a))??null,arme:by?by.player?c.moi().arme:by.arm?.i??-1:-1,tueur:by??null,moi:!!a.player};if(d.arme<0&&by?.player)d.arme=MOI.r_arme??-1;MORTS.push(d);if(MORTS.length>14)MORTS.shift();return d}
/** The last death that somebody caused, if it is fresh: the final elimination of a round. */
const derniere=(age=1.5)=>{const d=MORTS.at(-1);return d&&d.k&&d.qui&&S.t-d.t<age&&lisible(d)?d:null};
/** At least the last second and a half of the one who did it must be there. */
function lisible(d){if(!d?.k||!S.n)return false;const i=place(d.t-1.4);return i>=0&&trouve(i,d.k)>=0&&trouve(place(d.t-.03),d.k)>=0}
// ---------- Reading again ----------
/** The line just before the moment t (-1: too old). */
function place(t){if(!S.n)return-1;const a=Math.max(0,S.n-N+1);let j=Math.min(S.n-1,Math.max(a,lu));while(j>a&&TT[j%N]>t)j--;while(j<S.n-1&&TT[(j+1)%N]<=t)j++;lu=j;return TT[j%N]<=t?j:-1}
/** Where the body u is in the line j: an address in D, or -1. */
function trouve(j,u){if(j<0||j<=S.n-N||j>=S.n)return-1;const i=j%N,b=i*M*F,n=CT[i];for(let k=0;k<n;k++)if(D[b+k*F]===u)return b+k*F;return-1}
const R={x:0,y:0,z:0,yaw:0,pitch:0,f:0,g:-1,o:0,k:0};
/** Four points, a curve that passes by the two in the middle. */
const courbe=(a,b,d,e,k)=>b+.5*k*(d-a+k*(2*a-5*b+4*d-e+k*(3*(b-d)+e-a)));
/** The body u at the moment t: R, or null. */
function lis(u,t,j=place(t)){const o=trouve(j,u);if(o<0)return null;const p=trouve(j+1,u),i=j%N;R.o=o;R.f=D[o+FL];R.g=D[o+GUN];if(p<0){R.x=D[o+X];R.y=D[o+Y];R.z=D[o+Z];R.yaw=D[o+YAW];R.pitch=D[o+PIT];R.k=0;R.p=o;return R}
 const k=clamp((t-TT[i])/Math.max(1e-3,TT[(j+1)%N]-TT[i])),a=trouve(j-1,u),e=trouve(j+2,u),A=a<0?o:a,E=e<0?p:e;R.k=k;R.p=p;const saut=Math.hypot(D[p+X]-D[o+X],D[p+Z]-D[o+Z])>2.5;R.x=saut?D[o+X]:courbe(D[A+X],D[o+X],D[p+X],D[E+X],k);R.z=saut?D[o+Z]:courbe(D[A+Z],D[o+Z],D[p+Z],D[E+Z],k);R.y=mix(D[o+Y],D[p+Y],k);const y=D[o+YAW],y0=y-ang(y-D[A+YAW]),y1=y+ang(D[p+YAW]-y),y2=y1+ang(D[E+YAW]-D[p+YAW]);R.yaw=courbe(y0,y,y1,y2,k);R.pitch=mix(D[o+PIT],D[p+PIT],k);return R}
const val=(f)=>mix(D[R.o+f],D[R.p+f],R.k);
// ---------- The bodies of the film ----------
const FILMS=new Map,balles=[],liste=[];
/** One body of the film, dressed as the true one. */
function corpsDe(u){let p=FILMS.get(u);if(p)return p;const m=QUI.get(u);if(!m)return null;if(FILMS.size>26)FILMS.delete(FILMS.keys().next().value);p={q:PP.make(m.kind,{puppet:1,/* the legs go by the speed, as those of the living (squelette.js) */vitx:0,state:'libre',tint:m.tint,size:m.size,team:m.team,name:m.nom,clip:'repos',alive:true}),vu:0,pv:0,neuf:1};FILMS.set(u,p);return p}
let tour=0;
function peuple(t,dt,sauf){const j=place(t);liste.length=0;let nb=0;tour++;if(j<0)return liste;const i=j%N,b=i*M*F,n=CT[i];for(let k=0;k<n;k++){const u=D[b+k*F];if(u===sauf)continue;const r=lis(u,t,j);if(!r)continue;
  if(r.f&NADE){let o=balles[nb];if(!o){o=balles[nb]=W.single('grenade');c.scene.add(o)}nb++;o.visible=true;o.position.set(r.x,r.y,r.z);o.rotation.set(t*7,t*5,0);continue}
  const p=corpsDe(u);if(!p)continue;const q=p.q,o=r.o,clip=CL[D[o+CLIP]],coupes=D[o+COUPE];q.x=r.x;q.y=r.y;q.z=r.z;q.yaw=r.yaw;q.pitch=r.pitch;q.vx=val(VX);q.vz=val(VZ);q.v=Math.hypot(q.vx,q.vz);q.low=!!(r.f&BAS);q.alive=!!(r.f&VIF);q.gun=r.g>=0?ARMS[r.g].n:null;q.sol=q.alive||r.f&SOL?r.y:undefined;q.hidden=false;q.target=r.f&CIBLE?1:null;q.glisse=r.f&GLISSE?1:0;q.reload=D[o+RECH]>=0?1:0;
  const saut=p.neuf||tour-p.vu>1;if(saut){p.neuf=0;q.clip=clip;q.from=null;q.mix=1;q.t=D[o+OU];q.speed=D[o+PACE];p.coupes=coupes;p.pv=D[o+PV];q.penX=q.penZ=q.recul=q.flash=0;q.avx=q.vx;q.avz=q.vz;q.cx=q.cz2=0}
  else{if(q.clip!==clip||coupes!==p.coupes)PP.play(q,clip,D[o+PACE],coupes!==p.coupes);p.coupes=coupes;q.speed=D[o+PACE];if(!PP.clips[clip][3]&&Math.abs(q.t-D[o+OU])>.12)q.t=D[o+OU]}
  if(!q.alive&&/mort/.test(clip))q.mix=1;p.vu=tour;PP.step(q,dt);const pv=D[o+PV];if(pv<p.pv-.5){q.flash=1;p.touche=t}p.pv=pv;p.o=o;liste.push(q)}
 for(;nb<balles.length;nb++)balles[nb].visible=false;return liste}
// ---------- The eyes of somebody ----------
const O={x:0,y:0,z:0,yaw:0,pitch:0,tall:1.8,arm:NONE,aim:0,kick:0,reload:0,plein:1,run:0,bob:0,swap:0,bolt:0,vx:0,vz:0,griffe:0},eye=v3(),but=v3(),dir=v3();let bond=1,rec=0,tire=0,vue_=0,clair=false;
function pose(u){/* a new pair of eyes: nothing is left of the ones before */bond=1;rec=tire=vue_=0;Object.assign(O,{aim:0,kick:0,run:0,bob:Math.random()*6,swap:0,bolt:0,reload:0});O.u=u}
/** The hands and the eye for a body: r (place, look), what he holds, if he aims, how far his reload is. */
function habite(dt,r,g,vise,rech,h,court,vx,vz,bas,griffe,exact){const k=x=>bond?1:1-Math.exp(-dt*x),arm=g>=0?ARMS[g]:NONE,v=Math.hypot(vx,vz);if(O.arm!==arm){O.arm=arm;O.swap=bond?0:1}O.x=r.x;O.z=r.z;O.y=bond?r.y:O.y+(r.y-O.y)*k(16);O.yaw=bond?r.yaw:O.yaw+ang(r.yaw-O.yaw)*k(exact?40:19);O.pitch=bond?r.pitch:O.pitch+(r.pitch-O.pitch)*k(exact?40:15);O.h=bond||O.h===undefined?h:O.h+(h-O.h)*k(11);O.tall=O.h+.12;
 const veut=rech>=0||griffe||arm.two||arm.spin?0:vise;O.aim=exact?vise:O.aim+(veut-O.aim)*k(8.5);S.vise=O.aim;O.run+=((rech>=0?.18*court:court)-O.run)*k(8);O.bob+=v*dt*1.5;O.vx=vx;O.vz=vz;O.kick=Math.max(0,O.kick-dt*(arm.hand2?3:arm.shot||arm.six?5:9));O.swap=Math.max(0,O.swap-dt*(1.9+1.9*(arm.mob??1)));O.bolt=Math.max(0,O.bolt-dt);O.plein=1;O.reload=rech>=0?Math.max(.002,1-rech):0;O.griffe=griffe?1:0;rec*=Math.exp(-dt*8);bond=0}
const feu=a=>{O.kick=1;if(a.hand2||a.pump)O.bolt=a.wait;rec=Math.min(.05,rec+(a.up??.01)*.55)};
/** His eye is drawn to the one he shoots at, as long as nothing stands between them: a bot turns his whole body, a player his look. */
function attire(dt,p,force){eye.set(O.x,O.y+O.h,O.z);but.copy(p);const x=but.x-eye.x,y=but.y-eye.y,z=but.z-eye.z,d=Math.hypot(x,z)||.1,g=ang(Math.atan2(-x,-z)-O.yaw),e=Math.atan2(y,d)-O.pitch;if(!(vue_++%5))clair=W.sight(eye,but);const w=force*(clair?1:0)*clamp(1.5-Math.abs(g)/.42);tire+=(w-tire)*(1-Math.exp(-dt*7));O.yaw_=O.yaw+g*tire;O.pitch_=O.pitch+e*tire}
// ---------- The film of a death ----------
const film={};
/** Shows the death d again. o: {avant: seconds before it, apres, lent, fin(): afterwards}. False: there is nothing to show. */
function joue(d,o={}){if(!suit()||!lisible(d))return false;let t0=d.t-(o.avant??3.6);/* as far back as he is known */while(t0<d.t-1.3&&(place(t0)<0||trouve(place(t0),d.k)<0))t0+=.1;Object.assign(film,{d,cl:undefined,t:t0,t0,t1:d.t+(o.apres??.75),fin:o.fin,lent:o.lent??.36});Object.assign(S,{vu:'film',occupe:true,sourd:true,d,k:0});pose(d.k);for(const s of TIRS)s.vu=0;for(const b of BOUMS)b.vu=0;const j=place(t0);if(trouve(j,d.k)<0){coupe();return false}document.body.classList.add('ralenti');return true}
/** Stops what is shown: what had to follow does. */
function coupe(){const f=S.vu==='film'?film.fin:null;film.fin=null;vide();f?.()}
function vide(){S.vu='';S.occupe=S.sourd=false;S.d=null;document.body.classList.remove('ralenti','yeux');for(const o of balles)o.visible=false;for(const g of c.nades)g.o.visible=true}
/** Nobody is on the screen for longer than what is kept. */
function scene(dt){const d=film.d,avantT=film.t,r0=film.t>d.t-.32&&film.t<d.t+.22?film.lent:1,q=dt*r0;film.t+=q;if(film.t>=film.t1||S.t-film.t>7.9){coupe();return false}S.k=clamp((film.t-film.t0)/(film.t1-film.t0));
 const j=place(film.t),r=lis(d.k,film.t,j);if(!r){coupe();return false}const m=d.qui,exact=!!m?.me||!!m?.pid,o=r.o,g=r.g,h=val(OEIL),vise=val(VISE),rech=D[o+RECH],court=val(COURT),vx=val(VX),vz=val(VZ),f=r.f;habite(q,r,g,vise,rech,h,court,vx,vz,f&BAS,f&GRIFFE,exact);O.yaw_=O.yaw;O.pitch_=O.pitch;
 /* the dead one stays where he fell: the eye that shot him does not leave him */peuple(film.t,q,d.k);const p=FILMS.get(d.v);if(!exact&&p&&p.vu===tour){const v=p.q,vif=v.alive;but.set(v.x,v.y+(vif?v.low?.75:d.tete?1.52:1.18:.35),v.z);attire(q,but,vif?lisse((film.t-(d.t-1.6))/1.1)*.92:.5*Math.max(0,1-(film.t-d.t)*1.6))}
 for(const s of TIRS)if(s.t>avantT&&s.t<=film.t&&!s.vu){s.vu=1;S.sourd=false;c.tracer(s.a,s.b,s.c,s.k);if(s.u===d.k){const a=ARMS[g];if(a)feu(a);c.coup(s.s,a)}else{const q=FILMS.get(s.u);if(q)q.q.recul=1;if(s.s)c.son(s.s,s.a,.8)}c.poussiere(s.b);S.sourd=true}
 for(const b of BOUMS)if(b.t>avantT&&b.t<=film.t&&!b.vu){b.vu=1;S.sourd=false;c.souffle(b.p,b.r);S.sourd=true}
 if(p?.touche===film.t){dir.set(p.q.x-O.x,0,p.q.z-O.z).normalize();but.set(p.q.x,p.q.y+(d.tete&&!p.q.alive?1.55:1.2),p.q.z);S.sourd=false;c.sang(but,dir);c.marque(!p.q.alive?'#ff3b2b':'#fff');S.sourd=true}
 /* where the name of the one who falls is written */S.cible=null;if(p&&p.vu===tour&&p.q.alive){eye.set(O.x,O.y+O.h,O.z);but.set(p.q.x,p.q.y+(p.q.low?1.35:2.02),p.q.z);dir.copy(but);dir.y-=.55;if(film.cl===undefined||!(vue_%4))film.cl=W.sight(eye,dir);if(film.cl)S.cible=but}
 return true}
/** One's own body on the ground, from outside: the eye goes back and up, never through a wall. */
const CP={t:0,l:0};function corps(){if(!suit()||!moiNum)return false;Object.assign(S,{vu:'corps',occupe:true,sourd:false});CP.t=0;CP.l=.2;CP.yaw=MOI.yaw;return true}
/** The eyes of a living one (the partner), instead of his back. */
function yeux(a){if(!suit()||!a?.alive||a.hidden){if(S.vu==='yeux')vide();return false}if(S.vu==='yeux'&&S.a===a)return true;if(S.vu)return false;S.vu='yeux';S.a=a;pose(a.r_id);S.tirs=iT;document.body.classList.add('yeux');return true}
const ray={origin:v3(),direction:v3()};
/** One picture. dessine(): the ordinary drawing of the game. */
function image(dt,now,dessine){if(!S.vu)return dessine(dt,now);const was=AI.S.film;for(const g of c.nades)g.o.visible=S.vu!=='film';
 if(S.vu==='film'){if(!scene(dt))return dessine(dt,now);AI.S.film=liste;try{c.prete(O,()=>dessine(dt,now))}finally{AI.S.film=was}return}
 if(S.vu==='yeux'){const a=S.a;if(!a.alive||!AI.actors.includes(a)){vide();return dessine(dt,now)}const v=a.v??0,rech=avance(a,a.arm?.load),vise=epaule(a,rech,v);R.x=a.x;R.y=a.y;R.z=a.z;R.yaw=a.yaw;R.pitch=a.pitch??0;habite(dt,R,a.arm?a.arm.i:-1,vise,rech,a.low?1.03:1.63,v>4.55?1:0,a.vx??0,a.vz??0,a.low,0,false);O.yaw_=O.yaw;O.pitch_=O.pitch;if(vise&&!a.remote&&!a.puppet){const t=a.target;but.set(t.x,t.y+(t.eye??1.5)*.8,t.z);attire(dt,but,.85)}else tire=0;
  for(;S.tirs<iT;S.tirs++){const s=TIRS[S.tirs%TIRS.length];if(s.u===a.r_id&&a.arm)feu(ARMS[a.arm.i])}
  liste.length=0;for(const b of AI.actors)if(b!==a)liste.push(b);for(const b of AI.S.plus??[])liste.push(b);AI.S.film=liste;try{c.prete(O,()=>dessine(dt,now))}finally{AI.S.film=was}return}
 /* corps */CP.t+=dt;liste.length=0;for(const b of AI.actors)liste.push(b);MOI.hidden=false;PP.step(MOI,dt);MOI.sol=MOI.y;liste.push(MOI);AI.S.film=liste;try{dessine(dt,now)}finally{AI.S.film=was;MOI.hidden=true}}
/** Puts the eye of the camera, once the game has put it its own way (draw, jeu.js). */
function oeil(cam){if(!S.vu)return;if(S.vu==='corps'){const k=lisse(CP.t/.75),g=CP.yaw+.55*k,H=MOI.y+mix(1.55,.55,k);eye.set(MOI.x,H,MOI.z);const L=2.9*k;dir.set(Math.sin(g)*.86,.62,Math.cos(g)*.86).normalize();ray.origin.copy(eye);ray.direction.copy(dir);const h=W.shot(ray,L+.4),l=Math.max(.15,Math.min(L,(h?h.distance:L+.4)-.3));CP.l=l<CP.l?l:CP.l+(l-CP.l)*.25;cam.position.copy(eye).addScaledVector(dir,CP.l);cam.rotation.set(mix(-.1,-.66,k),g,0);return}
 cam.position.set(O.x,O.y+O.h+Math.sin(O.bob*2)*.018*Math.min(1,Math.hypot(O.vx,O.vz)/6),O.z);cam.rotation.set(clamp(O.pitch_+rec,-1.5,1.5),O.yaw_,0)}
return Object.defineProperties(Object.assign(S,{actif,suit,commence,arrete,tick,tir,boum,mort,derniere,lisible,joue,coupe,corps,yeux,vide,image,oeil,O,MOI,film,liste,/** Who a number is. */qui:u=>QUI.get(u),numero}),Object.getOwnPropertyDescriptors({get moiNum(){return moiNum},get lignes(){return Math.min(S.n,N)},get noms(){return QUI.size},get corpsDuFilm(){return FILMS.size}}))}
