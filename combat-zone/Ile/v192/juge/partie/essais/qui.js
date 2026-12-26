const V=cz.BR.AM.V,AI=cz.AI,G=cz.BR.G,out=[];for(let i=0;i<30*70;i++){cz.tick(1/30);if(V.phase==='jeu'&&!G.dead)G.dead=1e9;if(i%90===0)out.push(V.round+V.phase+' '+V.us+'-'+V.them+' '+AI.actors.map(a=>(a.team)+':'+(a.alive?a.hp|0:'x')+(a.hu?'h'+a.hu.n:'')+(a.target?'!':'')+a.state[0]+a.k_).join(' '))}
return V.P.map(p=>p.name+p.team+' k'+p.k+' d'+p.d).join(', ')+'\n'+out.join('\n')
