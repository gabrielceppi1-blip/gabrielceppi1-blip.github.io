// Dead for good in the Battle Royale: the button RELANCER, alone and with the bot; the key N while one watches; at the end screen
const zz=ms=>new Promise(r=>setTimeout(r,ms)),G=cz.BR.G,AI=cz.AI,out=[];if(G.on)cz.BR.quit();await zz(500);calm(0);
const $=i=>document.getElementById(i),run=s=>{for(let i=0;i<s*30;i++)cz.tick(1/30)},meurs=()=>{G.safe=0;G.armor=0;cz.BR.hurt(900,'Éliminé par Test',true,AI.actors.find(a=>a.alive&&!a.ally))};
const part=async m=>{cz.begin(m);for(let i=0;i<200&&!G.on;i++)await zz(200);cz.show(true);run(60);G.safe=0};
for(const m of['solo','duo']){await part(m);const r={m,duo:G.duo};for(let k=0;k<4&&cz.mode!=='spec';k++){meurs();run(8);if(G.duel){G.safe=0;meurs();run(8)}}
 r.mode=cz.mode;r.page=$('menu').style.display;r.bouton=$('menu').querySelector('[data-encore]')?.innerText.replace(/\s+/g,' ');r.corps=document.body.className;const t0=G.t;$('menu').querySelector('[data-encore]')?.click();await zz(700);for(let i=0;i<60&&!G.on;i++)await zz(200);
 r.relance={on:G.on,duo:G.duo,t:+G.t.toFixed(1),avant:+t0.toFixed(1),mode:cz.mode,corps:document.body.className,vivants:AI.alive()};cz.show(true);run(3);r.menu=$('menu').style.display;out.push(r);
 // once more, with the key N while one watches
 if(m==='solo'){run(50);for(let k=0;k<4&&cz.mode!=='spec';k++){meurs();run(8);if(G.duel){meurs();run(8)}}cz.show(true);const T=G.t;dispatchEvent(new KeyboardEvent('keydown',{code:'KeyN',bubbles:true}));await zz(700);for(let i=0;i<60&&!G.on;i++)await zz(200);out.push({touche:'N',avant:+T.toFixed(0),apres:+G.t.toFixed(1),on:G.on,mode:cz.mode})}
 cz.BR.quit();await zz(400)}
return JSON.stringify(out)
