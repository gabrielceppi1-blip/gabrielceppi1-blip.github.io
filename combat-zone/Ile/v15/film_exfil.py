# The last film of the way out: the take-off seen from the open ground, then the mist lifts over the whole valley at sunrise.
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v15/outils')
from ed import ed
R=sys.argv[1]
t=open(R+'exfil.js',encoding='utf8').read();a=t.index("// ---------- The last film ----------\n");b=t.index("// ---------- Screen ----------");old=t[a:b]
new='''// ---------- The last film ----------
/** The air of the last flight, map by map: see mood() in nuit.js. */
const AUBE={ligne:{brume:[.66,.60,.585],dens:.0037,soleil:[1,.76,.52],force:3.3,lum:1.0,ciel:.30,teinte:[.96,.90,.92]},valbrune:{brume:[.33,.24,.21],dens:.0046,soleil:[1,.58,.36],force:2.6,lum:2.3,ciel:.42,teinte:[.9,.76,.78]}};
/** The climb of those that stand on the ground: straight up at first, then forward, nose down. */
const monte=(h,t)=>{const d=t-[.9,2.5,3.4][h.i],u=Math.max(0,d);return[u*u*.34,.52*u*u*(1+.02*u)]};
/** Where a man with a camera would stand: in the open, clear of the machines, nothing between him and the whole climb of the first helicopter, seen three quarters from the front. */
function camera0(h){const f=h.yaw,s=Math.sin(f),k=Math.cos(f),P=[];for(const t of[0,3,4.6,6]){const[a,u]=monte(h,t);for(const o of[-6,0,6])P.push({x:h.q.x-s*(a+o),y:h.q.y+u+1.6,z:h.q.z-k*(a+o),eye:0})}let b=null,m=-1e9;for(let i=0;i<48;i++)for(const r of[13,16,19.5,23]){const g=i*Math.PI/24,x=h.q.x+Math.sin(g)*r,z=h.q.z+Math.cos(g)*r,y=W.terrain(x,z);if(Math.abs(W.floor(x,z,y+2.2)-y)>.35||Math.abs(y-h.q.y)>3)continue;let d=99;for(const o of H)if(o!==h&&o.o.visible&&o.p.y-y<9)d=Math.min(d,Math.hypot(o.p.x-x,o.p.z-z)-10);for(const q of CV.L)d=Math.min(d,Math.hypot(q.p.x-x,q.p.z-z)-3.6);if(d<0)continue;let v=0;for(const q of P)if(AI.sight({x,y,z,eye:1.3},q))v++;const n=Math.abs(ang(g-f-Math.PI)),c=v*1.6-Math.abs(n-.8)*2.2-Math.abs(r-17)*.10+Math.min(d,4)*.4;if(c>m){m=c;b=[x,y,z,g]}}return b??[h.q.x+Math.sin(f+Math.PI+.7)*15,h.q.y,h.q.z+Math.cos(f+Math.PI+.7)*15,f+Math.PI+.7]}
/** Their places behind the first one: to the right, up, behind. */
const VEE=[[0,0,0],[-14,1.5,12],[14,2.5,13],[-28,3,25],[29,4,26]];
/** Puts a helicopter where the film wants it. d: where it goes; bank: how much it leans. */
function posed(h,i,x,y,z,yaw,bank,dt,t){const s=Math.sin(yaw),k=Math.cos(yaw),[r,u,b]=VEE[i],w=Math.sin(t*.9+i*1.7);h.p.set(x+k*r+s*b,y+u+w*.5,z-s*r+k*b);h.yaw=yaw;h.roll=bank+w*.02;h.pitch=-.10+Math.sin(t*.7+i)*.012;h.o.visible=true;h.o.position.copy(h.p);h.o.rotation.set(h.pitch,h.yaw,h.roll);h.rotor.rotation.y+=dt*31;h.tail.rotation.x+=dt*62;const D=h.p.distanceTo(c.camera.position);h.near.visible=D<150;h.far.visible=!h.near.visible;if((h.bruit-=dt)<0){h.bruit=6.2;if(D<260)c.sound('helico_vol',h.p,i<3?1.6:1,.96+i*.02)}}
function film(){S.phase='film';S.monte=true;S.air=c.air?.()??null;S.brume=[scene.fog.density,W.loin];if(!guest())c.flot(false);const L=S.lieu,say=suite(FIN,W.here.id),w=[];let t=6.5;for(const o of say){w.push({...o,t,d:o.d+.15});t+=o.d+(o.pause??.4)}
 const T_=t+3.5,h=H[0],fog=scene.fog,k=(T_-6)/5,at=n=>6+k*n,B=W.here.half??110,rayon=Math.min(82,B*.62),P=[],C0=camera0(h),bus=W.movers?.find(e=>e.bus)?.car?.p,sun=scene.children.find(o=>o.isDirectionalLight),sa=sun?Math.atan2(sun.position.x-sun.target.position.x,sun.position.z-sun.target.position.z):0;let top=0;for(let g=0;g<6.28;g+=.2)top=Math.max(top,W.terrain(Math.sin(g)*rayon,Math.cos(g)*rayon));top+=44;
 // A ground camera for the passage over the heads: the road, open sky above.
 const g0=(()=>{const L=W.here.K.routes?.flatMap?.(r=>r.p??r)??[],a=(W.here.K.arrets?.map(q=>[q[0],q[1]])??W.here.K.depart??[[0,0]]);let b=[0,0],m=-1;for(const[x,y]of a)for(let i=0;i<16;i++)for(const r of[4,8,12]){const X=x+Math.sin(i*.39)*r,Z=-y+Math.cos(i*.39)*r,G=W.terrain(X,Z);if(Math.abs(W.floor(X,Z,G+2)-G)>.3||W.under(X,G+40,Z,45)>G+1)continue;let f=0;for(let q=0;q<8;q++)if(AI.sight({x:X,y:G,z:Z,eye:1.4},{x:X+Math.sin(q*.785)*26,y:G+9,z:Z+Math.cos(q*.785)*26,eye:1}))f++;if(f>m){m=f;b=[X,Z]}}return b})(),y0=W.terrain(g0[0],g0[1]);
 const orbit=t=>{const g=2.2+(t-6)*.19;return[Math.sin(g)*rayon,top+Math.sin(t*.35)*3,Math.cos(g)*rayon,Math.atan2(-Math.cos(g),Math.sin(g))]};
 // Where the first one is at each moment, shot after shot: around the valley, over our heads, around again, away.
 const ou=t=>{if(t<at(2)||t>=at(3)&&t<at(4))return orbit(t);if(t<at(3)){const s=(t-at(2))/k*170-78,a=sa+.5;return[g0[0]+Math.sin(a)*s+Math.cos(a)*17,y0+29,g0[1]+Math.cos(a)*s-Math.sin(a)*17,a+Math.PI]}const s=8+(t-at(4))*(t-at(4))*3.2+(t-at(4))*13;return[Math.sin(sa)*s,top-4+s*.05,Math.cos(sa)*s,sa+Math.PI]};
 const now=()=>c.film.S.t,rel=(r,u,b)=>()=>{const[x,y,z,g]=ou(now()),s=Math.sin(g),m=Math.cos(g);return[x+m*r+s*b,y+u,z-s*r+m*b]};
 c.sound('helico_passe',h.p,2);c.musique?.('musique_depart');
 P.push({t:6,de:[C0[0],C0[1]+1.15,C0[2]],a:[C0[0]+Math.sin(C0[3])*1.6,C0[1]+1.75,C0[2]+Math.cos(C0[3])*1.6],vers:()=>[h.p.x,h.p.y+1.8,h.p.z],fov:58,fov2:48,secoue:.02,lieu:['MODE ZOMBIES · ÉVASION RÉUSSIE','TU ES À BORD, LES ZOMBIES RESTENT EN BAS'],f(){for(const h of H)h.yaw0=undefined}});
 P.push({t:k,noir:true,de:rel(17,6.5,7),a:rel(12,5,-3),vers:rel(-3,.4,0),fov:56,fov2:50,lin:true,secoue:.006,f(){c.air&&c.mood({...AUBE[W.here.id]??AUBE.ligne});c.sound('helico_passe',h.p,1.4)}});
 P.push({t:k,de:rel(9,3.2,-34),a:rel(4,2,-22),vers:rel(0,1,8),fov:46,fov2:42,lin:true,secoue:.005});
 P.push({t:k,de:[g0[0],y0+1.5,g0[1]],a:[g0[0]+.5,y0+1.7,g0[1]+.4],vers:()=>{const p=ou(now());return[p[0],p[1]+1,p[2]]},fov:62,fov2:54,secoue:.012,f(){setTimeout(()=>S.phase==='film'&&c.sound('helico_passe',c.camera.position,2),k*260)}});
 P.push({t:k,de:rel(3,-3.6,-1),vers:()=>bus?[bus.x,bus.y+1,bus.z]:[-6,W.terrain(0,0)+2,-8],vers2:()=>bus?[bus.x,bus.y+1,bus.z]:[14,W.terrain(0,0),10],fov:52,fov2:bus?24:46,lin:true,secoue:.006});
 P.push({t:k,de:()=>[-Math.sin(sa)*16+Math.cos(sa)*7,top+3,-Math.cos(sa)*16-Math.sin(sa)*7],a:()=>[-Math.sin(sa)*13+Math.cos(sa)*6,top+7,-Math.cos(sa)*13-Math.sin(sa)*6],vers:()=>{const p=ou(now());return[p[0],p[1]+1.5,p[2]]},fov:50,fov2:40,lieu:['ÉVASION RÉUSSIE',`TU AS SURVÉCU À ${V.wave} MANCHES`]});
 const d1=(AUBE[W.here.id]??AUBE.ligne).dens,far0=W.loin,d0=fog.density;
 c.film.play({plans:P,textes:w,chaque(dt,t){if(!guest())V.wait=Math.max(V.wait,20);CV.tick(dt);if(!guest())TR.tick(dt);if(t<6){for(const h of H)if(h.o.visible){if(h.i>2){vole(h,dt);continue}const[a,u]=monte(h,t),s=Math.sin(h.yaw0??=h.yaw),k=Math.cos(h.yaw0);h.p.set(h.q.x-s*a,h.q.y+u,h.q.z-k*a);h.yaw=h.yaw0+u*.012;h.pitch=-Math.min(.16,a*.03);h.roll=0;h.o.position.copy(h.p);h.o.rotation.set(h.pitch,h.yaw,h.roll);h.rotor.rotation.y+=dt*31;h.tail.rotation.x+=dt*62;if(u<9&&Math.random()<dt*46){const g=R(0,6.28),r=R(3,9);c.puff(v3(h.p.x+Math.cos(g)*r,h.q.y+.3,h.p.z+Math.sin(g)*r),v3(Math.cos(g)*8,R(.3,1.6),Math.sin(g)*8),R(1.2,2.2),R(1,1.9),0x9a9384)}}return}
   const[x,y,z,g]=ou(t),turn=t<at(2)||t>=at(3)&&t<at(4)?.17:0;H.forEach((h,i)=>posed(h,i,x,y,z,g,-turn,dt,t));if(c.air)fog.density=d1*(1+2.4*(1-smooth((t-6)/8)));else{const u=smooth((t-6)/7);fog.density=d0+(Math.min(d0,.0062)-d0)*u;W.loin=Math.max(far0,60+u*900)}},fin(){jour();fini();c.gagne()}});setTimeout(()=>say1('part',EXFIL.part),900)}
/** The air of the map again, whether the film has ended or been cut. */
function jour(){if(!S.brume)return;c.musique?.(null);if(S.air)c.mood(S.air);[scene.fog.density,W.loin]=S.brume;S.brume=S.air=null}
'''
ed(R+'exfil.js',[(old,new),("function stop(){if(S.air){scene.fog.density=S.air[0];W.loin=S.air[1];S.air=null}CV.stop()","function stop(){jour();CV.stop()")])
ed(R+'jeu.js',[("BR=rules({film:CINE,","BR=rules({mood:a=>NIGHT.mood(a),air:()=>NIGHT.air,film:CINE,")])
