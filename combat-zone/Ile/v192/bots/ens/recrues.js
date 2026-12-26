// Soldiers hired for good against the dead: what late money is for. They follow the one who pays, come back at the end of the round when they have fallen, and training makes them better. The same code fills a private match with bots.
const R=(a,b)=>a+Math.random()*(b-a),pick=L=>L[Math.random()*L.length|0];
/** Name, figure, weapon, life, armour. */
export const ROLES={r_fusil:{t:'Fusilier',k:['soldat','soldat2'],g:0,hp:900,ar:200,sure:1.05},r_lourd:{t:'Mitrailleur',k:['raid'],g:8,hp:2400,ar:700,size:1.05,sure:1},r_medic:{t:'Infirmier',k:['soldat2'],g:9,hp:1200,ar:300,sure:1,soin:1},
 bot:{t:'Bot',k:['soldat','soldat2','raid'],g:0,hp:650,ar:100,sure:1,soin:1}};
const NAMES=['Malo','Inès','Sacha','Yanis','Louane','Naël'],TOP=5;
/** What the armoury sells: name, words, price in the Battle Royale, price against the dead, picture. */
export const VENTE={r_fusil:['Fusilier','Un soldat à toi jusqu’à la fin de la partie, fusil d’assaut en main. S’il tombe, il revient à la fin de la manche.',0,8000,{bust:'soldat'}],r_lourd:['Mitrailleur','Grosse armure et mitrailleuse : il retient la foule pendant que tu recharges. Il revient lui aussi à chaque manche.',0,15000,{bust:'raid'}],r_medic:['Infirmier','Ta vie remonte plus vite près de lui. Une fois par manche, il te relève si tu tombes.',0,20000,{bust:'soldat2'}],r_niveau:['Entraînement','Tes recrues montent d’un niveau : plus de vie et plus de dégâts. Cinq niveaux.',0,6000,{s:'presse',c:'#8fd377'}]},RANG={r_fusil:8,r_lourd:12,r_medic:15,r_niveau:9};
export function recruits(c){const{W,AI,G,V}=c,L=[],S={lv:0,used:-1,seen:-1};
const mine=()=>L.filter(r=>!r.at),guest=()=>c.net?.on&&c.net.guest;
/** Down from the sky next to their chief. */
function jump(r){const K=ROLES[r.q],p=r.at??AI.player,g=R(0,6.28),x=p.x+Math.cos(g)*4,z=p.z+Math.sin(g)*4,j=AI.nearFree(x,z),n=Math.max(1,V.wave),k=(1+.35*r.lv)*(1+n*.03);if(r.a){const i=AI.actors.indexOf(r.a);if(i>=0&&!r.a.alive)r.a.dead=Math.max(r.a.dead,1)}
 const i=L.indexOf(r),gun=r.q==='bot'?n<4?[9,6,3][i%3]:n<10?[0,10,7][i%3]:n<20?[1,8,12][i%3]:[8,12,8][i%3]:K.g,hp=Math.round(K.hp*k),a=AI.add(r.k,{team:0,ally:true,slot:5+i,troupe:r.q,recrue:1,owner:r.at,name:r.name,hp,max:hp,armor:Math.round(K.ar*k),size:K.size??1,sure:K.sure,lv:Math.min(24,n*.4+r.lv*2.2)});r.a=a;AI.arm(a,gun);const tx=j>=0?AI.X(j):x,tz=j>=0?AI.Z(j):z;AI.drop(a,tx+R(-6,6),85+i*5,tz+R(-6,6),tx,tz)}
/** at: another player, when it is not the one of this computer. */
function hire(q,at){if(q==='r_niveau'){if(!at){S.lv=Math.min(TOP,S.lv+1)}for(const r of L)if((r.at??null)===(at??null)){r.lv=Math.min(TOP,r.lv+1);if(r.a?.alive){r.a.max=Math.round(r.a.max*1.3);r.a.hp=r.a.max;r.a.lv+=2.2;r.a.armor+=100}}if(guest()&&!at)c.net.troupe(q);return}
 if(guest()&&!at){L.push({q,name:ROLES[q].t,lv:S.lv,loin:1});c.net.troupe(q);return}const K=ROLES[q],r={q,at,k:pick(K.k),name:K.t+(at?.name?' de '+at.name:''),lv:at?Math.max(0,...L.filter(o=>o.at===at).map(o=>o.lv)):S.lv,a:null};L.push(r);jump(r)}
/** Players of a private match that nobody has taken. */
function bots(n){for(let i=0;i<n;i++){const K=ROLES.bot,r={q:'bot',k:K.k[i%3],name:'Bot '+NAMES[(S.nb=(S.nb??Math.random()*6|0)+1)%6],lv:0,a:null};L.push(r);jump(r)}}
const has=q=>L.some(r=>r.q===q&&!r.at),price=()=>Math.round(6000*[1,1.8,3,5,8][Math.min(4,S.lv)]/100)*100;
/** Why one cannot buy it, empty when one can. */
function no(q){if(q==='r_niveau')return!mine().some(r=>r.q!=='bot')?'Engage d’abord une recrue.':S.lv>=TOP?'Au maximum, jusqu’à la fin de la partie.':'';return has(q)?'Il est déjà avec toi.':''}
const near=(r,d)=>{const p=c.body.start;return r.a?.alive&&r.a.state!=='saut'&&Math.hypot(r.a.x-p.x,r.a.z-p.z)<d};
/** The one of a guest: only its picture is here, known by its name. */
const helper=d=>mine().find(r=>ROLES[r.q].soin&&(r.loin?AI.actors.some(a=>a.alive&&a.ally&&a.name.startsWith(ROLES[r.q].t)&&Math.hypot(a.x-c.body.start.x,a.z-c.body.start.z)<d):near(r,d)));
/** Down: one of them picks the player up, once a round. */
function saves(){if(S.used===V.wave)return false;const r=helper(45);if(!r)return false;S.used=V.wave;c.log((r.q==='bot'?r.name:'L’infirmier')+' te relève');return true}
function tick(dt){if(!L.length)return;if(!G.dead&&G.calm>1.2&&G.hp<c.full()&&mine().some(r=>r.q==='r_medic')&&helper(9))G.hp=Math.min(c.full(),G.hp+11*dt);if(guest())return;
 if(V.wait>0&&V.wave&&V.wait<26){for(const r of L)if(!r.a?.alive&&!(r.at&&!r.at.up)){jump(r);if(!r.at)c.log(r.name+' est de retour')}}
 if(V.wave!==S.seen){S.seen=V.wave;for(const r of L)if(r.a?.alive)r.a.lv=Math.max(r.a.lv,Math.min(24,V.wave*.4+r.lv*2.2))}}
function stop(){L.length=0;S.lv=0;S.used=S.seen=-1}
return{L,S,TOP,hire,bots,has,no,price,saves,tick,stop,get:()=>({lv:S.lv,L:mine().filter(r=>r.q!=='bot').map(r=>r.q),bots:mine().filter(r=>r.q==='bot').length}),set(o){S.lv=o?.lv??0;for(const q of o?.L??[])if(ROLES[q])hire(q);if(o?.bots)bots(o.bots)}}}
