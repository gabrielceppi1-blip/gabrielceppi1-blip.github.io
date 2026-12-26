// What the first bullet near each kind of house costs, then the next one.
cz.begin('sol');cz.free=true;vide();const W=cz.W,T=cz.T,out=[],now=()=>performance.now();for(const n in W.A){const a=W.A[n],m=W.PL.inst[n]?.[0];if(!a.battants||!m)continue;const r=new T.Ray(new T.Vector3(m[0]+20,m[2]+1.6,-m[1]),new T.Vector3(-1,0,0));let t=now();W.shot(r,40,null,true);const x=now()-t;t=now();for(let i=0;i<20;i++)W.shot(r,40,null,true);out.push([n,Math.round(x),+((now()-t)/20).toFixed(2)])}
out.sort((a,b)=>b[1]-a[1]);return 'total '+out.reduce((s,o)=>s+o[1],0)+' ms\n'+out.map(o=>o.join(' ')).join('\n')
