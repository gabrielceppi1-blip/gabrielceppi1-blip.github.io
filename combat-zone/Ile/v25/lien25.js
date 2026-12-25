
(async()=>{const l=document.createElement('link');l.rel='preload';l.as='script';l.href='PROGRAMME';document.head.append(l);
// [name, weight on the wire, packed, file, for the menu, not on a phone, only when asked for, (weight, file) for a phone]: the menu first, then the game while one is in the menu.
const tel=window.CZ_TEL??(/[?&#]tel/.test(location.href)||/Android|iPhone|iPad|iPod|Mobile/i.test(navigator.userAgent)||/Macintosh/.test(navigator.userAgent)&&navigator.maxTouchPoints>1);
/* a phone takes the small pictures and does without the relief, as before */if(tel)window.CZ_LEGER=1;
const L=(await(await fetch('LISTE')).json()).filter(x=>tel?!x[5]:x[0]!=='film_tel.webm').map(x=>({n:x[0],z:tel&&x[7]||x[1],plie:x[2],f:tel&&x[8]||x[3],menu:x[4],tard:x[6]})),F=window.FICHIERS,b=document.getElementById('barre'),t=document.getElementById('texte');
const A=L.filter(x=>!x.tard),K=A.filter(x=>x.menu).length,M=new Map(L.map(x=>[x.n,x])),vite=[];CZ_FILES.note(A.map(x=>[x.n,x.z]),K);let n=0,i=0,lance=0,ouverts=0;const all=A.slice(0,K).reduce((s,x)=>s+x.z,0);
/* whoever waits for a file has it before the others; one that comes late is only fetched then */
const veut=x=>{(window.CZ_VOULUS??=[]).push(x.n);if(x.pris||x.vite)return;x.vite=1;vite.push(x);while(vite.length&&ouverts<14&&vite.length>ouverts-8){ouverts++;one().catch(e=>console.error(e))}},pres=(x,p)=>({then:(a,c)=>{veut(x);return p.then(a,c)},catch:c=>p.catch(c)});
for(const x of L.filter(x=>x.tard)){CZ_FILES.tard(x.n);F[x.n].tard=1}for(const x of L){const p=F[x.n];if(p?.attend)p.attend=pres(x,p.attend)}
const suivant=()=>{while(vite.length){const x=vite.shift();if(!x.pris)return x}while(i<A.length){const x=A[i++];if(!x.pris)return x}};
async function one(){try{for(let x;x=suivant();){x.pris=1;for(let e=0;;e++)try{const r=await fetch('f/'+x.f);if(!r.ok)throw 0;const d=new Uint8Array(await r.arrayBuffer());x.plie?CZ_FILES.plie(x.n,()=>d):CZ_FILES.voici(x.n,d);break}catch(q){if(e>6){if(!window.cz?.menu)t.textContent='Téléchargement coupé : recharge la page.';CZ_FILES.rate(x.n,'coupé');window.CZ_CASSE?.();throw q}await new Promise(r=>setTimeout(r,800*(e+1)))}if(x.menu&&!lance){n+=x.z;b.style.width=n/all*60+'%';t.textContent='Téléchargement… '+Math.round(n/1e6)+' / '+Math.round(all/1e6)+' Mo'}}}finally{ouverts--}}
CZ_PLI.then(()=>{lance=1;const s=document.createElement('script');s.src='PROGRAMME';document.body.append(s)}).catch(CZ_RATE);while(ouverts<8){ouverts++;one().catch(e=>console.error(e))}})().catch(e=>console.error(e));
