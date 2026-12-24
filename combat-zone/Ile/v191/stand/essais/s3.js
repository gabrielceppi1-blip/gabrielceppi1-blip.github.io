// After the range: normal matches, the right weapons, no error; then the range again from a small map.
const zz=ms=>new Promise(r=>setTimeout(r,ms)),out=[],SD=cz.SD;const attend=async(f,s=60)=>{const t=performance.now();while(!f()&&performance.now()-t<s*1000)await zz(150);return Math.round(performance.now()-t)};
const pas=(s,f)=>{for(let i=0;i<s*30;i++){f?.(i);cz.tick(1/30);if(i%3===0)cz.draw(1/60,N_+=50)}};
const ici=()=>`mode ${cz.mode} lieu ${cz.W.here?.id??'île'} arme ${cz.arm.n} partie ${cz.BR.G.on} arène ${cz.BR.G.arene} acteurs ${cz.AI.actors.length} mer ${cz.W.sea.visible} ciel ${cz.scene.userData.dome.visible} classe corps « ${document.body.className} » lumières ${(()=>{let n=0;cz.scene.traverseVisible(o=>n+=o.isLight?1:0);return n})()}`;
const env0=cz.scene.environment?.uuid;out.push('avant : '+ici());
cz.begin('sol',cz.arms.findIndex(a=>a.n==='MP5'));cz.show(true);pas(1);out.push('stand : '+ici());cz.quit();out.push('dehors : '+ici()+' env '+(cz.scene.environment?.uuid===env0));
calm(0);cz.begin('mme',undefined,'hameau');let ms=await attend(()=>cz.BR.G.on&&document.getElementById('charge').style.display==='none');calm(1);cz.show(true);pas(6);out.push('mme ('+ms+' ms) : '+ici()+' classe '+cz.C.a.classe);cz.BR.quit();await zz(300);
calm(0);cz.begin('sol',cz.arms.findIndex(a=>a.n==='M870'));calm(1);cz.show(true);pas(1);out.push('stand depuis la petite map : '+ici()+' sol '+cz.state.ground+' y '+cz.state.y.toFixed(2));cz.quit();
calm(0);cz.begin('solo');ms=await attend(()=>cz.BR.G.on);calm(1);cz.show(true);pas(3);out.push('solo ('+ms+' ms) : '+ici()+' cars '+cz.cars.length+' cibles '+cz.targets.length);cz.press('Space');pas(4);out.push('  saut : '+cz.mode);cz.BR.quit();await zz(300);
calm(0);cz.begin('survie',undefined,'ligne');ms=await attend(()=>cz.BR.G.on&&document.getElementById('charge').style.display==='none');calm(1);cz.show(true);pas(3);out.push('zombies ('+ms+' ms) : '+ici());cz.BR.quit();
return out.join('\n')
