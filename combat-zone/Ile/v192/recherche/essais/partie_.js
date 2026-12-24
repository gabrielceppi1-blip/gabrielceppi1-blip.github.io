// One real search and the match that follows. A: {m, t: force the length (s) or 0, vite: click « Lancer maintenant »}
const out=[],log=(...a)=>out.push(a.map(x=>typeof x==='string'?x:JSON.stringify(x)).join(' ')),nap=t=>new Promise(r=>setTimeout(r,t)),E_=[];addEventListener('error',e=>E_.push(e.message));if(cz.BR.G.on)cz.quit();await nap(300);
const ch=document.getElementById('cherche'),q=s=>ch.querySelector(s)?.textContent.trim();cz.ENT.force=1;const t0=performance.now(),T=()=>((performance.now()-t0)/1000).toFixed(1);cz.ENT.cherche(A.m);let d='',noms=[],vote=0;
for(let i=0;i<1400&&(performance.now()-t0)<(A.max??58)*1000;i++){await nap(100);if(!ch.className&&!cz.ENT.cherchant)break;const l=q('.dit')+' | '+q('.rn')+' | '+q('.cte');if(q('.dit')&&q('.dit')!==d){d=q('.dit');log(T(),l,ch.querySelectorAll('.rl i.ok,.rl i.moi').length)}
 if(A.vite&&ch.querySelector('.va.la')){dispatchEvent(new KeyboardEvent('keydown',{code:'Enter',key:'Enter',bubbles:true}));log(T(),'Entrée : lancer maintenant');A.vite=0}
 if(A.quitte&&T()>A.quitte){dispatchEvent(new KeyboardEvent('keydown',{code:'Escape',key:'Escape',bubbles:true}));await nap(100);log(T(),'Échap : cherchant',cz.ENT.cherchant,'écran',ch.className||'fermé','menu',document.getElementById('menu').style.visibility||'visible');break}
 if(q('.rn')==='Partie trouvée')noms=[...ch.querySelectorAll('.rl i>span')].map(e=>e.textContent)}
if(A.quitte)return out.join('\n')+'\nerreurs '+E_.length+' '+E_.slice(0,3).join(' / ');
for(let i=0;i<300&&!cz.BR.G.on;i++)await nap(100);log(T(),'en partie',cz.BR.G.on,cz.W.here?.id??'Montambre','noms de l’écran',noms.length,'retrouvés dans la partie',noms.slice(1).filter(n=>cz.AI.actors.some(a=>a.name===n)).length+'/'+(noms.length-1),'doublons',noms.length-new Set(noms).size);
cz.ENT.force=0;return out.join('\n')+'\nerreurs '+E_.length+' '+E_.slice(0,3).join(' / ')
