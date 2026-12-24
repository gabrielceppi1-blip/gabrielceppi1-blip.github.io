"""Builds neuf/humains.js from Base/humains.js: every change is written here, one by one."""
import os
D = os.path.dirname(os.path.abspath(__file__)); t = open(D + '/../Base/humains.js', encoding='utf8').read()
def r(o, n, k=1):
    global t
    assert t.count(o) == k, (t.count(o), o[:120]); t = t.replace(o, n)
# ---------- The levels ----------
r("""the rest: habits in a fight. */
export const NIVEAUX=[""", """the rest: habits in a fight.
 Between themselves (version 1.9.1) they have their own hand, because nobody has to be spared there: q: how often a bullet hits; pose: seconds to settle; suit: what is left of it on somebody who runs; marche: what is left of it when he walks himself; pause: rest between two bursts; long: bullets in a burst; vise: how long he aims before the first one; chasse: how fast he runs after somebody he has hurt. */
const EUX=[
 {q:.40,pose:1.05,suit:.60,marche:.70,pause:[.28,.70],long:[6,15],vise:0,chasse:3.4},
 {q:.42,pose:.75,suit:.72,marche:.80,pause:[.18,.46],long:[4,9],vise:.04,chasse:4.3},
 {q:.50,pose:.50,suit:.82,marche:.88,pause:[.12,.32],long:[3,8],vise:.10,chasse:4.9},
 {q:.53,pose:.40,suit:.88,marche:.92,pause:[.09,.25],long:[3,7],vise:.12,chasse:5.1}];
export const NIVEAUX=[""")
r("""lent:1.03,route:2.9}];""", """lent:1.03,route:2.9}].map((h,i)=>({...h,...EUX[i]}));""")
r("""/** How many of each in a bag of twenty; the second one for somebody who has just begun. */
const SAC=[[5,8,5,2],[8,8,3,1]];""", """/** How many of each in a bag of twenty: on the island, for somebody who has just begun, on the small maps. */
const SAC=[[8,8,3,1],[11,7,2,0],[7,8,4,1]];""")
r("""const{S,W,wall,ix,X,Z,free,linked,line,ang,way,flank,shelter,reach,fire,rival,mine,wants,c,actors}=o;""", """const{S,W,wall,ix,X,Z,free,linked,line,ang,way,flank,shelter,reach,fire,rival,mine,wants,sight,c,actors}=o;""")
r("""SAC[S.neuf?1:0].entries()""", """SAC[S.neuf?1:S.arene?2:0].entries()""")
r("""a.bombs=Math.random()<.6?1:n>1?2:0;a.h_kits=2;a.h_mal=9}""", """a.bombs=Math.random()<.6?1:n>1?2:0;a.h_kits=S.arene?1:2;a.h_mal=9}""")
# ---------- Eyes ----------
r("""// ---------- Eyes ----------
""", """/** Somebody who holds a mouse: him, or a friend on another computer. He is spared a little (see « The person »). */
const humain=t=>!!(t.player||t.remote);
/** Two of them, neither a person, nor the friend of the island, nor a dead man that walks: there they shoot to kill. */
const entre=(a,t)=>!humain(t)&&!t.brain&&(S.arene||!a.ally&&!t.ally);
const reste=b=>humain(b)?100:(b.hp??100)+(b.armor??0);
// ---------- Eyes ----------
/** Whom he takes among those he can see: the closest first, and before him the one he already has, the one who hurts him, the one who aims at him, the one who is nearly dead. The first one of the list who is not behind a wall. */
const VU=[];
/** How well two of them notice each other on the island: like people near a person (forty metres), as the rhythm of the match wants it (S.pace) where nobody looks. */
const vers=a=>Math.min(Math.hypot(a.x-c.camera.position.x,a.z-c.camera.position.z),c.net?.near(a.x,a.z)??1e9),frein=a=>{const k=clamp((vers(a)-40)/70,0,1),n=clamp(.5+.45*S.pace,.5,.95),b=clamp(.9*S.pace-.06,0,.95);return n+(b-n)*k};
function choix(a){const h=a.hu,L=S.list;VU.length=0;let la;for(const b of L){if(b===a||!rival(a,b))continue;const dx=b.x-a.x,dz=b.z-a.z;if(dx>210||dx<-210||dz>210||dz<-210)continue;const d=Math.hypot(dx,dz),lui=b===a.target,lie=lui||b===a.alarm||b.target===a;let r=((a.arm?.scope?135:78)+(b.noise>0?45:0))*h.vue*(b.voile??1)*(b.eau??1);
  // Far from any person, and only there, the rhythm of the match decides whether two of them notice each other: once they have, they fight for good.
  if(!humain(b)&&!b.ally&&!a.ally&&!lie&&!S.arene)r*=la??=frein(a)
  if(d>r)continue;const k=Math.abs(ang(Math.atan2(-dx,-dz)-a.yaw));if(ignore(a,b,d,k))continue;
  let s=d*(lui?.55:1)*(b===a.alarm?.5:1)*(b.target===a?.75:1);if(h.n&&!humain(b)){if(reste(b)<45)s*=.7;if(h.n>1&&b.target&&b.target!==a)s*=.9}if(humain(b)&&!lui&&foule(a,b)>1)s*=1.5;VU.push([s,b,d])}
 if(!VU.length)return[null,1e9];if(VU.length>1)VU.sort((p,q)=>p[0]-q[0]);for(let i=0,n=Math.min(VU.length,4);i<n;i++)if(sight(a,VU[i][1]))return[VU[i][1],VU[i][2]];return[null,1e9]}
""")
r("""(1+Math.min(1.2,d/70)+k*.35)*""", """(1+Math.min(1.2,d/70)+k*.35)*(d<9?.7:1)*""")
r("""a.h_suit=0;a.strafeT=0;a.h_neuf=1;""", """a.h_suit=h.n*.06;a.strafeT=0;a.h_neuf=1;a.h_dure=a.h_rien=a.h_mur=a.h_nb=0;a.h_tv=undefined;""")
# ---------- Fire ----------
r("""// ---------- Fire ----------
function chance(a,t,d,run){const h=a.hu,s=a.arm.scope,e=Math.abs(ang(a.yaw-Math.atan2(a.x-t.x,a.z-t.z)));return clamp(""", """// ---------- The person ----------
/** How many others are shooting at him just now. */
function foule(a,t){const L=t.h_tir;let n=0;if(L)for(const[b,q]of L){if(b===a)continue;if(!b.alive||now-q>1.1||now<q)L.delete(b);else n++}return n}
/** Two at a time, and one alone while he is still looking for where it comes from: the others aim, step aside and wait for their turn. */
const tour=(a,t)=>foule(a,t)<(now-(t.h_al??-9)<1.4?1:2);
/** The first bullets after a quiet moment: he hears them before they hurt. */
function annonce(a,t){if(!(now-(t.h_dern??-99)<5&&now>=(t.h_dern??0)))t.h_al=now;t.h_dern=now;(t.h_tir??=new Map).set(a,now)}
/** How much surer each level is in front of a person, on the island (plates, distance) and on the small maps. */
const FACE=[[1.5,1.5,1.65,1.75],[1.35,1.3,1.35,1.45]];
const sursis=t=>{const k=now-(t.h_al??-9);return k<.55?0:k<1.3?.6:1};
// ---------- Fire ----------
/** One of them against another: he kills or he dies. The longer it lasts, the surer the hand. */
function duel(a,t,d,run){const h=a.hu,s=a.arm.scope,e=Math.abs(ang(a.yaw-Math.atan2(a.x-t.x,a.z-t.z)));return clamp(h.q*(S.arene?.70:1)*(s?d<12?.7:1.1:1)*S.skill*(1-d/(s?210:115)*.70)*(1-.55*Math.exp(-(a.h_suit??0)/h.pose))*(run>4?h.suit:run>1.6?(1+h.suit)/2:1)*(a.v>2?h.marche:1)*((t.eye??1.5)<1.2?.88:1)*(1-Math.min(.45,h.recul*(a.h_br??0)))*clamp(1.15-e*3.5,.25,1)*(a.air?.55:1)*(1+clamp((a.h_dure??0)-3,0,4)*.15),.03,.9)}
function chance(a,t,d,run){if(entre(a,t))return duel(a,t,d,run);const h=a.hu,s=a.arm.scope,e=Math.abs(ang(a.yaw-Math.atan2(a.x-t.x,a.z-t.z)));return(humain(t)?sursis(t)*(!h.n&&(a.h_nb??9)<4?.3:1):1)*clamp((humain(t)?FACE[S.arene?1:0][h.n]:1)*""")
r("""const rafale=(a,d)=>{const m=a.arm,n=a.hu.n;if(m.bolt)return 1;if(m.shot||m.wait>.2)return 1+(Math.random()*2|0);if(d<11)return""", """const rafale=(a,d,t)=>{const m=a.arm,n=a.hu.n;if(m.bolt)return 1;if(m.shot||m.wait>.2)return 1+(Math.random()*2|0);if(entre(a,t)){const[u,v]=a.hu.long;return Math.round(R(u,v)*(d<11?1.5:d>40?.6:1))}if(d<11)return""")
i = t.index('function tire(a,t,d,dt){'); j = t.index('/** Empty: another magazine')
t = t[:i] + """function tire(a,t,d,dt){a.shotT=Math.max(a.shotT-dt,-dt);a.hold-=dt;const h=a.hu,e=Math.abs(ang(a.yaw-Math.atan2(a.x-t.x,a.z-t.z)));if(e<.5)a.h_suit=Math.min(4,(a.h_suit??0)+dt);if(a.nage||a.react>0||a.reload>0||(a.h_pris??0)>0||a.hold>0||a.shotT>0||e>h.cadre+clamp(.7/d,0,.18))return;const p=humain(t),E=entre(a,t);
 if(a.burst<=0){
  // Three bullets in a row stopped by something: he does not empty his magazine on it, he goes and finds another angle.
  if((a.h_mur??0)>2){a.h_mur=0;a.h_av=R(.6,1.4);a.low=false;a.strafeT=0;a.hold=R(.2,.5);return}
  if(p&&!tour(a,t)){a.hold=R(.25,.7);return}if(E&&d>10&&(a.h_suit??0)<h.vise)return;a.burst=rafale(a,d,t);a.h_br=0}
 do{const r=a.shotT;if(p)annonce(a,t);fire(a,t);a.shotT+=r;a.h_br=(a.h_br??0)+1;a.h_nb=(a.h_nb??0)+1;if(a.arm.wait>.12)a.shotT*=R(1,1.35);a.burst--}while(a.shotT<=0&&a.burst>0&&a.ammo>0&&t.alive!==false);
 if(a.burst<=0)a.hold=a.arm.bolt?R(.25,.7):E?R(...h.pause)*(1+d/60):R(.16,.62)*(1+d/70)*(h.n?1:1.35);if(a.ammo<=0)vide1(a,d)}
""" + t[j:]
# ---------- Fights ----------
r("""let s=vite?.04:h.fige+(loin?.22:0);if(a.h_neuf){a.h_neuf=0;if(!h.n)s+=.15}""", """let s=vite?.04:h.fige+(loin?.22:0);if(a.h_mal<1.2)s*=h.n?.25:.6;/* nobody stands there while it rains on him */if(a.h_neuf){a.h_neuf=0;if(!h.n)s+=.15}""")
i = t.index(" const mal=a.hp<(S.dur?12:h.peur),M=mine(a);"); j = t.index(" if(a.bombs>0&&d>9&&d<27&&(a.lobT=")
t = t[:i] + """ {const v=t.hp===undefined?NaN:t.hp+(t.armor??0);a.h_rien=v<(a.h_tv??1e9)-.5?0:(a.h_rien??0)+dt;a.h_tv=v;a.h_dure=(a.h_dure??0)+dt}
 const vide_=a.reload>.5,V=reste(t),fini=V<45&&!vide_,mal=a.hp<(S.dur?12:h.peur)&&!fini&&a.hp+a.armor<V,M=mine(a);
 // He shoots and nothing happens: round the side, while he goes on shooting. The beginner does not think of it.
 if(h.n&&M&&!a.inside&&!a.arm.scope&&d>11&&a.showT>a.nerve+2&&a.h_rien>1.8){a.showT=0;const p=Math.random()<h.cote*1.8?flank(a,t):null;if(p){a.path=way(a.x,a.z,...p,1500,a)??[p];a.pi=0;a.manT=R(1.2,2.6);a.state='contour';return}}
 // Behind something: the time of one magazine, or because it goes badly; never when the other one is nearly done. And out again.
 if(!a.fled&&(mal||vide_&&a.h_couvre&&d>5||d>40&&a.expo>a.nerve*(h.n?2:3))&&Math.random()<dt*5){const q=shelter(a,t);a.fled=mal?6:4;if(q&&Math.hypot(q[0]-a.x,q[1]-a.z)<(mal?11:7+h.n)&&reach(a,q)){a.state='abri';a.peek=[a.x,a.z,a.y];a.heal=0;a.sit=mal&&a.hp<h.soin&&a.h_kits>0?3.2:Math.max(.1,a.reload)+R(.05,.5);a.expo=0;a.nerve=R(1.4,3.6);a.low=false;if(h.n>1)a.glisse?.(q);/* the slide of version 1.9.1, when a body has one: a.glisse([x,z]) */return}}
""" + t[j:]
r("""f=mal?-.8:a.reload>0&&h.n&&d<24?-.45:d<pres?-.7:""", """f=(a.h_av=(a.h_av??0)-dt)>0?.9:mal?-.8:fini&&h.n&&d>4?.95:a.reload>0&&h.n&&d<24?-.45:d<pres?-.7:""")
r("""v=a.low?0:a.h_vs??3.3,""", """v=a.low?0:fini&&h.n&&d>4?h.chasse:a.h_vs??3.3,""")
r("""a.wz=(uz*f+ux*a.strafe)*v;
""", """a.wz=(uz*f+ux*a.strafe)*v;{const w=Math.hypot(a.wx,a.wz);if(w>5.4){a.wx*=5.4/w;a.wz*=5.4/w}}
""")
r("""a.sit=a.hp<h.soin?3.2:R(.6,1.6);a.h_soin=0""", """a.sit=a.hp<h.soin&&a.h_kits>0?3.2:R(.4,1.2);a.h_soin=0""")
# Out of sight.
r("""if(a.brave<.35&&!(a.bold>0))return;/* the timid one waits, kneeling: ia.js */const r=Math.random();if(r<h.guet)a.tient=R(.7,2.8);""", """a.h_vite=undefined;
 // He was nearly dead, or his magazine is empty: after him at once.
 if(h.n&&!humain(t)&&(reste(t)<55||t.reload>.6)&&a.reload<=.3&&a.hp>25){a.bold=Math.max(a.bold??0,6);a.h_vite=h.chasse;if(h.n>1&&d>6)a.glisse?.([t.x,t.z]);return}
 if(a.brave<.35&&!(a.bold>0)){if(h.n&&Math.random()<.6)a.bold=R(8,14);else{a.last.t=R(1.3,2.4);return}}/* the timid one waits a little, kneeling: ia.js */const r=Math.random();if(r<h.guet)a.tient=R(.5,1.9);""")
