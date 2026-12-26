// The line of the search: the true time that the server of the game takes to answer, measured by the browser itself (the work of the page does not enter into it).
const L=[];let vu=null,cle=0;const finir=e=>{const v=e.responseStart-e.requestStart;if(v>0&&v<5000){L.push(v);while(L.length>5)L.shift()}};
export const LIGNE={/** ms, or null while nothing is known. */get ms(){return L.length?Math.max(1,Math.round(Math.min(...L))):null},
/** Three short questions, one after the other. */
async mesure(n=3){try{vu??=(()=>{const o=new PerformanceObserver(l=>{for(const e of l.getEntries())if(e.name.includes('ligne_cz='))finir(e)});o.observe({type:'resource'});return o})();for(let i=0;i<n;i++){const s=new AbortController,t=setTimeout(()=>s.abort(),4000);await fetch(location.pathname+'?ligne_cz='+Date.now()+(cle++),{method:'HEAD',cache:'no-store',signal:s.signal}).catch(()=>0);clearTimeout(t)}}catch{}},
mot(t){const v=LIGNE.ms;return v?`Recherche… ${v} ms · ${t}`:`Recherche… ${t}`}};
