// the time of the preparation alone (no drawing): ten pictures at once, the best and the middle of 400 rounds. A.k: bodies, A.n: how many people, A.d: first one, A.p: metres between them.
const {PP,T,S,cam,acteur}=cz_,R=[];cam.aspect=16/9;cam.fov=60;cam.position.set(0,1.7,0);cam.lookAt(0,1.2,-10);cam.updateProjectionMatrix();cam.updateMatrixWorld();
for(const [N,d0,p] of A.n??[[18,3,1],[18,4,.12],[60,3,1.9]]){const L=[];for(let i=0;i<N;i++){const d=d0+i*p,s=((i*37)%17/17-.5)*d*.75;const a=acteur({k:A.k[i%A.k.length],arm:'M4A1',clip:i%3?'marche':'vise',v:i%3?1.4:0,id:i});a.x=s;a.z=-d;a.t=i/N;L.push(a)}
 for(let f=0;f<400;f++){for(const a of L)PP.step(a,1/30);PP.draw(L,cam)}const X=[];for(let r=0;r<400;r++){for(const a of L)PP.step(a,1/30);const t1=performance.now();for(let f=0;f<10;f++)PP.draw(L,cam);X.push((performance.now()-t1)/10)}X.sort((a,b)=>a-b);
 R.push(`${N} a ${d0} m: ${X[8].toFixed(3)} / ${X[120].toFixed(3)} (${PP.SQ.poses})`)}
return R.join(' | ')+(PP.SQ.rate?' RATE '+PP.SQ.rate.message+PP.SQ.rate.stack:'')
