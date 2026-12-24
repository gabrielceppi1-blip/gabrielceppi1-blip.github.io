// The squares of the bots on a place, floor by floor, and where the graph stops. A {k}
const k=A.k;if(cz.W.here?.id!==k){if(cz.BR.G.on)cz.BR.quit();await cz.travelTo(k)}const m=cz.W.here,E=cz.AI.ETG,N=160,Q=N*N,K=m.K,y0=K.y0??5,out=[];
let NF=0;for(let i=0;i<E.T;i++)if(E.H[i]>-1e9)NF++;out.push(k+' étages '+E.NIV+' tenables '+NF+' gardées '+E.tous.length);
const ok=new Set(E.tous);const xs=K.lim.map(p=>p[0]),ys=K.lim.map(p=>p[1]),c0=Math.floor((Math.min(...xs)+56)/.7),c1=Math.floor((Math.max(...xs)+56)/.7),r0=Math.floor((56-Math.max(...ys))/.7),r1=Math.floor((56-Math.min(...ys))/.7);
for(const[a,b]of A.H??[[-.6,.6]]){out.push('hauteurs '+a+' à '+b);for(let r=r0;r<=r1;r++){let s='';for(let c=c0;c<=c1;c++){let q=' ';for(let e=0;e<E.NIV;e++){const i=r*N+c+e*Q,h=E.H[i]-y0;if(h>=a&&h<b)q=ok.has(i)?(E.V[i*8]<0&&E.V[i*8+2]<0?'|':E.V[i*8+1]<0&&E.V[i*8+3]<0?'-':'#'):'o'}s+=q}out.push(s+' '+(-((r+.5)*.7-56)).toFixed(1))}}
return out.join('\n')
