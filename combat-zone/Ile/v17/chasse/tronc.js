const G=cz.BR.G;G.safe=1e9;const I=cz.W.PL.inst,out=[];
const L=Object.keys(I).filter(n=>/^(arbre|sapin|pin|chene|bouleau|erable)/.test(n));
for(const nom of L){let pris=0,sorti=0,k=0;
 for(const e of I[nom].slice(0,A?.n??12)){const X=e[0],Z=-e[1];if(cz.W.terrain(X,Z)<2)continue;k++;
  cz.go(X+.05,cz.W.terrain(X,Z)+.02,Z+.05);for(const q in cz.keys)cz.keys[q]=0;
  go(.2,30);const a=[cz.body.start.x,cz.body.start.z];cz.keys.KeyW=1;cz.look(1,0);go(1,30);const b=Math.hypot(cz.body.start.x-a[0],cz.body.start.z-a[1]);go(2.4,30);const c=Math.hypot(cz.body.start.x-a[0],cz.body.start.z-a[1]);cz.keys.KeyW=0;if(b<.4)pris++;if(b<.4&&c>1)sorti++}
 out.push([nom,k,'pris',pris,'sortis',sorti].join(' '))}
return out.join('\n')
