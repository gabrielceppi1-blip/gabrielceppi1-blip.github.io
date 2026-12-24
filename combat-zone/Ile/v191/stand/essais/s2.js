// The range by script: aim, shoot, count; class, plates; back to the same page; then a normal match.
const zz=ms=>new Promise(r=>setTimeout(r,ms)),out=[],SD=cz.SD,Z=SD.Z,T=cz.T;const argent=JSON.stringify([cz.C.a.argent,cz.C.a.xp,cz.C.a.stats,cz.C.a.armes,cz.C.a.passe,cz.C.a.defis]);
cz.MENU.go('arsenal',{sous:'',gun:'M4A1',place:''});const page0=[cz.MENU.onglet,document.querySelector('#menu').innerHTML.length,cz.MENU.where];
const bt=[...document.querySelectorAll('#menu [data-gun]')];out.push('bouton : '+(bt[0]?.innerText??'AUCUN'));const t0=performance.now();bt[0]?.click();out.push('entrée '+Math.round(performance.now()-t0)+' ms, arme '+cz.arm.n);cz.show(true);
const pas=(s,f)=>{for(let i=0;i<s*60;i++){f?.(i);cz.tick(1/60);if(i%3===0)cz.draw(1/60,N_+=50)}};
const vise=(x,y,z)=>{const p=cz.body.start,e={x:p.x,y:p.y-.28+1.68,z:p.z},dx=x-e.x,dy=5+y-e.y,dz=z-e.z;cz.look(Math.atan2(-dx,-dz),Math.atan2(dy,Math.hypot(dx,dz)))};
const etat=()=>document.getElementById('sd_n').innerText.replace(/\n+/g,' | ');
pas(1.2);out.push('corps '+cz.body.start.toArray().map(v=>v.toFixed(2))+' sol '+cz.state.ground);
const tire=(s,x,y,z)=>{cz.keys.M2=1;pas(.5,()=>vise(x(),y,z));cz.keys.M0=1;pas(s,()=>vise(x(),y,z));cz.keys.M0=0;cz.keys.M2=0;pas(.1)};
// 1. a dummy at 10 m, no plate
const g=SD.gens;tire(.7,()=>g[0].a.x,1.2,-10);out.push('A mannequin 10 m sans plaque : '+etat());const vivant=g[0].a.alive;pas(1);out.push('  tombé '+(!vivant)+' ; après 1 s '+g[0].a.alive);pas(1.3);out.push('  après 2,3 s debout '+g[0].a.alive+' vie '+g[0].a.hp+' y '+(g[0].a.y-5).toFixed(2));
// 2. three plates
SD.zero(1);cz.press('KeyV');cz.press('KeyV');cz.press('KeyV');cz.press('KeyR');pas(3.2);tire(1.6,()=>g[0].a.x,1.2,-10);out.push('B avec 3 plaques : '+etat());pas(3);
// 3. head at 25 m, moving
SD.zero(1);for(let i=0;i<1;i++)cz.press('KeyV');cz.press('KeyG');cz.press('KeyR');pas(3.2);const x0=g[1].a.x;pas(1);out.push('C bouge de '+(g[1].a.x-x0).toFixed(2)+' m en 1 s, geste '+g[1].a.clip);cz.keys.M2=1;pas(.6);let q=0;for(let k=0;k<6&&g[1].a.alive;k++){vise(g[1].a.x,1.66,-25);cz.draw(1/60,N_+=16);vise(g[1].a.x,1.66,-25);cz.draw(1/60,N_+=16);cz.keys.M0=1;pas(.034);cz.keys.M0=0;pas(.25)}cz.keys.M2=0;out.push('  tête à 25 m : '+etat());cz.press('KeyG');pas(3);
// 4. paper
SD.zero(1);cz.press('KeyR');pas(3);out.push('D offre '+(cz.state.offer??'-'));cz.use();pas(6);out.push('  papier à '+SD.salle.lignes[2].d.toFixed(1)+' m');for(let k=0;k<5;k++){cz.keys.M2=1;pas(.5);vise(0,1.47,-SD.salle.lignes[2].d);cz.keys.M0=1;pas(.04);cz.keys.M0=0;pas(.3)}cz.keys.M2=0;out.push('  papier : '+etat()+' trous '+SD.salle.lignes[2].trous);
// 5. steel plates
SD.zero(1);pas(.3);const p=SD.salle.plaques;for(let k=0;k<3;k++){cz.keys.M2=1;pas(.5);vise(p[k].x,p[k].y,p[k].z);cz.keys.M0=1;pas(.04);cz.keys.M0=0;pas(.15)}cz.keys.M2=0;out.push('E plaques d’acier : '+etat()+' à terre '+p.filter(p=>p.bas).length);pas(3.6);out.push('  relevées '+p.filter(p=>!p.bas&&p.a===0).length+' sur '+p.length);
// 6. a floor full of nothing: ammunition, second weapon
const a0=cz.arm.ammo;cz.press('Digit2');pas(1);out.push('F arme 2 : '+cz.arm.n+', arme 1 avait '+a0+' balles');cz.keys.M0=1;pas(.1);cz.keys.M0=0;cz.press('Digit1');pas(1);
// 7. menu of Escape
cz.free=false;cz.show(false);cz.free=true;out.push('G menu : '+cz.MENU.onglet+' | '+[...document.querySelectorAll('#menu button')].map(b=>b.innerText.replace(/\n/g,' ')).join(' / '));
const clique=s=>{const b=document.querySelector('#menu '+s);if(!b)return out.push('  ABSENT '+s);b.click()};clique('[data-std="vue:cibles"]');out.push('  cibles : '+[...document.querySelectorAll('#menu button')].map(b=>b.innerText).join(' / '));clique('[data-std="plaques:2"]');clique('[data-std="dist:50"]');dispatchEvent(new KeyboardEvent('keydown',{code:'Escape'}));out.push('  après Échap : '+cz.MENU.onglet+' '+!!document.querySelector('#menu [data-std="vue:classes"]')+' plaques '+SD.R.plaques);
clique('[data-std="vue:classes"]');out.push('  classes : '+document.querySelectorAll('#menu .sd-cl').length);const k=2,cl=cz.C.a.classes[k];clique('[data-std="classe:2"]');cz.show(true);pas(1);out.push('  classe '+cl.nom+' ('+cl.armes+') en main : '+cz.arm.n+' accessoires '+JSON.stringify(cz.arm.set??cz.arm.pris??'?').slice(0,120));
// 8. out
cz.free=false;cz.show(false);cz.free=true;clique('[data-quit="1"]');const page1=[cz.MENU.onglet,document.querySelector('#menu').innerHTML.length,cz.MENU.where];out.push('H retour : '+page0+' puis '+page1+' stand '+SD.on+' ici '+cz.W.here?.id);
out.push('I compte intact : '+(argent===JSON.stringify([cz.C.a.argent,cz.C.a.xp,cz.C.a.stats,cz.C.a.armes,cz.C.a.passe,cz.C.a.defis])));
return out.join('\n')
