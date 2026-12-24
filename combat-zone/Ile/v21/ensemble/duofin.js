// The great ending n° 2 with friends: the host has chosen 2, the guests 1; the same film, shot by shot, on every page. ARG {carte, pages}
if(!await partie('survie',ARG.carte??'ligne'))return out.join('\n');
log('partie',await tous(()=>[cz.NET.host,cz.NET.others.map(a=>a.name),cz.W.here?.id]));
await tous(()=>{cz.BR.GF.choisit(cz.NET.host?2:1)});await ev('a',()=>cz.TEST.aller(101));
const pas=()=>tous(()=>{for(let i=0;i<10;i++){GG.hp=100;GG.safe=1;cz.tick(1/30);if(cz.CINE.on)cz.CINE.view(cz.camera)}return[cz.BR.GF.S.on,cz.BR.GF.n,cz.BR.GF.st?.shot??'',+(cz.CINE.S.t||0).toFixed(1),cz.BR.GF.S.phase,cz.BR.GF.todo,SVV.wave]});
let on=0,vu='',ecart=0,pire='';const T0=Date.now();for(let i=0;i<1500&&Date.now()-T0<250000;i++){const r=await pas();if(r.some(q=>q[0])&&!on){on=1;log('le film part',r)}if(on){const s=r.map(q=>q[2]).join(' / ');if(s!==vu&&r.every(q=>q[0])){vu=s;log(s,'temps',r.map(q=>q[3]).join(' '))}const d=Math.max(...r.map(q=>q[3]))-Math.min(...r.map(q=>q[3]));if(d>ecart){ecart=d;pire=s}if(r.every(q=>q[4]==='bilan')){log('bilan partout, écart le plus grand',ecart.toFixed(1),'s dans',pire,'n°',r.map(q=>q[1]));break}}await sleep(4)}
log('fiches',await tous(()=>[...document.querySelectorAll('#victoire2')].map(e=>e.innerText.replace(/\s+/g,' ').slice(0,220))));
await sleep(1000);await ev('a',()=>{dispatchEvent(new KeyboardEvent('keydown',{code:'Space',key:' '}));dispatchEvent(new KeyboardEvent('keyup',{code:'Space',key:' '}))});for(let i=0;i<12;i++){await pas();await sleep(20)}
log('après « Continuer »',await tous(()=>[GG.on,cz.BR.GF.S.on,cz.BR.GF.S.reste,SVV.wave,+SVV.wait.toFixed(0),cz.mode]));log('erreurs',await tous(()=>(window.E_??[]).slice(0,3)));return'fini'
