// Puts the player (or two soldiers) in the middle of a movement, for a picture. A.k: 1 (first person, slide), 3 (from behind), sprint, saut, mur, autres
const W=cz.W,K=cz.keys,b=cz.body,MV=cz.MV,AI=cz.AI;if(cz.mode!=='sol'||W.here){cz.begin('sol')}cz.show(true);cz.free=true;vide();calm(1);
const lache=()=>{for(const k in K)K[k]=0},T=(s,f=60)=>{for(let i=0;i<Math.round(s*f);i++){cz.tick(1/f);cz.draw(1/f,performance.now()+i*16)}};const P=A.p??[-239.87,256.79,2.11];
lache();cz.opt.vue3=A.k==='3'?1:0;cz.go(P[0],W.under(P[0],W.terrain(P[0],P[1])+1.5,P[1],4)+.02,P[1]);cz.look(P[2],A.pitch??-.05);T(.5);
if(A.arme!==undefined)cz.BR.arm?.(A.arme);
if(A.k==='autres'){const L=[];for(const[i,k,l]of[[0,'soldat',0],[1,'raid',.9],[2,'soldat2',-.8]]){const s=-Math.sin(P[2]),c=-Math.cos(P[2]),d=3.4+i*.9,x=b.start.x+s*d-c*(i-1)*1.5,z=b.start.z+c*d+s*(i-1)*1.5,a=AI.add(k,{x,y:W.terrain(x,z),z,team:0,puppet:1,brain(){}});a.gun='M4A1';const g=P[2]+1.57;a.yaw=a.look=g+l;a.vx=-Math.sin(g)*6;a.vz=-Math.cos(g)*6;a.v=6;a.sol=a.y;cz.PP.play(a,i===2&&A.compare?'accroupi':'glisse',1,true);for(let j=0;j<12;j++)cz.PP.step(a,1/30);a.pas=Math.max(-1.05,Math.min(1.05,-l));a.jambes=a.pas;L.push([a.clip,a.f0])}calm(0);return JSON.stringify(L)}
K.KeyW=1;K.ShiftLeft=1;if(A.k==='sprint'){cz.press('ShiftLeft');cz.press('ShiftLeft')}T(A.k==='sprint'?.9:.8);
if(A.k==='1'||A.k==='3'){K.KeyC=1;T(A.t??.28)}if(A.k==='vise'){K.KeyC=1;T(.05);K.M2=1;T(.35)}if(A.k==='saut'){K.Space=1;T(.2)}
calm(0);return JSON.stringify({on:MV.on,t:MV.t,v:MV.v,roulis:MV.roulis,dy:MV.dy,fov:cz.camera.fov,sprint:MV.sprint,vu:cz.V3.vu,haut:b.end.y-b.start.y+.56,cam:cz.camera.position.y-b.start.y+.28})
