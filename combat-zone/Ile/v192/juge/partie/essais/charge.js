const B=cz.BR;if(B.G.on)B.quit();const out=[];for(const k of A.L){const t0=performance.now();const p=cz.W.tex,E0=performance.now();let te=0;const was=cz.W.enter;await cz.travelTo(null);const t1=performance.now();
 const m=await cz.W.enter(k);te=performance.now()-t1;out.push(k+' retour '+((t1-t0)/1000).toFixed(1)+' enter '+(te/1000).toFixed(1)+' '+JSON.stringify(window.CHRONO??0));await cz.W.enter(null)}
return out.join('\n')
