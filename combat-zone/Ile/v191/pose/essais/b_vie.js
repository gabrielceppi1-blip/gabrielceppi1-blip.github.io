// Little lives of a soldier: the look turns, he walks one way and looks another, runs, reloads… A.f: name of the sheet
const {PP,T,D,cam}=cz_,ang=a=>Math.atan2(Math.sin(a),Math.cos(a)),clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),R=[],w=250,h=330,F_=new T.Frustum;F_.intersectsSphere=()=>true;
const SPEED={marche:1.45,recule:1.45,gauche:1.45,droite:1.45,court:2.9,sprint:3.6,courtg:2.9,courtd:2.9},SENS={recule:Math.PI,gauche:Math.PI/2,courtg:Math.PI/2,droite:-Math.PI/2,courtd:-Math.PI/2};
/** the legs of ia.js */
function legs(a){const v=a.v;if(a.clipf){PP.play(a,a.clipf);return}if(v<.35||a.reload>0&&v<.6){a.plant??=a.yaw;let o=ang(a.plant-a.yaw);if(Math.abs(o)>.75)a.pivot=true;if(a.pivot){a.plant=ang(a.plant-o*.14);o=ang(a.plant-a.yaw);if(Math.abs(o)<.06)a.pivot=false}a.pas=clamp(o,-1.05,1.05);if(a.reload>0)PP.play(a,'recharge',1);else if(a.pivot&&!a.low)PP.play(a,o>0?'droite':'gauche',.9);else PP.play(a,a.low?'accroupi':a.target||a.state==='combat'?'vise':'repos');return}
 a.plant=a.yaw;a.pivot=false;const d=ang(Math.atan2(-a.vx,-a.vz)-a.yaw),k=Math.abs(d),was=a.dirc??0,F=was===0?1.2:1.0,B=was===2?1.95:2.15;const m=k<F?0:k>B?2:1;a.dirc=m;const vite=/^(court|sprint)/.test(a.clip)?1.9:2.3,q=m===0?(v>(a.clip==='sprint'?3.9:4.5)&&k<.75?'sprint':v>vite?'court':'marche'):m===2?'recule':v>vite?(d>0?'courtg':'courtd'):(d>0?'gauche':'droite');PP.play(a,q,clamp(v/SPEED[q],.6,1.9));a.pas=a.v<.35?0:clamp(ang(Math.atan2(-a.vx,-a.vz)-a.yaw-(SENS[a.clip]??0)),-1.05,1.05)}
/** T seconds of life; f(a,t) gives the orders. */
window.vie=(o,T_,f,dt=1/30)=>{const a=cz_.acteur({arm:'M4A1',clip:'vise',...o});a.jambes=a.pas=0;for(let t=0;t<T_;t+=dt){f?.(a,t);a.v=Math.hypot(a.vx,a.vz);legs(a);if(a.reload>0)a.reload-=dt;PP.step(a,dt);PP.SQ?.choisit([a],cam,F_,1)}return a};
const va=(v,s,y=0)=>a=>{const g=s*D;a.yaw=y*D;a.vx=-Math.sin(g)*v;a.vz=-Math.cos(g)*v};
const vues={f:[[1.7,1.75,-2.9],[0,.95,0],32],t:[[2.9,1.5,-1.4],[0,.95,0],32],d:[[-1.9,1.7,2.7],[0,.95,0],32],h:[[.6,3.6,-1.6],[0,1.1,0],32]};
const tourne=g=>(a,t)=>{a.yaw=g*D*clamp((t-.5)/.35,0,1)},C=g=>{const c=Math.cos(g*D),s=Math.sin(g*D);return([p,q,f])=>[[p[0]*c+p[2]*s,p[1],-p[0]*s+p[2]*c],q,f]};
const L={
 tour:()=>[30,-30,60,-60,90,-90,150,-150].flatMap(g=>[[`regard ${g}°`,()=>vie({},.88,tourne(g)),C(g)(vues.f)]]).concat([30,-30,60,-60,90,-90,150,-150].map(g=>[`${g}° dos`,()=>vie({},.88,tourne(g)),C(g)(vues.d)])),
 haut:()=>[50,-50].flatMap(p=>['M4A1','M9','L96A1','M249'].map(w=>[`${w} ${p>0?'haut':'bas'}`,()=>vie({arm:w,pitch:p},.3),vues.t])),
 marche:()=>[0,45,90,135,180,-135,-90,-45].map(s=>[`va vers ${s}°`,()=>vie({},1.1,va(2.6,s)),vues.f]),
 court:()=>[['marche',()=>vie({},1.0,va(1.4,0)),vues.t],['trot',()=>vie({},1.0,va(3.2,0)),vues.t],['court',()=>vie({vise:0},1.0,va(5.4,0)),vues.t],['court face',()=>vie({vise:0},1.12,va(5.4,0)),vues.f],['accroupi',()=>vie({low:1},1.2,a=>a.low=true),vues.f],['accroupi marche',()=>vie({low:1},1.2,(a,t)=>{va(2,60)(a);a.low=true}),vues.f],['repos',()=>vie({vise:0},2),vues.f],['repos pistolet',()=>vie({vise:0,arm:'M9'},2),vues.f]],
 recharge:()=>[.12,.35,.5,.68,.86].map(u=>[`recharge ${u}`,()=>vie({reload:2.6},2.6*u),vues.f]).concat([.2,.45,.8].map(u=>[`pistolet ${u}`,()=>vie({arm:'M9',reload:2},2*u),vues.f])),
};
const out={},n0=A?.f??'vie';for(const k of A?.l??Object.keys(L)){const P=L[k]();const col=8,c=document.createElement('canvas'),q=c.getContext('2d');c.width=col*w;c.height=Math.ceil(P.length/col)*h;P.forEach(([t,f,v],i)=>{const a=f();tuile([a],v,w,h);const x=i%col*w,y=(i/col|0)*h;q.drawImage(cz_.gl.domElement,x,y);q.fillStyle='rgba(0,0,0,.6)';q.fillRect(x,y,w,20);q.fillStyle='#ffe28a';q.font='bold 14px sans-serif';q.fillText(t,x+5,y+15)});out[n0+'_'+k+'.jpg']=c.toDataURL('image/jpeg',.88)}
if(PP.SQ?.rate)out.rate=String(PP.SQ.rate.stack);return out
