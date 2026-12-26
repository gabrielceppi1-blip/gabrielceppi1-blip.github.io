// The match is brought to the zone before the last ones, then the drop is watched
const LA=cz.BR.LA,G=cz.BR.G,AI=cz.AI,out=[];const f=v=>+(+v).toFixed(1);if(A.zone)LA.zone=A.zone;
calm(1);G.safe=1e9;for(let i=0;i<20;i++){go(1,20);if(cz.mode==='avion')cz.press('Space');}
let n=0;while(G.phase<LA.zone&&n++<700&&G.on){go(1,15);G.safe=1e9;if(G.dead)break}
out.push(['phase',G.phase,'voulue',LA.zone,'t',f(G.t),'vivants',AI.alive(),'sans arme',AI.actors.filter(a=>a.alive&&!a.arm).length,cz.mode]);
let serre=0,mesures=0,plus=0;for(let i=0;i<70&&G.on;i++){go(1,20);G.safe=1e9;const S=LA.S;if(!S)continue;for(const q of S.L){const L=AI.actors.filter(a=>a.alive&&a.i_lar?.q===q);plus=Math.max(plus,L.length);for(let j=0;j<L.length;j++)for(let k=0;k<j;k++){mesures++;if(Math.hypot(L[j].x-L[k].x,L[j].z-L[k].z)<.8)serre++}}if(i%5===0)out.push([f(S.t),'vers',S.L.map(q=>AI.actors.filter(a=>a.alive&&a.i_lar?.q===q).length).join(''),'etats',AI.actors.filter(a=>a.alive&&a.i_lar).map(a=>a.i_lar.e).join(','),'ouv',S.L.map(q=>f(q.ouvert)).join(' '),'fin',S.L.map(q=>q.fini?1:0).join(''),'pris par bots',S.bots??0,'vivants',AI.alive()])}
const S=LA.S;if(S)out.push(['rayon',G.next&&f(G.next.r),'zone',f(G.zone.r),'ecarts',S.L.map((q,i)=>f(Math.min(...S.L.filter(o=>o!==q).map(o=>Math.hypot(o.x-q.x,o.z-q.z))))).join(' '),'collés',serre+'/'+mesures,'au plus par colis',plus]);
return out.map(x=>JSON.stringify(x)).join('\n')
