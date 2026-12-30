// The supply stations of the Battle Royale (30 Dec.): what is sold in which row, the station at a reduced price, the few strong things, what the bots buy, the marks in the world and on the compass.
import {POCHE} from './plaques.js';
/** The rows of the screen, the most useful first: the keys 1 to 0 follow this order. */
export const RAYONS=[['Protection',['plaque','pleines','soin','masque'],'#4a97dd'],['Équipement',['munitions','mieux','grenade','mine'],'#d9a441'],['Séries',['drone','frappe','missile','helico'],'#e0523c'],['Équipe et colis',['largage','pote'],'#6cbf52']];
/** How many of the two strongest things one station has for the whole match. */
export const STOCK={missile:1,helico:1},REMISE=30;
export const rabais=(p,r=REMISE)=>Math.max(50,Math.round(p*(100-r)/5000)*50);
const LOIN=130,hyp=Math.hypot;
/** c: shops() gives [[x,y,z,degrees]…], G, AI, prix(k), nom(s), say, log, sound, camera, body, epingle, $, guest(), phone. */
export function stations(c){const{G,AI}=c,S={promo:-1,/** % off everywhere, while the sales last (evenements.js) */solde:0,vendu:{},dit:false,t:0,B:[]};let pin=null,cap=null;
const L=()=>G.survie||G.arene?[]:c.shops(),ici=()=>G.shop?L().indexOf(G.shop):-1,reste=(i,k)=>STOCK[k]===undefined?null:Math.max(0,STOCK[k]-(S.vendu[i+k]??0));
/** What the station number i takes off its prices, in %. */
const taux=i=>i<0?0:S.solde||(S.promo===i?REMISE:0),fait=(i,p)=>{const r=taux(i);return r?rabais(p,r):p};
/** The same station on every computer of a match: drawn from the first circle, which all of them know, and inside it. */
function tire(){const s=L(),z=G.next??(G.sansZone&&G.zone);if(S.promo>=0||!s.length||!z||z===S.vu)return;const f=v=>Math.round(v*100)/100/* as the line tells it */,n={x:f(z.x),z:f(z.z),r:f(z.r)},P=s.map((_,i)=>i).filter(i=>hyp(s[i][0]-n.x,-s[i][1]-n.z)<n.r-15),O=P.length?P:s.map((_,i)=>i);S.promo=O[Math.abs(Math.round(n.x*7.3)+Math.round(n.z*13.7))%O.length]}
const vendu=q=>S.vendu[q]=(S.vendu[q]??0)+1;
/** Where a customer stands: in front of the station, two metres out. */
const devant=s=>{const a=s[3]*Math.PI/180;return{x:s[0]+2.2*Math.sin(a),y:s[2],z:-(s[1]-2.2*Math.cos(a))}};
const sous=a=>(a.sous??=200+Math.random()*700)+200*(a.fouilles??0)-(a.paye??0);
/** One bot at a time per station: calm, near, short of plates, with the money for it. */
function robots(){if(c.guest())return;const s=L(),z=G.zone;if(S.B.length!==s.length||S.B[0]&&S.B[0].s!==s[0])S.B=s.map((s,i)=>({k:'shop',i,s,...devant(s)}));for(const b of S.B){if(hyp(b.x-z.x,b.z-z.z)>z.r-12||b.i_par?.alive&&b.i_par.i_prend===b)continue;const p=fait(b.i,c.prix('plaque'));let m=null,D=60;for(const a of AI.actors){if(!a.alive||a.ally||a.remote||a.hidden||!a.arm||a.target||a.last||a.nage||a.inside||a.steps||a.flee||a.h_soin>0||a.state!=='libre'&&a.state!=='aller'||a.achatT>G.t)continue;const d=hyp(a.x-b.x,a.z-b.z);if(d<D&&sous(a)>=p&&POCHE.veut(a)){D=d;m=a}}
  if(m){m.achatT=G.t+90;b.i_par=m;m.i_prend=b;m.i_mieux=1;m.state='ramasse';m.i_ramT=D/4+7;m.home=null;m.path=null;m.h_camp=0;AI.travel(m,b.x,b.z)}}}
return{S,ici,tire,
begin(){S.promo=-1;S.solde=0;S.vendu={};S.dit=false;S.t=0;S.B=[];S.vu=c.guest()?G.next:null/* a guest still has the circle of the match before */;c.net?.listen?.('shop',o=>o.v?Object.assign(S,{vendu:o.v,promo:o.p}):vendu(o.i),()=>({k:'shop',v:S.vendu,p:S.promo}))},
stop(){if(pin)pin.style.display='none'},
/** The % off of this station, 0: none. */enPromo:s=>taux(L().indexOf(s)),
/** The price of the day; elsewhere than in front of a station nothing changes. */
prix:(k,p)=>fait(ici(),p),
/** Why this station cannot sell it. */
non(k){const i=ici();return i>=0&&reste(i,k)===0?'Épuisé dans cette station.':''},
vend(k){const i=ici();if(i<0||STOCK[k]===undefined)return;vendu(i+k);const n=c.net;if(n?.on)n.send({k:'shop',i:i+k})},
/** What the card of the thing says more than its price. */
fiche(k,p){const i=ici();if(i<0)return{};const n=reste(i,k);return{...(taux(i)?{vieux:p}:{}),...(n===null?{}:{stock:n})}},
/** A bot has come to the station (ia.js, grab): he pays, his plates go in his pocket. */
achete(a,b){const p=fait(b.i,c.prix('plaque'));b.i_par=null;if(sous(a)<p)return;a.paye=(a.paye??0)+p;POCHE.trouve(a,2);c.sound('recharge0',a,.5,1.35)},
tick(dt){if(!L().length)return;tire();if(!S.dit&&S.promo>=0&&G.pied>20){S.dit=true;const n=c.nom(L()[S.promo]);c.say(`PROMOTION : −${REMISE} % ${n?'AU SHOP DE '+n.toUpperCase():'DANS UN SHOP'}, en orange sur la carte`,4.5)}if((S.t-=dt)<0){S.t=1.5;robots()}},
/** The nearest station: a sign through the walls, and on the compass. */
hud(){if(!pin){pin=document.createElement('div');pin.className='ctpin';c.$('ath').append(pin);const t=!c.phone&&c.$('cap')?.firstElementChild;cap=t?[-1,0,1].map(()=>{const b=document.createElement('b');b.textContent='$';b.style.cssText='top:calc(22*var(--u));padding:0 calc(6*var(--u));font-size:calc(19*var(--u));font-weight:700;color:#fff;background:#3f7a2a';t.append(b);return b}):[]}
 const p=c.body.start;let s=null,D=LOIN;if(c.sol()&&!G.dead&&!G.duel&&!G.shop)for(const q of L()){const d=hyp(q[0]-p.x,-q[1]-p.z);if(d<D){D=d;s=q}}
 for(const b of cap)b.style.display=s?'':'none';if(!s||D<6)pin.style.display='none';else c.epingle(pin,c.camera(),c.v.set(s[0],s[2]+3.3,-s[1]),taux(L().indexOf(s))?'#e08a1e':'#5c9a3a',`${Math.round(D)} m<small>SHOP</small>`,false);
 if(s){const g=Math.atan2(s[0]-p.x,p.z+s[1])*180/Math.PI;cap.forEach((b,i)=>b.style.left=`calc(${((g+360*i)*5.2).toFixed(1)}*var(--u))`)}}}}
