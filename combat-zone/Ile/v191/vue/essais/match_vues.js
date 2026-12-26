// Pictures of a true match: the bots as they live, seen from close. ARG {m, carte, n, dossier}
const out=[],fs=process.getBuiltinModule('fs'),D='/tmp/claude-0/s/676820219990/scratchpad/v191/vue/vues/'+ARG.d;fs.mkdirSync(D,{recursive:true});const p=P.a;
await p.evaluate(async([m,k])=>{const zz=ms=>new Promise(r=>setTimeout(r,ms));if(cz.BR.G.on)cz.BR.quit();await zz(300);calm(0);cz.begin(m,undefined,k||undefined);for(let i=0;i<900;i++){await zz(200);if((cz.BR.G.on||cz.mode==='sol')&&document.getElementById('charge').style.display==='none')break}calm(1);cz.show(true);const V=cz.BR.AM?.V;for(let i=0;i<400&&V?.on&&V.phase!=='jeu';i++)cz.tick(1/30)},[ARG.m,ARG.carte]);
for(let s=0;s<(ARG.n??4);s++){const q=await p.evaluate(async([s])=>{const W=cz.W,AI=cz.AI,G=cz.BR.G;for(let i=0;i<30*(s?4:7);i++){G.safe=9;G.hp=100;cz.tick(1/30);if(i%60===0)await new Promise(r=>setTimeout(r,0))}
 const L=AI.actors.filter(a=>a.alive&&!a.hidden&&a.arm);if(!L.length)return null;const P0=AI.player;let best=null,bs=-1e9;for(const a of L){const n=L.filter(b=>b!==a&&Math.hypot(b.x-a.x,b.z-a.z)<14).length,u=[a.target?3:0,a.v>4?2:0,/femme|banquise|eclipse/.test(a.kind)&&s%2?4:0,a.vu2?-9:0].reduce((x,y)=>x+y,n);if(u>bs){bs=u;best=a}}best.vu2=1;
 const a=best,y0=a.y,g=a.yaw+(s%2?.75:-.65),d=2.7,x=a.x-Math.sin(g)*d,z=a.z-Math.cos(g)*d,y=Math.max(W.terrain(x,z)+.5,y0+1.45);
 // the bodies near the camera get their skeleton
 const c=cz.camera;const v=[x,y,z,a.x,y0+1.2,a.z,48];return{v,k:a.kind,arme:a.arm?.n,clip:a.clip,v_:+(a.v||0).toFixed(1),etat:a.state}},[s]);if(!q){out.push('personne');continue}
 const t=Date.now();await photo(p,D+'/m'+s+'.jpg',{vue:q.v,q:88});out.push('m'+s+' '+q.k+' '+q.arme+' '+q.clip+' '+q.v_+' m/s '+q.etat+' '+((Date.now()-t)/1000).toFixed(0)+' s')}
return out.join('\n')
