await pages();
// 1. Escape and « quitter » while the map is still opening
for(const h of['a','b']){const g=h==='a'?'b':'a';log('=== '+g+' (invité) quitte PENDANT LE CHARGEMENT, hôte '+h);
 for(const n of T)await ev(n,()=>{if(cz.BR.G.on)cz.quit();cz.NET.quitterSalon()});await sleep(500);await ev(h,async()=>{await cz.NET.creer({mode:'survie',carte:'valbrune'})});const code=await ev(h,()=>cz.NET.room.code);await ev(g,c=>cz.NET.rejoindre(c),code);
 // slow opening for the guest: he leaves in the middle
 await ev(g,()=>{window.QUITTE=0;const f=cz.NET.onRoom(r=>{if(r.etat==='partie'){f();window.QUITTE='net '+cz.NET.on+' partie '+GG.on;cz.free=false;cz.show(false);cz.quit();window.QUITTE+=' puis net '+cz.NET.on}})});
 for(const n of T)await ev(n,()=>cz.NET.pret(true));const t0=Date.now();for(let i=0;i<120&&!(await lire(h)).on;i++)await sleep(500);log('  hôte en jeu après '+((Date.now()-t0)/1000).toFixed(0)+' s','a quitté:',await ev(g,()=>window.QUITTE),'invité',vu(await lire(g)));log('  hôte',vu(await lire(h)));await sleep(1500);await tue(h);await suit(h,20,'hôte tombé');log('  invité',vu(await lire(g)));await ev(g,()=>{cz.free=true;0});erreurs()}
// 2. The loop of the guest is broken, the host falls
if(log('mém',await memoire())||await pret('a')){log('=== la boucle de l’invité est en panne (le lien vit) ; l’hôte tombe');await casse('b');await sleep(800);await tue('a');await suit('a',20,'hôte');await casse('b','');ERR.b=[];erreurs()}
if(await pret('a')){log('=== la boucle de l’hôte est en panne ; l’invité tombe');await casse('a');await sleep(800);await tue('b');await suit('b',20,'invité');await casse('a','');ERR.a=[];erreurs()}
// 3. The line is cut for good, no word
if(await pret('a')){log('=== ligne coupée pour de bon ; l’hôte tombe');await ligne({coupe:true});await sleep(500);await tue('a');await suit('a',30,'hôte');log('  invité',vu(await lire('b')));await suit('b',10,'invité');await ligne({coupe:false,file:[]});erreurs()}
log('TOUT EST FAIT');if(!GARDE)await ferme();return 'fini'
