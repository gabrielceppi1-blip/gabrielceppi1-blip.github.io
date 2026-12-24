// (a) during the countdown, all the keys pressed: how far the body and the picture go; then at GO. A: {m:[modes]}
const zz=ms=>new Promise(r=>setTimeout(r,ms)),B=cz.BR,G=B.G,out=[],hy=Math.hypot;
async function part(m){if(G.on)B.quit();await zz(250);calm(0);cz.free=true;cz.begin(m,undefined,A.k?.[m]);let ok=false;for(let i=0;i<260;i++){await zz(120);if(G.on&&document.getElementById('charge').style.display==='none'){ok=true;break}}calm(1);return ok}
function essai(nom){const V=B.AM.V,b=cz.body.start,K=cz.keys;let x0=b.x,z0=b.z,dep=0,cam=0,bond=0,t=0,g=0,mx=0;const w0=V.wait,am=cz.arm.ammo,n0=G.nades,bots=cz.AI.actors.map(a=>[a,a.x,a.z,a.hp,a.ammo]);
 for(let i=0;i<8;i++){cz.tick(1/60);t+=1/60;}x0=b.x;z0=b.z;cz.draw(1/60,N_+=16);let c0=cz.camera.position.clone(),cy=c0.clone();Object.assign(K,{KeyW:1,Space:1,ShiftLeft:1,M0:1});
 while(V.phase==='pret'&&t<14){cz.tick(1/60);t+=1/60;mx=Math.max(mx,hy(b.x-x0,b.z-z0));cz.draw(1/60,N_+=16);const c=cz.camera.position;bond=Math.max(bond,hy(c.x-cy.x,c.y-cy.y,c.z-cy.z));cam=Math.max(cam,hy(c.x-c0.x,c.z-c0.z));cy=c.clone();if(!g&&t>.5){g=1;cz.press('KeyG');cz.press('Digit6');cz.press('Digit2')}}
 let bb=0,tir=0;for(const[a,x,z,h,q]of bots)if(!a.remote){bb=Math.max(bb,hy(a.x-x,a.z-z));if(a.hp!==h||a.ammo!==q)tir++}
 const y0=b.y,x1=b.x,z1=b.z,tG=t,fin=V.phase;K.Space=0;let d1=0,ph=0;for(let i=0;i<60;i++){cz.tick(1/60);if(i===11)d1=hy(b.x-x1,b.z-z1)}
 out.push(`${nom} : attente ${w0.toFixed(1)} s, tenu ${tG.toFixed(1)} s, corps ${(mx*100).toFixed(1)} cm, image ${(cam*100).toFixed(1)} cm, plus grand bond ${(bond*100).toFixed(1)} cm, balles ${am}->${cz.arm.ammo} (arme ${cz.arm.n}), grenades ${n0}->${G.nades}, bots bougés ${bb.toFixed(2)} m tirs ${tir} | après ${fin} : 0,2 s ${d1.toFixed(2)} m, 1 s ${hy(b.x-x1,b.z-z1).toFixed(2)} m`);for(const k in K)K[k]=0}
for(const m of A.m){try{if(!await part(m)){out.push(m+' ne part pas');continue}const V=B.AM.V;essai(m+' manche '+(V.round||1));
 if(/rd|esc|tournoi/.test(m)){/* the next round */for(let i=0;i<60*20&&V.phase==='jeu';i++){G.safe=9;for(const a of cz.AI.actors)if(a.alive&&a.team!==0&&i%30===0)cz.AI.damage(a,999,cz.AI.player);cz.tick(1/60)}G.safe=0;const p=V.phase;for(let i=0;i<60*20&&V.phase!=='pret';i++)cz.tick(1/60);if(V.phase==='pret')essai(m+' manche '+V.round+' (après '+p+')');else out.push(m+' : pas de 2e manche, phase '+V.phase)}
}catch(e){out.push(m+' ERREUR '+e.message+' '+(e.stack??'').split('\n')[1])}}
if(G.on)B.quit();return out.join('\n')
