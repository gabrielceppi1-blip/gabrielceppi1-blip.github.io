// No vest anywhere: the ground, every chest, parcels, bodies, all the shops; three plates from the first second; what the screen says.
const zz=ms=>new Promise(r=>setTimeout(r,ms)),B=cz.BR,G=B.G,AI=cz.AI,W=cz.W,out=[],$=i=>document.getElementById(i),kinds=()=>{const n={};for(const i of G.items)n[i.k]=(n[i.k]??0)+1;return n},txt=e=>(e?.innerText||e?.textContent||'').replace(/\s+/g,' ').trim();
if(G.on)B.quit();await zz(400);calm(0);cz.begin('solo');for(let i=0;i<150&&!G.on;i++)await zz(300);for(let i=0;i<60&&$('charge').style.display!=='none';i++)await zz(300);await zz(500);calm(1);
out.push('départ : armure '+G.armor+' plaques en poche '+G.plates+' vest='+G.vest+' sac='+G.sac+' au sol '+JSON.stringify(kinds()));
// on the ground, near a shop, nobody around
const s=W.PL.shops[0],j=AI.nearFree(s[0]+3,-s[1]+3),x=AI.X(j),z=AI.Z(j);cz.go(x,W.floor(x,z,60),z);for(let i=AI.actors.length;i--;)if(AI.actors[i].alive&&i>8)AI.actors.splice(i,1);G.safe=1e6;G.items.length=0;go(1);
const lis=()=>({barres:[0,1,2].map(i=>[$('p'+i).style.width,$('p'+i).className,$('p'+i).parentNode.style.visibility].join('|')).join('  '),objets:txt($('objets')),niveaux:txt($('niveaux')),attente:$('attente').style.display+' '+txt($('t_attente'))});
out.push('écran au départ '+JSON.stringify(lis()));
G.plates=3;cz.keys.Digit3=1;cz.press('Digit3');cz.keys.KeyW=1;const suite=[];let t=0;for(let i=0;i<10;i++){go(.45,30);t+=.45;suite.push(t.toFixed(2)+'s armure '+G.armor+' v '+Math.hypot(cz.speed.x,cz.speed.z).toFixed(1)+' ['+[0,1,2].map(i=>parseFloat($('p'+i).style.width||0).toFixed(0)+($('p'+i).className?'*':'')).join(' ')+'] '+txt($('t_attente')))}cz.keys.Digit3=0;cz.keys.KeyW=0;out.push('3 plaques en gardant la touche : \n  '+suite.join('\n  '));
cz.press('Digit3');out.push('une de trop : '+txt($('journal').firstChild));G.plates=0;G.armor=0;cz.press('Digit3');out.push('sans plaque : '+txt($('journal').firstChild));
// a shot at him while he does it, then he fires himself
G.plates=2;G.armor=0;G.safe=0;cz.press('Digit3');go(.4);B.hurt(5,'essai',false,{name:'x',x:x+5,y:0,z,remote:1});out.push('touché pendant la pose : occupé '+!!G.busy+' armure '+G.armor);go(1.1);out.push('  puis armure '+G.armor);cz.press('Digit3');go(.3);const b0=!!G.busy;cz.keys.M0=1;go(.07);out.push('tir pendant la pose : avant '+b0+', après '+!!G.busy);const am=cz.arm.ammo;go(.6);out.push('  arme '+cz.arm.n+' balles '+am+' vers '+cz.arm.ammo);cz.keys.M0=0;G.safe=1e6;
// the bag
for(const lv of[2,3]){B.drop({k:'sac',lv,n:1},cz.body.start.x,cz.body.start.y-.3,cz.body.start.z);go(.3);out.push('sac '+lv+' : '+txt($('annonce'))+' // '+txt($('niveaux'))+' // '+txt($('objets')));G.items.length=0}
// every chest
let n=0;const vu={};for(const q of B.CH.all.slice()){if(q.open)continue;G.items.length=0;B.unlock(q);for(const i of G.items)vu[i.k]=(vu[i.k]??0)+1;n++}out.push(n+' coffres : '+JSON.stringify(vu)+' plaques par coffre '+((vu.plaque??0)/n).toFixed(2));
const co={};for(let i=0;i<40;i++){G.items.length=0;B.unlock({parcel:true,p:{x,y:W.floor(x,z,60),z},own:i%2===1});for(const i of G.items)co[i.k+(i.k==='sac'?i.lv:'')]=(co[i.k+(i.k==='sac'?i.lv:'')]??0)+1}out.push('40 colis : '+JSON.stringify(co));G.items.length=0;
// the shops
let bad=0,noms=new Set;for(const s of W.PL.shops){B.shop(s);for(let k=0;k<2;k++){const e=$('shop');for(const b of e.querySelectorAll('.case b'))noms.add(txt(b));if(/gilet/i.test(e.innerHTML))bad++;B.MK.turn(1)}B.shop(null)}out.push(W.PL.shops.length+' shops, gilet '+bad+' fois : '+[...noms].join(', '));
B.shop(W.PL.shops[0]);const im=[...$('shop').querySelectorAll('.case')].find(b=>/Protection/.test(b.innerText));out.push('case : '+txt(im)+' image '+(im?.querySelector('img')?.src.length??0));
G.cash=800;G.armor=20;G.plates=0;G.sac=1;out.push('achat Protection complète '+B.buy('gilet')+' : armure '+G.armor+' plaques '+G.plates+' argent '+G.cash);B.shop(null);
// all the words of the page
out.push('mot gilet dans la page : '+(document.body.innerText.match(/gilet/gi)??[]).length);
G.safe=0;B.quit();return out.join('\n')
