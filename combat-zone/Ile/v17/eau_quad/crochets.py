# My edits of the shared files, small and exact. Run by refaire.sh with the folder of the sources.
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v15/outils')
from ed import ed
R=sys.argv[1]
# ---------- Movements: swimming, riding ----------
ed(R+'perso.js',[
 ("import {bytes,json,v3,LEGER} from './monde.js';","import {bytes,json,v3,LEGER} from './monde.js';\nimport {bouts} from './nage.js';"),
 ("D.images+=E.images;return r})();","D.images+=E.images;return bouts(r,D,n=>n.endsWith('.json')?json(n):bytes(n).slice().buffer)})();"),
 # somebody who sits on a machine is tilted as one piece, like it (a pitch above 5 says so)
 ("pp=iB.w*haut+iD.w*haut*.10","pp=(iB.w>5.?0.:iB.w)*haut+iD.w*haut*.10"),
 ("p.x+=iE.x*hh*(.6+.4*haut);p.z+=iE.y*hh*(.6+.4*haut);","if(iB.w>5.){float a=cos(iE.y),b=sin(iE.y),e=cos(iE.x),f=sin(iE.x);p=vec3(e*p.x+f*p.y,e*p.y-f*p.x,p.z);p=vec3(p.x,a*p.y-b*p.z,b*p.y+a*p.z);}else{p.x+=iE.x*hh*(.6+.4*haut);p.z+=iE.y*hh*(.6+.4*haut);}"),
])
# ---------- The wrecks at the bottom, the chests beside them ----------
ed(R+'monde.js',[
 ("import {squeezer} from './serre.js';","import {squeezer} from './serre.js';\nimport {epaves} from './nage.js';"),
 ("await build(PL.inst);NAT.masque(","epaves(PL,terrain,PL.ile??1);await build(PL.inst);NAT.masque("),
])
ed(R+'regles.js',[
 ("import {chests,plate} from './coffres.js';","import {chests,plate} from './coffres.js';\nimport {coffresDuFond} from './nage.js';"),
 ("function press(k){if(!G.on)return false;","function press(k){if(!G.on)return false;if(c.refuse?.(k))return true;"),
 ("IN],phone?120:220,c.body.clone());","IN],phone?120:220,c.body.clone());if(!W.here)coffresDuFond(CH,W);"),
])
ed(R+'coffres.js',[("if(!c.open&&Math.abs(c.y-y)<1.2)","if(!c.open&&Math.abs(c.y-y)<(c.y<-1.2?2.2:1.2))")])
ed(R+'regles.js',[("Math.abs(i.z-p.z)>1.2||Math.abs(i.y-y)>1.1)continue;","Math.abs(i.z-p.z)>1.2||Math.abs(i.y-y)>(i.y<-1.2?1.9:1.1))continue;")])
# ---------- Hands in the water ----------
ed(R+'gestes.js',[
 (" // ---------- Short gestures of the left hand, over the weapon ----------",""" // ---------- In the water: [t, sideways, up, forward], the same way for both arms ----------
 const BRASSE=[[0,.050,-.115,-.56],[.13,.055,-.115,-.60],[.32,.40,-.16,-.47],[.48,.33,-.33,-.29],[.60,.10,-.31,-.27],[.76,.055,-.19,-.42],[1,.050,-.115,-.56]],CRAWL=[[0,.13,-.07,-.58],[.13,.11,-.17,-.60],[.32,.06,-.44,-.36],[.47,.22,-.62,-.02],[.62,.50,-.36,.04],[.80,.40,.00,-.32],[1,.13,-.07,-.58]];
 let na=0,MEM={};
 function nage({k,t,sous,pitch,dt}){for(const o of all.children)o.visible=false;na=Math.min(1,na+dt*2.2);eye(sous?-.02:-.045,.02);const B=q.setFromAxisAngle(V(1,0,0),sous?0:-pitch*.55).clone(),r=(x,y,z)=>V(x,y,z).applyQuaternion(B),b=-.42*(1-ease(na));
  for(const s of[-1,1]){let P,F_,N_,c,e_;if(k==='crawl'){const u=(t+(s>0?0:.5))%1,[x,y,z]=at(CRAWL,u),tire=ramp(u,.08,.22)*(1-ramp(u,.44,.56)),haut=ramp(u,.52,.66)*(1-ramp(u,.86,1));P=r(x*s,y,z);F_=r(-s*.12,.05,-1).lerp(r(-s*.10,-.92,-.40),tire).lerp(r(-s*.30,-.25,-.92),haut);N_=r(-s*.10,-1,-.05).lerp(r(-s*.20,-.35,.92),tire);c='ouvert';e_=r(s*(.42+.22*haut),-.40+.42*haut,-.02)}
   else if(k==='brasse'){const[x,y,z]=at(BRASSE,t),o=ramp(t,.13,.32),i=ramp(t,.36,.54),f=ramp(t,.62,.80);P=r(x*s,y,z);F_=r(-s*.04,.02,-1).lerp(r(s*.42,-.10,-.88),o*(1-i)).lerp(r(-s*.42,-.32,-.86),i*(1-f));N_=r(s*.28,-.95,0).lerp(r(s*.62,-.46,.62),o*(1-i)).lerp(r(-s*.62,.05,.70),i*(1-f));c='ouvert';e_=r(s*(.40+.16*o*(1-f)),-.40,-.04)}
   else if(k==='echelle'){const u=(t+(s>0?0:.5))%1,m=ramp(u,.62,1);P=r(s*.165,.17-.50*Math.min(1,u/.62)+.50*m,-.455+.09*Math.sin(m*3.14));F_=r(-s*.55,.50,-.70);N_=r(-s*.05,-.42,-.90);c='poing';e_=r(s*.40,-.55,-.05)}
   else{const w=t*6.283+(s>0?.5:0),g=Math.sin(w);P=r(s*(.28+.085*g),-.205+.018*Math.cos(2*w),-.45+.03*Math.cos(w));F_=r(s*(.10+.30*g),.10,-1);N_=r(-s*.42*Math.cos(w),-1,.08);c='ouvert';e_=r(s*.50,-.48,-.08)}
   P.y+=b;/* from one stroke to the other the arms do not jump */const m=MEM[s],w=Math.exp(-dt*15);if(m)[P,F_,N_,e_].forEach((v,i)=>m[i].copy(v.lerp(m[i],w)));else MEM[s]=[P,F_,N_,e_].map(v=>v.clone());hand(s,P,F_,N_,.020,c,1,e_)}}
 // ---------- Short gestures of the left hand, over the weapon ----------"""),
 ("return{tick,fly,start,","return{nage(o){if(!o){na=0;MEM={};return}nage(o)},tick,fly,start,"),
])
# ---------- The others: they float, swim to the bank, do not shoot there ----------
ed(R+'ia.js',[
 ("import {steps} from './pas.js';","import {steps} from './pas.js';\nimport {flotte,nager,brasser} from './nage.js';"),
 ("const g=near?W.under(a.x,a.y+.95,a.z,2.6):W.floor(a.x,a.z,a.y+1);if(a.y>g+.5)","const g=flotte(a,near?W.under(a.x,a.y+.95,a.z,2.6):W.floor(a.x,a.z,a.y+1));if(a.y>g+.5)"),
 ("a.y+=(g-a.y)*Math.min(1,dt*14)}a.sol=g}","a.y+=(g-a.y)*Math.min(1,dt*(a.nage?5:14))}a.sol=a.nage?undefined:g}"),
 ("live(a,q);slipping(a);const k=","live(a,q);slipping(a);if(a.nage)nager(W,a,a.ally&&!S.arene?chief(a):null,q);const k="),
 ("function legs(a){const v=a.v;","function legs(a){if(a.nage){brasser(a,PP);return}const v=a.v;"),
 ("function shoot(a,t,d,dt){if(a.react<=0","function shoot(a,t,d,dt){if(!a.nage&&a.react<=0"),
 # two metres of water stop a bullet
 ("a.ammo--;a.shotT=arm.wait","a.mouille=1;a.ammo--;a.shotT=arm.wait"),
 ("if(w&&w.distance<D-(t.ride?3.6:.35))hit=false;","if(w&&w.distance<D-(t.ride?3.6:.35)){if(w.wet&&D-w.distance<2)a.mouille=1-(D-w.distance)/2;else hit=false}"),
 ("if(!hit)return;const dm=(arm.shot?","if(!hit)return;const dm=a.mouille*(arm.shot?"),
 ("PP.draw(S.film??(me?[...actors,me]:actors),","PP.draw(S.film??(me||S.plus?.length?[...actors,...(me?[me]:[]),...(S.plus??[])]:actors),"),
])
# ---------- Two computers ----------
ed(R+'reseau.js',[
 ("(s.reload?2:0)|(s.aim?4:0)","(s.reload?2:0)|(s.aim?4:0)|((s.nage??0)<<3)|(s.siege?64:0)"),
 ("a.ride=ride!==-1;a.vx=vx;","a.ride=ride!==-1;a.nage=fl>>3&7;a.siege=fl>>6&1;a.vx=vx;"),
 ("a.hidden=mode==='avion'||ride!==-1;","a.hidden=mode==='avion'||ride!==-1&&car(ride)?.kind!=='quad';"),
 ("a.sol=s.fly?undefined:a.y;","a.sol=s.fly||a.nage?undefined:a.y;"),
 ("c.dead?Math.ceil(c.dead):0,me?1:0]","c.dead?Math.ceil(c.dead):0,me||c.bot?1:0]"),
])
# ---------- The game ----------
J=R+'jeu.js'
ed(J,[
 ("import {CREDITS} from './credits.js';","import {CREDITS} from './credits.js';\nimport {nage} from './nage.js';\nimport {quads,parc,monteQuad,VIE_QUAD} from './quad.js';"),
 ("const oct={pickup:W.octree(W.A.pickup),","const oct={quad:W.octree(W.A.quad),pickup:W.octree(W.A.pickup),"),
 ("const FULL={pickup:650,","const FULL={quad:VIE_QUAD,pickup:650,"),
 ("const cars=W.PL.vehicules.map(([kind,x,y,a])=>{","const cars=[...W.PL.vehicules,...parc(W)].map(([kind,x,y,a])=>{"),
 ("  if(kind==='pickup')for(const[wx,wz]of","  if(kind==='quad')monteQuad(c,W);else if(kind==='pickup')for(const[wx,wz]of"),
 ("(heli?5.6:3.1)*k,1,(heli?13:5.9)*k)","(heli?5.6:c.kind==='quad'?1.9:3.1)*k,1,(heli?13:c.kind==='quad'?3.3:5.9)*k)"),
 ("if(c.kind==='pickup'&&c.p.distanceTo(p)<r)c.vy=","if(c.kind!=='helico'&&c.p.distanceTo(p)<r)c.vy="),
 # sounds
 ("BR.CH.sing(audio,loops.sfx,BR.gilt);","BR.CH.sing(audio,loops.sfx,BR.gilt);QUAD.son();"),
 # the driver of a quad has no cabin around him
 ("wreck(c,d*1.8,a);if(!ride)return;d*=.5}","wreck(c,d*(c.kind==='quad'?.7:1.8),a);if(!ride)return;d*=c.kind==='quad'?1.8:.5}"),
 # network
 ("low:tall<1.4,reload:reload>0,","low:tall<1.4&&!NAGE.on,nage:NAGE.etat,siege:ride?.passager?1:0,reload:reload>0,"),
 ("aim:aim>.5}},ride:()=>ride,","aim:aim>.5}},ride:()=>ride?.passager?null:ride,"),
 # getting on and off
 ("if(c.dead||NET.on&&c.busy&&c.other>0)continue;","if(c.dead||QUAD.pris(c)||NET.on&&c.busy&&c.other>0&&!QUAD.place(c))continue;"),
 ("return b&&{t:b.kind==='pickup'?","return b&&{t:b.kind==='quad'?QUAD.mot(b):b.kind==='pickup'?"),
 ("f:()=>{ride=b;mode=b.kind;yaw=b.yaw;","f:()=>{ride=b;mode=b.kind==='quad'?'pickup':b.kind;if(b.kind==='quad')QUAD.monte(b);yaw=b.yaw;"),
 (":[[-1.9,-.2],[1.9,-.2],[-2.1,1.4]",":c.kind==='quad'?[[-1.05,.1],[1.05,.1],[-1.2,1.1],[1.2,1.1],[0,1.9],[0,-2.1],[0,0]]:[[-1.9,-.2],[1.9,-.2],[-2.1,1.4]"),
 # reload, keys
 ("function doReload(){if(mode==='sol'&&","function doReload(){if(mode==='sol'&&!NAGE.on&&"),
 ("boom,toss,launch,growl,","refuse:k=>NAGE.refuse(k),boom,toss,launch,growl,"),
 # bullets in the water
 ("const hit=W.shot(ray,900),far=hit?hit.distance:900;caster.ray.copy(ray);","const hit=W.shot(ray,900),far=(hit?hit.distance:900)+(hit?.wet?2:0);caster.ray.copy(ray);"),
 ("dm=dz*(sniper?who.head?","dm=(hit?.wet&&who.d>far-2?clamp((far-who.d)/2,.05,1):1)*dz*(sniper?who.head?"),
 ("if(hit.wet){puff(p,v3(0,2.2,0),.6,1.6,0xe4eef2);return}","if(hit.wet){NAGE.impact(p.addScaledVector(ray.direction,-2));return}"),
 # the legs
 ("const low=keys.KeyC||pad.low,want=low?1.15:TALL,p=body.start;","if(NAGE.pas(dt))return;const low=keys.KeyC||pad.low,want=low?1.15:TALL,p=body.start;"),
 ("shake=.09;play(cz.roof||","shake=.09;NAGE.atterrit()||play(cz.roof||"),
 # map
 ("mp.fillStyle=c.kind==='pickup'?'#ffd34d':'#6fd3ff';mp.beginPath();mp.arc(u(c.p.x),u(c.p.z),big?7:4.5,0,7)","mp.fillStyle=c.kind==='helico'?'#6fd3ff':c.kind==='quad'?'#ff9d4d':'#ffd34d';mp.beginPath();mp.arc(u(c.p.x),u(c.p.z),(big?7:4.5)*(c.kind==='quad'?.75:1),0,7)"),
 # the shadow, and whoever shows my body: it swims
 ("S.low=!!(keys.KeyC||pad.low);","S.nage=NAGE.etat;S.low=!NAGE.on&&!!(keys.KeyC||pad.low);"),
 # camera
 ("D=mode==='avion'?33:dist+(heli?9:0),","D=mode==='avion'?33:dist*(ride?.kind==='quad'?.74:1)+(heli?9:0),"),
 ("if(ride?.kind==='pickup'&&Math.abs(ride.v)>3){","if(ride&&!heli&&Math.abs(ride.passager?ride.spd??0:ride.v)>3){"),
 ("e.set(p.x,p.y-R+tall-.12-eyeFix,p.z);","e.set(p.x,p.y-R+tall-.12-eyeFix+NAGE.dy,p.z);"),
 ("(mode==='voile'?-axis().s*.06:0)+","(mode==='voile'?-axis().s*.06:0)+NAGE.roulis+"),
 ("armed=mode==='sol'&&!arm.none&&!down_,","armed=mode==='sol'&&!arm.none&&!down_&&!NAGE.on,"),
 ("||GE.on||!!down_);hands.visible=","||GE.on||!!down_||NAGE.on);hands.visible="),
 ("GUNS.sink(.6);if(air){","GUNS.sink(.6);if(!NAGE.on)GE.nage(null);if(NAGE.on&&!BR.G.busy)GE.nage(NAGE.mains(dt));else if(air){"),
 ("W.eye.value.copy(e);","W.eye.value.copy(e);QUAD.image(dt);NAGE.avant(e,dt,now);"),
 ("composer?composer.render():gl.render(scene,camera);","composer?composer.render():gl.render(scene,camera);NAGE.apres();NAGE.montre(dt);"),
 ("(ride.kind==='helico'?'HÉLICOPTÈRE':'PICK-UP')","(ride.kind==='helico'?'HÉLICOPTÈRE':ride.kind==='quad'?'QUAD':'PICK-UP')"),
 ("Math.round(Math.abs(ride.v)*3.6)+' km/h'","Math.round(Math.abs(ride.passager?ride.spd??0:ride.v)*3.6)+' km/h'"),
 # ticks
 ("&&ride.kind==='pickup')for(const a of AI.actors)","&&ride.kind!=='helico'&&!ride.passager)for(const a of AI.actors)"),
 ("Math.hypot(a.x-ride.p.x,a.z-ride.p.z)<1.7&&","!a.quad&&!a.seat_&&Math.hypot(a.x-ride.p.x,a.z-ride.p.z)<(ride.kind==='quad'?1.25:1.7)&&"),
 ("reload<=0&&swap<=0;wait2-=dt*qk;","reload<=0&&swap<=0&&!NAGE.on;wait2-=dt*qk;"),
 ("for(const c of cars){if(c.kind==='pickup'){if(c===ride||Math.abs(c.v)>.05||c.air)drive(c,d,c===ride)}","for(const c of cars){if(c.kind==='quad'){if(c===ride||c.bot||c.v||c.lat||c.air||c.vy)QUAD.roule(c,d,c===ride)}else if(c.kind==='pickup'){if(c===ride||Math.abs(c.v)>.05||c.air)drive(c,d,c===ride)}"),
 ("  for(const c of cars){settle(c);burn(c,dt);","  QUAD.tick(dt);NAGE.tick(dt);NAGE.autres(AI.actors,dt);for(const c of cars){settle(c);burn(c,dt);"),
 # one watches: the quads of the others go on
 ("for(const c of cars)settle(c);return}nadeMove(dt);","QUAD.seuls(dt);NAGE.autres(AI.actors,dt);for(const c of cars)settle(c);return}nadeMove(dt);"),
 # building them
 ("let stale=false;const click=","""const NAGE=nage({W,scene,camera,body,speed,keys,pad,sun,phone,$,gl,TALL,axis,setBody,loops,play:(...a)=>play(...a),at:(...a)=>at(...a),bed:(...a)=>bed(...a),puff,turquoise:W.PL.ile===2,coffres:()=>BR.G.on&&!BR.G.survie&&!BR.G.arene?BR.CH.all:[],capsule:()=>new Capsule(v3(),v3(),R-.03),collide:()=>collide(),ledge:()=>findLedge(),grimpe(l){climb=l},libere(){ground=false;blocked=false;wet=true;eyeFix*=.9},vite:()=>(BR.CO.has('jambes')?1.17:1)*(EN.leger?1.08:1)*(BR.Q.is('voltigeur')?1.05:1),lache(){reload=0;aim=0;pad.low=0;if(opt.basAccroupi)keys.KeyC=0;if(BR.G.busy&&/plaque|soin/.test(BR.G.busy.k))BR.G.busy=null},touche:k=>MENU.keyName(k),bruit(v){AI.player.noise=Math.max(AI.player.noise,v*.5)},voile(v){AI.player.voile=v;AI.player.nage=NAGE.on},hurt:(...a)=>BR.hurt(...a),shake(k){shake=Math.max(shake,k)},get tall(){return tall},set tall(v){tall=v},get mode(){return mode},get yaw(){return yaw},get pitch(){return pitch},get bloque(){return blocked},get audio(){return audio}}),
 QUAD=quads({W,cars,AI,PP,scene,camera,keys,pad,axis,play:(...a)=>play(...a),at:(...a)=>at(...a),bed:(...a)=>bed(...a),puff,wreck:(...a)=>wreck(...a),leave:()=>leave(),hurt:(...a)=>BR.hurt(...a),log:t=>BR.log(t),shake(k){shake=Math.max(shake,k)},buzz:(...a)=>buzz(...a),gerbe:(...a)=>NAGE.gerbe(...a),capsule:()=>new Capsule(v3(),v3(),.5),habit:()=>SELF.tint,film:()=>CINE.on,get BR(){return BR},get net(){return NET},get ride(){return ride}});
Object.assign(beds,{quad_lent:1.976,quad_fort:2.343,eau_fond:9});for(const o of NAGE.matieres())o.userData.vif=true;for(const c of QUAD.all)settle(c);
let stale=false;const click="""),
 ("spot:i=>spot(i),NET,NIGHT,","spot:i=>spot(i),NAGE,QUAD,NET,NIGHT,"),
])
# ---------- Its matters are built behind the loading screen ----------
ed(J,[
 ("const L=W.matieres(),r=new T.WebGLRenderTarget(8,8);gel++;","const L=[...W.matieres(),...NAGE.matieres()],r=new T.WebGLRenderTarget(8,8);gel++;"),
])
