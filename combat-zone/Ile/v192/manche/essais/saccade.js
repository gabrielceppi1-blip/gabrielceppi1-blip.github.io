await pages();for(const n of T)await ev(n,OEIL);const LI={min:40,max:150,trou:.1,duree:.5};
const court=(t,r)=>{const v=r.vu;log(t,'images/s',r.images_s,'image ms',r.image_ms,'ms/image',r.ms_par_image,'reçus/s',r.recus_s,'Ko/s',r.ko_s,'gros',r.plus_gros,'envoyés/s',r.envoyes_s,r.env_ko_s+' Ko/s','file',Math.round(r.file));for(const k in v)log('      ',k,'corps',v[k].corps,'figé',v[k].fige,'saut',v[k].saut,'recul',v[k].recul,'écart',v[k].ecart,'pire',v[k].pire_m+' m')};
if(await partie('survie','ligne','a')){log('mém',await memoire());
 for(const n of A_MANCHES){await manche('a',n);await cours(T,1);await avance(3,T,'GG.safe=9;GG.hp=100');for(const[nom,l]of[['bonne ligne',{min:0,max:0,trou:0}],['mauvaise ligne',LI]]){await ligne(l);await sleep(2500);const r=await Promise.all(T.map(n=>ev(n,()=>oeil(8))));log('=== manche '+n+' '+nom);court('  hôte  ',r[0]);court('  invité',r[1]);if(l.max)log('   sortes (nombre/s, Ko/s) invité',r[1].par,'hôte',r[0].par)}await stop();erreurs()}
 log('mém',await memoire());
 // alone, the same round
 await ev('b',()=>{cz.free=true;cz.quit()});await sleep(800);await manche('a',A_MANCHES[0]);await cours(['a'],1);await avance(3,['a'],'GG.safe=9;GG.hp=100');await sleep(1500);const r=await ev('a',()=>oeil(8));log('=== SEUL manche '+A_MANCHES[0]);court('  seul  ',r);await stop(['a']);erreurs()}
log('TOUT EST FAIT');if(!GARDE)await ferme();return 'fini'