# His man is down: he looks for the next one at once.
r("""if(a.target?.alive)return false;if(a.h_long""", """if(a.target?.alive)return false;if(a.target){a.target=null;a.burst=0;a.h_vite=undefined;a.wake=Math.min(a.wake,R(.03,.12)+h.react[0]*.4)}if(a.h_long""")
# Far away, hit, and nobody has won: he breaks off and leaves by the other side, like people do, when the match goes too fast.
r("""a.expo=0;a.nerve=R(1.4,3.6);a.low=false;if(h.n>1)a.glisse""", """a.expo=0;a.nerve=R(1.4,3.6);a.low=false;a.h_rompt=!S.arene&&!humain(t)&&d>20&&S.pace<.7&&Math.random()<.75;if(h.n>1)a.glisse""")
r("""if(s==='abri'||s==='contour'||s==='coin'||!a.arm)return false;""", """if(s==='abri'&&a.h_rompt&&a.heal>.5&&a.last){a.h_rompt=false;const l=a.last,g=Math.atan2(a.z-l.z,a.x-l.x);for(let i=0;i<8;i++){const q=g+R(-.8,.8)*(1+i*.2),e=R(26,55),x=a.x+Math.cos(q)*e,z=a.z+Math.sin(q)*e,j=ix(x,z),y=c.zone().next??c.zone().zone;if(free(j)&&linked(j)&&Math.hypot(x-y.x,z-y.z)<y.r){a.last=a.via=a.alarm=null;a.low=false;a.state='fuite';a.home=null;o.travel(a,x,z);return false}}}
 if(s==='abri'||s==='contour'||s==='coin'||!a.arm)return false;""")
