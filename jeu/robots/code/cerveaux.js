// What each one of the Battle Royale wants: the places of the map, a plan of the landings drawn again for each match, eight characters, the next goal chosen by a small score, his own corner of the next circle. The eyes, the hands and the fights are elsewhere (humains.js, ia.js).
import {NEUVES,PREMIER,enService} from './armes_neuves.js';
const clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),R=(a,b)=>a+Math.random()*(b-a),pick=a=>a[Math.random()*a.length|0],hyp=(a,b)=>Math.sqrt(a*a+b*b),melange=L=>{for(let i=L.length;i>1;){const j=Math.random()*i--|0;[L[i],L[j]]=[L[j],L[i]]}return L};
/** The weapons by family, those of the 1.9 included. */
const FAM={assaut:[0,1,12,13],pm:[6,9,10],pompe:[7,14],precision:[2,11],lourde:[8],poing:[3,4,5]},DE={};NEUVES.forEach((q,i)=>enService(q.arme.n)&&FAM[q.fam]?.push(PREMIER+i));for(const k in FAM)for(const i of FAM[k])DE[i]=k;
/** part: how many of them among beginners, average, good, experts; ville: likes the towns (+) or the lone houses (-) to land; pas: metres a second when nothing presses; pieces, reste: rooms he looks into, seconds in each; pause: seconds in a house nobody sees; lasse: how soon he has had enough of houses; tot: seconds of margin before he leaves for the circle; bord: where he settles in it (0 the middle, 1 the edge); bruit, loin: shots draw him (+) or push him away (-), and from how far; maison, poste, marche: what he feels like doing; brave: the heart (ia.js); tenir: seconds at the same post; detour: share of his ways that are not the shortest; soin: heals and hides earlier (+) or later; arme: what he likes to hold; jeu: how far chance goes. */
export const GENRES={
 fouilleur:{part:[6,5,3,1],ville:-.15,pas:4.6,pieces:5,pause:[9,15],reste:[.8,2.2],lasse:3,tot:[4,18],bord:[.2,.85],bruit:-.5,loin:95,maison:30,poste:-20,marche:0,brave:[.36,.64],tenir:[4,9],detour:.25,soin:1,arme:['assaut','pm','pompe','assaut'],jeu:26},
 chasseur:{part:[1,3,5,6],ville:.8,pas:5.1,pieces:2,pause:[4,8],reste:[.5,1.3],lasse:11,tot:[4,20],bord:[.05,.7],bruit:1,loin:190,maison:4,poste:-10,marche:34,brave:[.66,1],tenir:[3,8],detour:.55,soin:.88,arme:['assaut','assaut','pm','lourde'],jeu:26},
 campeur:{part:[3,3,2,1],ville:-.3,pas:4.2,pieces:3,pause:[8,14],reste:[4,11],lasse:16,tot:[26,55],bord:[.1,.7],bruit:-.2,loin:70,maison:10,poste:46,marche:-20,brave:[.36,.6],tenir:[30,65],detour:.3,soin:1.12,arme:['pompe','assaut','lourde','pm'],jeu:22},
 prudent:{part:[4,3,2,1],ville:-.8,pas:3.9,pieces:3,pause:[6,11],reste:[1.5,4],lasse:9,tot:[38,72],bord:[.70,.95],bruit:-1,loin:130,maison:14,poste:20,marche:14,brave:[.12,.45],tenir:[12,28],detour:.6,soin:1.25,arme:['assaut','pm','precision'],jeu:22},
 nerveux:{part:[5,3,1,1],ville:.7,pas:5.6,pieces:1,pause:[2.5,5],reste:[.3,.9],lasse:6,tot:[2,30],bord:[0,.92],bruit:.4,loin:115,maison:14,poste:-40,marche:34,brave:[.5,.95],tenir:[1.5,4],detour:.4,soin:.75,arme:['pm','pm','assaut','pompe'],jeu:46},
 tireur:{part:[1,2,3,4],ville:-.5,pas:4.5,pieces:2,pause:[5,9],reste:[1,3],lasse:14,tot:[20,48],bord:[.3,.92],bruit:.1,loin:150,maison:8,poste:48,marche:6,brave:[.36,.62],tenir:[22,48],detour:.45,soin:1.05,arme:['precision','precision','assaut'],jeu:24},
 pilote:{part:[2,2,2,2],ville:-.1,pas:5,pieces:2,pause:[4,8],reste:[.5,1.4],lasse:10,tot:[8,28],bord:[.1,.8],bruit:.25,loin:120,maison:8,poste:-10,marche:44,brave:[.4,.85],tenir:[3,8],detour:.15,soin:.95,arme:['assaut','pm','lourde'],jeu:26},
 opportuniste:{part:[1,2,3,3],ville:.4,pas:4.9,pieces:3,pause:[5,10],reste:[.7,2],lasse:7,tot:[12,34],bord:[.15,.75],bruit:.8,loin:170,maison:16,poste:4,marche:18,brave:[.55,.85],tenir:[5,12],detour:.5,soin:1.05,arme:['assaut','pm','assaut'],jeu:28}};
