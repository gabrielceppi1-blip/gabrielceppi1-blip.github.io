// In the range: in, one burst at each target, the numbers.
const zz=ms=>new Promise(r=>setTimeout(r,ms)),out=[];
const t0=performance.now();cz.begin('sol',A?.g??1);const t1=performance.now();out.push('entrée '+Math.round(t1-t0)+' ms, construction '+Math.round(cz.SD?.salle?.ms??-1)+' ms, sommets '+cz.SD?.salle?.q.nb+', solides '+(cz.SD?.salle?.q.dur.length/9|0)+', lumière '+!!FICHIERS['stand_lum.bin']);
cz.show(true);const pas=(s,f)=>{for(let i=0;i<s*60;i++){f?.(i);cz.tick(1/60);if(i%4===0)cz.draw(1/60,N_+=16)}};pas(.5);
out.push('mode '+cz.mode+' ici '+cz.W.here?.id+' corps '+cz.body.start.toArray().map(v=>v.toFixed(2))+' acteurs '+cz.AI.actors.length+' cars '+cz.cars.length);
for(const q of cz.SD.salle.q.tas)out.push(q.n.slice(0,14)+' '+(q.P.length/3|0)+' s '+(q.X.length/3|0)+' t');
return out.join('\n')
