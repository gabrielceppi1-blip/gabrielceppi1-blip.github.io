import {ruses} from './ruses.js';import {feuillage} from './feuillage.js';
// The others play like people: four levels, eyes that take their time, a hand that overshoots, habits and mistakes. Only for the enemies and friends of the Battle Royale and of the small maps: the dead and the allied army know nothing of this.
const clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),R=(a,b)=>a+Math.random()*(b-a),G=()=>Math.random()+Math.random()+Math.random()-1.5,signe=()=>Math.random()<.5?-1:1;
/** vu: from the first sight to « somebody is there »; react: then to the finger; p: how often a bullet hits; cale: seconds to settle on somebody; mene: what is left of it on somebody who runs; tete: share of heads; recul: lost with each shot of a burst; vif, max, elan: how the look turns; rate: how far it goes too far; trembl: the hand; vue, oreille: how far; coin: looks into the corners; regard: looks around; abri: reloads and hides behind something; peur: life under which he runs; soin: life under which he heals; the rest: habits in a fight.
 Between themselves (version 1.9.1) they have their own hand, because nobody has to be spared there: q: how often a bullet hits; pose: seconds to settle; suit: what is left of it on somebody who runs; marche: what is left of it when he walks himself; pause: rest between two bursts; long: bullets in a burst; vise: how long he aims before the first one; chasse: how fast he runs after somebody he has hurt. */
const EUX=[
 {q:.40,pose:1.05,suit:.60,marche:.70,pause:[.28,.70],long:[6,15],vise:0,chasse:3.4},
 {q:.42,pose:.75,suit:.72,marche:.80,pause:[.18,.46],long:[4,9],vise:.04,chasse:4.3},
 {q:.50,pose:.50,suit:.82,marche:.88,pause:[.12,.32],long:[3,8],vise:.10,chasse:4.9},
 {q:.53,pose:.40,suit:.88,marche:.92,pause:[.09,.25],long:[3,7],vise:.12,chasse:5.1}];
export const NIVEAUX=[
 {t:'recrue',vu:[.10,.29],react:[.18,.37],p:.27,cale:1.5,mene:.36,tete:.04,recul:.050,cadre:.17,vif:6.5,max:5.2,elan:34,rate:.30,trembl:.060,vue:.80,oreille:.70,coin:.15,regard:.30,abri:.25,peur:35,soin:60,saut:.05,fige:.14,bas:.10,change:.10,grenade:.25,cote:.25,guet:.20,erreur:.55,lent:1.35,route:4.3},
 {t:'intermédiaire',vu:[.07,.20],react:[.13,.27],p:.37,cale:1.0,mene:.50,tete:.09,recul:.034,cadre:.12,vif:8.5,max:7,elan:52,rate:.22,trembl:.038,vue:.95,oreille:1,coin:.50,regard:.45,abri:.62,peur:40,soin:60,saut:.07,fige:.15,bas:.15,change:.40,grenade:.50,cote:.35,guet:.25,erreur:.32,lent:1.2,route:3.6},
 {t:'confirmé',vu:[.06,.16],react:[.12,.24],p:.46,cale:.7,mene:.63,tete:.15,recul:.022,cadre:.10,vif:10.5,max:9,elan:76,rate:.15,trembl:.024,vue:1.1,oreille:1.2,coin:.80,regard:.55,abri:.86,peur:48,soin:75,saut:.12,fige:.08,bas:.17,change:.75,grenade:.75,cote:.40,guet:.32,erreur:.18,lent:1.1,route:3.1},
 {t:'expert',vu:[.05,.15],react:[.10,.21],p:.51,cale:.55,mene:.72,tete:.20,recul:.014,cadre:.09,vif:12.5,max:10.5,elan:98,rate:.10,trembl:.016,vue:1.2,oreille:1.35,coin:.95,regard:.62,abri:.92,peur:45,soin:85,saut:.22,fige:.05,bas:.16,change:.90,grenade:.85,cote:.55,guet:.34,erreur:.10,lent:1.03,route:2.9}].map((h,i)=>({...h,...EUX[i]}));
