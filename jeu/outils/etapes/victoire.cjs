// A man who is NOT protected plays the island alone against 59: he jumps, loots, walks by the ways of the bots, fights, stays in the circle. ESSAIS= matches at most, until one is won; then the screen of the victory as a player sees it (cz.manual off when the match ends), a picture, and back to the menu.
module.exports=async({p,say,etat,attend,pause,photo,E_})=>{const N=+(E_.ESSAIS??14);let gagne=false;/* the software card draws nothing until the end */await p.evaluate(()=>{const K=cz.composer??cz.gl;window.__r??=K.render;K.render=()=>{}});
 for(let e=1;e<=N&&!gagne;e++){await p.evaluate(()=>{cz.manual=false;window.ROB=null;cz.begin('solo')});
  if(!await attend(()=>cz.BR.G.on&&document.getElementById('charge').style.display==='none'&&/avion|chute|voile|sol/.test(cz.mode),600000)){say('PAS DE PARTIE');return}
  let r;for(let n=0;n<400;n++){r=await p.evaluate(async()=>{const s0=()=>cz.state.hits;const G=cz.BR.G,AI=cz.AI,W=cz.W,K=cz.keys,P=AI.player,B=window.ROB??={t:0,tirs:0,vu:0,but:null,ch:null,pi:0,fige:0,lx:0,lz:0,essais:new Map,hp:0,morts:0,coffres:0,min:100,err:{},tue:0,rec:0,safe:0,duels:0};
    const H=(a,b)=>Math.hypot(a,b),dir=(x,z)=>Math.atan2(-(x-P.x),-(z-P.z)),lache=()=>{for(const k in K)K[k]=0},arme=()=>G.slots?.some(s=>s);
    const va=(x,z)=>{const c=AI.way(P.x,P.z,x,z,40000);B.ch=c;B.pi=0;B.but=[x,z];return!!c};
    for(let k=0;k<300&&G.on;k++){B.t+=1/30;const s=cz.state,m=s.mode;if(G.safe>.5)B.safe++;
     if(m==='avion'){if(B.t>4&&!B.pose){/* a chest far from where the others mean to land, not too far from the line of the plane */const h=B.d0??=[P.x,P.z];if(H(P.x-h[0],P.z-h[1])>20){const L=H(P.x-h[0],P.z-h[1]),dx=(P.x-h[0])/L,dz=(P.z-h[1])/L,HO=AI.actors.filter(a=>a!==P&&a.h0).map(a=>a.h0);let best=-1e9;for(const q of cz.BR.CH.all){const w=q.p??q;if(!AI.free(AI.ix(w.x,w.z))&&AI.nearFree(w.x,w.z)<0)continue;const u=(w.x-P.x)*dx+(w.z-P.z)*dz,v=Math.abs((w.x-P.x)*-dz+(w.z-P.z)*dx);if(u<40||v>190)continue;const m=Math.min(...HO.map(o=>H(o.x-w.x,o.z-w.z))),n=cz.BR.CH.all.filter(o=>H((o.p??o).x-w.x,(o.p??o).z-w.z)<90).length,s=Math.min(m,160)+n*9-v*.25+Math.random()*25;if(s>best){best=s;B.pose=q;B.loin=m|0}}}}
      if(B.pose){const w=B.pose.p??B.pose,d=H(w.x-P.x,w.z-P.z);if(d>(B.dm??1e9)+.5||d<70)cz.press('Space');B.dm=Math.min(B.dm??1e9,d)}}
     else if(m==='chute'||m==='voile'){K.KeyW=1;let c=B.pose;if(!c){let d0=1e9;for(const q of cz.BR.CH.all){const w=q.p??q,d=H(w.x-P.x,w.z-P.z)+(cz.BR.gilt(q)?-60:0);if(d<d0&&AI.free(AI.ix(w.x,w.z))){d0=d;c=q}}B.pose=c}const w=c?.p??c;if(w){const d=H(w.x-P.x,w.z-P.z);cz.look(dir(w.x,w.z),d<25?-1.2:-.5);K.KeyW=d>4?1:0}}
     else if(m==='sol'){
      const moi={x:s.x,y:s.y,z:s.z,eye:1.6};
      if(k%3===0||!B.e?.alive){let b=null,bd=arme()?(B.t<330&&!G.duel?55:90):0;for(const a of AI.actors){if(a===P||!a.alive||a.ally||a.team===0||/avion|saut/.test(a.state))continue;const d=H(a.x-s.x,a.z-s.z);if(d<bd&&AI.sight(moi,a)){bd=d;b=a}}B.e=b;if(b)B.vu=B.t}
      const t=B.e,z=G.next??G.zone,dz=H(z.x-P.x,z.z-P.z);
      if(G.shop)cz.press('Escape');
      // plates and care
      if(k%20===0&&!t){if(G.hp<65&&G.kits>0)cz.press('Digit4');else if(G.armor<100&&G.plates>0)cz.press('Digit3')}
      if(t){const d=H(t.x-s.x,t.z-s.z),v=[(t.x-(t.rx??t.x))*30,(t.z-(t.rz??t.z))*30],tt=d/600;const h=(t.eye??1.6)*.72;cz.look(Math.atan2(-(t.x+v[0]*tt-s.x),-(t.z+v[1]*tt-s.z)),Math.atan2(t.y+h-s.y-1.6,d));t.rx=t.x;t.rz=t.z;K.M1=d>14?1:0;K.M0=k%10<7?1:0;K.ShiftLeft=0;K.KeyW=G.duel&&d>14?1:0;const c=(B.t*.8|0)%3;K.KeyA=c===1&&d<25?1:0;K.KeyD=c===2&&d<25?1:0;if(cz.state.ammo===0){cz.press('KeyR');K.M0=0}B.tirs+=K.M0;B.ch=null}
      else{K.M0=K.M1=K.KeyA=K.KeyD=0;if(cz.state.ammo<10&&k%40===0&&arme())cz.press('KeyR');
       const o=cz.state.offer??'';if(k%5===0&&(/^Ouvrir/.test(o)&&!/shop/i.test(o)&&!/porte/i.test(o)||/^Prendre/.test(o)&&(!/pareil|place/.test(o))||/^Ouvrir la porte/.test(o)&&B.fige>5)){if(/coffre|caisse/i.test(o))B.coffres++;cz.use()}
       // where to go: a chest near by while there is time, else the circle
       if(!B.ch||B.pi>=B.ch.length){let c=null,d0=arme()?(G.t<240?170:70):600;for(const q of cz.BR.CH.all){const w=q.p??q;if(q.open||(B.essais.get(q)??0)>1)continue;const d=H(w.x-P.x,w.z-P.z);if(H(w.x-z.x,w.z-z.z)>z.r*.95&&arme())continue;if(d<d0&&d>.5){d0=d;c=q}}
         if(!arme())for(const q of G.items??[])if(q.k==='arme'){const d=H(q.x-P.x,q.z-P.z);if(d<d0&&d>.5&&(B.essais.get(q)??0)<2){d0=d;c=q}}
         if(dz>z.r*.8&&arme())c=null;if(c){const w=c.p??c;B.essais.set(c,(B.essais.get(c)??0)+1);if(!va(w.x,w.z))B.ch=null}else if(dz>z.r*.55||B.t-(B.tour??0)>25){B.tour=B.t;const a=Math.random()*6.28,r=z.r*Math.random()*.4,j=AI.nearFree(z.x+Math.cos(a)*r,z.z+Math.sin(a)*r);if(j>=0)va(AI.X(j),AI.Z(j))}}
       const c=B.ch?.[B.pi];if(c){const d=H(c[0]-P.x,c[1]-P.z);cz.look(dir(c[0],c[1]),-.08);K.KeyW=1;K.ShiftLeft=1;if(d<1.1)B.pi++;if(k%15===0){const q=H(P.x-B.lx,P.z-B.lz);B.lx=P.x;B.lz=P.z;if(q<.5){B.fige++;if(B.fige%3===1)cz.press('Space');if(B.fige%4===2){K.KeyA=1}if(B.fige>9){B.ch=null;B.fige=0;B.rec++}}else B.fige=0}}else{K.KeyW=0;K.ShiftLeft=0}}
     }else if(k%30===0)B.modes=(B.modes??'')+m[0];
     if(G.dead&&!B.md)B.morts++;B.md=!!G.dead;B.min=Math.min(B.min,G.hp);
     // the match must end as for a player: the screen comes
     const seul=AI.actors.filter(a=>a.alive&&a!==P).length<=3;cz.manual=!seul;
     try{cz.tick(1/30);if(k%30===0)cz.draw(1/60,performance.now())}catch(e){const q=e.message.slice(0,90)+(e.stack??'').split('\n')[1]?.slice(0,80);B.err[q]=(B.err[q]??0)+1}
     if(k%60===0){cz.manual=true;await new Promise(r=>setTimeout(r,0))}}
    if(G.on&&cz.mode!=='mort')cz.manual=true;const L=AI.actors.filter(a=>a.alive&&a!==P);return{t:B.t|0,mode:cz.mode,on:G.on,vifs:L.length,hp:G.hp|0,pl:G.armor|0,arme:G.slots?.map(s=>s?cz.arms[s.a]?.n:0),k:G.kills,morts:B.morts,dead:G.dead>1e8?'fini':+!!G.dead,tirs:B.tirs|0,coffres:B.coffres,rec:B.rec,safe:B.safe,loin:B.loin,touche:s0(),why:G.why,par:G.killer?.name??G.killer,min:B.min|0,res:G.result,x:P.x|0,z:P.z|0,err:B.err}});
   if(n%12===0||!r.on)say('essai',e,JSON.stringify(r).slice(0,520));if(!r.on||r.dead==='fini'||r.t>1100)break}
  gagne=!!r.res?.won;say('ESSAI',e,gagne?'GAGNÉ':'perdu',JSON.stringify(r).slice(0,600));
  if(!gagne){await p.evaluate(()=>{for(const k in cz.keys)cz.keys[k]=0;cz.manual=true;if(cz.BR.G.on)cz.BR.quit?.()});await pause(2500)}}
 if(!gagne){say('AUCUNE VICTOIRE');return}
 await p.evaluate(()=>{for(const k in cz.keys)cz.keys[k]=0;(cz.composer??cz.gl).render=window.__r;cz.manual=false});for(let i=0;i<4;i++){await pause(9000);await photo('victoire'+i);say('écran',i,await p.evaluate(()=>cz.mode+' | '+document.body.innerText.replace(/\s+/g,' ').slice(0,260)))}
 await p.keyboard.press('Space');await pause(3000);const b=await p.evaluate(()=>[...document.querySelectorAll('button,[data-a],[role=button]')].filter(e=>e.offsetWidth>0).map(e=>e.textContent.trim().slice(0,30)).filter(Boolean).slice(0,14));say('boutons',JSON.stringify(b));
 await p.evaluate(()=>{const e=[...document.querySelectorAll('button,[data-a],[role=button]')].filter(e=>e.offsetWidth>0).find(e=>/menu|quitter|continuer|retour/i.test(e.textContent));e?.click()});await pause(6000);await photo('apres_victoire');say('après',await p.evaluate(()=>cz.mode+' '+cz.BR.G.on+' | '+document.body.innerText.replace(/\s+/g,' ').slice(0,200)))};
