// De VRAIES touches (page.keyboard, molette) dans une vraie partie, comme un joueur : chaque appui doit faire son effet et ne casser rien (30 déc. : le programme allégé plantait à chaque touche, aucun essai ne le voyait).
module.exports=async({p,say,attend,E_})=>{const er=[];p.on('pageerror',e=>er.push(String(e.message).slice(0,160)));
 await p.evaluate(()=>{const K=cz.composer;window.__r??=K.render;K.render=()=>{}});await p.evaluate(m=>cz.begin(m),E_.MODE_CLAVIER||'solo');
 if(!await attend(()=>cz.BR.G.on&&document.getElementById('charge').style.display==='none'&&cz.mode==='avion',300000)){say('PAS D AVION',await p.evaluate(()=>cz.mode));return}
 const etat=()=>p.evaluate(()=>({mode:cz.mode,carte:document.getElementById('carte')?.className,shop:!!cz.BR.G.shop,arme:cz.BR.G.slot??cz.BR.G.sel??null,reperes:cz.BR.RJ?.L?.length,menu:document.body.className}));
 const tape=async(k,ms=60)=>{await p.keyboard.down(k);await new Promise(r=>setTimeout(r,ms));await p.keyboard.up(k);await new Promise(r=>setTimeout(r,250))};
 await p.evaluate(()=>{cz.manual=true;const pas=n=>{for(let i=0;i<n&&cz.BR.G.on;i++)cz.tick(1/30)};pas(300);cz.manual=false});
 await tape('Space');await new Promise(r=>setTimeout(r,1500));const saut=(await etat()).mode;say('ESPACE dans l avion',saut);
 await p.evaluate(()=>{cz.manual=true;for(let k=0;k<3000&&cz.mode!=='sol'&&cz.BR.G.on;k++)cz.tick(1/30);const G=cz.BR.G;G.safe=9999;G.money=9000;cz.manual=false;const c=document.querySelector('canvas');c?.requestPointerLock?.()});say('au sol',JSON.stringify(await etat()));
 const O={};for(const k of['KeyR','KeyE','KeyF','KeyG','KeyX','KeyC','KeyV','KeyB','KeyT','KeyH','Digit1','Digit2','Digit3','Digit4','Digit5','KeyQ','KeyA','KeyD','KeyS','Tab','ControlLeft','ShiftLeft','Space']){const n=er.length;await tape(k);if(er.length>n)O[k]=er[er.length-1]}
 {const n=er.length;await tape('KeyM');const a=await etat();await tape('KeyM');const b=await etat();say('M : carte',JSON.stringify([a.carte,b.carte,er.length-n]))}
 {const n=er.length;await tape('KeyZ');const a=await etat();say('Z : repere',JSON.stringify([a.reperes,er.length-n]))}
 {const n=er.length;await p.mouse.move(400,200);await p.mouse.down({button:'middle'});await p.mouse.up({button:'middle'});await p.mouse.wheel(0,120);await p.mouse.down();await p.mouse.up();await p.mouse.down({button:'right'});await p.mouse.up({button:'right'});await new Promise(r=>setTimeout(r,400));say('souris',JSON.stringify([(await etat()).reperes,er.length-n]))}
 {const x=await p.evaluate(()=>{const s=cz.body.start;return[s.x,s.z]});await p.keyboard.down('KeyW');await new Promise(r=>setTimeout(r,2500));await p.keyboard.up('KeyW');const y=await p.evaluate(()=>{const s=cz.body.start;return[s.x,s.z]});say('avance',Math.hypot(x[0]-y[0],x[1]-y[1]).toFixed(1)+' m')}
 {const n=er.length;await tape('Escape');const a=await etat();await new Promise(r=>setTimeout(r,600));await tape('Escape');say('ECHAP',JSON.stringify([a.menu,(await etat()).menu,er.length-n]))}
 say('TOUCHES',JSON.stringify({ratees:O,erreurs:er.length,er:er.slice(0,4),encore:await p.evaluate(()=>cz.BR.G.on)}))};
