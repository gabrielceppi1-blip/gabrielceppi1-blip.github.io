// Every door of Montambre with the true legs of the game: straight through, both ways; what stops one, how high the step is.
const zz=ms=>new Promise(r=>setTimeout(r,ms)),W=cz.W,B=cz.BR,AI=cz.AI,K=cz.keys,T=cz.T,P=cz.body.start,V3=(x,y,z)=>new T.Vector3(x,y,z),f1=v=>+(+v).toFixed(1),out=[],T0=performance.now();
window.SOURD=1;if(B.G.on)B.quit();cz.begin('sol',undefined,'ile');await new Promise(r=>setTimeout(r,2500));if(W.here)return'PAS SUR LA MAP '+W.here.id;cz.free=true;vide();calm(1);cz.PT.arrive();cz.PT.neuf();for(const d of cz.PT.all)cz.PT.toggle(d,1,true);for(let i=0;i<40;i++)cz.PT.tick(1/30,[]);
const lache=()=>{for(const q in K)K[q]=0},pied=()=>P.y-.28;cz.free=true;
const go_=(ax,ay,az,bx,by,bz,s=3,saut=0)=>{lache();cz.poseE(ax,ay+.02,az,1.8);for(let i=0;i<3;i++)cz.pasE(1/30);const L=Math.hypot(bx-ax,bz-az);let m=1e9,qui=new Set;K.KeyW=1;for(let i=0;i<s*30;i++){cz.look(Math.atan2(-(bx-P.x),-(bz-P.z)),0);K.Space=saut&&i%20===8?1:0;cz.pasE(1/30);const d=Math.hypot(bx-P.x,bz-P.z);if(d<m-.02)m=d;else{const n=cz.corpsE().bo;if(n)qui.add(n)}if(d<.35&&Math.abs(pied()-by)<1.3)return{ok:1,t:i/30}}lache();return{ok:0,m:f1(m),qui:[...qui].join('+'),ou:[f1(P.x),f1(pied()),f1(P.z)],L:f1(L)}};
const DIR={s:[0,-1],n:[0,1],e:[1,0],w:[-1,0]},mal=[],marches=[];let ok=0,n=0;const types={};
for(const D of cz.PT.all){if(D.lock)continue;n++;const dir=DIR[D.q.v]??[0,-1],a=D.inst[3]*Math.PI/180,dx=dir[0]*Math.cos(a)-dir[1]*Math.sin(a),dy=dir[0]*Math.sin(a)+dir[1]*Math.cos(a),nx=dx,nz=-dy;
 const pt=t=>{const X=D.cx+nx*t,Z=D.cz+nz*t;return[X,W.under(X,D.y+1.2,Z,6),Z]};const E=pt(1.5),I=pt(-1.15),d0=E[1]-D.y;
 const e=go_(...E,...I),s=go_(...I,...E);
 if(e.ok&&s.ok){ok++;const h=[pt(.35),pt(.7),pt(1.1)].map(p=>p[1]-D.y);if(Math.min(...h,d0)<-.62)marches.push([D.house,f1(D.cx),f1(D.cz),f1(D.y),'vide devant',h.map(f1).join('/'),f1(d0)].join(' '))}
 else{const e2=e.ok?e:go_(...E,...I,4,1),s2=s.ok?s:go_(...I,...E,4,1),k=(e.ok?'':e2.ok?'entrer:SAUT ':'entrer:NON('+e.qui+' '+e.m+') ')+(s.ok?'':s2.ok?'sortir:SAUT ':'sortir:NON('+s.qui+' '+s.m+') ');const type=D.house+' '+D.q.v+' '+D.q.d.map(f1).join(',')+' z'+f1(D.q.z);(types[type]??=[]).push([f1(D.cx),f1(D.cz),f1(D.y),k,'dehors',f1(d0),'dedans',f1(I[1]-D.y)].join(' '))}
 if(n%40===0)await zz(0)}
lache();const total={};for(const k in W.PL.inst)total[k]=W.PL.inst[k].length;
return n+' portes, '+ok+' se passent sans saut, '+((performance.now()-T0)/1000|0)+' s\nVIDE '+marches.length+'\n'+marches.slice(0,40).join('\n')+'\nBLOQUÉES\n'+Object.entries(types).sort((a,b)=>b[1].length-a[1].length).map(([k,L])=>k+' ('+L.length+'/'+total[k.split(' ')[0]]+') '+L.slice(0,4).join(' ; ')).join('\n')