import {M2,ECH} from './m2j_base.js';import {vol as vol2} from './m2j_zone.js';import {BOTS} from './m2j_chemins.js';
export function cerveaux(o){
const{S,W,wall,ix,X,Z,free,linked,nearFree,actors,HOMES,c,player,travel,follow,vise,PP}=o;let now=0,tour=0,dir=0,LX=null,prevu=false,bruits=[],sac={},sorti=new Map,k0=0;
const vide=()=>{now=tour=dir=0;prevu=false;bruits=[];sac={};sorti.clear();player.c_seul=0},bot=a=>a.alive&&!a.ally&&!a.remote&&!a.puppet&&a.team!=='z',vole=a=>a.state==='avion'||a.state==='saut';
/** The players made of flesh. */
const joueurs=()=>{const L=[player];for(const a of actors)if(a.remote&&a.alive&&!a.ally)L.push(a);return L};
/** The character of somebody, drawn the first time one asks: from his level, and never always the same ones. */
function de(a){if(a.c)return a.c;const n=a.hu?.n??1,K=Object.keys(GENRES),P=K.map(k=>GENRES[k].part[n]/(1+(sac[k]??0)*.5));let r=Math.random()*P.reduce((s,v)=>s+v,0),i=0;while(i<K.length-1&&(r-=P[i])>0)i++;const k=K[i],g=GENRES[k],q=a.c={k,...g};sac[k]=(sac[k]??0)+1;for(const m of['pas','lasse','loin','bruit','maison','poste','marche'])q[m]*=R(.86,1.14);q.pas=Math.min(5.9,q.pas);q.jeu*=[1.5,1.1,.9,.7][n];q.bord=R(...g.bord);a.brave=R(...g.brave);a.wary=R(...g.tot)*/* the beginner notices the zone late, the expert leaves early */[.3,.85,1.15,1.5][n];if(a.hu){a.hu.soin=clamp(a.hu.soin*g.soin,25,95);a.hu.peur=clamp(a.hu.peur*g.soin,12,72)}return q}
// ---------- The places ----------
/** Towns and villages first (many houses close together), then hamlets and farms, then the lone houses. */
function lieux(){if(LX)return LX;const L=HOMES.map(h=>({h,l:null})),d=(a,b)=>hyp(a.h.x-b.h.x,a.h.z-b.h.z),O=[];for(;;){let b=null,n=4;for(const q of L){if(q.l)continue;let k=0;for(const p of L)if(!p.l&&d(p,q)<58)k++;if(k>n){n=k;b=q}}if(!b)break;const l={t:n>8?'ville':'village',H:[]};for(const p of L)if(!p.l&&d(p,b)<58){p.l=l;l.H.push(p.h)}O.push(l)}
 for(const q of L){if(q.l)continue;const l={t:'seule',H:[q.h]},F=[q];q.l=l;while(F.length){const e=F.pop();for(const p of L)if(!p.l&&l.H.length<5&&d(p,e)<38){p.l=l;l.H.push(p.h);F.push(p)}}if(l.H.length>1)l.t='hameau';O.push(l)}
 for(const l of O){l.x=l.H.reduce((s,h)=>s+h.x,0)/l.H.length;l.z=l.H.reduce((s,h)=>s+h.z,0)/l.H.length;for(const h of l.H)h.c_l=l}/* houses around this one, itself included */for(const q of L)q.h.c_n=L.reduce((n,p)=>n+(d(p,q)<60?1:0),0);return LX=O}
// ---------- The landings ----------
/** Something higher than the way of the canopy between here and there. */
const relief=(x,z,y,x1,z1,y1)=>{for(let k=.12;k<.93;k+=.1)if(W.terrain(x+(x1-x)*k,z+(z1-z)*k)>y+(y1+8-y)*k-3)return true;return false};
/** Drawn when the line of the plane is known: 3 to 6 towns with somebody in many houses (two or three where one fights at once), hamlets and farms, lone houses, and some who come down close to the players. */
function prevoir(p,d){prevu=true;const B=actors.filter(a=>a.state==='avion'&&bot(a));if(!B.length)return;lieux();const VA=M2?vol2({p,d}):{a:-392,b:388};const off=-p.x*d.z+p.z*d.x,s0=h=>h.x*d.x+h.z*d.z,pied=h=>{const s=clamp(s0(h),VA.a,VA.b);return[d.x*s-d.z*off,d.z*s+d.x*off]},por=h=>Math.max(0,(p.y-h.y-14)*2.2),loin=h=>{const[x,z]=pied(h);return hyp(h.x-x,h.z-z)};
 const vu=new Map,ok=h=>{let v=vu.get(h);if(v===undefined){const[x,z]=pied(h);v=loin(h)<por(h)*.97&&!relief(x,z,p.y-3,h.x,h.z,h.y);vu.set(h,v)}return v},U=[];for(const a of B){de(a);const u=U.find(u=>u[0].team===a.team);u?u.push(a):U.push([a])}
 const N=U.length,pris=[],pres=(h,r)=>pris.reduce((n,q)=>n+(hyp(q.x-h.x,q.z-h.z)<r?1:0),0),prend=h=>{pris.push(h);return h},V=[],M=[],E=[],nV=Math.round(N*R(.33,.39)),nM=Math.round(N*R(.22,.27)),nP=Math.min(4,Math.round(N*.065));
 // The towns: big ones more often, far from each other.
 const T=lieux().filter(l=>/vil/.test(l.t)).map(l=>({l,H:melange(l.H.filter(ok))})).filter(q=>q.H.length>2).map(q=>({...q,s:q.H.length*R(.3,1)*(1+loin(q.H[0])/330)})).sort((a,b)=>b.s-a.s),C=[];for(const q of T)if(C.length<(M2?Math.round(9*ECH*ECH):6)&&C.every(o=>hyp(o.l.x-q.l.x,o.l.z-q.l.z)>105))C.push(q);const chaud=2+(Math.random()<.5?1:0),deux=U.some(u=>u.length>1);let reste=nV;C.forEach((q,i)=>{const n=Math.min(reste,q.H.length,deux?i<chaud?3:2:i<chaud?5+(Math.random()<.6?1:0):3+(Math.random()*2|0));let k=0;for(const h of q.H)if(k<n&&pres(h,42)<5){k++;V.push(prend(h))}reste-=k});
 const H=melange(lieux().filter(l=>l.t==='hameau').map(l=>melange(l.H.filter(ok))).filter(h=>h.length));for(const tour of[0,1])for(const L of H){const n=tour?1:pick([1,1,2,2,3]);for(const h of L.slice(0,n+tour))if(M.length<nM+reste&&!pris.includes(h)&&pres(h,45)<3)M.push(prend(h))}
 // Alone: the edges of the map first; if they are all taken, a little closer to somebody.
 const nE=N-V.length-M.length-nP,seul=h=>(h.c_n>3?170:h.c_n>2?75:0)+h.c_n*14-hyp(h.x,h.z)*.2-loin(h)*.25+R(0,80),A=HOMES.filter(h=>ok(h)).map(h=>[seul(h),h]).sort((a,b)=>a[0]-b[0]).map(q=>q[1]);for(const r of[72,58,40,22,0]){for(const h of A){if(E.length>=nE)break;if(!pris.includes(h)&&!pres(h,h.c_n<3?Math.min(r,52):r))E.push(prend(h))}}
 // Who goes where: the quiet ones far away, the others where it moves.
 U.sort((a,b)=>b[0].c.ville+R(-.8,.8)-a[0].c.ville-R(-.8,.8));const J=[...V,...M,...E],pl=[],suiv=[];while(U.length>J.length&&U.length)suiv.push(U.splice(U.length*R(.15,.7)|0,1)[0]);for(const u of U.slice(V.length+M.length))for(const a of u)a.c_loin=1;while(suiv.length<nP&&U.length>8){suiv.push(U.splice(U.length*R(.15,.7)|0,1)[0]);J.pop()}
 U.forEach((u,i)=>u.forEach((a,j)=>{let h=J[i];if(j){let b=1e9;for(const q of HOMES){const e=hyp(q.x-J[i].x,q.z-J[i].z);if(q!==h&&e<b&&!pris.includes(q)){b=e;a.h0=q}}h=a.h0;pris.push(h)}else a.h0=h;const s=s0(h),e=loin(h),m=Math.sqrt(Math.max(0,(por(h)*.93)**2-e*e)),av=j?u[0].c_av:clamp(Math.random()**1.5*m,6,210);a.c_av=av;a.c_ou=devant(a,h);a.jump=clamp(s-av,VA.a-8,VA.b+2)}));
 suiv.forEach((u,i)=>u.forEach(a=>{a.c_vois=1+i;a.jump=VA.b+7;const L=A.filter(h=>s0(h)>120);a.h0=pick(L.length?L:HOMES);a.c_ou=devant(a,a.h0)}));if(M2&&BOTS)BOTS.saute(U,{loin,por,relief:s=>{const[x,z]=pied(s);return relief(x,z,p.y-3,s.x,s.z,s.y)},saut:s=>{const e=loin(s),m=Math.sqrt(Math.max(0,(por(s)*.9)**2-e*e));return clamp(s0(s)-Math.min(130,m*.6),VA.a-8,VA.b+2)}})}
/** In front of the door; the beginner a little beside it. */
function devant(a,h){const t=pick(h.doors).o,n=a.hu?.n??1,r=n?R(0,7):R(0,20),g=R(0,6.28),j=ix(t[0]+Math.cos(g)*r,t[1]+Math.sin(g)*r);return r>2&&free(j)&&linked(j)&&!wall[j]?[X(j),Z(j)]:t}
/** Each time the plane has moved: those who want to come down near a player go out just after him. */
function avion(p,d){if(!prevu)prevoir(p,d);const L=joueurs();for(const a of actors){if(a.state!=='avion'||!a.c_vois)continue;const j=L[(a.c_vois-1)%L.length];if(!sorti.has(j)){if(j.y<p.y-16||hyp(j.x-p.x,j.z-p.z)>20)sorti.set(j,now);else continue}if(now-sorti.get(j)>.5+a.c_vois*.8&&!a.c_ici){a.c_ici=1;a.jump=-1e9;a.x=p.x;a.z=p.z;voisin(a,j,p.y-3)}}}
/** A house close to where this player comes down, within reach from here. */
function voisin(a,j,y=a.y){const v=hyp(j.vx??0,j.vz??0)||1,h=Math.max(0,(j.y??0)-W.terrain(j.x,j.z)),f=Math.min(170,h*.9),x=j.x+(j.vx??0)/v*f,z=j.z+(j.vz??0)/v*f;let b=null,B=1e9;for(const q of HOMES){const e=hyp(q.x-x,q.z-z),D=hyp(q.x-a.x,q.z-a.z);if(D>(y-q.y-12)*1.8||e<32||e>210)continue;const s=Math.abs(e-R(65,115))+foule(q.x,q.z,40,a)*24+R(0,20);if(s<B&&!relief(a.x,a.z,y,q.x,q.z,q.y)){B=s;b=q}}if(!b)return;a.h0=b;a.c_ou=devant(a,b);if(a.state==='saut'){a.tx=a.c_ou[0];a.tz=a.c_ou[1]}}
/** Out of the plane: how early he must open to get there. */
function largue(a){const g=W.floor(a.tx,a.tz,60),D=hyp(a.tx-a.x,a.tz-a.z),H=a.y-g;a.open=a.c_vois||relief(a.x,a.z,a.y,a.tx,a.tz,g)?a.y-R(5,14):g+clamp(Math.max((D-.74*H)/1.1*1.1+26,R(40,68)),40,H-5)}
/** The fall: like the one of the player, who can open high and glide far. Too short, he lands on the way and walks. */
function tombe(a,dt){if(a.c_vois&&(a.c_vT=(a.c_vT??1.5)-dt)<0){a.c_vT=1.6;const L=joueurs(),j=L[(a.c_vois-1)%L.length];if(a.y>W.terrain(a.x,a.z)+48&&!(j===player&&player.alive))voisin(a,j)}
 const g=W.floor(a.tx,a.tz,60),dx=a.tx-a.x,dz=a.tz-a.z,d=hyp(dx,dz),veil=a.y<a.open,p=d/Math.max(1,a.y-g);a.fallv+=((veil?p>1.65?-5.6:p<.6?-8.6:-7.4:-42)-a.fallv)*Math.min(1,dt*(veil?1.8:.9));const v=Math.min(veil?13.2:34,d/Math.max(.6,(a.y-g)/-a.fallv));if(d>.2){a.x+=dx/d*Math.min(v*dt,d);a.z+=dz/d*Math.min(v*dt,d);a.yaw=Math.atan2(-dx,-dz)}a.veil=veil;
 const roof=d>1&&a.y<g+30?W.floor(a.x+dx/d*2.5,a.z+dz/d*2.5,60)+1.3:-9;if(a.y+a.fallv*dt>roof||a.y<roof-6)a.y+=a.fallv*dt;else a.fallv=Math.max(a.fallv,-3);let sol=g;
 if(d>3){sol=Math.max(0,W.terrain(a.x,a.z));if(a.y<=sol+.05){const j=ix(a.x,a.z);if(sol>.1&&(!free(j)||!linked(j))){a.y=sol+.5;a.fallv=Math.max(a.fallv,-1.5);return}}}
 if(a.y<=sol+.05){a.y=a.sol=sol;a.state='libre';a.veil=false;a.vy=0;PP.play(a,'vise');a.landed=true;a.c_pose=now}}
// ---------- What he knows ----------
/** How many others stand there or are on their way there. */
function foule(x,z,r,a){let n=0;const r2=r*r;for(const b of actors){if(b===a||!b.alive||a&&b.team===a.team)continue;const p=vole(b)?b.h0??b:b.home&&/^(aller|entrer)$/.test(b.state)?b.home:b.c_but??b;if((p.x-x)**2+(p.z-z)**2<r2||p!==b&&!vole(b)&&(b.x-x)**2+(b.z-z)**2<r2)n++}if(player.alive&&(player.x-x)**2+(player.z-z)**2<r2)n++;return n}
/** What he lacks, from 0 (everything he needs) to more than 100 (no weapon). */
const besoin=a=>(a.arm?(a.lv??0)<1?20:0:100)+(a.armor<50?22:a.armor<100?7:0)+(a.hp<55?12:0);
const cercle=z=>z.next??z.zone,dedans=(q,t,m=0)=>hyp(q.x-t.x,q.z-t.z)<t.r-m,sec=(x,z)=>W.terrain(x,z)>.7;
/** Shots and deaths of the last seconds. */
const frais=(e,t=15)=>now-e.t<t,vont=e=>actors.reduce((n,b)=>n+(b.alive&&b.c_but?.e===e?1:0),0);
/** The other one of his team, in pairs. */
const pair=a=>{if(S.trio)return S.trio.pair(a);if(a.c_pair===undefined)a.c_pair=actors.find(b=>b!==a&&b.team===a.team&&!b.ally)??null;return a.c_pair?.alive?a.c_pair:null};
// ---------- What he does next ----------
/** The house that suits him best now: what it may hold, how far, who is there, the shots, the circle, his character. */
function maison(a,z,poste){const k=de(a),t=cercle(z),P=z.phase,L=[],m=pair(a),mb=m&&(m.home??m.c_but??m),n=besoin(a),tenu=P||z.closing,loinM=poste?300:n>90?420:230;
 for(const h of HOMES){if(a.visited.has(h)||poste&&!dedans(h,t,8))continue;const d=hyp(h.x-a.x,h.z-a.z);if(d>loinM)continue;let s=-d*(k.k==='nerveux'?.34:n>90?.9:.55);
  if(!dedans(h,t,6)){if(tenu)continue;/* still time before the first circle closes: one searches here and leaves afterwards */const e=hyp(h.x-t.x,h.z-t.z)-t.r;if(d/4.6+20+e/3.4>z.left+12)continue;s-=8+e*.05}
  if(poste)s-=Math.abs(hyp(h.x-t.x,h.z-t.z)/t.r-k.bord)*40;if(mb)s-=Math.max(0,hyp(h.x-mb.x,h.z-mb.z)-30)*1.1;const v=h.c_n??4;s+=h.r>9?9:0;s+=k.ville*(v>7?34:v>4?22:v>2?-8:-28);if(a.c_loin&&!P)/* he came down far from everybody: from one lone house to the next */s+=d*.27+(v<3?48:v<5?4:-52);L.push([s+R(0,k.jeu),h])}
 L.sort((a,b)=>b[0]-a[0]);let b=null,B=-1e9;for(let i=0;i<Math.min(9,L.length);i++){let[s,h]=L[i];const f=foule(h.x,h.z,54,a);s-=f<3?f*(k.bruit>.6?5:k.bruit<0?28:16):f<5?80:500;for(const q of actors)if(q!==a&&q.alive&&q.home===h&&/^(aller|entrer|dedans|pause|sortir)$/.test(q.state)&&q.team!==a.team)s-=130;for(const e of bruits)if(frais(e,12)&&hyp(e.x-h.x,e.z-h.z)<62)s+=k.bruit<0?k.bruit*70:k.bruit*12;if(s>B){B=s;b=h}}
 return b&&B>-320?{h:b,s:B}:null}
/** Goes there: how fast, how long he stays, for how long he believes in it. */
function va(a,x,z,q={}){a.home=null;a.path=null;a.state='libre';a.c_but={x,z,t:cercle(c.zone()),r:2.2,tient:R(...a.c.tenir),fin:now+90,n:0,...q};return true}
/** A place in the circle by drawing lots: note(x, z) says how good it is. */
function cherche(t,f0,f1,note,n=18,g0=0,ouv=3.14){let b=null,B=-1e9;for(let i=0;i<n;i++){const g=g0+R(-ouv,ouv),r=t.r*Math.sqrt(R(f0*f0,f1*f1)),x=t.x+Math.cos(g)*r,z=t.z+Math.sin(g)*r,j=ix(x,z);if(!free(j)||!linked(j)||!sec(x,z))continue;const s=note(x,z);if(s>B){B=s;b=[x,z]}}return b}
const abrite=(x,z)=>{for(const[u,v]of[[2.4,0],[-2.4,0],[0,2.4],[0,-2.4]])if(wall[ix(x+u,z+v)])return 1;return 0};
/** His own corner of the next circle: on his side of it for the quiet ones, away from the others for everybody. */
function coin(a,z=c.zone(),vite=0){const k=de(a),t=cercle(z),r=Math.min(58,t.r*.4),calme=vite||/prudent|campeur|tireur/.test(k.k),haut=k.k==='tireur'?.6:0,m=pair(a),e=m&&(m.home??m.c_but??m);return cherche(t,vite?.72:clamp(k.bord-.24,0,.9),vite?.94:clamp(k.bord+.2,.12,.93),(x,q)=>-hyp(x-a.x,q-a.z)*(vite?.8:calme?.35:.12)-foule(x,q,r,a)*18+abrite(x,q)*(calme?10:4)+W.terrain(x,q)*haut-(e?Math.max(0,hyp(x-e.x,q-e.z)-20)*.6:0)+R(0,14),16,Math.atan2(a.z-t.z,a.x-t.x),calme?1.2:2.5)}
/** A height from where one sees far. */
const hauteur=(a,z)=>{const t=cercle(z),f=t.r>60?.9:.8;return cherche(t,.05,f,(x,q)=>{const y=W.terrain(x,q);let s=0;for(let i=0;i<4;i++)s+=y-W.terrain(x+[34,-34,0,0][i],q+[0,0,34,-34][i]);return clamp(s*.9,-40,60)-Math.abs(hyp(x-a.x,q-a.z)-70)*.16-foule(x,q,50,a)*26+abrite(x,q)*8+R(0,10)},26)};
/** A walk: the pilot goes far, the hunter towards the houses where people are, the nervous one anywhere. */
const balade=(a,z)=>{const k=a.c,t=cercle(z),libre=!z.phase&&!z.closing&&z.left>45,u=libre?{x:a.x*.6+t.x*.4,z:a.z*.6+t.z*.4,r:170}:t,D=k.k==='pilote'?260:k.k==='nerveux'?95:120;return cherche(u,.05,.92,(x,q)=>{const f=foule(x,q,50,a);return-Math.abs(hyp(x-a.x,q-a.z)-Math.min(D,u.r))*.3-(k.bruit>.6?f>3?f*22:-f*13:f*20)+R(0,k.jeu)},18)};
/** Beside a noise, not in the middle of it: from a side where nobody is. */
const approche=(a,e)=>{const g=Math.atan2(a.z-e.z,a.x-e.x),d=e.mort?R(1,5):R(14,30);return cherche({x:e.x,z:e.z,r:d},.7,1,(x,z)=>-hyp(x-a.x,z-a.z)*.5+abrite(x,z)*12+R(0,10),14,g,1.4)};
/** The next thing: every wish has a mark, the best one wins. false: nothing for him here. */
function decide(a,z){const k=de(a),t=cercle(z),n=besoin(a),P=z.phase;let B=-150,f=null;const vote=(s,g)=>{s+=R(0,k.jeu);if(s>B){B=s;f=g}};
 const h=P<4&&t.r>16?maison(a,z):null;if(h)vote(h.s+k.maison+34+n*.95-(a.c_m??0)*k.lasse-P*7,()=>{vise(a,h.h);a.c_but=null;a.c_tient=a.c_tenu=0;a.c_m=(a.c_m??0)+1;return true});
 if(!a.arm)return f?f():false;
 /* in pairs the second one stays with the first */{const m=pair(a),q=m&&(m.home??m.c_but??m),d=q?hyp(q.x-a.x,q.z-a.z):0;if(m&&a.id>m.id&&!vole(m)&&d>38)vote(70+Math.min(90,d*.7),()=>{const p=cherche({x:q.x,z:q.z,r:16},.4,1,(x,z)=>-hyp(x-a.x,z-a.z)*.2+abrite(x,z)*8+R(0,8),12);return p?va(a,...p,{v:5.1,tient:R(4,9),fin:now+40}):false})}
 /* far from everybody he likes his corner: he searches, listens a while around the house, then goes to the next lone one */const seul=a.c_loin&&!P&&!z.closing&&z.left>22&&!(k.bruit>.6);if(seul&&!a.c_tenu)vote((h?h.s+k.maison:0)+90,()=>{a.c_tenu=1;const p=cherche({x:a.x,z:a.z,r:13},.3,1,(x,z)=>abrite(x,z)*10+R(0,8),10);return p?va(a,...p,{bas:1,tient:R(20,42)}):false});
 for(const e of seul?[]:bruits){const d=hyp(e.x-a.x,e.z-a.z);if(d>k.loin||d<16||!frais(e,e.mort?24:12)||a.c_deja===e||!dedans(e,P||z.closing?t:z.zone,4))continue;const q=vont(e);if(q>1||foule(e.x,e.z,40,a)>4)continue;vote(k.bruit*(96-50*d/k.loin)-q*30-n*.6+(e.mort?k.k==='opportuniste'?26:-14:0),()=>{const p=approche(a,e);if(!p)return false;a.c_deja=e;return va(a,...p,{e,v:Math.max(4.4,k.pas),tient:e.mort?R(2,4):R(4,9),fin:now+45})})}
 // What falls from the sky draws those who live on the others.
 if(k.bruit>.5)for(const q of S.colisR?.()??[]){if(q.open||a.c_colis===q||!dedans(q,t,3))continue;const d=hyp(q.x-a.x,q.z-a.z);if(d>230||foule(q.x,q.z,30,a)>2)continue;vote((k.k==='opportuniste'?78:44)-d*.16,()=>{const p=approche(a,{x:q.x,z:q.z});if(!p)return false;a.c_colis=q;return va(a,...p,{tient:R(8,18),v:k.pas})})}
 if(M2&&BOTS&&k.poste>0&&!seul&&a.arm&&P<4){const s=BOTS.poste(a,t);if(s)vote(k.poste+34-n*.85+(k.k==='tireur'?30:0)+(a.hu?.n>1?14:0),()=>BOTS.but(a,s,va))}
 if(k.poste>0&&!seul)vote(k.poste+20-n*.85+P*4,()=>{if(k.k==='campeur'&&P<4&&t.r>20&&Math.random()<.75){const m=maison(a,z,1);if(m){vise(a,m.h);a.c_but=null;a.c_tient=now+hyp(m.h.x-a.x,m.h.z-a.z)/4+R(...k.tenir);return true}}const p=k.k==='tireur'&&t.r>24?hauteur(a,z):coin(a,z);return p?va(a,...p,{bas:1}):false});
 if(!seul)vote(k.marche+4-n*.7,()=>{const p=balade(a,z)??coin(a,z);return p?quad(a,va(a,...p,{tient:R(1,5)})):false});
 if(!f)return false;if(f())return true;const p=coin(a,z);return p?va(a,...p):false}
/** The pilot takes the way of the quad that waits close by; quad.js puts him on it. */
function quad(a,r){const b=a.c_but;if(a.c.k!=='pilote'||!b||hyp(b.x-a.x,b.z-a.z)<110)return r;let q=null,D=95;for(const e of S.quads??[]){if(e.dead||e.noye||e.bot||e.other>0||e.p.y<.3)continue;const d=hyp(e.p.x-a.x,e.p.z-a.z);if(d<D){D=d;q=e}}if(q&&D>14){const j=nearFree(q.p.x+1.6,q.p.z);if(j>=0&&linked(j))a.c_but={...b,x:X(j),z:Z(j),r:4,tient:0,suite:b}}return r}
/** Where it is most open: 0 against a wall, 1 far. */
const ouvert=(a,g)=>{for(let i=1;i<9;i++)if(wall[ix(a.x-Math.sin(g)*2.4*i,a.z-Math.cos(g)*2.4*i)])return(i-1)/8;return 1};
/** At his post: he looks where one can come from, kneels, changes his place now and then. */
function garde(a,b,dt){a.wx=a.wz=0;if((b.vT=(b.vT??0)-dt)<0){b.vT=R(1.6,5.5);const t=c.zone().zone,g0=Math.atan2(a.x-t.x,a.z-t.z);let q=a.look,Q=-1;for(let i=0;i<5;i++){const g=i?R(-3.14,3.14):g0+R(-.5,.5),s=ouvert(a,g)+Math.random()*.45;if(s>Q){Q=s;q=g}}b.vue=q}a.low=!!b.bas&&Math.sin(now*.31+a.id*1.7)>-.35;if(a.low||!a.h_pres)a.look=b.vue+Math.sin(now*.55+a.id)*.22;/* standing and seen: humains.js gives him his glances */
 if(b.tient>14&&(b.bouge=(b.bouge??R(7,16))-dt)<0){b.bouge=R(8,18);for(let i=0;i<8;i++){const g=R(0,6.28),d=R(2,5.5),x=a.x+Math.cos(g)*d,z=a.z+Math.sin(g)*d,j=ix(x,z);if(free(j)&&linked(j)&&sec(x,z)&&dedans({x,z},b.t,1)){b.x=x;b.z=z;b.la=0;b.r=.8;b.n=0;break}}}}
/** Nothing presses: he goes on with what he wants, or wants something else. true: busy with it. */
function mene(a,dt,z){let b=a.c_but;if(b&&(now>b.fin||b.t!==cercle(z)&&!dedans(b,cercle(z)))){b=a.c_but=null}if(!b){if(!decide(a,z))return false;b=a.c_but;if(!b||a.state!=='libre')return true}
 const d=hyp(b.x-a.x,b.z-a.z);if(b.la||d<b.r){if(!b.la){b.la=1;if(b.suite){a.c_but={...b.suite,fin:now+90,n:0};a.path=null;return true}a.c_rate=0;if(!b.vu){b.vu=1;b.fin=now+b.tient}a.path=null;a.want=null}garde(a,b,dt);return true}
 if(!a.path){if(!a.asked){if(++b.n>4){a.c_but=null;if((a.c_rate=(a.c_rate??0)+1)>1){/* closed in: straight to the nearest true ground (unstick, ia.js, does the rest) */const j=nearFree(a.x+R(-3,3),a.z+R(-3,3));if(j>=0&&linked(j)){a.path=[[X(j),Z(j)]];a.pi=0;a.state='fuite'}}return true}travel(a,b.x,b.z)}a.wx=a.wz=0;return true}
 const v=b.la===0?2.2:b.v??a.c.pas;if(!follow(a,v,dt))a.look=Math.atan2(-a.wx,-a.wz);return true}
// ---------- The circle ----------
const FERME=[60,55,45,35,30,45];
/** Must he leave for the next circle now? off: metres to it. The one who still lacks everything stays a little longer. */
function part(a,off,z){const k=de(a),w=besoin(a)>34?Math.min(a.wary,8):a.wary;const p=Math.min(z.phase,5);if(z.closing)return p>1||off/2.6>z.left-20||z.zone.r-hyp(a.x-z.zone.x,a.z-z.zone.z)<110+w;return z.left<off/(p<2?2.5:3)-FERME[p]*[.72,.3,0,0,0,0][p]+w+(p<2?12:6)}
/** The wall comes and he is still far outside: nobody goes on shooting there, he breaks off and runs. */
function urgence(a,z){if(a.brain||a.nage||a.i_lar||a.inside&&a.area?.ready)return;const t=cercle(z),off=hyp(a.x-t.x,a.z-t.z)-t.r;if(off<=0)return;const T=z.closing?z.left:z.left+FERME[Math.min(z.phase,5)],m=z.zone.r-hyp(a.x-z.zone.x,a.z-z.zone.z);/* the ways go round the houses and the cliffs */if(off/2.7+12<T&&!(z.closing&&m<12)&&m>0)return;if(a.state==='fuite'&&!a.target){a.wake=Math.max(a.wake,1);return}
 const b=a.target;if(b&&m>5&&hyp(b.x-a.x,b.z-a.z)<12&&off/3.8<T)return;a.target=a.last=a.via=a.home=a.steps=a.c_but=null;a.h_q=null;a.tient=0;a.low=false;a.wake=R(1.6,3);a.state='fuite';travel(a,...coin(a,z,1)??[t.x,t.z])}
/** The circle has moved while he was running towards the old one: he turns towards the new one. */
function suit(a,z){const t=cercle(z),e=a.path?.[a.path.length-1];if(a.state!=='fuite'||!e||a.c_cer===t||a.asked)return;a.c_cer=t;if(dedans({x:e[0],z:e[1]},t,-2)||dedans(a,t))return;const p=coin(a,z,1);if(p)travel(a,...p)}
/** How fast he goes there: at his own pace when he left early. */
function presse(a,z){const t=cercle(z),off=hyp(a.x-t.x,a.z-t.z)-t.r;return!a.arm||hyp(a.x-z.zone.x,a.z-z.zone.z)>z.zone.r-9||off>0&&(z.closing||z.left<off/3.4+4)?/* outside the circle he runs for his life */off>25&&(z.closing||z.left<off/4)?6.7:a.c?.k==='nerveux'?5.7:5.4:a.c?Math.min(5.2,a.c.pas):5.4}
/** Not always the shortest way: a place to pass by, on the side where fewer people are. */
function detour(a,x,z){const k=a.c;if(!k||S.arene||a.last||a.state==='ramasse'||Math.random()>k.detour+(a.hu?.n>2?.3:0))return null;const q=c.zone(),dx=x-a.x,dz=z-a.z,d=hyp(dx,dz);if(d<48||q.closing&&a.state==='fuite')return null;let b=null,B=-1e9;for(let i=0;i<4;i++){const s=i%2?1:-1,w=d*R(.12,.34),f=R(.35,.65),X1=a.x+dx*f-dz/d*w*s,Z1=a.z+dz*f+dx/d*w*s,j=ix(X1,Z1);if(!free(j)||!linked(j)||!sec(X1,Z1)||hyp(X1-q.zone.x,Z1-q.zone.z)>q.zone.r-10||Math.abs(W.terrain(X1,Z1)-(W.terrain(a.x,a.z)+W.terrain(x,z))/2)>16)continue;const n=foule(X1,Z1,45,a),v=(k.bruit>.6?n*4:-n*14)+R(0,16)+(a.hu?.n>1?abrite(X1,Z1)*14+(W.terrain(X1,Z1)-W.terrain(a.x,a.z))*.6:0);if(v>B){B=v;b=[X(j),Z(j)]}}return b}
// ---------- Small answers for ia.js ----------
const porte=(a,h)=>a.c&&h.doors.length>1&&Math.random()<.42?pick(h.doors):null;
/** Rooms he will look into; the one who camps in a house stays there until the circle calls him. */
const pieces=a=>{if(a.rooms>8)return 0;if(a.c_tient>now){a.rooms=2;return 99}return a.c?a.c.pieces:a.brave<.5?3:2},reste=a=>a.c?a.c_tient>now?R(4,12):R(...a.c.reste):R(1.2,a.brave<.5?6:3),pause=a=>a.c?a.c_tient>now?a.c_tient-now:R(...a.c.pause):R(2.2,5);
const arme=a=>pick(FAM[Math.random()<.8?pick(a.c.arme):Math.random()<.6?'assaut':'pm']),aime=(a,i)=>!!a.c&&!!a.arm&&(i.lv??0)>=(a.lv??0)&&a.c.arme.includes(DE[i.a])&&!a.c.arme.includes(DE[a.arm.i]);
/** Shots close by: does he go and see? Never one more where there are already many. */
const ose=(a,b)=>a.c?foule(b.x,b.z,40,a)>3||a.c_loin&&!c.zone().phase&&a.c.bruit<.6?.04:clamp((.40+a.c.bruit*.42)*(a.hp>70&&a.armor>49?1.35:a.armor<20||a.hp<55?.45:1),.04,.92):.45;/* strong: he goes and sees; weak: he lets them */
// ---------- Now and then ----------
/** He looks again at what he wants: too many people there, shots, something better. */
function repense(a,z){if(a.target||a.last||a.i_lar||a.brain||a.inside||!a.arm||!a.c)return;const k=a.c,h=a.state==='aller'?a.home:null,b=a.state==='libre'?a.c_but:null,q=h??b;if(!q)return;const d=hyp(q.x-a.x,q.z-a.z);
 if(d>16&&!a.i_sauf&&(foule(q.x,q.z,38,a)>4||k.bruit<-.3&&d>26&&bruits.some(e=>frais(e,6)&&hyp(e.x-q.x,e.z-q.z)<42)||k.bruit>.5&&!b?.e&&besoin(a)<30&&Math.random()<.4&&bruits.some(e=>frais(e,5)&&a.c_deja!==e&&hyp(e.x-a.x,e.z-a.z)<k.loin*.75&&vont(e)<2))||b?.la&&k.bruit>.5&&bruits.some(e=>frais(e,4)&&a.c_deja!==e&&hyp(e.x-a.x,e.z-a.z)<k.loin*.8&&vont(e)<2)){if(h){a.visited.delete(h);a.home=null}a.c_but=null;a.path=null;a.state='libre'}}
/** Nobody of flesh stays alone for minutes: if there is nobody around for a while, somebody whose way it could be passes by. */
function compagnie(z,q){for(const j of joueurs()){if(!j.alive||j===player&&!player.alive)continue;let n=0;for(const a of actors)if(bot(a)&&!vole(a)&&hyp(a.x-j.x,a.z-j.z)<115)n++;j.c_seul=n?0:(j.c_seul??0)+q;if(j.c_seul<32)continue;let b=null,B=1e9;for(const a of actors){if(!bot(a)||vole(a)||!a.arm||a.target||a.last||a.i_lar||a.brain||a.inside||!a.c||!/^(libre|aller)$/.test(a.state))continue;const d=hyp(a.x-j.x,a.z-j.z);if(d>330)continue;const s=d-a.c.bruit*70+R(0,50);if(s<B){B=s;b=a}}if(!b)continue;const p=cherche({x:j.x,z:j.z,r:115},.6,1,(x,y)=>(dedans({x,z:y},z.zone,6)?0:-200)+abrite(x,y)*10-hyp(x-b.x,y-b.z)*.2+R(0,14),16);if(p){va(b,...p,{v:Math.max(4.8,b.c.pas),tient:R(6,14),fin:now+100});j.c_seul=6}}}
/** Every half second: the noises, the dead, a few heads. */
function tick(dt){if(!actors.length||S.arene||c.mode!=='br')return;now+=dt;if((tour+=dt)<.4)return;const q=tour,z=c.zone();tour=0;if(!z?.on||c.net?.on&&c.net.guest)return;
 for(const a of S.list??actors){if(a.alive&&a.noise>1.05){let e=bruits.find(e=>!e.mort&&hyp(e.x-a.x,e.z-a.z)<30);if(!e)bruits.push(e={x:a.x,z:a.z,n:0,d:now});e.t=now;e.n++}else if(!a.alive&&!a.player&&!a.c_vu){a.c_vu=1;bruits.push({x:a.x,z:a.z,t:now,d:now,mort:1})}}
 bruits=bruits.filter(e=>now-e.t<(e.mort?24:15));k0=(k0+1)%8;for(const a of actors)if(bot(a)&&!vole(a)&&a.arm){urgence(a,z);suit(a,z);if(a.id%8===k0)repense(a,z)}if((dir+=q)>2){compagnie(z,dir);dir=0}}
if(HOMES.length>30)lieux();
return{va,tick,vide,de,lieux,avion,largue,tombe,mene,maison,coin,part,presse,detour,porte,pieces,reste,pause,arme,aime,ose,foule,get bruits(){return bruits}}}