# When too many have fallen already, those who live keep a corner for a while instead of running into each other.
r(""" if(S.arene||S.dur||a.ally||a.nage)return false;""", """ // On the small maps too somebody keeps a corner now and then, instead of running from one end to the other without a stop.
 if(S.arene&&a.charg===undefined&&!a.nage&&!a.inside&&!a.last&&!(a.free>0)&&!S.busy?.(a)){if(a.h_camp>0){a.h_camp-=dt;a.wx=a.wz=0;a.low=(a.id&1)===1&&a.h_camp>.6;cherche(a,dt);if(a.h_mal<1)a.h_camp=0;return true}
  if((a.h_campT=(a.h_campT??R(2,8))-dt)<0&&a.path){a.h_campT=R(2.5,7);if([0,1.57,3.14,4.71].some(g=>wall[ix(a.x+Math.sin(g)*1.1,a.z+Math.cos(g)*1.1)])){a.h_camp=R(2.5,8.5);a.h_chT=0;return true}}}
 if(S.arene||S.dur||a.ally||a.nage)return false;""")
r(""" // Alone and hurt: he heals;""", """ if(a.h_camp>0){a.h_camp-=dt;a.wx=a.wz=0;a.low=(a.id&1)===1;cherche(a,dt);if(a.last||a.h_mal<1||dehors(a)||c.zone().closing)a.h_camp=0;return true}
 if(S.pace<.7&&(s==='libre'||s==='aller')&&!a.inside&&!a.steps&&!a.last&&!a.i_lar&&(a.h_campT=(a.h_campT??R(1,7))-dt)<0){a.h_campT=R(1.5,4);const z=c.zone();if(!dehors(a)&&!z.closing&&(z.left??99)>20&&[0,1.57,3.14,4.71].some(g=>wall[ix(a.x+Math.sin(g)*2.6,a.z+Math.cos(g)*2.6)])){a.h_camp=R(12,34)*(1.15-S.pace);a.h_campT=R(3,8);a.h_chT=0;return true}}
 // Alone and hurt: he heals;""")
r("return{naitre,vide,ignore,", "S.niveaux=NIVEAUX;\nreturn{naitre,vide,choix,frein:a=>S.arene?1:frein(a),ignore,")
open(D + '/neuf/humains.js', 'w', encoding='utf8').write(t); print('humains.js', len(t))
