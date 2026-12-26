// the time of a crowd: the processor (skeletons) and the drawing by the software card. The same people, the same places.
const {PP,T,S,cam,gl,acteur}=cz_,R=[];gl.setSize(960,540,false);cam.aspect=960/540;cam.fov=60;cam.position.set(0,1.7,0);cam.lookAt(0,1.2,-10);cam.updateProjectionMatrix();cam.updateMatrixWorld();
for(const N of[18,60]){const L=[];for(let i=0;i<N;i++){const d=3+i*(N===18?1.0:1.9),s=((i*37)%17/17-.5)*d*.75;const a=acteur({k:A.k[i%A.k.length],arm:'M4A1',clip:i%3?'marche':'vise',v:i%3?1.4:0,id:i});a.x=s;a.z=-d;a.t=i/N;L.push(a)}
 let sq=0,de=0,n=0;const px=new Uint8Array(4),g=gl.getContext();for(let f=0;f<A.f;f++){for(const a of L)PP.step(a,1/30);const t0=performance.now();PP.draw(L,cam);const t1=performance.now();gl.render(S,cam);g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,px);const t2=performance.now();if(f>=(A.d??4)){sq+=t1-t0;de+=t2-t1;n++}}
 R.push(`${N} personnes : preparation ${(sq/n).toFixed(2)} ms (${(sq/n/N).toFixed(3)} par personne), dessin ${(de/n).toFixed(0)} ms, triangles ${gl.info.render.triangles}`)}
return A.nom+'\n'+R.join('\n')+(PP.SQ.rate?' RATE '+PP.SQ.rate.message:'')
