// Version 1.9.2: what the others do against a person. How sure their hand is in front of him (four levels), what they guess of his state (his plates are broken, he is loading), how two of them take him from two sides, how they come out of a cover by another place, and how the next one avoids the door where the last one fell. Nothing here goes through a wall: every bullet is still stopped by the first thing on its way (fire(), ia.js). The dead and the allied army know nothing of this.
const clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),R=(a,b)=>a+Math.random()*(b-a),hyp=(a,b)=>Math.sqrt(a*a+b*b),ang=a=>Math.atan2(Math.sin(a),Math.cos(a));
/** DOSE: one number for all of them in front of a person: .85 and fewer of their bullets hit, and each hurts less. p: how sure he is when everything is right, haut: never more than this share of his bullets; pas: how fast he steps aside while he shoots; cale: seconds to settle on him; suit, glisse: what is left of it when he runs, when he slides; marche: when the bot walks himself; grace: the first bullets after a quiet moment; force: share of the true damage; pause, long: rest between two bursts, bullets in one; court: how fast he goes after him; malin: how often he thinks of something. */
export const DOSE=1,FACE=[
 {p:2.4,haut:.62,cale:.42,suit:.60,glisse:.50,marche:.76,grace:.48,force:.80,pause:[.18,.45],long:[4,9],court:3.6,pas:[2.3,3.4],malin:0},
 {p:2.6,haut:.68,cale:.34,suit:.68,glisse:.58,marche:.82,grace:.52,force:.82,pause:[.14,.36],long:[4,9],court:4.3,pas:[2.7,4.1],malin:.38},
 {p:2.8,haut:.70,cale:.30,suit:.79,glisse:.68,marche:.88,grace:.62,force:.85,pause:[.10,.27],long:[4,9],court:4.8,pas:[3.3,4.7],malin:.62},
 {p:2.8,haut:.72,cale:.25,suit:.87,glisse:.76,marche:.93,grace:.68,force:.86,pause:[.08,.20],long:[5,10],court:5.1,pas:[3.7,5.1],malin:.80}];
