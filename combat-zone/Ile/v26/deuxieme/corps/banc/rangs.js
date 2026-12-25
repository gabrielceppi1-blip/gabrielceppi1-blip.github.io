// the columns of the bones of a few people, to compare two versions of the code: {rangs.json}
const {PP,T,S,cam,acteur}=cz_;Math.random=()=>.5;cam.aspect=16/9;cam.fov=60;cam.position.set(0,1.7,0);cam.lookAt(0,1.2,-10);cam.updateProjectionMatrix();cam.updateMatrixWorld();const L=[],O={};let i=0;
for(const d of[3,5.5,9,16])for(const[clip,arm]of[['vise','M4A1'],['marche','AK-47'],['recharge','M4A1'],['mort1','M4A1']]){const a=acteur({k:i%2?'soldat2':'femme',arm,clip,v:clip==='marche'?1.4:0,id:i});a.x=((i%4)-1.5)*d*.25;a.z=-d;a.t=.1;a.nom=clip+' '+d;L.push(a);i++}
for(let f=0;f<41;f++){for(const a of L)PP.step(a,1/30);PP.draw(L,cam)}const t=PP.SQ.tex.image,D=t.data,W=t.width*4;for(const a of L)O[a.nom+' M'+a.sqM]=Array.from(D.subarray(a.sqS*W,a.sqS*W+W)).map(v=>+v.toFixed(5));
return JSON.stringify(O)
