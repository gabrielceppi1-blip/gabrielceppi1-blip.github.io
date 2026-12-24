if(P.z&&!P.z.isClosed())await P.z.context().close();
await Promise.all(T.map(n=>page(n)));log('pages prêtes');await ligne({min:40,max:150,trou:.1,duree:.5});
/** What the other one gets, second after second (true time). */
const suit=async(n,sec,titre)=>{let av='';const t0=Date.now();for(let i=0;i<sec*2;i++){const e=await lire(n),s=typeof e==='string'?e:JSON.stringify({on:e.on,mode:e.mode,net:e.net,amis:e.amis.map(a=>a.slice(0,3)),man:e.man,mort:e.mort,morts:e.morts,reste:e.reste,menu:e.menu.slice(0,40),ecran:e.ecran.slice(0,90),salle:e.salle,msg:e.msg.slice(0,60)});if(s!==av){log('   ',titre,'+'+((Date.now()-t0)/1000).toFixed(1)+'s',s);av=s}await sleep(500)}};
const tue=n=>ev(n,()=>{GG.safe=0;GG.revive=0;cz.BR.hurt(1e4,'essai',true,cz.AI.actors.find(a=>a.team==='z')??{name:'un zombie',x:0,z:0})});
const pret=async(h='a')=>{if(!await partie('survie','ligne',h))return false;await ev(h,()=>{SVV.wait=.5});await avance(8,T,'GG.safe=9;GG.hp=100');log('en jeu',await deux());return true};
// 1. The story: the guest leaves by the menu, then the host falls
for(const h of['a','b']){const g=h==='a'?'b':'a';if(!await pret(h))continue;
 log('=== hôte '+h+' ; l’invité '+g+' met la pause et quitte, l’hôte tombe');await ev(g,()=>{cz.free=false;cz.show(false)});await sleep(700);log('  pause',await lire(g));await ev(g,()=>cz.quit());await sleep(1200);log('  l’hôte',await lire(h),'l’invité',await lire(g));await tue(h);await suit(h,9,'hôte');await ev(g,()=>{cz.free=true});erreurs()}
// 2. The host falls first, the guest leaves then
if(await pret('a')){log('=== l’hôte est tombé et regarde ; l’invité quitte');await tue('a');await sleep(3000);log('  avant',await deux());await ev('b',()=>cz.quit());await suit('a',8,'hôte');erreurs()}
// 3. The guest falls first, the host leaves
if(await pret('a')){log('=== l’invité est tombé et regarde ; l’hôte quitte');await tue('b');await sleep(3000);log('  avant',await deux());await ev('a',()=>cz.quit());await suit('b',6,'invité');erreurs()}
// 4. Both fall
if(await pret('a')){log('=== les deux tombent');await tue('b');await sleep(1500);await tue('a');await suit('a',8,'hôte');log('  invité',await lire('b'));erreurs()}
await ferme();return out.join('\n')
