const zz=ms=>new Promise(r=>setTimeout(r,ms)),LA=cz.BR.LA,G=cz.BR.G,AI=cz.AI,out=[],f=v=>+(+v).toFixed(1);
if(G.on)cz.quit();await zz(200);cz.begin('duo');for(let i=0;i<60&&!G.on;i++)await zz(200);calm(1);cz.show(true);for(let i=0;i<30&&(cz.mode!=='sol'||i<24);i++){G.safe=1e9;if(cz.mode==='avion')cz.press('Space');go(1,20)}
const j=AI.nearFree(20,-60);cz.go(AI.X(j),cz.W.floor(AI.X(j),AI.Z(j),60),AI.Z(j));go(6,20);LA.zone=9;LA.lance({x:AI.X(j),z:AI.Z(j),r:30});for(let i=0;i<30;i++){G.safe=1e9;go(1,20)}const q=LA.S.L[1],a=AI.actors.find(a=>a.ally);cz.go(q.x+6,cz.W.floor(q.x+6,q.z,q.f+3),q.z);
for(let i=0;i<20;i++){G.safe=1e9;go(1,20);const m=a.i_lar;out.push([i,m?.e,m?'colis '+LA.S.L.indexOf(m.q):'', 'ici',f(a.x),f(a.z),'but',m?.ou?.map(f),'dist',m?.ou?f(Math.hypot(m.ou[0]-a.x,m.ou[1]-a.z)):'','v',f(a.v),'path',a.path?.length??0,'asked',!!a.asked,'p',f(m?.p??0),a.target?'cible':'',a.state,a.slip?'slip':'',a.jam?f(a.jam):''].join(' '))}
return out.join('\n')
