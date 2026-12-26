// What has arrived of the files of the game, and what is still on its way. A plain script, written in the page itself by fabriquer.py and leger.py: it runs before everything.
// FICHIERS[n] is first a promise of the file ({attend}), then the file. The shapes are opened (zlib) by two helpers beside the page.
window.CZ_FILES=(()=>{const F=window.FICHIERS,P={},faim=[],libres=[];let all=0,got=0,aide=0;
const ouvre=async s=>{const b=s.t===undefined?s:CZ_B(s.t,s.n);return(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer())};
const voici=(n,v)=>{const p=P[n];if(!p||p.la)return;p.la=1;/* the map in use has taken the plain names (iles.js) */for(const k of[n,n.replace('_2.','.')])if(F[k]===p)F[k]=v;got+=p.z;p.ok()},rate=(n,e)=>{P[n]?.no(Error('fichier '+n+' : '+e))};
const suite=()=>{while(faim.length&&libres.length){const[n,f]=faim.shift(),w=libres.pop();w.n=n;w.postMessage(f())}};
function aides(){if(aide)return;aide=1;const u=URL.createObjectURL(new Blob([(window.CZ_BF?'const CZ_B=('+CZ_BF+')();':'')+'const ouvre='+ouvre.toString()+';onmessage=async e=>{try{const r=await ouvre(e.data);postMessage(r,[r])}catch(x){postMessage(String(x))}}'],{type:'text/javascript'}));
 const seul=()=>{aide=2;(async()=>{for(let q;q=faim.shift();)try{voici(q[0],new Uint8Array(await ouvre(q[1]())))}catch(x){rate(q[0],x)}aide=3})()};
 try{for(let i=0;i<((navigator.hardwareConcurrency||4)>5&&!window.CZ_TEL?3:2);i++){const w=new Worker(u);w.onmessage=e=>{const n=w.n;w.n='';if(typeof e.data==='string')rate(n,e.data);else voici(n,new Uint8Array(e.data));libres.push(w);suite()};w.onerror=()=>{if(w.n)rate(w.n,'aide');w.n=''};libres.push(w)}}catch{seul()}
 window.CZ_SEUL=seul}
return{/** [[name, weight] …] in order; the k first ones are those of the menu: CZ_PLI is kept when they are all there. */
 note(L,k,k2=k){for(const[n,z]of L){const p=P[n]={n,z:z||1};p.attend=new Promise((ok,no)=>{p.ok=ok;p.no=no});p.attend.catch(()=>{});F[n]=p;all+=p.z}window.CZ_PLI=Promise.all(L.slice(0,k).map(q=>P[q[0]].attend));window.CZ_PLI.catch(()=>{});/* what the 3D of the menu needs, waited for behind it (jeu.js) */window.CZ_SUITE=Promise.all(L.slice(k,k2).map(q=>P[q[0]].attend));window.CZ_SUITE.catch(()=>{})},
 voici,rate,/** A file that is fetched only when somebody waits for it (the link, lien25.js): it does not count in the bar. */
 tard(n){const p=P[n]={n,z:0};p.attend=new Promise((ok,no)=>{p.ok=ok;p.no=no});p.attend.catch(()=>{});F[n]=p},/** A packed file: f gives it (text or bytes) when a helper is free. */
 plie(n,f){faim.push([n,f]);aides();if(aide===3)window.CZ_SEUL();else suite()},
 /** The elements of the page read so far. */
 page(){for(const e of document.querySelectorAll('script[data-f]:not([data-la])')){e.dataset.la=1;const n=e.dataset.f;if(P[n])P[n].vu=1;if('z'in e.dataset)this.plie(n,()=>{const s={t:e.textContent,n:+e.dataset.n};e.remove();return s});else voici(n,e)}},
 /** The page is read to its end: what is not in it will never come. */
 fin(){this.page();for(const n in P)if(!P[n].la&&!P[n].vu)rate(n,'absent')},
 get part(){return all?got/all:1},get mo(){return[got/1e6,all/1e6]}}})();
window.CZ_RATE=e=>{const t=document.getElementById('texte');if(t)t.textContent=typeof DecompressionStream==='undefined'?'Ton navigateur est trop vieux. Ouvre le jeu avec Chrome, Edge ou Firefox à jour.':'Le fichier du jeu est abîmé : télécharge-le de nouveau.';window.CZ_CASSE?.();console.error(e)};
