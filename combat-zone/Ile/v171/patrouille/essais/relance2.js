// Two friends: both dead, one of them asks for another match; then the host asks while the other one still plays
const T=['a','b'],NOM=['Karim','Lucas'],sleep=t=>new Promise(r=>setTimeout(r,t)),ev=(n,f,a)=>P[n].evaluate(f,a),out=[],log=(...a)=>out.push(a.map(x=>typeof x==='string'?x:JSON.stringify(x)).join(' '));
for(const[i,n]of T.entries())await ev(n,k=>{cz.C.a.nom=k;if(cz.BR.G.on)cz.quit();cz.NET.quitterSalon()},NOM[i]);await sleep(400);
const code=await ev('a',async()=>{await cz.NET.creer({mode:'duo',carte:''});return cz.NET.room.code});let ok=false;for(let k=0;k<3&&!ok;k++)ok=await ev('b',c=>cz.NET.rejoindre(c),code);log('entré',ok);
for(const n of T)await ev(n,()=>{calm(1);cz.NET.pret(true)});const part=async()=>{for(const n of T)await P[n].waitForFunction(()=>cz.BR.G.on&&cz.NET.on,null,{timeout:60000,polling:100}).catch(()=>log('NE PART PAS',n))};await part();
const run=async s=>{for(let i=0;i<s*5;i++){await Promise.all(T.map(n=>ev(n,()=>{for(let k=0;k<6;k++)cz.tick(1/30)})));await sleep(8)}},etat=()=>Promise.all(T.map(n=>ev(n,()=>({on:cz.BR.G.on,duo:cz.BR.G.duo,t:+(cz.BR.G.t??0).toFixed(0),net:cz.NET.on,mode:cz.mode,mort:cz.BR.G.dead,amis:cz.NET.others.length,salle:cz.NET.room?.etat}))));
const tue=n=>ev(n,()=>{const G=cz.BR.G;G.safe=0;G.armor=0;cz.BR.hurt(900,'Chute trop haute',true)});
await run(70);log('en jeu',await etat());await tue('a');await run(2);await tue('b');await run(6);log('tous morts',await etat());
await ev('b',()=>cz.NET.encore());await sleep(2500);await part();await run(3);log('RELANCER par l’invité',await etat());
await run(70);await tue('a');await run(2);await ev('a',()=>cz.NET.encore());await run(4);log('l’hôte demande, l’autre joue encore',await etat());await tue('b');await run(6);await sleep(2500);await part();await run(3);log('repartis',await etat());
return out.join('\n')
