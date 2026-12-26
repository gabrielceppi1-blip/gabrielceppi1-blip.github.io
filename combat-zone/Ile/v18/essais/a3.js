const LA=cz.BR.LA,G=cz.BR.G,AI=cz.AI,out=[];const f=v=>+(+v).toFixed(1);
if(!G.on||!LA.S){return 'pas de largage : phase '+G.phase}
const S=LA.S;for(let k=0;k<2;k++){out.push('t '+f(S.t)+' zone '+f(G.zone.r)+' suite '+(G.next&&f(G.next.r))+' reste '+f(G.left)+(G.closing?' ferme':''));for(const a of AI.actors)if(a.alive)out.push([a.name,a.state,a.arm?.n??'sans arme',a.inside?'dedans':'',f(Math.min(...S.L.map(q=>Math.hypot(q.x-a.x,q.z-a.z)))),'v',f(a.v??0),a.target?'cible':'',a.last?'last':'',a.i_lar?a.i_lar.e+' '+f(a.i_lar.t)+' ou '+a.i_lar.ou?.map(f)+' ici '+f(a.x)+','+f(a.z):'','vus',a.i_vus?.length??0,'lag',f(a.lag??0)].join(' '));go(4,20);G.safe=1e9}
return out.join('\n')