/** How many of each in a bag of twenty: on the island, for somebody who has just begun, on the small maps. */
const SAC=[[15,20,11,4],[20,20,8,2],[3,6,8,3],/* the infected: their match was weighed with these */[7,8,4,1]];
export function humains(o){
const{S,wall,ix,X,Z,free,linked,line,ang,way,flank,shelter,reach,fire,rival,mine,wants,sight,c,actors}=o;let sac=[],now=0,FE=null;const U=ruses({S,c,wall,ix,free,linked,line,way,sight,actors,humain:t=>!!(t.player||t.remote)});
const tire1=()=>{if(!sac.length)for(const[i,n]of SAC[S.arene&&S.skill>1.15?3:S.neuf?1:S.arene?2:0].entries())for(let k=0;k<n;k++)sac.push(i);return sac.splice(Math.random()*sac.length|0,1)[0]};
/** One more: his level (kept for the whole match on the small maps), and numbers that nobody else has. */
function naitre(a){if(!S.hu||a.brain||a.puppet||a.remote||a.duel||a.armee||a.team==='z'||a.kind==='chien')return;const n=a.niv??a.rec?.niv??tire1(),h={n,...NIVEAUX[n]};if(a.rec)a.rec.niv=n;for(const k in h)if(typeof h[k]==='number'&&k!=='n')h[k]*=R(.88,1.12);a.hu=h;a.bombs=Math.random()<.6?1:n>1?2:0;a.h_kits=S.arene?1:2;a.h_mal=9;U.naitre(a,n)}
const vide=()=>{sac=[];U.vide()};
/** Somebody who holds a mouse: him, or a friend on another computer. He is spared a little (see « The person »). */
const humain=t=>!!(t.player||t.remote);
/** Two of them, neither a person, nor the friend of the island, nor a dead man that walks: there they shoot to kill. */
const entre=(a,t)=>!humain(t)&&!t.brain&&(S.arene||!a.ally&&!t.ally);
/** The bushes and trees of the island, once the map is there (ile(), ia.js). */
const plante=()=>{FE=o.PL?.inst?feuillage(o.PL.inst):null};
/** Eyes, on a person: leaves hide him, when both his head and his chest are behind them. */
const cache=(a,b)=>{if(!FE||S.arene||!humain(b))return false;const y=a.y+(a.eye??1.55),e=b.eye??1.5;return FE.epais(a.x,y,a.z,b.x,b.y+e,b.z)>=.8&&FE.epais(a.x,y,a.z,b.x,b.y+e*.6,b.z)>=.8},voit=(a,b)=>sight(a,b)&&!cache(a,b);
/** How many have this person in their eyes, and how many may: three, and four experts when the match ends. */
const visent=(a,t)=>{let n=0;for(const b of actors)if(b!==a&&b.target===t&&b.alive)n++;return n},place=a=>S.arene?9:a.hu.n===3&&(c.zone().phase??0)>=4?4:3;
const reste=b=>humain(b)?U.vie(b):(b.hp??100)+(b.armor??0);
// ---------- Eyes ----------
/** Whom he takes among those he can see: the closest first, and before him the one he already has, the one who hurts him, the one who aims at him, the one who is nearly dead. The first one of the list who is not behind a wall. */
const VU=[];
/** How well two of them notice each other on the island: like people near a person (forty metres), as the rhythm of the match wants it (S.pace) where nobody looks. */
const vers=a=>Math.min(Math.hypot(a.x-c.camera.position.x,a.z-c.camera.position.z),c.net?.near(a.x,a.z)??1e9),frein=a=>{const k=clamp((vers(a)-40)/70,0,1),n=clamp(.34+.62*S.pace,.38,.95),b=clamp(.9*S.pace-.06,0,.95);return n+(b-n)*k};
function choix(a){const h=a.hu,L=S.list;VU.length=0;let la;for(const b of L){if(b===a||!rival(a,b))continue;const dx=b.x-a.x,dz=b.z-a.z;if(dx>210||dx<-210||dz>210||dz<-210||b.h_paix>0&&humain(b))continue;const d=Math.hypot(dx,dz),lui=b===a.target,lie=lui||b===a.alarm||b.target===a;let r=((a.arm?.scope&&!b.froid?135:78)+(b.noise>0?45:0))*h.vue*(b.voile??1)*(b.eau??1);
  // Far from any person, and only there, the rhythm of the match decides whether two of them notice each other: once they have, they fight for good.
  if(!humain(b)&&!b.ally&&!a.ally&&!lie&&!S.arene)r*=la??=frein(a)
  /* somebody low and still is hard to make out from far */if(humain(b)&&!lie&&!(b.noise>0)&&(b.eye??1.5)<1.2)r*=Math.hypot(b.vx??0,b.vz??0)<1?.45:.65;
  if(d>r||humain(b)&&!lie&&d>25&&visent(a,b)>=place(a))continue;const k=Math.abs(ang(Math.atan2(-dx,-dz)-a.yaw));if(ignore(a,b,d,k))continue;
  let s=d*(lui?.55:1)*(b===a.alarm?.5:1)*(b.target===a?.75:1);if(h.n&&!humain(b)){if(reste(b)<45)s*=.7;if(h.n>1&&b.target&&b.target!==a)s*=.9}if(humain(b)&&!lui&&foule(a,b)>1)s*=1.5;s*=U.poids(b);VU.push([s,b,d])}
 if(!VU.length)return[null,1e9];if(VU.length>1)VU.sort((p,q)=>p[0]-q[0]);for(let i=0,n=Math.min(VU.length,4);i<n;i++)if(voit(a,VU[i][1]))return[VU[i][1],VU[i][2]];return[null,1e9]}
/** Behind his back one hears steps, one does not see. */
function ignore(a,b,d,k){if(b===a.target||b===a.alarm)return false;const h=a.hu;if(b.noise>0&&d<55*h.oreille)return false;if(k<1.15)return false;const v=Math.hypot(b.vx??0,b.vz??0);return d>(b.ninja?1:v>3.4?8:v>1.6?4.5:1.8)*h.oreille}
/** Somebody new: it takes a moment before he notices. true: not yet. */
function tarde(a,b,d){const h=a.hu;if(a.h_q!==b||now-a.h_vu>1.6){a.h_q=b;const v=Math.hypot(b.vx??0,b.vz??0),k=Math.abs(ang(Math.atan2(a.x-b.x,a.z-b.z)-a.yaw));/* a person: the whole time to react (FACE, ruses.js), longer when he is far, on the side, low */if(humain(b)&&!S.arene){a.h_T=R(...U.f(a).reac)*(1+Math.min(.45,d/220))*(k>1?1.3:k>.5?1.12:1)*((b.eye??1.5)<1.2?1.2:1);a.h_du=now+a.h_T*.4}else a.h_du=now+R(...h.vu)*(a.alarm===b||a.target?k>1.5?1:.45:1)*(S.arene?.78:1)*(1+Math.min(1.2,d/70)+k*.35)*(d<9?.7:1)*(v<.6?1.35:1)*((b.eye??1.5)<1.2?1.4:1)*(b.noise>0?.7:1)*(a.last?.7:1)}
 a.h_vu=now;if(now>=a.h_du)return false;a.alarm=b;a.wake=Math.min(a.wake,Math.max(.03,a.h_du-now));return true}
/** He has seen him: the time to react; the first movement of the hand goes too far or not far enough. */
function trouve(a,b,d){const h=a.hu,e=ang(Math.atan2(a.x-b.x,a.z-b.z)-a.yaw);a.h_err=e*G()*h.rate*1.2+G()*.03;a.h_suit=h.n*.06;a.strafeT=0;a.h_neuf=1;a.h_dure=a.h_rien=a.h_mur=a.h_nb=0;a.h_tv=undefined;a.h_soin=0;a.tient=0;a.h_arr=null;a.h_prem=0;a.h_lun=undefined;a.h_gele=!h.n&&Math.random()<.12?R(.3,.7):0;if(humain(b)&&!S.arene){const T=a.h_T??R(...U.f(a).reac);a.h_T=undefined;return T*.6}return R(...h.react)*(Math.abs(e)>1.5?1.6:S.arene?.74:1)*(1+Math.min(.8,d/110))*(a.last?.75:1)}
/** The look: a mass that starts, brakes, goes a little too far and comes back. */
function regard(a,q,near){const h=a.hu;if(!near||q>.075){a.yaw+=ang(a.look-a.yaw)*Math.min(1,q*(a.target?8:6));a.h_w=0;return}
 const t=!!a.target||a.state==='combat';let L=a.look;if(t){a.h_err=(a.h_err??0)*Math.exp(-q*(2.6+h.n*1.3));a.h_eq=(a.h_eq??0)*Math.exp(-q*2.4)+G()*h.trembl*Math.sqrt(q)*2.2;L+=a.h_err+a.h_eq*(1.7-Math.min(1,(a.h_suit??0)/h.cale))}
 const e=ang(L-a.yaw),E=Math.abs(e),A=t?h.elan:20,m=t?h.max:a.state==='fuite'?3.2:3.9,k=t?h.vif:4.6,but=Math.sign(e)*Math.min(m,E*k,Math.sqrt(1.5*A*E)),w=a.h_w??0;a.h_w=w+clamp(but-w,-A*q,A*q);a.yaw+=a.h_w*q}
/** How open it is that way: 0 against a wall, 1 far. */
const ouvert=(a,g)=>{const s=-Math.sin(g),k=-Math.cos(g),u=S.arene?1.3:2.4;for(let i=1;i<8;i++)if(wall[ix(a.x+s*u*i,a.z+k*u*i)])return(i-1)/7;return 1};
/** Stands and looks around, by glances, never at a wall when there is something else to see. */
function cherche(a,dt,large=1){if((a.h_chT=(a.h_chT??0)-dt)>0)return;a.h_chT=R(.45,1.5)/(.7+a.hu.regard);let b=a.look,B=-1;for(let i=0;i<4;i++){const g=a.yaw+signe()*R(.35,1.9)*large,q=ouvert(a,g)+Math.random()*.35;if(q>B){B=q;b=g}}a.look=b}
/** One who runs looks around too, and into the corner before he takes it. */
function oeil(a,q){const h=a.hu,P=a.path;{const g=U.coin(a);if(g!==null)return g}if(P&&a.pi+1<P.length&&((a.pi*7+a.id*3)%10)/10<h.coin){const p=P[a.pi],n=P[a.pi+1],dx=p[0]-a.x,dz=p[1]-a.z,d=Math.hypot(dx,dz);if(d<5){const g=ang(Math.atan2(p[0]-n[0],p[1]-n[1])-Math.atan2(-dx,-dz));if(Math.abs(g)>.35)return clamp(g,-1.05,1.05)*(1-d/6.5)}}
 if((a.i_scanT=(a.i_scanT??R(0,1.5))-q)<0){const r=Math.random(),s=a.last?.3:h.regard*(a.state==='fuite'?.7:1);a.i_scan=r>s?0:signe()*(r<s*.5?R(.22,.6):r<s*.88?R(.6,1):R(1,1.35));a.i_scanT=a.i_scan?R(.35,1.1):R(.7,2.4)}return(a.i_scan??0)*(a.v>4.4?.72:1)}
// ---------- The person ----------
/** How many others are shooting at him just now. */
function foule(a,t){const L=t.h_tir;let n=0;if(L)for(const[b,q]of L){if(b===a)continue;if(!b.alive||now-q>1.1||now<q)L.delete(b);else n++}return n}
/** Three at a time, and two while he is still looking for where it comes from: the others aim, step aside and wait for their turn. */
const tour=(a,t)=>foule(a,t)<(S.arene?now-(t.h_al??-9)<.9?2:3:place(a));
/** The first bullets after a quiet moment: he hears them before they hurt. */
function annonce(a,t){if(!(now-(t.h_dern??-99)<5&&now>=(t.h_dern??0)))t.h_al=now;t.h_dern=now;(t.h_tir??=new Map).set(a,now)}
/** How much surer each level is in front of a person, on the island (plates, distance) and on the small maps. */
const FACE=[[1.5,1.5,1.65,1.75],[1.35,1.3,1.35,1.45]];
const sursis=t=>{const k=now-(t.h_al??-9);return k<.55?0:k<1.3?.6:1};
// ---------- Fire ----------
/** One of them against another: he kills or he dies. The longer it lasts, the surer the hand. */
function duel(a,t,d,run){const h=a.hu,s=a.arm.scope,e=Math.abs(ang(a.yaw-Math.atan2(a.x-t.x,a.z-t.z)));return clamp(h.q*(S.arene?.70:1)*(s?d<12?.7:1.1:1)*S.skill*(1-d/(s?210:115)*.70)*(1-.55*Math.exp(-(a.h_suit??0)/h.pose))*(run>4?h.suit:run>1.6?(1+h.suit)/2:1)*(a.v>2?h.marche:1)*((t.eye??1.5)<1.2?.88:1)*(1-Math.min(.45,h.recul*(a.h_br??0)))*clamp(1.15-e*3.5,.25,1)*(a.air?.55:1)*(1+clamp((a.h_dure??0)-3,0,4)*.15)*(S.arene?1:clamp(.5+.8*S.pace,.55,1)),.03,.9)}
function chance(a,t,d,run){/* bullets thrown at a bush: somebody may be there */if(t.fantome){const q=t.fantome;return q.alive!==false&&Math.hypot(q.x-t.x,q.z-t.z)<1.2?.07:0}if(entre(a,t))return duel(a,t,d,run);if(humain(t))return U.chance(a,t,d,run);const h=a.hu,s=a.arm.scope,e=Math.abs(ang(a.yaw-Math.atan2(a.x-t.x,a.z-t.z)));return(humain(t)?sursis(t)*(!h.n&&(a.h_nb??9)<4?.3:1):1)*clamp((humain(t)?FACE[S.arene?1:0][h.n]:1)*h.p*(s?1.5:1)*S.skill*(a.sure??1)*(1-d/(s?190:95)*.72)*(1-.5*Math.exp(-(a.h_suit??0)/h.cale))*(run>4?h.mene:run>1.6?(1+h.mene)/2:1)*(a.v>2?h.n<2?.58:.70:1)*((t.eye??1.5)<1.2?.8:1)*(1-Math.min(.5,h.recul*(a.h_br??0)))*clamp(1.18-e*4.5,.2,1)*(a.air?.45:1)*(t.player||t.remote?.92:1),.02,.8)}
const rafale=(a,d,t)=>{const m=a.arm,n=a.hu.n;if(m.bolt)return 1;if(m.shot||m.wait>.2)return 1+(Math.random()*2|0);if(entre(a,t)){const[u,v]=a.hu.long;return Math.round(R(u,v)*(d<11?1.5:d>40?.6:1))}if(humain(t))return U.rafale(a,d);if(d<11)return 6+(Math.random()*9|0);if(!n)return 4+(Math.random()*8|0);return d<26?3+(Math.random()*5|0):2+(Math.random()*(n>2?2:4)|0)};
function tire(a,t,d,dt){if(t.h_paix>0&&humain(t)){a.burst=0;return}a.shotT=Math.max(a.shotT-dt,-dt);a.hold-=dt;const h=a.hu,e=Math.abs(ang(a.yaw-Math.atan2(a.x-t.x,a.z-t.z)));if(e<.5)a.h_suit=Math.min(4,(a.h_suit??0)+dt);if(a.nage||a.react>0||a.reload>0||(a.h_pris??0)>0||a.hold>0||a.shotT>0||e>h.cadre+clamp(.7/d,0,.18))return;const p=humain(t),E=entre(a,t);
 if(a.burst<=0){
  // Three bullets in a row stopped by something: he does not empty his magazine on it, he goes and finds another angle.
  if((a.h_mur??0)>2){a.h_mur=0;a.h_av=R(.6,1.4);a.low=false;a.strafeT=0;a.hold=R(.2,.5);return}
  if(p&&d>25&&!tour(a,t)){a.hold=R(.2,.5);return}if(E&&d>10&&(a.h_suit??0)<h.vise)return;/* the eye in the scope takes its time, before each bullet */if(p&&a.arm.scope&&!S.arene){a.h_lun??=now+R(...U.f(a).vise)*(a.h_prem?.7:1);if(now<a.h_lun)return}a.burst=rafale(a,d,t);a.h_br=0;if(p)a.h_part=U.partie(a)}
 do{const r=a.shotT;if(p)annonce(a,t);fire(a,t);a.shotT+=r;a.h_br=(a.h_br??0)+1;a.h_nb=(a.h_nb??0)+1;if(a.arm.wait>.12)a.shotT*=R(1,1.35);a.burst--;if(p&&a.arm.scope){a.h_prem=1;a.h_suit=Math.min(a.h_suit??0,1);a.h_lun=undefined}}while(a.shotT<=0&&a.burst>0&&a.ammo>0&&t.alive!==false);
 if(a.burst<=0)a.hold=a.arm.bolt?R(.25,.7):E?R(...h.pause)*(1+d/60):p?U.pause(a,d):R(.16,.62)*(1+d/70)*(h.n?1:1.35);if(a.ammo<=0||/* the beginner loads at the wrong moment */!h.n&&a.burst<=0&&a.ammo<a.arm.size*.7&&Math.random()<.10)vide1(a,d)}
/** Empty: another magazine, or the pistol when the other one is close. */
function vide1(a,d){const h=a.hu;a.h_br=a.burst=0;if(h.n)a.strafeT=0;if(!a.h_long&&!a.ally&&d<15&&a.arm.size>1&&a.arm.i!==3&&a.arm.load>1.5&&Math.random()<h.change){a.h_long=a.arm;prend(a,c.ARMS[3]);a.h_pris=R(.38,.62)*h.lent;return}a.reload=a.arm.load*1.12*h.lent;a.ammo=a.arm.size;a.h_couvre=Math.random()<h.abri}
const prend=(a,m)=>{a.arm=m;a.gun=m.n;a.ammo=m.size;a.reload=0};
/** Puts the long one back in his hands. */
const range=a=>{if(!a.h_long)return;const m=a.h_long;a.h_long=null;prend(a,m);a.reload=m.load*1.12*a.hu.lent};
// ---------- Fights ----------
const jet=(a,p)=>{for(const b of actors)if(b!==a&&b.alive&&b.team===a.team&&Math.hypot(b.x-p.x,b.z-p.z)<6.5)return false;const q=c.me?.();if(a.team===0&&q?.alive&&Math.hypot(q.x-p.x,q.z-p.z)<6.5)return false;a.bombs--;a.h_pris=R(.5,.9);a.lobT=R(5,11);c.lob?.(a,p);return true};/* a person: see ruses.js */const jette=(a,t,p)=>U.grenade(t)&&jet(a,p)&&U.grenade(t,1);
/** Never twice the same steps: a side, the other, still, kneeling, a jump. */
function pas(a,d){const h=a.hu,loin=a.arm.scope||d>32,r=Math.random();a.low=false;a.h_vs=humain(a.target??0)?U.vif(a):R(2.3,3.9);const vite=a.reload>0&&h.n>0;let s=vite?.04:h.fige+(loin?.22:0);if(a.h_mal<1.2)s*=h.n?.25:.6;/* nobody stands there while it rains on him */if(a.h_neuf){a.h_neuf=0;if(!h.n)s+=.15}
 if(r<s){a.strafe=0;a.h_vs=1.2;a.strafeT=R(.3,h.n?.8:1.3);return}if(r<s+h.bas&&d>7&&!a.air&&!vite){a.strafe=0;a.low=true;a.strafeT=R(.5,1.7);return}
 a.strafe=Math.random()<.68?-(a.strafe||signe()):signe();a.strafeT=Math.random()<.5?R(.2,.6):R(.5,1.5);if(d<20&&Math.random()<h.saut*2)saute(a)}
/** In the gas nobody goes on shooting for long: he breaks off and runs. */
const dehors=a=>{if(S.arene||a.ally)return false;const z=c.zone().zone;return Math.hypot(a.x-z.x,a.z-z.z)>z.r+1};
/** What has just hurt him, in points of life, forgotten in a second and a half. */
const subi=a=>(a.h_subi??0)*Math.exp(-(now-(a.h_subT??-99))/1.5);
/** He breaks off: he runs away from there (l), rather to a place that cannot be seen from there, and looks at nobody meanwhile (h_court). */
function decroche(a,l,u=16,v=34){if(a.inside||a.nage||!mine(a))return false;const g=Math.atan2(a.z-l.z,a.x-l.x),y=c.zone().next??c.zone().zone;let b=null;for(let i=0;i<9;i++){const q=g+R(-.8,.8)*(1+i*.2),e=R(u,v),x=a.x+Math.cos(q)*e,z=a.z+Math.sin(q)*e,j=ix(x,z);if(!free(j)||!linked(j)||Math.hypot(x-y.x,z-y.z)>y.r)continue;const s=!sight({x,y:a.y,z,eye:1.4},l);if(s||!b)b=[x,z];if(s)break}if(!b)return false;a.target=a.last=a.via=a.alarm=a.h_q=null;a.burst=0;a.low=false;a.state='fuite';a.home=null;a.h_court=now+Math.min(4,1+Math.hypot(b[0]-a.x,b[1]-a.z)/7);o.travel(a,b[0],b[1]);return true}
const court=a=>now<(a.h_court??0);
function combat(a,dt){if(dehors(a)&&Math.random()<dt*(.5+a.hu.n*.5)){a.target=a.last=a.via=null;a.h_q=null;a.wake=R(1.6,3.2);a.state='libre';a.low=false;a.wx=a.wz=0;return}const t=a.target,h=a.hu,dx=t.x-a.x,dz=t.z-a.z,d=Math.hypot(dx,dz)||.1;a.look=Math.atan2(-dx,-dz);a.aimp=clamp(Math.atan2(t.y+(t.eye??1.5)*.8-a.y-1.42,d),-.9,.9);a.react-=dt;a.expo=(a.expo??0)+dt;a.showT=(a.showT??0)+dt;
 {const v=t.hp===undefined?NaN:t.hp+(t.armor??0);a.h_rien=v<(a.h_tv??1e9)-.5?0:(a.h_rien??0)+dt;a.h_tv=v;a.h_dure=(a.h_dure??0)+dt}
 const vide_=a.reload>.5,V=reste(t),fini=(V<45||humain(t)&&U.recharge(a,t,d))&&!vide_,mal=!fini&&(a.hp<(S.dur?12:h.peur)&&a.hp+a.armor<V||!!a.h_peur&&subi(a)>25),M=mine(a);if(U.combat(a,t,d,dt,M))return;
 // He shoots and nothing happens: round the side, while he goes on shooting. The beginner does not think of it.
 if(h.n&&M&&!a.inside&&!a.arm.scope&&d>11&&a.showT>a.nerve+2&&a.h_rien>1.8){a.showT=0;const p=Math.random()<h.cote*1.8?flank(a,t):null;if(p){a.path=way(a.x,a.z,...p,1500,a)??[p];a.pi=0;a.manT=R(1.2,2.6);a.state='contour';return}}
 // Behind something: the time of one magazine, or because it goes badly; never when the other one is nearly done. And out again.
 if(!a.fled&&(mal||vide_&&a.h_couvre&&d>5||d>(h.n>2?16:40)&&a.expo>a.nerve*(h.n>2?1.3:h.n?2:3))&&Math.random()<dt*[2.5,4,6,9][h.n]){if(mal&&a.h_peur===1&&!S.arene&&decroche(a,t)){a.fled=6;return}const q=shelter(a,t);a.fled=mal?6:4;if(q&&Math.hypot(q[0]-a.x,q[1]-a.z)<(mal?16:7+h.n)&&reach(a,q)){a.state='abri';a.peek=U.sortie(a,t,q);a.heal=0;a.sit=mal&&a.hp<h.soin&&a.h_kits>0?3.2:Math.max(.1,a.reload)+R(.05,.5);a.expo=0;a.nerve=R(1.4,3.6);a.low=false;a.h_rompt=!S.arene&&!humain(t)&&d>20&&S.pace<.7&&Math.random()<.75;if(h.n>1){a.gl_c=null;a.gl_t=0}/* the slide of version 1.9.1, when a body has one: a.glisse([x,z]) */return}if(mal&&!S.arene&&decroche(a,t))return}
 if(a.bombs>0&&d>9&&d<27&&(a.lobT=(a.lobT??R(2,6))-dt)<0){a.lobT=R(4,9);if((!a.inside||Math.abs(t.y-a.y)<1)&&Math.random()<h.grenade)jette(a,t,t)}
 if((a.strafeT-=dt)<0)pas(a,d);
 const pres=a.arm.scope?28:a.push??9,loin=a.arm.scope?95:34,f=(a.h_av=(a.h_av??0)-dt)>0?.9:mal?-.8:fini&&h.n&&d>4?.95:a.reload>0&&h.n&&d<24?-.45:d<pres?-.7:d>loin?1:a.brave>.6&&d>14?.6:Math.sin(now*1.3+a.id)*.25,v=a.low?0:fini&&h.n&&d>4?h.chasse:a.h_vs??3.3,ux=dx/d,uz=dz/d;a.wx=(ux*f-uz*a.strafe)*v;a.wz=(uz*f+ux*a.strafe)*v;{const w=Math.hypot(a.wx,a.wz);if(w>5.4){a.wx*=5.4/w;a.wz*=5.4/w}}
 if(a.inside&&a.area?.ready){if(o.ST.near(a.area,a.x+a.wx*.22,a.y,a.z+a.wz*.22,.5)<0){a.strafe*=-1;a.wx=a.wz=0}}else if(wall[ix(a.x+a.wx*.5,a.z+a.wz*.5)]||wall[ix(a.x+a.wx*.25,a.z+a.wz*.25)]){a.strafe*=-1;a.strafeT=Math.min(a.strafeT,R(.15,.5));a.wx=a.wz=0}
 /* the beginner: he stands there, his eyes wander */if(!h.n){if(a.h_gele>0){a.h_gele-=dt;a.wx=a.wz=0}if(Math.random()<dt*.14)a.h_err=(a.h_err??0)+signe()*R(.25,.6)}
 tire(a,t,d,dt)}
/** He saw him go in there, or heard him shoot from there: one burst or two into the leaves, never after him. */
function arrose(a,t){const l=a.last;if(!l||!humain(t)||S.arene||!a.arm||a.arm.scope||a.inside||a.ammo<4||Math.hypot(l.x-a.x,l.z-a.z)>60||Math.random()>U.f(a).arrose)return;const e=[1.6,1.2,1,.8][a.hu.n];a.h_arr={x:l.x+G()*e,y:l.y,z:l.z+G()*e,eye:1.2,vx:0,vz:0,fantome:t,n:3+(Math.random()*8|0),t:3}}
/** Out of sight: he keeps his barrel on the corner, throws something behind it, goes round, or runs after him; the beginner is mistaken about the place. */
function perdu(a,t){const h=a.hu,e=[2.8,1.8,.9,.5][h.n];a.h_suit=(a.h_suit??0)*.4;a.last={x:t.x+(t.vx??0)*.9+G()*e,y:t.y,z:t.z+(t.vz??0)*.9+G()*e,t:h.n&&humain(t)?R(8,14):R(5,9)};if(cache(a,t))arrose(a,t);if(a.inside)return;a.path=null;a.via=null;a.viaT=5;a.tient=0;if(!mine(a))return;const d=Math.hypot(t.x-a.x,t.z-a.z);
 if(a.bombs>0&&d>9&&d<26&&Math.random()<h.grenade*.8)jette(a,t,{x:a.last.x,y:t.y,z:a.last.z});a.h_vite=undefined;
 // He was nearly dead, or his magazine is empty: after him at once.
 if(humain(t))a.h_vite=U.court(a);if(h.n&&(reste(t)<55||t.reload>.6)&&a.reload<=.3&&a.hp>25){a.bold=Math.max(a.bold??0,6);a.h_vite=h.chasse;/* he slides into it, once for each enemy (mouvement.js) */if(h.n>1&&d>6&&a.gl_p!==t){a.gl_p=t;a.gl_c=null;a.gl_t=0}return}
 if(a.brave<.35&&!(a.bold>0)){if(h.n&&Math.random()<.6)a.bold=R(8,14);else{a.last.t=R(1.3,2.4);return}}/* the timid one waits a little, kneeling: ia.js */const r=Math.random();if(r<h.guet)a.tient=R(.5,1.9);else if(r<h.guet+h.cote&&a.brave>.2)a.via=flank(a,a.last);else a.tient=R(.05,.45)}
/** Hit without having seen anybody: he turns towards it, more or less well, and gets out of there. */
function touche(a,by,d=0){const h=a.hu;/* a few bullets in a row: does he run (1: anywhere, 2: behind something) or shoot back (0)? By his level, drawn once each time it rains on him: the beginner panics, the expert stands it */if(subi(a)<8){const r=Math.random();a.h_peur=r<[.45,.12,0,0][h.n]?1:r<[.85,.72,.55,.38][h.n]?2:0}a.h_subi=subi(a)+d;a.h_subT=now;a.h_mal=0;a.h_soin=0;if(court(a)){a.last=a.alarm=null;return}if(a.target)U.touche(a,by);if(humain(by??0))by.h_paix=0;if(a.target||!by||by.alive===false)return;/* he knows from where, not exactly */if(humain(by)&&a.last){const e=1+Math.hypot(by.x-a.x,by.z-a.z)*.07;a.last.x+=G()*e;a.last.z+=G()*e}a.look+=G()*2*h.erreur;a.wake=Math.min(a.wake,h.react[0]*.6);a.tient=0;a.h_coup=1}
/** Before anything else, with nobody in front of him. true: busy with it. */
function avant(a,dt){const h=a.hu,s=a.state;a.h_mal=(a.h_mal??9)+dt;if(a.h_pris>0)a.h_pris-=dt;if(court(a)&&s==='fuite'){a.last=a.via=a.alarm=null;a.wake=Math.max(a.wake,.2);return false}if(a.target?.alive)return false;if(a.target){a.target=null;a.burst=0;a.h_vite=undefined;a.wake=Math.min(a.wake,R(.03,.12)+h.react[0]*.4)}if(a.h_long&&a.h_mal>.9)range(a);if(a.last&&dehors(a)&&s!=='abri'){a.last=a.via=null;a.tient=0}if(s==='abri'&&a.h_rompt&&a.heal>.5&&a.last){a.h_rompt=false;if(decroche(a,a.last,26,55))return false}
 if(s==='abri'||s==='contour'||s==='coin'||!a.arm)return false;
 {const g=a.h_arr;if(g){if((g.t-=dt)<0||g.n<=0||a.reload>0||a.ammo<=0||g.fantome.h_paix>0)a.h_arr=null;else{a.wx=a.wz=0;a.look=Math.atan2(a.x-g.x,a.z-g.z);a.shotT-=dt;if(a.shotT<=0&&Math.abs(ang(a.yaw-a.look))<.12&&tour(a,g.fantome)){annonce(a,g.fantome);fire(a,g);g.n--;if(g.n%4===0)a.shotT+=R(.2,.6)}return true}}}
 if(a.h_coup){a.h_coup=0;if(!a.inside&&!a.nage&&mine(a)&&s!=='fuite'&&!(a.fled>0)&&a.last&&(a.h_peur||a.hp<h.peur)){if(a.h_peur===1&&!S.arene&&decroche(a,a.last)){a.fled=6;return false}const q=shelter(a,a.last),l=a.last;a.fled=4;if(q&&reach(a,q)){a.state='abri';a.peek=[a.x,a.z,a.y];a.heal=0;a.sit=a.hp<h.soin&&a.h_kits>0?3.2:R(.4,1.2);a.h_soin=0;return true}if(!S.arene&&decroche(a,l))return false}}
 if(a.reload<=0&&a.ammo<a.arm.size*(h.n?.72:.9)&&a.h_mal>1.5&&(a.h_calme=(a.h_calme??0)+dt)>[9,3,2.4,1.8][h.n]){a.h_calme=0;a.reload=a.arm.load*1.12*h.lent;a.ammo=a.arm.size}
 if(a.last&&a.tient>0&&!a.inside&&mine(a)){a.tient-=dt;a.wx=a.wz=0;a.low=a.tient>.5&&h.n>0&&(a.id&1)===1;a.look=Math.atan2(a.x-a.last.x,a.z-a.last.z)+Math.sin(now*1.7+a.id)*.10;return true}
 // On the small maps too somebody keeps a corner now and then, instead of running from one end to the other without a stop.
 if(S.arene&&a.charg===undefined&&!a.nage&&!a.inside&&!a.last&&!(a.free>0)&&!S.busy?.(a)){if(a.h_camp>0){a.h_camp-=dt;a.wx=a.wz=0;a.low=(a.id&1)===1&&a.h_camp>.6;cherche(a,dt);if(a.h_mal<1)a.h_camp=0;return true}
  if((a.h_campT=(a.h_campT??R(2,8))-dt)<0&&a.path){a.h_campT=R(2.5,7);if([0,1.57,3.14,4.71].some(g=>wall[ix(a.x+Math.sin(g)*1.1,a.z+Math.cos(g)*1.1)])){a.h_camp=R(2.5,8.5);a.h_chT=0;return true}}}
 if(S.arene||S.dur||a.ally||a.nage)return false;
 if(a.h_camp>0){a.h_camp-=dt;a.wx=a.wz=0;a.low=(a.id&1)===1;cherche(a,dt);if(a.last||a.h_mal<1||dehors(a)||c.zone().closing||U.tard(a))a.h_camp=0;return true}
 if(S.pace<.7&&(s==='libre'||s==='aller')&&!a.inside&&!a.steps&&!a.last&&!a.i_lar&&(a.h_campT=(a.h_campT??R(1,7))-dt)<0){a.h_campT=R(1.5,4);const z=c.zone();if(!dehors(a)&&!z.closing&&(z.left??99)>20&&!U.tard(a)&&[0,1.57,3.14,4.71].some(g=>wall[ix(a.x+Math.sin(g)*2.6,a.z+Math.cos(g)*2.6)])){a.h_camp=R(12,34)*(1.15-S.pace);a.h_campT=R(3,8);a.h_chT=0;return true}}
 // Alone and hurt: he heals; a better weapon or a plate on the way: he takes it.
 if(a.h_soin>0){a.h_soin-=dt;a.wx=a.wz=0;a.low=true;cherche(a,dt,.7);if(a.h_soin<=0){a.low=false;a.h_kits--;a.hp=Math.min(100,a.hp+45);if(a.armor<50)a.armor=Math.min(100,a.armor+50)}return true}
 if(a.hp<h.soin&&a.h_kits>0&&a.h_mal>3+h.n&&!a.last&&!dehors(a)&&(s==='libre'||s==='aller')&&!a.steps&&!a.i_lar&&!c.zone().closing){a.h_soin=R(2.1,3.4);return true}
 if((s==='aller'||s==='libre')&&!a.inside&&!a.last&&!a.i_lar&&(a.h_vois=(a.h_vois??R(0,2))-dt)<0){a.h_vois=R(1.1,2.2);let b=null,B=15;for(const i of S.items?.()??[]){if(i.k==='argent'||i.f||i.on||(i.i_non??0)>0||Math.abs(i.x-a.x)>B||Math.abs(i.z-a.z)>B||Math.abs(i.y-a.y)>1.3||!wants(a,i)||i.i_par?.alive&&i.i_par!==a&&i.i_par.i_prend===i)continue;const d=Math.hypot(i.x-a.x,i.z-a.z);if(d<B){B=d;b=i}}
  if(b&&line(ix(a.x,a.z),ix(b.x,b.z))){if(a.home)a.visited.delete(a.home);b.i_par=a;a.i_prend=b;a.i_mieux=1;a.state='ramasse';a.path=[[b.x,b.z]];a.pi=0;a.i_ramT=5}}
 return false}
// ---------- On foot ----------
/** Off the ground: near the player only, and never under a roof nor against a wall. */
function saute(a){if(a.air||a.inside||a.nage||a.low||!a.h_pres)return;const w=Math.hypot(a.wx,a.wz)||1;for(const d of[.8,1.8])if(wall[ix(a.x+a.wx/w*d,a.z+a.wz/w*d)])return;a.air=1;a.vy=R(3.7,4.3)}
function vol(a,g,dt){a.vy-=12.5*dt;a.y+=a.vy*dt;a.sol=g;if(a.vy<0&&a.y<=g+.02){a.y=g;a.air=0;a.vy=0}else if(a.y<g)a.y=g}
const libre=a=>!(a.target||a.slip||a.flee||a.nage||a.inside||a.i_lar||a.ally&&!S.arene||a.h_soin>0||a.tient>0||/^(entrer|sortir|abri|combat|contour|coin|dedans)$/.test(a.state)||S.busy?.(a));
/** Nobody walks like a train: he hurries, slows down, stops an instant beside a wall, drifts a little, jumps. */
function allure(a,q,near){a.h_pres=near;if(!near||!libre(a))return;const h=a.hu,w=Math.hypot(a.wx,a.wz);if(w<.3){if(!a.last&&!a.low&&(a.state==='libre'||a.state==='pause')&&!(a.free>0))cherche(a,q);return}
 const vite=a.last||!a.arm||a.state==='fuite'||a.state==='ramasse';
 if((a.h_alT=(a.h_alT??R(.5,4))-q)<0){const r=Math.random();if(!vite&&r<(S.arene?.05:.09)*(1+h.n*.25)&&[0,1.57,3.14,4.71].some(g=>wall[ix(a.x+Math.sin(g)*2.4,a.z+Math.cos(g)*2.4)])){a.h_al=0;a.h_alT=R(.4,1.5);a.h_chT=0}else if(!vite&&r<.2+h.n*.03){a.h_al=R(.5,.72);a.h_alT=R(.7,2.2)}else{a.h_al=R(.93,1.07);a.h_alT=R(1.6,5.5)}}
 const k=vite?Math.max(.95,a.h_al??1):a.h_al??1;if(k===0){a.wx=a.wz=0;cherche(a,q);return}
 const L=Math.atan2(-a.wx,-a.wz),suit=Math.abs(ang(a.look-L))<.02;let X1=a.wx*k,Z1=a.wz*k;const p=a.path?.[a.pi];
 if(p&&Math.hypot(p[0]-a.x,p[1]-a.z)>3.5){/* under fire he zigzags */const g=(.15*Math.sin(now*.8+a.id)+.10*Math.sin(now*2.1+a.id*1.7))*(court(a)?.5:1)+(court(a)?.5*Math.sin(now*5+a.id):0),C=Math.cos(g),D=Math.sin(g),x=X1*C-Z1*D,z=X1*D+Z1*C,u=S.arene?1.5/w/k:2.4/w/k;if(line(ix(a.x,a.z),ix(a.x+x*u,a.z+z*u))){X1=x;Z1=z}if(w>3.4&&Math.random()<q*(.03+h.saut*.35))saute(a)}
 a.wx=X1;a.wz=Z1;if(suit)a.look=Math.atan2(-X1,-Z1)}
/** Not always the shortest way: a place to pass through, a little to the side. */
function detour(a,x,z){if(!S.arene)return null;const u=U.detour(a,x,z);if(a.last||a.via||S.busy?.(a)||Math.random()>u)return null;const dx=x-a.x,dz=z-a.z,d=Math.hypot(dx,dz);if(d<14)return null;const s=U.bord(a,x,z),w=d*R(.18,.42),k=R(.35,.65),X1=a.x+dx*k-dz/d*w*s,Z1=a.z+dz*k+dx/d*w*s,j=ix(X1,Z1);return free(j)&&linked(j)?[X(j),Z(j)]:null}
S.niveaux=NIVEAUX;S.paire=U.paire;
return{court,naitre,vide,choix,frein:a=>S.arene?1:frein(a),ignore,tarde,trouve,regard,oeil,cherche,chance,tire,combat,perdu,touche,avant,range,saute,vol,allure,detour,dose:U.dose,rythme:U.rythme,humain,plante,arrose,cache,/** Height of what he aims at, share of the eyes; what it is worth. */haut:(a,t)=>[.97,.74,.36][a.h_part??1],vaut:a=>[1.7,1,.8][a.h_part??1],
/** Four seconds of peace for a person who lands or comes back, unless he shoots (S.list only holds those who are there). */tick(dt){now+=dt;U.tick(dt);if(!S.arene)for(const t of S.list??[]){if(!humain(t)||!t.alive||t.state==='saut')continue;if(now-(t.h_la??-99)>3)t.h_paix=4;else if(t.h_paix>0)t.h_paix=t.noise>1.3?0:t.h_paix-dt;t.h_la=now;if(dt>0){t.h_vy=(t.y-(t.h_y??t.y))/dt;t.h_y=t.y}}}}}
