// the wall of the zone for real: a match alone, on the ground, the circle brought close
const zz=ms=>new Promise(r=>setTimeout(r,ms)),G=cz.BR.G;cz.manual=true;cz.free=true;if(!G.on){calm(0);cz.begin('solo');for(let i=0;i<300&&!G.on;i++)await zz(100);for(let i=0;i<60&&document.getElementById('charge').style.display!=='none';i++)await zz(200)}calm(1);
for(let i=0;i<60*30&&cz.mode!=='sol';i++){cz.tick(1/30);if(cz.mode==='avion'&&i>200)cz.leap();G.hp=100}for(let i=0;i<60;i++)cz.tick(1/30);
const p=cz.body.start,d=A.d??30;G.zone={x:p.x-160,z:p.z,r:160+d+6};G.next={x:p.x-160,z:p.z,r:60};G.was={...G.zone};G.phase=1;G.closing=true;G.left=40;for(let i=0;i<45;i++){G.hp=100;cz.tick(1/30)}
cz.look?.(-1.5708,0);if(cz.vise)cz.vise(-1.5708,.04);return JSON.stringify({mode:cz.mode,x:p.x,z:p.z,zone:G.zone,dehors:G.outside,dit:document.getElementById('front')?.innerText,vu:document.getElementById('front')?.className})
