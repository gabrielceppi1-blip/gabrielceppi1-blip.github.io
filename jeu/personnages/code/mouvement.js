// How the player moves: the slide, the sprint, the jump that keeps its speed, the walls one goes over, and what the eye and the weapon do meanwhile. The bodies of the others slide too.
import * as T from 'three';
import {v3} from './monde.js';
import {EN} from './atouts.js';
const R=.28,PI=Math.PI,clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),ang=a=>Math.atan2(Math.sin(a),Math.cos(a)),al=(a,b)=>a+Math.random()*(b-a);
// ---------- The pose of somebody who slides, for the bodies of the matches ----------
/** The skeleton of the matches at rest: head of each bone, and its parent (the same as in vue3.js). */
const H='0,.8952,0;0,1.0154,.0016;0,1.1685,.0086;0,1.3212,.0197;0,1.5208,.0122;0,1.5871,-.0081;-.0728,1.4594,.0236;-.2104,1.4281,.0254;-.4162,1.2299,.0192;-.5877,1.0456,-.0809;-.0884,.8952,0;-.1095,.497,-.0163;-.117,.1016,.0145;-.1511,.0024,-.1192;.0728,1.4594,.0236;.2104,1.4281,.0254;.4162,1.2299,.0192;.5876,1.0456,-.0809;.0884,.8952,-0;.1095,.497,-.0163;.117,.1016,.0145;.1511,.0024,-.1192'.split(';').map(p=>p.split(',').map(Number)),PAR=[-1,0,1,2,3,4,3,6,7,8,0,10,11,12,3,14,15,16,0,18,19,20];
const mul=(a,b)=>{const o=[];for(let i=0;i<3;i++)for(let j=0;j<3;j++)o.push(a[i*3]*b[j]+a[i*3+1]*b[3+j]+a[i*3+2]*b[6+j]);return o},app=(m,p)=>[0,1,2].map(i=>m[i*3]*p[0]+m[i*3+1]*p[1]+m[i*3+2]*p[2]),rx=a=>{const c=Math.cos(a),s=Math.sin(a);return[1,0,0,0,c,-s,0,s,c]},ry=a=>{const c=Math.cos(a),s=Math.sin(a);return[c,0,s,0,1,0,-s,0,c]},rz=a=>{const c=Math.cos(a),s=Math.sin(a);return[c,-s,0,s,c,0,0,0,1]};
/** One more movement in the picture that the graphics card reads: on the hip, a leg stretched ahead, the other knee up, the bust back; the arms keep the weapon as somebody who aims does. */
export function glissade(raw,D){raw=finsExe(raw,D);const V=D.clips.vise,nb=D.os,L=nb*12,n=16;if(!V||D.clips.glisse||nb<23)return raw;const o=new Uint16Array(raw.length+n*L);o.set(raw);const HF=T.DataUtils.fromHalfFloat,TH=T.DataUtils.toHalfFloat;
 for(let i=0;i<n;i++){const s=(V[0]+Math.round(i/n*V[1])%V[1])*L,w=Math.sin(i/n*PI*2),lit=b=>{const m=[],t=[];for(let r=0;r<3;r++){for(let c=0;c<3;c++)m.push(HF(raw[s+(b*3+r)*4+c]));t.push(HF(raw[s+(b*3+r)*4+3]))}return{m,t}},A=[],Q=[],X=[];for(let b=0;b<nb;b++)A.push(lit(b));
  // How each part turns: the bust leans back little by little, the head and the arms stay level.
  const dos={0:.52,1:.50,2:.40,3:.24,4:.12};for(let b=0;b<22;b++)Q[b]=b in dos?mul(rx(dos[b]+w*.012),b?A[b].m:rz(-.10)):A[b].m;
  const jambe=(k,b,g)=>{const y=ry(b);g.forEach((a,j)=>Q[k+j]=mul(y,rx(a)))};jambe(10,.10,[1.42+w*.02,1.40-w*.02,1.10,1.10]);jambe(18,-.50,[2.06,-.62+w*.03,-.04,-.04]);
  X[0]=[.02,.215+w*.004,.12];for(let b=1;b<22;b++){const q=PAR[b],d=app(Q[q],[0,1,2].map(j=>H[b][j]-H[q][j]));X[b]=[0,1,2].map(j=>X[q][j]+d[j])}
  /* both arms and the weapon move together: the hands stay on it */const c0=app(A[14].m,H[14]).map((v,j)=>v+A[14].t[j]),dx=[0,1,2].map(j=>X[14][j]-c0[j]);
  for(let b=0;b<nb;b++){const bras=b>5&&b<10||b>13&&b<18||b===nb-1,m=b<22?Q[b]:A[b].m,h=b<22?app(m,H[b]):null,t=bras?A[b].t.map((v,j)=>v+dx[j]):[0,1,2].map(j=>X[b][j]-h[j]),e=raw.length+i*L+b*12;for(let r=0;r<3;r++){for(let c=0;c<3;c++)o[e+r*4+c]=TH(m[r*3+c]);o[e+r*4+3]=TH(t[r])}}}
 D.clips.glisse=[D.images,n,0,1];D.images+=n;return o}