export function ruses(o){
const{S,c,wall,ix,free,linked,line,way,sight,actors,humain}=o;let now=0,tour=0,deuil=[],moi=null;
const f=a=>FACE[a.hu.n];
/** Gentler with somebody in his first five matches, and among the infected (S.skill is only that high there), where he comes with bare hands. */
/** Two against two, one life a round: two of them on one person is already a lot (measured: as many falls as eliminations). */
const doux=()=>DOSE*(S.dose??1)*(S.skill>1.15?.72:1)*(S.neuf?.86:1);
// ---------- The hand ----------
/** The first bullets after a quiet moment: he hears them before all of them hurt. */
const grace=(a,t)=>{const k=now-(t.h_al??-9);return k<.18?f(a).grace:k<.5?(1+f(a).grace)/2:1};
/** How far a weapon is worth something: nobody is touched by a pistol from the other end of a field. */
const portee=m=>m.scope?210:m.shot?30:m.cal==='9'?78:135;
function chance(a,t,d,run){const h=a.hu,F=f(a),m=a.arm,s=m.scope,P=portee(m);if(d>P*1.2)return 0;const e=Math.abs(ang(a.yaw-Math.atan2(a.x-t.x,a.z-t.z)));return clamp(F.p*(s?d<12?.8:1.25:1)*S.skill*(1-Math.min(1,d/P)*.88)*(1-.5*Math.exp(-(a.h_suit??0)/F.cale))*(run>6.4?F.glisse:run>4?F.suit:run>1.6?(1+F.suit)/2:1)*(a.v>2?F.marche:1)*((t.eye??1.5)<1.2?.84:1)*(1-Math.min(.35,h.recul*(a.h_br??0)))*clamp(1.15-e*4,.2,1)*(a.air?.5:1)*grace(a,t),.01,F.haut*(S.arene?1.03:1-clamp((d-25)/P,0,1)*.8)*doux())}
/** The damage he really takes: known here, so that they can guess how he is. */
function dose(a,t,d){if(!a.hu)return .5;if(t.player)moi=t;const k=f(a).force*(S.dur?.7:1)*doux();t.r_mal=(t.r_mal??0)*Math.exp(-(now-(t.r_t??now))/6)+d*k;t.r_t=now;return k}
/** What he has left, as somebody who shot at him would guess it: he is patched up after a while. */
const vie=t=>Math.max(12,(S.dur||(S.arene?100:145))-(t.r_mal??0)*Math.exp(-(now-(t.r_t??-99))/6));
const rafale=(a,d)=>{const[u,v]=f(a).long;return Math.round(R(u,v)*(d<11?1.6:d>40?.6:1))},pause=(a,d)=>R(...f(a).pause)*(1+d/70);
// ---------- What he thinks of ----------
/** He hears him load, close by: that is the moment. Drawn once for each time he loads. */
function recharge(a,t,d){if(!(t.reload>.35)||d>20||!a.hu.n||a.hp<30){if(!(t.reload>0))a.r_re=0;return false}if(!a.r_re)a.r_re=Math.random()<.2+f(a).malin?1:2;return a.r_re===1}
/** A place beside him, on the side where the other one of the team is not. */
function cote(a,t,s){const dx=a.x-t.x,dz=a.z-t.z,d=hyp(dx,dz);if(d<6)return null;for(const k of[s,-s])for(let i=0;i<4;i++){const w=R(.55,.95)*Math.min(16,d),q=R(-.1,.35)*d,x=t.x+(dx*q-dz*w*k)/d,z=t.z+(dz*q+dx*w*k)/d,j=ix(x,z);if(free(j)&&linked(j))return[x,z]}return null}
/** Two of them in front of the same person, side by side: one goes round. true: he is on his way. */
function combat(a,t,d,dt,M){if(!humain(t)||!M||a.inside||a.arm.scope||!a.hu.n||d<8||d>48||a.showT<.5||(a.r_tT=(a.r_tT??R(.1,.7))-dt)>0)return false;a.r_tT=R(.7,1.5);if(now-(a.r_c??-9)<5||Math.random()>f(a).malin)return false;const g=Math.atan2(a.x-t.x,a.z-t.z);let b=null;for(const q of actors)if(q!==a&&q.alive&&q.team===a.team&&q.target===t&&q.state!=='contour'){const e=ang(Math.atan2(q.x-t.x,q.z-t.z)-g);if(Math.abs(e)<.8){b=e;break}}if(b===null)return false;const p=cote(a,t,b>0?1:-1);if(!p)return false;a.r_c=now;a.path=way(a.x,a.z,...p,1500,a)??[p];a.pi=0;a.manT=R(1.5,2.8);a.state='contour';a.showT=0;return true}
/** Out of a cover: not by the place where one is waited for, when there is another one from which one sees him too. */
function sortie(a,t,q){const v=[a.x,a.z,a.y];if(!t||a.inside||!a.hu.n||Math.random()>f(a).malin+.1)return v;const i0=ix(q[0],q[1]),b={x:t.x,y:t.y,z:t.z,eye:t.eye??1.5};for(let i=0;i<8;i++){const g=R(0,6.28),d=R(2.2,7),x=q[0]+Math.cos(g)*d,z=q[1]+Math.sin(g)*d,j=ix(x,z);if(hyp(x-a.x,z-a.z)<3.2||!free(j)||!linked(j)||!line(i0,j))continue;if(sight({x,y:a.y,z,eye:1.5},b))return[x,z,a.y]}return v}
/** Somebody throws at him: one grenade every six seconds at the most, whoever throws it. */
const grenade=(t,oui)=>{if(!humain(t))return true;if(oui){t.r_gr=now;return true}return now-(t.r_gr??-9)>6};
/** While he goes where he saw him last, his eyes are on the corner, not on his feet. */
function coin(a){const l=a.last;if(!l||!a.hu.n)return null;const d=hyp(l.x-a.x,l.z-a.z);if(d<1.5||d>24)return null;return clamp(ang(Math.atan2(a.x-l.x,a.z-l.z)-Math.atan2(-a.vx,-a.vz)),-1.25,1.25)}
// ---------- One after the other through the same door ----------
/** Somebody of his team has just fallen on this way: he takes another one. */
const tombe=(a,x,z)=>{const dx=x-a.x,dz=z-a.z,L=dx*dx+dz*dz||1;for(const e of deuil){if(e.team!==a.team||now-e.t>11)continue;const k=clamp(((e.x-a.x)*dx+(e.z-a.z)*dz)/L,.1,1);if(hyp(a.x+dx*k-e.x,a.z+dz*k-e.z)<6)return e}return null};
/** Small maps: rather two by two than one by one. Where the closest one of his team is going, or nothing. */
function paire(a){if(!a.hu||!a.hu.n||Math.random()>.2+f(a).malin*.6)return null;let b=null,B=32;for(const o of actors){if(o===a||!o.alive||o.team!==a.team||!o.hu)continue;const d=hyp(o.x-a.x,o.z-a.z);if(d<B){B=d;b=o}}if(!b)return null;const q=b.target??(b.last?b.last:b.r_but&&now-b.r_but.t<9?b.r_but:b);return{x:q.x,z:q.z}}
const detour=(a,x,z)=>{(a.r_but??={}).x=x;a.r_but.z=z;a.r_but.t=now;a.r_e=a.hu.n?tombe(a,x,z):null;return a.r_e?.9:.35};
const bord=(a,x,z)=>{const e=a.r_e;if(!e)return Math.random()<.5?-1:1;return((x-a.x)*(e.z-a.z)-(z-a.z)*(e.x-a.x))>0?-1:1};
/** Somebody of the team has just fallen close by: they know from where, and they come from two sides. */
function venge(a,k){if(!k||k.alive===false||k.team===a.team)return;let s=Math.random()<.5?1:-1;for(const o of actors){if(!o.alive||!o.hu||o.team!==a.team||o.target||o.last||o.inside||o.path===undefined||S.busy?.(o)||o.state==='abri'||hyp(o.x-a.x,o.z-a.z)>28||Math.random()>.35+f(o).malin*.7)continue;o.last={x:k.x+R(-2.5,2.5),y:k.y??o.y,z:k.z+R(-2.5,2.5),t:R(6,10)};o.path=null;o.state='libre';o.via=cote(o,k,s);o.viaT=5;o.h_vite=f(o).court;s=-s}}
function tick(dt){now+=dt;if((tour-=dt)>0)return;tour=.5;if(moi&&!moi.alive)moi.r_mal=0;if(!S.arene)return;for(const a of actors)if(!a.alive&&!a.r_vu){a.r_vu=1;if(a.killer&&a.killer!==a)a.killer.r_tue=now;if(a.hu){deuil.push({x:a.x,z:a.z,team:a.team,t:now});venge(a,a.killer)}}if(deuil.length>24)deuil=deuil.filter(e=>now-e.t<11)}
/** The heart that goes with the level: only a beginner stays on his knees behind his wall. */
function naitre(a,n){if(a.brave!==undefined)a.brave=Math.max(a.brave,[0,.2,.34,.42][n]);if(n>1&&S.arene)a.bombs=Math.max(1,a.bombs)}
/** Eyes: somebody close to a person looks more often. */
const rythme=(a,d)=>d<45&&!a.target?R(.12,.24):d<220?R(.22,.4):R(.7,1.1);
/** Already busy with somebody, and shot at by another one: he looks at that one too. */
function touche(a,by){if(!by||by===a.target||by.alive===false||!a.hu.n)return;a.alarm=by;a.wake=Math.min(a.wake,a.hu.react[0]*.8)}
/** The one who has just brought down somebody is the one they all look for. */
const poids=b=>now-(b.r_tue??-99)<9?.72:1;
/** On the island: is it time to leave his corner for the next circle? */
const tard=a=>{const z=c.zone(),t=z.next;if(!t)return false;const e=hyp(a.x-t.x,a.z-t.z)-t.r;return e>0&&(z.closing||z.left<e/3+20)};
return{touche,tard,paire,poids,chance,dose,vie,rafale,pause,recharge,combat,sortie,grenade,coin,detour,bord,naitre,rythme,tick,vide(){deuil=[]},court:a=>f(a).court,vif:a=>R(...f(a).pas),malin:a=>f(a).malin}}
