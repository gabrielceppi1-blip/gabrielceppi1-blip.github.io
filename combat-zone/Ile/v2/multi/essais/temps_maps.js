const out=[];if(cz.BR.G.on)cz.BR.quit();for(const k of A.K){const t=performance.now();await cz.travelTo(k);out.push(k+' '+Math.round(performance.now()-t)+' ms')}return out.join(', ')
