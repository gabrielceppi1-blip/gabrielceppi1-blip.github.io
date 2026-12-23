// Two friends in the same match: a door opened by one is open for the other, shut again too; a house left in the same state for both.
const T=['a','b'],NOM=['Karim','Lucas'],sleep=t=>new Promise(r=>setTimeout(r,t)),ev=(n,f,a)=>P[n].evaluate(f,a),out=[],log=(...a)=>out.push(a.map(x=>typeof x==='string'?x:JSON.stringify(x)).join(' '));
for(const[i,n]of T.entries())await ev(n,([k,i])=>{const A=cz.C.a;A.nom=k;cz.C.save();if(cz.BR.G.on)cz.quit();cz.NET.quitterSalon()},[NOM[i],i]);await sleep(400);
const code=await ev('a',async()=>{await cz.NET.creer({mode:'duo',carte:''});return cz.NET.room.code});let ok=false;for(let k=0;k<3&&!ok;k++)ok=await ev('b',c=>cz.NET.rejoindre(c),code);log('entré',ok);
for(const n of T)await ev(n,()=>{cz.NET.pret(true)});for(const n of T)await P[n].waitForFunction(()=>cz.BR.G.on&&cz.NET.on,null,{timeout:60000,polling:100}).catch(()=>log('NE PART PAS',n));
const run=async s=>{for(let i=0;i<s*5;i++){await Promise.all(T.map(n=>ev(n,()=>{cz.BR.G.safe=9;for(let k=0;k<6;k++)cz.tick(1/30)})));await sleep(6)}};
await run(70);log('à terre',await Promise.all(T.map(n=>ev(n,()=>[cz.BR.G.phase,cz.PT.all.length,cz.PT.all.filter(d=>d.open).length]))));
const etat=k=>Promise.all(T.map(n=>ev(n,k=>{const d=cz.PT.all[k];return[d.house,d.open,+d.k.toFixed(2)]},k))),va=(n,k)=>ev(n,k=>{const W=cz.W,d=cz.PT.all[k],a=(d.inst[3]+d.q.a)*Math.PI/180,x=d.cx+Math.sin(a)*1.4,z=d.cz+Math.cos(a)*1.4*1;const X=d.cx+Math.sin(a)*1.4,Z=d.cz-(-Math.cos(a))*1.4;cz.go(X,W.under(X,d.y+1.5,Z,4)+.02,Z);cz.look(Math.atan2(-(d.cx-X),-(d.cz-Z)),0);const o=cz.BR.offer()?.t;cz.use();return o??null},k);
const L=await ev('a',()=>{const S=[];for(const d of cz.PT.all)if(!d.open&&!d.lock&&!S.some(q=>cz.PT.all[q].house===d.house)&&S.length<6)S.push(d.id);return S});
for(const k of L){const r=[];r.push(await va('a',k));await run(1);r.push(await etat(k));r.push(await va('b',k));await run(1);r.push(await etat(k));log('porte',k,r)}
log('portes ouvertes à la fin',await Promise.all(T.map(n=>ev(n,()=>cz.PT.all.filter(d=>d.open).map(d=>d.id).join(',')))));
await ev('a',()=>{cz.quit();cz.NET.quitterSalon()});await sleep(1200);await ev('b',()=>{for(let i=0;i<20;i++)cz.tick(1/30)});return out.join('\n')
