// Finds where things can lie: walks everywhere a player can go in each kind of building.
// node butin.js <page of the island> <butin.json>
const{chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:320,height:180}});await p.goto('file://'+require('path').resolve(process.argv[2]));await p.waitForFunction(()=>window.cz?.ready,null,{timeout:100000});
const r=await p.evaluate(()=>{cz.manual=true;const W=cz.W,I=W.PL.inst,out={},log=[],{Vector3}=cz.T,cap=cz.body.clone(),S=.3;
 const T={etage:[[-1.5+3,-5.2]],caserne:[[1.5,-6.8]],maison:[[0,-3.7]],cabane:[[-1.5,-3.7]],baraque:[[6,-3.7]],entrepot:[[-3,-8.4]],hangar:[[8,-16],[8,16],[0,-19]],mirador:[[1.3,-9]],cargo:[[-4.6,4.1]],grue_haute:[[-1.15,-3]],grue_basse:[[-1.15,-3]],grue_geante:[[-1.15,-3]],usine:[[-12,-14],[12,-14]]};
 for(const k in T){let best=null;for(const m of I[k].slice(0,6)){const a=m[3]*Math.PI/180,c=Math.cos(a),s=Math.sin(a),to=(x,y)=>[m[0]+x*c-y*s,-(m[1]+x*s+y*c)],bx=W.octree(W.A[k]).box,x0=bx.min.x-1.4,x1=bx.max.x+1.4,y0=-bx.max.z-(k==='mirador'?0:2),y1=-bx.min.z+1.4;
  const ok=(x,y,h)=>{const[X,Z]=to(x,y);cap.start.set(X,m[2]+h+.62,Z);cap.end.set(X,m[2]+h+1.45,Z);cap.radius=.26;return!W.touch(cap)},fl=(x,y,h)=>{const[X,Z]=to(x,y);return W.under(X,m[2]+h+.95,Z,3)-m[2]};
  const seen=new Map,q=[];for(const[x,y]of T[k]){const h=fl(x,y,k==='cargo'?4:1.6),i=Math.round(x/S),j=Math.round(y/S);q.push([i,j,h])}
  while(q.length&&seen.size<60000){const[i,j,h]=q.pop(),key=i+','+j+','+Math.round(h/.6);if(seen.has(key))continue;seen.set(key,[i,j,h]);for(const[a,b]of[[1,0],[-1,0],[0,1],[0,-1]]){const x=(i+a)*S,y=(j+b)*S;if(x<x0||x>x1||y<y0||y>y1)continue;const g=fl(x,y,h);if(g>h+.5||g<h-.5||!ok(x,y,g))continue;q.push([i+a,j+b,g])}}
  const inside=[...seen.values()].filter(([i,j,h])=>{const x=i*S,y=j*S,[X,Z]=to(x,y);if(k==='cargo'?h<3.3:/grue|mirador/.test(k)?h<5:h<-.05)return false;if(m[2]+h<W.terrain(X,Z)+.02)return false;if(!/cargo|grue|mirador/.test(k)&&(x<bx.min.x+.5||x>bx.max.x-.5||y<-bx.max.z+.5||y>-bx.min.z-.5))return false;for(const[a,b]of[[.35,0],[-.35,0],[0,.35],[0,-.35]])if(Math.abs(fl(x+a,y+b,h)-h)>.05)return false;return true});
  if(!best||inside.length>best.length)best=inside}
  // Spread out: far enough from one another.
  const o=[];let z=7;const rnd=()=>(z=(z*16807)%2147483647)/2147483647;const L=best.map(v=>[rnd(),v]).sort((a,b)=>a[0]-b[0]).map(v=>v[1]),gap=/hangar|cargo|entrepot|usine/.test(k)?2.6:1.5;for(const[i,j,h]of L)if(o.every(q=>Math.hypot(q[0]-i*S,q[1]-j*S)>gap||Math.abs(q[2]-h)>1))o.push([+(i*S).toFixed(2),+(j*S).toFixed(2),+h.toFixed(2)]);
  out[k]=o;const by={};for(const q of o)by[Math.round(q[2])]=(by[Math.round(q[2])]??0)+1;log.push(k+' '+o.length+' '+JSON.stringify(by))}
 return{out,log}});fs.writeFileSync(process.argv[3],JSON.stringify(r.out));console.log(r.log.join('\n'));await b.close()})().catch(e=>{console.log('ECHEC',e.message);process.exit(1)});
