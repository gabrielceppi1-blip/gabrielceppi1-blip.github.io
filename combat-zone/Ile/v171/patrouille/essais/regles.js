// Who killed whom, and the match behind the menu
const zz=ms=>new Promise(r=>setTimeout(r,ms)),G=cz.BR.G,AI=cz.AI,out={};if(G.on)cz.BR.quit();await zz(500);calm(0);const M=()=>[...document.getElementById('morts').children].map(e=>e.innerText.replace(/\s+/g,' ').trim());
cz.begin('solo');for(let i=0;i<200&&!G.on;i++)await zz(200);cz.show(true);G.safe=1e9;for(let i=0;i<30*70;i++)cz.tick(1/30);const L=()=>AI.actors.filter(a=>a.alive&&a.state!=='avion'&&a.state!=='saut'&&!a.inside);let l=L();out.debout=l.length;document.getElementById('morts').innerHTML='';
const[a,b,c,d,e,f]=l;AI.arm(a,1);AI.kill(b,a,false);AI.kill(c,a,true);out.tue=M();document.getElementById('morts').innerHTML='';
AI.S.cause='zone';AI.kill(d,null);AI.S.cause='';out.zone=M();document.getElementById('morts').innerHTML='';
// a fall: a near one, dropped from 14 m
const p=cz.body.start;cz.go(e.x+6,e.y,e.z);cz.tick(1/30);cz.camera.position.set(e.x+6,e.y+2,e.z);e.y+=14;e.vy=0;e.sol=undefined;let n=0;while(e.alive&&n++<90)cz.tick(1/30);out.chute=[e.alive,+e.hp.toFixed(0),M()];document.getElementById('morts').innerHTML='';
// an explosion of the player
cz.go(f.x+9,f.y,f.z);for(let i=0;i<3;i++)cz.tick(1/30);const T=cz.T??null;try{cz.boom(cz.camera.position.clone().set(f.x,f.y+.5,f.z),7,400,AI.player)}catch(x){out.err=String(x).slice(0,120)}out.boum=[f.alive,M()];document.getElementById('morts').innerHTML='';
// the menu open: does the match go on?
cz.free=false;const t0=G.t,z0=G.zone?.r;cz.show(false);out.menu=document.getElementById('menu').innerText.replace(/\s+/g,' ').slice(0,170);for(let i=0;i<60;i++)cz.tick(1/30);out.avance=+(G.t-t0).toFixed(2);
// killed behind the menu
G.safe=0;G.armor=0;cz.BR.hurt?.(500,'Chute trop haute',true);out.mort=[G.dead,M()];for(let i=0;i<30*6;i++)cz.tick(1/30);out.apres=[cz.mode,G.dead,G.duel?1:0,document.getElementById('menu').style.display];cz.show(true);cz.free=true;for(let i=0;i<30;i++)cz.tick(1/30);out.revenu=[cz.mode,G.dead,!!G.duel];
cz.BR.quit();await zz(400);
// the other modes still wait
cz.begin('mme',undefined,'usine');for(let i=0;i<200&&!G.on;i++)await zz(200);for(let i=0;i<150;i++)cz.tick(1/30);cz.free=false;const t1=G.t;cz.show(false);out.menuMulti=document.getElementById('menu').innerText.replace(/\s+/g,' ').slice(0,120);for(let i=0;i<30;i++)cz.tick(1/30);out.multiAvance=+(G.t-t1).toFixed(2);cz.show(true);cz.free=true;const m=AI.actors.filter(a=>a.alive&&a.team!==0);document.getElementById('morts').innerHTML='';AI.kill(m[0],AI.actors.find(a=>a.team===0));AI.kill(m[1],AI.player,true);out.multi=M();cz.BR.quit();return JSON.stringify(out)
