"""Builds corr.json: the small hooks in the files of the 1.9.1. Each old text is found exactly once in Tout with the earlier changes applied."""
import json, os
D = os.path.dirname(os.path.abspath(__file__)); L = [
# ---------- jeu.js: the replay sees and hears by itself ----------
["jeu.js", "import {triche} from './triche.js';", "import {triche} from './triche.js';\nimport {ralenti} from './ralenti.js';import {TENUES} from './vitrine.js';"],
["jeu.js", "let audio,master,noise;const S={};", "let audio,master,noise,VO=null;const S={};/* the replay (ralenti.js): while its film runs, what goes on elsewhere is neither heard nor seen (sourd) */let RL=null;"],
["jeu.js", "function play(n,v,r=1){if(", "function play(n,v,r=1){if(RL?.sourd||"],
["jeu.js", "function at(n,p,v=1,r=1){if(", "function at(n,p,v=1,r=1){if(RL?.sourd||"],
["jeu.js", "function puff(p,v,t=.5,size=1,color=0xb7a78c,fire=0){", "function puff(p,v,t=.5,size=1,color=0xb7a78c,fire=0){if(RL?.sourd)return;"],
["jeu.js", "function tracing(a,b,cal,k){", "function tracing(a,b,cal,k){if(RL?.sourd)return;"],
["jeu.js", "function boom(p,r,dmg,by,from){p=p.clone();", "/** What one sees and hears of an explosion. */\nfunction souffle_(p,r){bang(p);boomL.position.copy(p).y+=1.5;boomL.intensity=700;FEU.blast(p,r/7);shake=Math.min(.35,shake+2.2*(r/7)/(4+p.distanceTo(camera.position)))}\nfunction boom(p,r,dmg,by,from){p=p.clone();RL?.boum(p,r);"],
["jeu.js", "if(!from)NET.boom(p,r,dmg,by);bang(p);boomL.position.copy(p).y+=1.5;boomL.intensity=700;const k=r/7,R=x=>(Math.random()-.5)*x;FEU.blast(p,k);", "if(!from)NET.boom(p,r,dmg,by);if(!RL?.sourd)souffle_(p,r);"],
["jeu.js", "const d0=p.distanceTo(camera.position);shake=Math.min(.35,shake+2.2*k/(4+d0));const o={", "const o={"],
["jeu.js", "s.s=2;s.t=2;s.c=a.cal;", "s.s=2;s.t=2;s.c=a.cal;i||RL?.tir(AI.player,s.a,t1,a.cal,a.quiet?'':a.snd);"],
["jeu.js", "const AI=brains({glisse:", "const AI=brains({tir:(...a)=>RL?.tir(...a),glisse:"],
["jeu.js", "film:CINE.on||!!BR.GF?.S.on", "film:CINE.on||!!RL?.vu||!!BR.GF?.S.on"],
["jeu.js", "tracer:tracing,sound:at,wreck,char,mend,get BR(){return", "tir:(...a)=>RL?.tir(...a),get vote(){return VO},tracer:tracing,sound:at,wreck,char,mend,get BR(){return"],
["jeu.js", "const place=v3(),BR=rules({gl,", "const place=v3(),BR=rules({RL:()=>RL,/* the names of the vote are those of the match, in the same teams */rangs(){const b=VO?.rangs;if(b)VO.rangs=null;return b},regarde:()=>watched,manette:()=>padIn,plan:()=>small&&{im:small,h:flat.right},gl,"],
["jeu.js", "function press(c){if(/^Shift/.test(c))", "function press(c){if(BR.AM.X.MA.presse(c))return;if(/^Shift/.test(c))"],
["jeu.js", "if($('menu').style.display!=='none')MENU.manette(g.buttons,padWas);", "if($('menu').style.display!=='none'&&!VO?.on)MENU.manette(g.buttons,padWas);"],
["jeu.js", "await souffle();const HUD=ecranDeMatch", """/** For the time of one picture, the hands and the eye of somebody else (ralenti.js): everything is given back after it. */
function prete(o,f){const g=[mode,yaw,pitch,tall,arm,aim,kick,recoil,reload,plein,run,bob,swap,bolt,eyeFix,climb,zip,back.x,back.y,NONE.mort],a=body.start.clone(),b=body.end.clone(),v=speed.clone(),n=o.arm.ammo;[mode,yaw,pitch,tall,arm,aim,kick,recoil,reload,plein,run,bob,swap,bolt,eyeFix,climb,zip,back.x,back.y,NONE.mort]=['sol',o.yaw_,o.pitch_,o.tall,o.arm,o.aim,o.kick,0,o.reload,1,o.run,o.bob,o.swap,o.bolt,0,null,null,0,0,o.griffe];o.arm.ammo=o.arm.size;setBody(o.x,o.y,o.z);speed.set(o.vx,0,o.vz);try{f()}finally{o.arm.ammo=n;[mode,yaw,pitch,tall,arm,aim,kick,recoil,reload,plein,run,bob,swap,bolt,eyeFix,climb,zip,back.x,back.y,NONE.mort]=g;body.start.copy(a);body.end.copy(b);speed.copy(v)}}
RL=ralenti({W,PP,AI,ARMS,NONE,opt,phone,scene,nades,prete,tracer:tracing,son:at,coup:(n,a)=>a.quiet?cough(a.cal==='9'?.30:.42,a.cal!=='9'):n&&play(n,a.hand2||a.shot?.9:.7,a.rate??1),poussiere:p=>puff(p,v3(0,.5,0),.38,.8,0xc4bcae),sang:(p,d)=>blood(p,d),souffle:souffle_,glisse:a=>glisseur(a,PP),marque(k){$('touche').style.color=k;$('touche').style.opacity=opt.marque},
 moi(){const p=body.start,t=TENUES[C.a.tenue]??TENUES.ombre;return{vif:BR.G.on&&!BR.G.dead,nom:mien(C.a),kind:t.g,tint:t.c,x:p.x,y:p.y-R,z:p.z,yaw,pitch,vx:speed.x,vz:speed.z,vy:speed.y,low:tall<1.45,air:!ground&&!climb,glisse:MV.on,rech:reload>0?1-reload/plein:-1,pv:BR.G.hp,arme:arm.none?-1:ARMS.indexOf(arm),vise:aim,oeil:tall-.12,court:run}}});
await souffle();const HUD=ecranDeMatch"""],
["jeu.js", "function draw(dt,now){const e=camera.position,p=body.start;", "function draw(dt,now){return RL?RL.image(dt,now,dessine):dessine(dt,now)}\nfunction dessine(dt,now){const e=camera.position,p=body.start;"],
["jeu.js", "const wantAim=armed&&", "const wantAim=RL?.vu==='film'||RL?.vu==='yeux'?RL.vise:armed&&"],
["jeu.js", "V3.oeil(dt);light+=", "RL?.oeil(camera);V3.oeil(dt);light+="],
["jeu.js", "if(watched)setBody(watched.x,watched.y,watched.z)}", "if(watched)setBody(watched.x,watched.y,watched.z);/* what one hears comes from his side too */if(RL?.vu==='yeux'){yaw=RL.O.yaw_??yaw;pitch=RL.O.pitch_??pitch}}"],
["jeu.js", "sauf('règles',()=>BR.tick(dt));", "sauf('règles',()=>BR.tick(dt));RL?.tick(dt);"],
# One more, at once: the same people vote again.
["jeu.js", "let joue='solo',bilanBR=false;", "let joue='solo',bilanBR=false,bilanE='';\n/** « Encore une » after a match of two against two: what was won is counted, then the same people vote for the next place. */\nfunction encoreE(){const m=bilanE,r=NET.room;bilanE='';SC.leave();if(r&&r.etat!=='rien'&&r.joueurs?.length>1){NET.encore();return}ENT.encore(m)}\n"],
["jeu.js", "addEventListener('keydown',e=>{if(e.code!=='KeyN'||e.repeat||", "addEventListener('keydown',e=>{if(bilanE&&e.code==='KeyN'&&!e.repeat){e.stopImmediatePropagation();encoreE();return}if(e.code!=='KeyN'||e.repeat||"],
["jeu.js", "bilanBR=!t.mode&&!z;", "bilanBR=!t.mode&&!z;bilanE=/escarmouche/i.test(t.mode??'')?/tournoi/i.test(t.mode)?'tournoi':'esc':'';"],
["jeu.js", "SC.final({encore:bilanBR,", "SC.final({encore:bilanBR||bilanE&&'Encore une',"],
["jeu.js", "watched=null;bilanBR=false;document.body.classList.remove('spec','fini');", "watched=null;bilanBR=false;bilanE='';document.body.classList.remove('spec','fini');"],
["jeu.js", "const ENT=entree({", "const ENT=entree({vote(v){VO=v},"],
["jeu.js", "if(!padIn)return;if(!on()){", "if(!padIn)return;/* the last screen: A goes on, Y for one more */if(SC.finale){const n=i=>g.buttons[i].pressed&&!padWas[i],y=n(3)&&bilanE,a=n(0);padWas=g.buttons.map(b=>b.pressed);if(y)encoreE();else if(a)SC.leave();return}if(!on()){"],
["ecrans.js", "get hold(){return hold},", "get hold(){return hold},/** The last screen of a match is there. */get finale(){return!!go},"],
["jeu.js", "const cz=window.cz={menu:true,", "const cz=window.cz={menu:true,get RL(){return RL},get VO(){return VO},"],
# ---------- ia.js: each shot of a bot is told to the replay ----------
["ia.js", "c.net?.botShot(a,mz,mt,arm.cal,arm.snd);", "c.tir?.(a,mz,mt,arm.cal,arm.snd);c.net?.botShot(a,mz,mt,arm.cal,arm.snd);"],
# ---------- reseau.js: who aims, the shots of the others, the vote ----------
["reseau.js", "a.low=!!(fl&1);", "a.low=!!(fl&1);a.vise=fl&4?1:0;"],
["reseau.js", "g.tracer(p,q,o.c,o.p?'':s?.peau);", "if(s)g.tir?.(s,p,q,o.c,o.s,s.peau);g.tracer(p,q,o.c,o.p?'':s?.peau);"],
["reseau.js", "'fini','parti','encore']);", "'fini','parti','encore','vote','voix','elu']);"],
["reseau.js", "function room(o,from){if(R.host){", "function room(o,from){if(/^(vote|voix|elu)$/.test(o.k)){scrutin(o,from);return}if(R.host){"],
["reseau.js", "R.etat='partie';R.loaded=R.force=false;", "const elu=R.elu;if(!elu&&g.vote?.faut(m,R.carte)){voter(m);return}R.elu='';g.vote?.ferme();R.etat='partie';R.loaded=R.force=false;"],
["reseau.js", "function go(){", """/** Two against two and nobody has chosen the place: the host draws two of them, everybody votes, then the match begins. The bots of the vote are only there to be seen. */
const urnes=(but=-1)=>R?.host?R.J.filter(j=>j.link&&j.pid!==but).map(j=>j.link):[];
function voter(m){const r=R,n=Math.max(2,R.J.length),bots=g.AI.names().slice(0,(m==='tournoi'?16:2*n)-R.J.length),q=g.vote.prepare(m,R.J.map(j=>({nom:j.nom,pid:j.pid,niveau:j.niveau})),bots);Object.assign(R,{etat:'compte',force:true,compte:0,message:'On vote pour la map…'});publish();UI.hide();hubb.send({k:'vote',m,q},urnes());montre(m,q,{fin(id){if(R!==r)return;r.elu=id;g.vote.rangs=bots;go()},dit(i){hubb.send({k:'elu',i},urnes())},voix(i){hubb.send({k:'voix',i,p:0},urnes())}})}
const montre=(m,q,o)=>g.vote.montre(q,{amis:1,moi:R.me,camps:[Math.max(2,q.G.length),2],up:NOMS[m],quitte:()=>quitterSalon(),...o});
function scrutin(o,from){if(R.host){if(o.k==='voix'){g.vote.recoit(from,o.i|0);hubb.send({k:'voix',i:o.i|0,p:from},urnes(from))}return}if(o.k==='vote'){UI.hide();montre(o.m,o.q,{voix(i){hubb.send({k:'voix',i},hostLink)}})}else if(o.k==='voix')g.vote.recoit(o.p|0,o.i|0);else g.vote.elu(o.i|0)}
function go(){"""],
["reseau.js", "g.small(m)?R.carte&&R.carte!=='tout'?R.carte:g.draw(m):''", "g.small(m)?elu?elu:R.carte&&R.carte!=='tout'?R.carte:g.draw(m):''"],
["reseau.js", "function enter(){const n=N.match,", "function enter(){g.vote?.ferme();const n=N.match,"],
["reseau.js", "function publish(){if(R?.host){", "function publish(){if(R?R.etat==='salon':g.vote?.on&&g.vote.S.o.amis)g.vote?.ferme();if(R?.host){"],
["reseau.js", "function gone(j){hubb.close(j.link);", "function gone(j){g.vote?.part(j.pid);hubb.close(j.link);"],
# ---------- modes.js ----------
["modes.js", "function me(first){c.change?.();", "function me(first){X.MA.debout();c.change?.();"],
["modes.js", "function tick(dt){const p=AI.player;V.safe=", "function tick(dt){X.MA.tick(dt);const p=AI.player;V.safe="],
["modes.js", "V.at=null;c.count('GO');", "V.at=null;X.MA.va()||c.count('GO');"],
["modes.js", "c.tone(660,.12,.1);c.count(Math.ceil(V.wait))", "c.tone(660,.12,.1);X.MA.compte()||c.count(Math.ceil(V.wait))"],
["modes.js", "if(G.dead&&V.mode!=='rd'){G.dead-=dt;if(G.dead<=0){me(false)}}", "if(G.dead&&V.mode!=='rd'){G.dead-=dt;/* his film first: one key passes it */if(G.dead<=0&&!X.MA.occupe())me(false)}"],
["modes.js", "V.killer=by;c.death({up:V.mode==='rd'?", "V.killer=by;if(X.MA.meurs(by,why,V.mode==='rd'?()=>c.watch():null))return;c.death({up:V.mode==='rd'?"],
["modes.js", "X.fell(a,by);if(V.mode!=='rd'", "X.fell(a,by,head);if(V.mode!=='rd'"],
["modes.js", "V.phase='fin';V.wait=5;V.plant&&(V.last=V.plant);if(t===0)V.us++;else V.them++;c.say((t===0?'MANCHE GAGNÉE':'MANCHE PERDUE')+' · '+why,4.5);c.tone(t===0?880:220,.2,.6)}", "V.phase='fin';V.plant&&(V.last=V.plant);if(t===0)V.us++;else V.them++;V.wait=X.MA.finRd(t,why)}"],
# ---------- modes_plus.js ----------
["modes_plus.js", "import {arbre,STYLE_T} from './tournoi.js';", "import {arbre,STYLE_T} from './tournoi.js';\nimport {manches} from './manche.js';"],
["modes_plus.js", "export const cartesDe=(m,L)=>{const q=", "export const cartesDe=(m,L)=>{/* two against two has maps of its own */if(m==='esc'||m==='tournoi'){const E=L.filter(k=>k.esc);if(E.length>2)return E}const q="],
["modes_plus.js", "function annonce(){const t=S.tir,n=V.round;", "function annonce(){if(X.MA.annonce())return;const t=S.tir,n=V.round;"],
["modes_plus.js", "X.begin=mode=>{ouvre();fini();", "X.begin=mode=>{X.MA.depart(mode);ouvre();fini();"],
["modes_plus.js", "wait:V.round===1?S.on==='esc'?6:4:3,t:40,", "wait:X.MA.attente(),t:40,"],
["modes_plus.js", "V.phase='fin';V.wait=2;if(t===0)V.us++;", "V.phase='fin';V.wait=X.MA.finit();if(t===0)V.us++;"],
["modes_plus.js", "function mot(){const[t,why,qui,u,e]=S.mot;", "function mot(){const[t,why,qui,u,e]=S.mot;if(X.MA){X.MA.fin(t,why,qui,u,e);return}"],
["modes_plus.js", "p.ami=q.pid;p.name=q.nom});S.noms=N;", "p.ami=q.pid;p.name=q.nom});const B_=c.rangs?.();if(B_)V.P.filter(p=>!p.me&&!p.ami).forEach((p,i)=>{p.name=B_[i]??p.name});S.noms=B_?.length>3?B_.slice(3).reverse():N;"],
["modes_plus.js", "X.fell=(a,by)=>{if(guest()", "X.fell=(a,by,head)=>{X.MA.tombe(a,by,head);if(guest()"],
["modes_plus.js", "moi().mort=1;G.dead=1e9;V.look=1.8;c.death(", "moi().mort=1;G.dead=1e9;if(X.MA.meurs(by,why,()=>c.watch()))return true;V.look=1.8;c.death("],
["modes_plus.js", "S.dern=m;camps();c.death({up:'TU CHANGES DE CAMP'", "S.dern=m;camps();if(X.MA.meurs(by,why))return true;c.death({up:'TU CHANGES DE CAMP'"],
["modes_plus.js", "else c.death({up:'TU TE RELÈVES',t:'Abattu',p},2.6);return true};", "else if(!X.MA.meurs(by,why,null,true))c.death({up:'TU TE RELÈVES',t:'Abattu',p},2.6);return true};"],
["modes_plus.js", "if(G.dead<=0&&V.phase==='jeu')mue(true)", "if(G.dead<=0&&V.phase==='jeu'&&!X.MA.occupe())mue(true)"],
["modes_plus.js", "function mue(at){if(at){", "function mue(at){X.MA.debout();if(at){"],
["modes_plus.js", "X.stop=()=>{ouvre();", "X.stop=()=>{X.MA.arret();ouvre();"],
["modes_plus.js", "X.draw=(dt,L)=>{if(!S.on)return;", "X.draw=(dt,L)=>{X.MA.draw(dt);if(!S.on)return;"],
["modes_plus.js", "if(!duel())return null;const q=S.anneau,M=", "if(!duel())return null;if(X.MA)return X.MA.hud();const q=S.anneau,M="],
["modes_plus.js", "X.vivants=vivants;return X}", "X.vivants=vivants;X.MA=manches(c,V,{S,X,net,guest,duel,image,mots:MOTS,tenue:i=>S.tir&&duel()?i===S.tir[0]?S.tir[1]:i===S.tir[2]?S.tir[3]:null:null,under:o.under,pv:()=>DUR.on?DUR.vie:100});return X}"],
# ---------- regles.js ----------
["regles.js", "const tenu=()=>G.on&&G.arene&&AM.V.phase==='pret';", "const tenu=()=>G.on&&G.arene&&(AM.V.phase==='pret'||AM.X.MA.tient());"],
["regles.js", "const SEUL=[[/chute|tomb/i,", "const SEUL=[[/du train/i,'est tombé du train','es tombé du train'],[/du toit/i,'est tombé du toit','es tombé du toit'],[/chute|tomb/i,"],
# ---------- entree.js: the vote ends the search ----------
["entree.js", "/** The level a bot shows: always the same for the same name. */\nconst niveauDe=n=>{let h=7;for(const q of String(n))h=h*31+q.charCodeAt(0)>>>0;return 1+h%54};", "import {niveauDe} from './manche.js';\nimport {vote} from './vote.js';\nimport {cartesDe} from './modes_plus.js';"],
["entree.js", "let S=null,noms=null,vrais=null;const garde={};", "let S=null,noms=null,vrais=null,derniers=null,memes=null;const garde={},VO=vote({maps:m=>{const L=c.maps.filter(k=>!k.zom);return m?cartesDe(m,L):L},pic:c.pic,tic:c.tic,son:c.ton,phone:c.phone,charge:id=>{if(!c.started())c.travelTo(id,true).catch(()=>{})}});c.vote?.(VO);\n/** Everybody is there and nobody has chosen the place: two of them, or the surprise. */\nfunction voter(){const s=S;s.vote=2;const q=VO.prepare(s.m,[{nom:moi(),pid:0,niveau:C.level?.().n}],s.N);VO.montre(q,{moi:0,camps:Array.isArray(BUTS[s.m]?.n)?BUTS[s.m].n:[2,14],up:modeDe(s.m)?.t,fin(id){if(S!==s)return;s.id=id;s.im=image(s.m,id);part()},quitte(){if(S===s)annule()}})}\n/** One more match with the same people: they vote again at once. */\nE.encore=m=>{memes=derniers;cherche(m)};"],
["entree.js", "const choisi=petit&&!!carteDe(k),id=petit?choisi?k:garde[m]??c.tire(m):null,", "const choisi=petit&&!!carteDe(k),vo=petit&&VO.faut(m,k),id=petit?choisi?k:vo?null:garde[m]??c.tire(m):null,"],
["entree.js", "const N=c.AI.names(tot-1).slice(0,tot-1);S={m,g,id,t0:now(),t:0,la:now(),D:3000+Math.random()*1100,", "const N=(memes??c.AI.names(tot-1)).slice(0,tot-1);S={m,g,id,vote:vo?1:0,t0:now(),t:0,la:now(),D:memes?90:3000+Math.random()*1100,"],
["entree.js", "S.T.sort((a,b)=>a-b);garde[m]=id;", "S.T.sort((a,b)=>a-b);garde[m]=id;memes=null;"],
["entree.js", "nom:petit?choisi?carteDe(id).t:'Carte au hasard':c.lieu.t,sous:petit?choisi?carteDe(id).s:'Elle est tirée au sort':c.lieu.s,", "nom:vo?'Deux maps au choix':petit?choisi?carteDe(id).t:'Carte au hasard':c.lieu.t,sous:vo?'Vous votez dès que tout le monde est là':petit?choisi?carteDe(id).s:'Elle est tirée au sort':c.lieu.s,"],
["entree.js", "setTimeout(()=>{if(S===s&&!c.started())c.travelTo(id,true)", "setTimeout(()=>{if(S===s&&!s.vote&&!c.started())c.travelTo(id,true)"],
["entree.js", "if(!S)return false;S=null;ferme();if(dit)c.tic();", "if(!S)return false;S=null;VO.ferme();ferme();if(dit)c.tic();"],
["entree.js", "if(S.fin&&t-S.fin>850&&E.force!==2)part()}", "if(S.fin&&t-S.fin>850&&E.force!==2){if(!S.vote)part();else if(S.vote<2)voter()}}"],
["entree.js", "function part(){const s=S;S=null;if(!ch.className)return;garde[s.m]=null;", "function part(){const s=S;S=null;if(!ch.className)return;garde[s.m]=null;derniers=s.N;VO.rangs=/^(esc|tournoi)$/.test(s.m)?s.N.slice():null;"],
["entree.js", "lieu(s.m,s.id);ferme();c.begin(", "lieu(s.m,s.id);ferme();VO.ferme();c.begin("],
["entree.js", "function lecons(m){const A=C.a.lecons??={},n=A[m]??0;A[m]=n+1;C.save();document.body.classList.remove('sauteur');if(m==='survie'||", "function lecons(m){const A=C.a.lecons??={},n=A[m]??0;A[m]=n+1;C.save();document.body.classList.remove('sauteur');/* two against two says it itself (manche.js) */if(m==='survie'||/^(esc|tournoi)$/.test(m)||"],
["entree.js", "min=I.net?2000:I.m==='sol'?1500:3000;", "min=/^(esc|tournoi)$/.test(I.m)?700:I.net?2000:I.m==='sol'?1500:3000;"],
["jeu.js", "tic:()=>click(1450),ici:()=>W.here?.id??null,", "tic:()=>click(1450),ton:(...a)=>{sound();tone(...a)},ici:()=>W.here?.id??null,"],
# ---------- the last screen, the options ----------
["autour.js", "<span>RELANCER</span>${phone?'':'<b>N</b>'}</div>`:''}`;", "<span>${encore===true?'RELANCER':encore}</span>${phone?'':'<b>N</b>'}</div>`:''}`;"],
["compte.js", "marque:1,degats:1,", "marque:1,ralenti:1,degats:1,"],
["menu.js", "+O.c('marque','Croix quand tu touches',YN)", "+(phone?'':O.c('ralenti','Ralenti quand tu tombes',YN))+O.c('marque','Croix quand tu touches',YN)"],
["menu.js", "const HELP={vue3:[", "const HELP={ralenti:['Ralenti','Quand tu tombes sur une petite map, tu revois les dernières secondes par les yeux de celui qui t’a eu. En escarmouche, la dernière élimination de chaque manche est remontrée. Une touche passe le film.'],vue3:["],
["menu.js", "'sprintAuto','marque','degats'],", "'sprintAuto','ralenti','marque','degats'],"],
]
T = {}
for f, o, n in L:
    if f not in T: T[f] = open(D + '/../../v191/Tout/' + f, encoding='utf8').read()
    k = T[f].count(o)
    if k != 1: print('À REPRENDRE', f, k, 'fois :', o[:120]); continue
    T[f] = T[f].replace(o, n)
open(D + '/corr.json.n', 'w', encoding='utf8').write(json.dumps(L, ensure_ascii=False, indent=0)); os.rename(D + '/corr.json.n', D + '/corr.json'); print('corr.json', len(L))
