// The same page again with the sources of now (no second page, no more memory). Node side.
const p=P.a,t0=Date.now();await p.reload({waitUntil:'commit'}).catch(e=>e.message);await p.waitForFunction(()=>window.cz?.ready||/^Erreur/.test(document.getElementById('texte')?.textContent??''),null,{timeout:200000});await p.evaluate(HELP);return 'page refaite en '+Math.round((Date.now()-t0)/1000)+' s'
