// The public events of the Battle Royale (30 Dec.): one or two in a match, drawn at random, told to everybody 15 s before. One table; nothing runs and nothing is looked at while none is on.
/** k: its name in the code; T: seconds it lasts; dit: the banner before and during; lance: what is called out when it begins. What each one does is in FAIT, below. */
export const TABLE=[
 {k:'soldes',t:'Soldes',T:75,dit:'−50 % dans tous les shops',lance:'SOLDES : tous les shops à −50 %'},
 {k:'reassort',t:'Réassort',T:8,dit:'Les coffres ouverts se remplissent',lance:'RÉASSORT : les coffres sont pleins, en mieux'},
 {k:'convoi',t:'Convoi d’or',T:120,dit:'Trois caisses dorées',lance:'CONVOI D’OR : trois caisses tombent du ciel'},
 {k:'retour',t:'Retour au combat',T:12,dit:'Les derniers éliminés reviennent',lance:'RETOUR AU COMBAT : ils sautent de nouveau'},
 {k:'brume',t:'Brouillard de guerre',T:60,dit:'Ni carte ni boussole',lance:'BROUILLARD DE GUERRE : plus de carte, plus de boussole'}];
export const REGLES={prevenu:15,debut:90,combattants:8,phase:4,/** the dead of the last four minutes, twelve at the most */mort:240,revenants:12,/** metres from the player for a chest to be filled again */loin:40,solde:50,repos:60};
/** When: the first between 2 min 30 and 4 min 20, the second (two matches out of three) between 6 min and 8 min 10. */
export const moments=(r=Math.random)=>[150+r()*110,...(r()<.67?[360+r()*130]:[])];
const hyp=Math.hypot,mm=s=>(s=Math.max(0,Math.ceil(s)),(s/60|0)+':'+String(s%60).padStart(2,'0'));
const CSS=`#evt{display:none;position:absolute;left:calc(40*var(--u) + 268*var(--u)*var(--ath,1)*var(--carteT,1));top:calc(36*var(--u));max-width:calc(300*var(--u));padding:calc(6*var(--u)) calc(14*var(--u)) calc(7*var(--u));box-sizing:border-box;font-size:calc(20*var(--u));line-height:1.2;font-weight:600;color:#d7dede;background:var(--fd);border-left:calc(5*var(--u)) solid #e9b949}#evt b{display:block;font-size:calc(26*var(--u));font-weight:700;color:#fff;text-transform:uppercase}#evt i{font-style:normal;font-weight:700;color:#ffd56b}#carte,#cap{transition:opacity .8s}body.brouillard #carte:not(.grande),body.brouillard #cap{opacity:0}`;
/** c: G, AI, W, CH, T3, $, body, say, log, tone, gun, clearing, comeBack, wake(), net, solde(%), brume(0 to 1), dore(crate), nom(x,z), loin(x,z), shops(). */
export function evenements(c){const{G,AI,W,CH,T3,$}=c,V={M:null,now:null,faits:new Set,morts:[],fini:[]};let el=null,vu='';
const zone=()=>G.next??G.zone,dans=(x,z,m=0)=>{const q=zone();return hyp(x-q.x,z-q.z)<q.r-m},R=(a,b)=>a+Math.random()*(b-a),debout=()=>AI.alive()+(G.dead?0:1);
const recents=()=>V.morts.filter(m=>G.t-m.t<REGLES.mort).slice(-REGLES.revenants);
/** He is out and looks at the match; on the screen of his death he stays there: he may be about to start again. */
const regarde=()=>(G.spec||G.duo===3&&G.dead>1e4)&&!G.duel&&$('menu').style.display==='none';
const net=()=>c.net?.on?c.net:null,chef=()=>!net()?.guest,vides=()=>{const P=[c.body.start,...(net()?.others??[])];return CH.all.filter(q=>q.open&&!q.verrou&&!q.lot&&P.every(p=>hyp(q.x-p.x,q.z-p.z)>REGLES.loin))};
/** Three dry open places near a named place of the next circle. */
function lieu(){const N=(W.PL.noms??[]).filter(n=>dans(n[1],-n[2],Math.min(60,zone().r*.3))&&!c.loin(n[1],-n[2]));for(let k=0;k<6;k++){const n=N[Math.random()*N.length|0],z=zone(),x0=n?n[1]:z.x,z0=n?-n[2]:z.z,L=[];for(let i=0;i<10&&L.length<3;i++){const p=c.clearing(x0,z0,2,50);if(p&&dans(p[0],p[1],4)&&L.every(q=>hyp(q[0]-p[0],q[1]-p[1])>7))L.push(p)}if(L.length===3)return{x:L.reduce((s,p)=>s+p[0],0)/3,z:L.reduce((s,p)=>s+p[1],0)/3,L,nom:n?.[0]??''}}return null}
/** si: can it happen now (what it gives is kept for the event); va: it begins; tour: at each picture while it lasts; fin: all is put back. */
const FAIT={
 soldes:{si:()=>c.shops().some(s=>dans(s[0],-s[1])),va(){c.solde(REGLES.solde)},fin(){c.solde(0)}},
 reassort:{si:()=>vides().length>7,va(n){n.L??=vides().map(CH.lieu);const L=n.L.map(CH.a).filter(Boolean);for(const q of L)Object.assign(q,{open:false,o:0,g:0,or:false/* the gold of a town is found once */,b:Math.min(2,(q.b??0)+1)});n.combien=L.length}},
 convoi:{si:lieu,va(n){n.caisses=n.p.L.map(([x,z],i)=>{const q=CH.parcel(x,z,false,'or');q.nid='or'+i;q.open=!!n.pris?.[i];c.dore(q);q.lot=()=>[c.gun(2,.25,4),{k:'argent',n:500},{k:'argent',n:500},{k:'plaque',n:1},{k:'plaque',n:1},{k:'soin',n:1}];return q});if(!chef())return;/* the closest ones who have nobody in front of them come and see */
  const P=n.p,L=AI.actors.filter(a=>a.alive&&!a.remote&&!a.ally&&!a.target&&!a.inside&&!a.nage&&a.state==='libre'&&a.arm).map(a=>[hyp(a.x-P.x,a.z-P.z),a]).filter(q=>q[0]<260).sort((a,b)=>a[0]-b[0]).slice(0,6);L.forEach(([,a],i)=>{const[x,z]=P.L[i%3],j=AI.nearFree(x+R(-9,9),z+R(-9,9));if(j<0)return;AI.C.de(a);AI.C.va(a,AI.X(j),AI.Z(j),{tient:R(10,22),v:a.c.pas})});n.bots=L.length}},
 retour:{si:()=>recents().length>2,va(n){n.file=recents();n.att=0;n.combien=0;n.joueur=regarde();if(n.joueur){if(T3.S.on)T3.S.att=T3.S.moi=null;if(!G.mate?.alive&&!net())G.mate=null;Object.assign(G,{spec:false,over:0,back:0,lie:0,place:0,killer:null,why:''});c.wake();c.comeBack()}if(G.duo===3&&!G.dead&&chef())for(let i=0;i<2&&T3.ramene();i++);},
  /* one every half second: twelve at once would be felt */tour(dt,n){if((n.att-=dt)>0||!n.file.length)return;const m=n.file[0],d=m.a,z=zone(),g=R(0,6.283),r=Math.sqrt(Math.random())*z.r*.8,j=AI.nearFree(z.x+Math.cos(g)*r,z.z+Math.sin(g)*r);if(j<0)return;n.att=.5;n.file.shift();const x=AI.X(j),q=AI.Z(j),y=Math.max(150,W.terrain(x,q)+95),o=AI.add(d.kind,{x:x+R(-25,25),y,z:q+R(-25,25),team:d.team,name:d.name,tint:d.tint,brave:d.brave,wary:R(5,40),h0:d.h0,armor:50});d.t3_eq?.push(o);AI.arm(o,3);AI.drop(o,o.x,y,o.z,x,q);V.morts.splice(V.morts.indexOf(m),1);n.combien++}},
 brume:{si:()=>true,va(){},tour(dt,n){const k=G.duel?0:Math.min(1,n.t/6,(n.e.T-n.t)/6);c.brume(Math.max(0,k));document.body.classList.toggle('brouillard',!G.duel)},fin(){c.brume(0);document.body.classList.remove('brouillard')}}};
/** On line the host draws, begins and gives up; the others are told. L: the chests filled again, pris: the golden crates already open. */
const etat=n=>({k:'evt',e:n.e.k,p:n.p,t:Math.round(n.t*10)/10,on:n.on?1:0,L:n.L,pris:n.caisses?.map(q=>q.open?1:0)}),dis=o=>{if(net()&&chef())net().send(o)};
function dit(n){c.say(`${n.e.t} dans ${Math.max(1,Math.round(-n.t))} secondes${n.p.nom?' : '+n.p.nom:''}`,5);[0,240,480].forEach(t=>setTimeout(()=>G.on&&c.tone(1320,.15,.11),t))}
function lance(n){n.on=true;FAIT[n.e.k].va(n);dis(etat(n));c.say(n.e.lance+(n.p.nom?', '+n.p.nom:''),4.5);c.tone(784,.14,.5)}
function recu(o){if(chef()||!V.M)return;const e=TABLE.find(e=>e.k===o.e);let n=V.now;if(!e){if(n&&!n.on)V.now=null;return}if(n?.e!==e){finit();n=V.now={e,p:o.p,t:o.t,on:false};if(!o.on)dit(n)}if(o.on&&!n.on){n.L=o.L;n.pris=o.pris;n.t=Math.max(0,o.t);lance(n)}}
/** Told to everybody. k: which one, for the tests; else one that has not been yet and that can happen. */
function annonce(k){const L=TABLE.filter(e=>k?e.k===k:!V.faits.has(e.k)).sort(()=>Math.random()-.5);for(const e of L){const p=FAIT[e.k].si();if(!p)continue;V.faits.add(e.k);V.now={e,p,t:-REGLES.prevenu,on:false};dis(etat(V.now));dit(V.now);return V.now}return null}
const possible=()=>G.t>=REGLES.debut&&!G.duel&&G.phase<REGLES.phase&&!G.end&&debout()>=REGLES.combattants;
function finit(){const n=V.now;V.now=null;if(n?.on){FAIT[n.e.k].fin?.();V.fini.push(n)}}
function tick(dt){if(!V.M)return;const n=V.now;if(!n){if(G.t<(V.M[0]??1e9))return;if(!possible()||!annonce())V.M[0]=G.t+5;else V.M.shift();return}
 if(!AI.alive()&&chef()){finit();return}n.t+=dt;const f=FAIT[n.e.k];
 if(!n.on){if(n.t<0||!chef())return;if(debout()<REGLES.combattants){V.now=null;dis({k:'evt'});return}lance(n)}
 f.tour?.(dt,n);if(n.t>=n.e.T){finit();if(V.M.length)V.M[0]=Math.max(V.M[0],G.t+REGLES.repos)}}
function hud(){const n=V.now,h=!n||G.duel?'':`<b>${n.e.t}</b>${n.e.dit}${n.p.nom?', '+n.p.nom:''} <i>${n.on?mm(n.e.T-n.t):'dans '+mm(-n.t)}</i>`;if(h===vu)return;vu=h;if(!el){const s=document.createElement('style');s.textContent=CSS;document.head.append(s);el=document.createElement('div');el.id='evt';$('ath').append(el)}el.style.display=h?'block':'none';if(h)el.innerHTML=h}
/** The convoy on the maps, from the moment it is announced to the last crate. */
function chart(mp,u,big){const n=V.now,p=n?.p;if(!p?.L||n.caisses?.every(q=>q.open))return;const i=W.ic??1,k=u(1)-u(0),x=u(p.x),y=u(p.z);mp.save();mp.fillStyle='rgba(255,200,60,.28)';mp.strokeStyle='#ffd04a';mp.lineWidth=(big?3.2:2.6)*i;mp.beginPath();mp.arc(x,y,Math.max(55*k,(big?11:8)*i),0,7);mp.fill();mp.stroke();if(big){mp.font=`700 ${17*i}px Affiche,Cz,Arial`;mp.textAlign='center';mp.textBaseline='middle';mp.lineJoin='round';mp.lineWidth=4.5*i;mp.strokeStyle='rgba(16,22,26,.92)';mp.strokeText('CONVOI D’OR',x,y-20*i);mp.fillStyle='#ffd04a';mp.fillText('CONVOI D’OR',x,y-20*i)}mp.restore()}
function stop(){finit();c.solde(0);c.brume(0);document.body.classList.remove('brouillard');V.M=null;V.faits.clear();V.morts.length=V.fini.length=0;if(el)el.style.display='none';vu=''}
return{V,annonce,tick,hud,chart,stop,/** Not in a visit. */begin(){stop();c.net?.listen?.('evt',recu,()=>V.now&&!(V.now.on&&V.now.e.k==='reassort')/* the chests he is told are full already */&&etat(V.now));if(!G.visite)V.M=chef()?moments():[]},/** Told by regles.js for each one who falls. */mort(a){if(!V.M||a.ally||a.puppet||a.remote)return;V.morts.push({a,t:G.t});if(V.morts.length>REGLES.revenants)V.morts.shift()}}}
