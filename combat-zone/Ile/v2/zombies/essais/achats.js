// Buys everything the mode sells, uses it in the middle of the dead, and looks at what it does. A {carte}
const poser=(x,y,z,a=0)=>{cz.go(x,y,z);cz.look(a,0)},zz=ms=>new Promise(r=>setTimeout(r,ms)),W=cz.W,B=cz.BR,AI=cz.AI,K=cz.keys,T=cz.T,P=cz.body.start,V3=(x,y,z)=>new T.Vector3(x,y,z),f1=v=>+(+v).toFixed(1),G=B.G,V=B.SV.V;window.SOURD=1;
const lache=()=>{for(const q in K)K[q]=0};if(!(G.on&&G.survie&&W.here?.id===A.carte&&A.garde)){if(G.on)B.quit();await zz(500);lache();calm(0);cz.begin('survie',undefined,A.carte);for(let i=0;i<300&&!G.on;i++)await zz(300);for(let i=0;i<100&&document.getElementById('charge').style.display!=='none';i++)await zz(300);await zz(600);calm(1);cz.show(true);for(let i=0;i<900&&cz.CINE.on;i++)cz.tick(1/30);if(!G.on)return'NE PART PAS'}
const T0=performance.now(),vires=()=>{for(let i=AI.actors.length;i--;)AI.actors.splice(i,1)};
const out=[],E_=[],ce=console.error;console.error=(...a)=>{E_.push(a.map(x=>x?.stack?x.message+' '+x.stack.split('\n').slice(1,4).join('<').slice(0,300):String(x)).join(' ').slice(0,420));ce(...a)};addEventListener('error',e=>E_.push(e.message));
B.CO.start(true);V.wave=40;V.wait=0;V.left=400;V.total=400;V.mix={marcheur:3,coureur:2,costaud:2,cracheur:1,garde:1,gonfle:1,charge:1,hurleur:1,blinde:1};V.sur={};V.boss=0;V.heli=0;V.gap=0;V.hgap=9e9;
const go_=(s,feu)=>{for(let i=0;i<s*30;i++){G.safe=1;G.hp=Math.max(G.hp,100);if(feu){const z=AI.actors.filter(a=>a.alive&&a.team==='z').sort((a,b)=>Math.hypot(a.x-P.x,a.z-P.z)-Math.hypot(b.x-P.x,b.z-P.z))[0];if(z)cz.look(Math.atan2(-(z.x-P.x),-(z.z-P.z)),Math.atan2(z.y+1.1-P.y-1.3,Math.hypot(z.x-P.x,z.z-P.z)));K.M0=i%10<8?1:0;if(!cz.arm.ammo)cz.press('KeyR')}cz.tick(1/30);if(i%6===0)cz.draw(1/60,performance.now())}K.M0=0};
go_(4);
const allies=()=>AI.actors.filter(a=>a.alive&&a.ally).length,L=A.L??['munitions','plaque','soin','grenade','mine','tourelle','c4','gilet','relever','*M4A1','mieux','mieux','feu','gel','foudre','w_visee','w_recul','w_cadence','w_perce','*M870','*M249','*MGL','obus40','*RPG','roquette','*M2010','*Minigun','mystere','mystere','mystere','tourplus','tourplus','largage','frappe','helico','missile','escouade','gi_leger','gi_lourd','r_fusil','r_lourd','r_medic','r_niveau','r_niveau','x_plan','infini','rage','double','purge','z_charg','z_poches','z_sante','z_mains','z_cadence','z_tete','z_leger','z_boum','z_prime','z_plaque'];
const armes=()=>G.slots.map(s=>s&&cz.arms[s.a].n+'+'+s.lv).join();
for(const k of L){
 G.cash=500000;const e0=E_.length,a0=allies(),k0=V.kills,w0=armes();B.shop([W.PL.inst.caisse_armee[0][0],W.PL.inst.caisse_armee[0][1]]);
 let r;try{r=B.buy(k)}catch(e){E_.push('ACHAT '+e.message+' '+(e.stack??'').split('\n')[1])}
 B.shop(null);const c=500000-G.cash;let use='';const t={tourelle:'KeyX',mine:'KeyV',missile:'Digit5',frappe:'Digit6',helico:'Digit6',grenade:'KeyG',c4:'KeyB'}[k];
 if(t){go_(.4);cz.press(t);use=' touche '+t;if(k==='c4'){go_(.6);cz.press('KeyN')}if(k==='missile'){for(let i=0;i<240&&cz.mode==='missile';i++){G.safe=1;cz.tick(1/30)}use+=' mode '+cz.mode}}
 go_(/^(\*|mystere)/.test(k)?4:/^(largage|frappe|helico|escouade|gi_|r_)/.test(k)?9:1.5,/^(\*|mystere|feu|gel|foudre|w_|mieux)/.test(k));
 out.push(`${k} ${r?'ok':'REFUSÉ'} ${c} $${use} tués ${V.kills-k0}${allies()!==a0?' alliés '+a0+'→'+allies():''}${/^(\*|mystere|mieux)/.test(k)?' '+w0+' → '+armes():''}${E_.length>e0?' ERREUR '+E_.slice(e0).slice(0,2).join(' | '):''}`);
 if(cz.mode!=='sol')out.push('  mode '+cz.mode);await zz(0)}
// the machines and the forge, by the key E
G.jus={};
for(const m of B.CO.S.L){const x=m.x+Math.sin(m.yaw)*1.2,z=m.z+Math.cos(m.yaw)*1.2;poser(x,W.under(x,m.y+1.5,z,3),z,m.yaw);G.cash=9000;go_(.2);const o=B.offer();cz.use();go_(2);out.push('machine '+m.k+' : '+(G.jus[m.k]?'bue':'NON BUE')+' '+(9000-G.cash)+' $ « '+(o?.t??'rien').slice(0,60)+' »')}
{const q=W.here.K.forge,w=q[2]*Math.PI/180,x=q[0]+Math.sin(w)*1.6,z=-q[1]+Math.cos(w)*1.6;poser(x,W.under(x,W.terrain(x,z)+2,z,4),z,w);G.cash=200000;go_(.3);const o=B.offer(),s=G.slots[G.cur],f0=s?.fo;let fait='';
 try{o?.f?.();go_(.3);const c0=G.cash;if(G.shop){cz.press('Digit1');go_(7);fait=(c0-G.cash)+' $';B.shop(null)}else go_(7)}catch(e){E_.push('forge '+e.message)}
 out.push('forge « '+(o?.t??'rien')+' » '+fait+' étoiles '+f0+' → '+G.slots[G.cur]?.fo)}
console.error=ce;return A.carte+' erreurs '+E_.length+'\n'+out.join('\n')