/** The legs of somebody who slides point where he goes, his chest where he looks. */
export function glisseur(a,PP){if(!PP.clips.glisse)return false;PP.play(a,'glisse',1);a.plant=a.yaw;a.pivot=false;a.pas=clamp(ang(Math.atan2(-a.vx,-a.vz)-a.yaw),-1.05,1.05);return true}
// ---------- The player ----------
/** BAS: height while sliding. FORCE: seconds of sprint. */
const BAS=.95,FORCE=4;
import {finsExe} from './executions.js';
export function mouvement(c){
const{W,body,speed,keys,pad,opt,phone}=c,p=body.start,M={on:false,x:0,z:-1,v:0,t:0,k:0,nb:0,roulis:0,dy:0,fov:0,sprint:0,BAS};
let t=0,c0=0,g0=0,p0=0,r0=0,tampon=0,leve=0,fat=0,u=0,pente=0,bute=0,prevu=0,airT=0,sol0=0,suite=0,vol=0,rapide=0,lis=0,dip=0,dipV=0,tapT=-9,envie=0,force=FORCE,repos=0,vite=false,sp=0,prT=0,mur=0,cote=-1,poudre=0,ph=0;
const dur=()=>{const h=W.terrain(p.x,p.z);return Math.abs(p.y-R-h)>.1||W.floor(p.x,p.z,p.y)-h>.02},courir=()=>!!(keys.ShiftLeft||keys.ShiftRight||keys.Sprint||pad.run);
// ---------- What one hears ----------
let F=null;/** The rub of the cloth on the ground: made here, it follows the speed. */
function frotte(v){const a=c.audio;if(!a||!c.noise)return;if(!F&&v>0){const s=a.createBufferSource(),f=a.createBiquadFilter(),g=a.createGain(),h=dur();s.buffer=c.noise;s.loop=true;s.playbackRate.value=h?.9:.62;f.type='bandpass';f.frequency.value=h?1450:820;f.Q.value=h?.9:.55;g.gain.value=0;s.connect(f).connect(g).connect(c.loops.sfx);s.start(0,Math.random());F={s,g,k:h?.15:.24}}
 if(F){F.g.gain.setTargetAtTime(v*F.k*(.78+Math.random()*.44),a.currentTime,v?.025:.06);if(!v){F.s.stop(a.currentTime+.45);F=null}}}
/** Told twice at most, to whoever runs and has never slid. */
let vus=0,court=0;try{vus=+localStorage.cz_glisse||0}catch{}const appris=n=>{vus=n;try{localStorage.cz_glisse=n}catch{}};
// ---------- The slide ----------
function part(elan=1){const v=Math.hypot(speed.x,speed.z)||.01;M.on=true;M.nb++;if(vus<2)appris(2);M.t=u=bute=airT=suite=0;pente=0;tampon=0;M.x=speed.x/v;M.z=speed.z/v;/* a burst, weaker each time when they follow each other too closely */M.v=elan?clamp(v*1.16,8.3,11.6)*(1-.13*Math.min(3.2,fat)):Math.min(v,10);if(elan)fat+=1;else u=.25;const n=Math.sin(c.yaw),k=Math.cos(c.yaw),l=M.x*k-M.z*n;cote=l>.35?-1:l<-.35?1:-1;dipV-=.35;const h=dur();c.play(h?'pas1':'herbe1',h?.45:.6,.72);c.play('herbe0',.42,.62);c.bruit(.9);c.vibre(.25,.35,90)}
const lache=()=>{if(opt.basAccroupi)keys.KeyC=0;pad.low=0};
/** Its end, by itself or against something. */
function fin(choc){if(!M.on)return;M.on=false;dipV-=choc?1.2:.6;c.shake(choc?.03:.014);c.play(dur()?'pas2':'herbe1',choc?.5:.28,.85);/* a key that switches: whoever still wants to run gets up by himself */if((pad.low||opt.basAccroupi)&&courir()&&c.axis().f>.3)lache()}
/** Cut. debout: by the player, who gets his run back at once. */
function coupe(debout){if(!M.on)return;M.on=false;if(debout){leve=1;lache();c.play('herbe1',.22,1.15)}}
/** First in each step of the legs: the keys, the beginning and the end. Returns true when one is low. */
function bas(dt){t+=dt;const C=keys.KeyC||pad.low?1:0,G=keys.KeyQ?1:0,q=courir(),v=Math.hypot(speed.x,speed.z),bascule=opt.basAccroupi||pad.low||p0,tenu=c.tenu();fat=Math.max(0,fat-dt*.95);tampon-=dt;suite-=dt;if(!C)leve=0;const neuf=C&&!c0||G&&!g0;
 if(M.on){if(tenu||c.arme.spin)coupe();else if(M.t>.1&&(neuf||C<c0&&bascule||q&&!r0))coupe(1);else if(M.v<3.3||M.t>2.3||opt.glisse&&!C&&!G)fin()}
 else if(neuf){tampon=.2;/* asked for in the air: it waits for the ground */vol=c.sol||c.mouille?0:1}else if(vol&&!c.sol&&(C||G))tampon=.2;if(!C&&!G||c.sol&&tampon<=0)vol=0;
 if(!M.on&&c.sol&&!c.mouille&&!tenu&&!c.arme.spin&&(c.tall>1.25||vol)){if(tampon>0&&v>(G?3.4:4.6)&&(G||rapide>0||q&&c.axis().f>.3))part();else if(suite>0&&(C||G)&&v>6)part(0)}
 c0=keys.KeyC||pad.low?1:0;g0=G;p0=pad.low;r0=q;return M.on||!!(c0&&!leve&&!vol)}
const O={x:0,z:0};
/** Where one goes when the legs do not decide: on the ground the slide, in the air the momentum, with a little control. */
function va(dt,wx,wz){const x=speed.x,z=speed.z,l=Math.hypot(x,z),w=Math.hypot(wx,wz);
 if(M.on&&c.sol){M.t+=dt;u+=dt*(1+clamp(pente*2.2,-.62,.9));let a=(2.2+11.5*u+11*pente)*(EN.leger&&!W.here?.K.zom?.72:1);if(w>.5){const X=wx/w,Z=wz/w;if(X*M.x+Z*M.z<-.4)a+=8;const g=clamp(M.x*Z-M.z*X,-1,1)*.62*dt,C=Math.cos(g),S=Math.sin(g),n=M.x*C-M.z*S;M.z=M.x*S+M.z*C;M.x=n}M.v=clamp(M.v-a*dt,0,12.2);prevu=M.v*dt;O.x=M.x*M.v;O.z=M.z*M.v;return O}
 if(M.on||w<.3||l<.5){O.x=w<.3||M.on?x:wx;O.z=w<.3||M.on?z:wz;return O}const d=(wx*x+wz*z)/w/l,m=d>0?Math.max(w,l*d):w*.6;O.x=wx/w*m;O.z=wz/w*m;return O}
/** What really happened: walls, steps, the ground that goes away, the landing. */
function apres(dt,dx,dz,dy,was,drop){const sol=c.sol,l=Math.hypot(dx,dz);if(sol){if(!was&&airT>.12&&drop<-2){dipV-=clamp((-drop-1.5)*.40,0,2.6);const h=dur();if(drop<-3)c.play(h?'pas'+(Math.random()*4|0):'herbe'+(Math.random()*2|0),clamp(-drop*.05,.15,.5),.8)}airT=0;sol0=p.y-R}else airT+=dt;
 if(!M.on)return;if(l>2||c.mouille){coupe();return}if(sol&&l>prevu+.2){/* squeezed under something and thrown out of it: he stays where he was */body.translate(g1.set(-dx,-dy,-dz));speed.set(0,0,0);fin(1);return}if(!sol){if(airT>.3){M.on=false;suite=.9}return}
 if(dy>.06){/* a step, a kerb: the slide goes on */M.v*=.94;speed.x=M.x*M.v;speed.z=M.z*M.v;pente=Math.min(.5,pente+.08);return}
 if(l>.004)pente+=(clamp(dy/l,-.7,.7)-pente)*Math.min(1,dt*14);const v=Math.hypot(speed.x,speed.z);if(v<M.v-.05){M.v=v;if(v>.5){M.x=speed.x/v;M.z=speed.z/v}}bute=l<prevu*.35?bute+dt:0;if(bute>.05||v<1)fin(1)}
/** The jump: out of a slide it keeps all its speed, and one is up again when one lands. */
function saute(){sol0=Math.min(sol0,p.y-R);if(!M.on)return;M.on=false;leve=1;lache();c.play('herbe0',.3,1.2)}
// ---------- The sprint ----------
/** The run key has been pressed: it cuts a slide; one sprints at once, or at the second quick press for whoever prefers it (opt.sprint). */
function course(deja){if(M.on){if(M.t>.1){coupe(1);if(opt.basCourt)keys.ShiftLeft=1;tapT=t}return}if(deja||!opt.sprint||t-tapT<.34){envie=1;tapT=-9;if(opt.basCourt)keys.ShiftLeft=1}else tapT=t}
/** How much faster than the ordinary run: four seconds, then one gets one's breath back. */
function elan(fast,dt){if(vus<2&&(court=fast?court+dt:Math.min(0,court))>2.2){court=-90;appris(vus+1);c.dit()}/* the key was already held: it counts as soon as one really runs, and again after a shot */const neuf=fast&&!vite;vite=!!fast;if(neuf&&force>.4&&(!opt.sprint||keys.Sprint))envie=1;if(fast){rapide=.25;if(opt.sprintAuto&&force>=FORCE)envie=1}else if((rapide-=dt)<0)envie=0;const y=fast&&envie&&force>0&&!c.arme.spin&&(c.recharge<=0||EN.fonceur&&!W.here?.K.zom);if(y){force-=dt;repos=1.1;if(force<=0)envie=0}else if((repos-=dt)<0){const F=EN.sprinteur&&!W.here?.K.zom?2*FORCE:FORCE;force=Math.min(F,force+dt*F/5.5)};/* the weapon comes down at once for whoever shoots: the first bullet never waited, only the second one did */sp+=((y?1:0)-sp)*Math.min(1,dt*(y?10:c.feu?32:18));M.sprint=sp;return 1+.15*sp}
// ---------- Walls ----------
/** The edge in front, if the hands can take it: from the ground, and in the air too as long as it is no higher than from the ground. */
function prise(sol){if(c.tenu())return null;if(!sol){if(airT<.05||--prT>0)return null;prT=3}const l=c.ledge();if(!l||!sol&&l.b.y-R>sol0+2.06)return null;l.T=clamp(.14+.085*(l.b.y-l.a.y),.18,.31);l.ve=clamp(Math.hypot(speed.x,speed.z)*.72,2.2,6.2);coupe();mur=1;c.geste();return l}
/** Up there: whoever still pushes goes on over it. Not on a train. */
function sorti(l){if(!l?.ve||c.train||c.axis().f<.2)return;speed.x=-Math.sin(c.yaw)*l.ve;speed.z=-Math.cos(c.yaw)*l.ve}
// ---------- Each picture ----------
const g1=v3(),g2=v3();
/** Dust and blades of grass under somebody who slides. */
function trace(x,y,z,dx,dz,v,h){const s=Math.random()<.5?-1:1,a=al(.1,.5);g1.set(x+dx*a-dz*s*.22,y+.06,z+dz*a+dx*s*.22);g2.set(dx*v*.28-dz*s*al(.5,1.4),al(.35,.95),dz*v*.28+dx*s*al(.5,1.4));if(h){if(Math.random()<.45)c.puff(g1,g2,.42,.62,0xb9b2a6)}else c.puff(g1,g2,al(.35,.6),al(.55,1),Math.random()<.3?0x5f6b3c:0x8d7b5d)}
function image(dt){if(c.mode!=='sol'||c.ride){coupe();sp=envie=0}const se=opt.secousse??1;lis*=Math.exp(-dt*(M.on?38:26));for(let i=0;i<2;i++){dipV+=(-340*dip-21*dipV)*dt/2;dip+=dipV*dt/2}M.dy=lis+clamp(dip,-.14,.05)*(.3+.7*se);
 M.k+=((M.on?1:0)-M.k)*(1-Math.exp(-dt*(M.on?17:10)));if(M.k<.002)M.k=0;mur*=Math.exp(-dt*7);M.roulis+=((M.on?cote*(.044+.012*Math.sin(t*2)):0)*(.4+.6*se)+mur*.03*se-M.roulis)*(1-Math.exp(-dt*(M.on?15:9)));M.fov+=((M.on?3.4*clamp(M.v/9,.3,1.2):sp*2.4)-M.fov)*(1-Math.exp(-dt*(M.on?14:7)));
 frotte(M.on&&c.sol?clamp(M.v/9,.15,1.15):0);if(M.on&&c.sol&&(poudre-=dt)<0&&!c.film){poudre=phone?.09:.034;trace(p.x,p.y-R,p.z,M.x,M.z,M.v,dur())}
 /* the others */ph-=dt;if(ph<0){ph=phone?.12:.05;const e=c.oeil;for(const a of c.AI.actors)if(a.clip==='glisse'&&a.alive&&!a.hidden&&a.v>2.2&&Math.hypot(a.x-e.x,a.z-e.z)<48){if(!a.gl_s){a.gl_s=1;c.at('herbe0',a,.75,.66);c.at('pas1',a,.4,.75)}trace(a.x,a.y,a.z,a.vx/a.v,a.vz/a.v,a.v,a.y-W.terrain(a.x,a.z)>.1)}else if(a.gl_s&&a.clip!=='glisse')a.gl_s=0}}
/** The weapon: it tilts in a slide, it goes up against the shoulder in a sprint. */
function arme(h,a,aim){const l=1-aim,k=M.k*l,s=sp*c.run*l;if(k>.002){h.position.x-=.030*k;h.position.y+=.014*k;h.position.z+=.018*k;h.rotation.x+=.05*k;h.rotation.z+=(a.small?.22:.36)*k}if(s>.002){h.position.x+=.085*s;h.position.y-=.09*s;h.position.z-=.02*s;h.rotation.x+=(a.small?.84:1.18)*s;h.rotation.y-=.50*s;h.rotation.z-=.10*s}}
// ---------- The bots ----------
/** One who runs into a fight may slide into it: never the beginners, more often the best ones, and only where the way is free. */
function bot(a,q,near){if(a.puppet||a.remote)return;if(a.glisse>0){const k=a.gl_d-=q;if(k<=0||a.slip||a.nage||a.air||a.inside||!a.alive||a.v<1.4&&k<.6){a.glisse=0;a.low=false;a.gl_t=al(5,11);return}const v=3.3+4.7*Math.sqrt(k/.8);a.wx=a.gl_x*v;a.wz=a.gl_z*v;a.low=true;return}
 const n=a.hu?.n;if(!(n>0))return;const b=a.target,neuf=!!b&&b!==a.gl_c;a.gl_c=b;a.gl_t=(a.gl_t??al(1,5))-q;if(a.gl_t>0||!near||!a.arm||a.v<4||a.nage||a.air||a.inside||a.slip||a.flee||a.steps)return;const d=b?Math.hypot(b.x-a.x,b.z-a.z):0;if(b&&d<5)return;
 if(Math.random()>(neuf?[0,.25,.5,.65][Math.min(3,n|0)]:b||a.state==='abri'?q*[0,.12,.35,.55][Math.min(3,n|0)]:0))return;const x=a.vx/a.v,z=a.vz/a.v,A=c.AI;for(let r=.6;r<5.6;r+=.6)if(!A.free(A.ix(a.x+x*r,a.z+z*r)))return;if(!A.straight(a.x,a.z,a.x+x*5.2,a.z+z*5.2))return;a.glisse=1;a.gl_d=.8;a.gl_x=x;a.gl_z=z;bot(a,0,near)}
return Object.assign(M,{bas,va,apres,saute,course,elan,prise,sorti,image,arme,bot,coupe,part,/** The size has changed by d: the eye follows it softly. */oeil(d){if(d)lis=clamp(lis-d,-.4,.4)},get force(){return force},get fatigue(){return fat}})}
