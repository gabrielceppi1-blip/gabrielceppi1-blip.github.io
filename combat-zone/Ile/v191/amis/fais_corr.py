"""python3 fais_corr.py : builds corr.json (changes of the « amis » workshop) and checks each old text (once, in Base with the earlier changes)."""
import json,os
D=os.path.dirname(os.path.abspath(__file__));B=D+'/../Base/';L=[];T={}
def c(f,o,n):
    t=T.get(f) or open(B+f,encoding='utf8').read();k=t.count(o);assert k==1,(f,k,o[:120]);T[f]=t.replace(o,n);L.append([f,o,n])
# ---------- 1. The four new modes with friends: the menus and the room offer them ----------
for m in ("{id:'esc',t:'Escarmouche',","{id:'tournoi',t:'Tournoi d’escarmouche',","{id:'conf',t:'Kill confirmé',","{id:'inf',t:'Infecté',"):c('modes_plus.js',m,m+'net:1,')
c('reseau.js',"const NOMS={mme:'Match à mort par équipe',","const NOMS={esc:'Escarmouche',tournoi:'Tournoi d’escarmouche',conf:'Kill confirmé',inf:'Infecté',mme:'Match à mort par équipe',")
c('reseau.js',"${tile('duo',g.pic('carte.webp'),","${tile('esc',g.map('depot9'),'Toi et ton ami contre 2, armes au hasard')}${tile('tournoi',g.map('usine'),'8 équipes, une seule gagne')}${tile('conf',g.map('cale'),'Ramassez les plaques des ennemis')}${tile('inf',g.map('ruines'),'Survivez, ou changez de camp')}${tile('duo',g.pic('carte.webp'),")
# nine games to choose from: three in a line, beside the list of the players
c('reseau.js','<div class="m" style="grid-template-columns:1fr 1fr">','<div class="m tout">')
c('reseau.js',"#salon .m button:last-child{grid-column:1/-1}","#salon .d:has(.tout){grid-template-columns:1fr 2fr}#salon .sb:has(.tout){width:min(calc(1680*var(--u)),94vw)}")
# ---------- 2. « Infecté » between several computers: the host runs the infected and the survivors, each one keeps his own side as « us » ----------
M='modes_plus.js'
c(M,"for(const p of V.P)if(!p.me)naitre(p,true);o.me(true);c.say('INFECTÉ","S.gm=null;if(guest()){S.gm={g1:V.P[0].g1,g2:V.P[0].g2,inf:0};V.P.length=1}else for(const[i,q]of(net()?.crew??[]).filter(q=>q.pid).entries())Object.assign(V.P[1+i],{ami:q.pid,name:q.nom});for(const p of V.P)if(!p.me&&!p.ami)naitre(p,true);o.me(true);c.say('INFECTÉ")
c(M,"a.ally=p.team===0}for(const a of AI.actors)if(a.alive)a.alarm=null}","""a.ally=p.team===0;if(a.remote)a.mordu=p.inf?1:0}for(const a of AI.actors)if(a.alive)a.alarm=null}
/** A friend who has changed sides gets up with the look and the walk of the others of his side, on every screen. */
X.marche=(a,dt)=>{if(!a.sain){a.sain=a.kind;a.kind=MORTS[a.pid%MORTS.length]}if((a.coupT=(a.coupT??0)-dt)>0)return;const q=a.v>3.8?'z_sprint':a.v>1.7?'z_court':a.v>.3?'z_marche':'z_repos';PP.play(a,q,clamp(a.v/({z_sprint:5,z_court:2.6,z_marche:.95}[q]??1),.6,1.6))};c.net?.listen?.('griffe',(m,a)=>{if(a?.mordu){a.coupT=.6;PP.play(a,'z_frappe',1.25,true)}});""")
c(M,"shield:(d,by)=>by?.player?d:","shield:(d,by)=>by?.player||by?.remote?d:")
c(M,"if(p.me){camps();mue()}else{const a=p.a","if(p.me){camps();mue()}else if(p.ami)camps();else{const a=p.a")
c(M,"S.coup=.72;S.porte=.17;","S.coup=.72;S.porte=.17;net()?.send({k:'griffe'});")
c(M,"else SR.S.n=Math.min(SR.S.n,8);if(V.phase!=='jeu')return;\n","else SR.S.n=Math.min(SR.S.n,8);if(V.phase!=='jeu')return;if(guest()){if(S.av<=0)V.t=Math.max(0,V.t-dt);return}\n")
c(M,"(r.back-=dt)<=0&&!r.me){r.a=null;naitre(r,false)}","(r.back-=dt)<=0&&!r.me&&!r.ami){r.a=null;naitre(r,false)}")
c(M,"const m=moi();G.dead=3;if(!m.inf){m.inf=1;","const m=moi();G.dead=3;if(!m.inf){m.inf=1;if(S.gm)S.gm.inf=1;")
c(M,"V.phase==='arbre'?S.T.E.map(e=>[e.n,e.moi?1:0]):0]:0]:0;","V.phase==='arbre'?S.T.E.map(e=>[e.n,e.moi?1:0]):0]:0]:S.on==='inf'?[f2(S.av),S.dern?S.dern.me?0:S.dern.ami||-1:-1,V.why||'']:0;")
c(M,"dit(ev)}return false}\n","""dit(ev)}return false}
 if(S.on==='inf'){const m=moi(),av=S.av,L=new Map;S.av=x[0];for(const a of AI.actors)if(a.alive)L.set(a.name,a);for(const q of V.P){q.inf=q.pl?1:0;if(!q.me)q.a=L.get(q.name)??q.a}const pris=m.pl&&!S.gm.inf&&V.phase==='jeu';if(pris)S.gm.inf=1;Object.assign(m,S.gm);camps();if(pris)mue();else if(av>0&&S.av<=0){const q=V.P.find(q=>q.inf);if(q)c.say(q.name+' EST INFECTÉ',3);c.tone(110,.3,1.2);c.tone(147,.2,1.4)}
  const R_=vivants(),d=R_.length===1&&S.av<=0?R_[0]:null;if(d&&!S.dernier&&V.phase==='jeu')c.say(d.me?'TU ES LE DERNIER SURVIVANT : tiens jusqu’au bout':'DERNIER SURVIVANT : '+d.name,3.6);S.dernier=d;if(p==='bilan'){V.why=x[2];o.end(R_.length?!m.inf:!!m.inf&&x[1]!==net()?.pid);return true}return false}
""")
c(M,"X.col=p=>duel()?X.vie(p):p.pl||0;","X.col=p=>duel()?X.vie(p):S.on==='inf'?p.inf?1:0:p.pl||0;")
c('reseau.js',"else{a.veil=false;g.AI.legs(a)}","else{a.veil=false;if(a.mordu)g.BR.AM.X.marche(a,dt);else g.AI.legs(a)}")
# ---------- 3. The host leaves in the middle of one of them: the one who is left goes on, with bots ----------
c(M,"X.stop=()=>{ouvre();","""/** The host has gone. True: the match goes on here; false: it cannot; undefined: like the ordinary modes. */
X.releve=nom=>{if(!S.on)return;if(V.phase==='bilan'||!V.P.length)return false;if(S.on==='conf'){S.nev+=1000;for(const q of S.pl)q.name??='un joueur';return}const L=new Map,N=melange(c.names()),teint=t=>{const s=R(.9,1.1);return t?[s,s*.95,s*.9]:[s,s,s]};for(let i=AI.actors.length;i--;){const a=AI.actors[i];if(!a.puppet&&!a.remote)continue;if(a.alive&&!a.remote)L.set(a.name,a);AI.actors.splice(i,1)}V.guest=false;V.raid=25;V.hold=0;S.noms=N;
 for(const r of V.P)if(!r.me){if(r.name===nom)r.name=N.pop()??r.name;Object.assign(r,{ami:0,back:0,a:null,gun:0,tint:teint(r.team),kind:r.team?'raid':pick(['soldat','soldat2'])})}
 if(S.on==='inf'){const F=()=>pick(armesDe(Math.random()<.5?'pompe':'pm'));S.fuite=[null,null,null];S.fT=0;S.dernier=null;V.P.forEach((r,i)=>{if(r.me)return;const p=L.get(r.name);Object.assign(r,{g1:F(),g2:pick(armesDe('poing')),groupe:i%3,premier:0,kind:pick(['soldat','soldat2','raid'])});if(!p){r.back=R(1,2.5);return}const a=naitre(r,false,p);a.hp=Math.min(a.hp,Math.max(1,p.hp));a.yaw=a.look=p.yaw});camps();if(V.phase==='pret')V.wait=Math.max(V.wait,1);return true}
 if(S.T){for(const e of S.T.E)e.f??=e.moi?1:R(.8,1.25);S.tm=S.T.M[S.T.tour].map(()=>R(16,40))}if(V.phase==='arbre')return true;const f=V.us>=V.goal||V.them>=V.goal;S.rang=0;sol(S.nsol??S.ordre[0]);if(f){V.phase='fin';V.wait=1.5;return true}if(V.phase!=='fin')V.round=Math.max(0,V.round-1);manche();return true};
X.stop=()=>{ouvre();""")
c('modes.js',"tie,why,P,plus_]){const p=PH[ph];","tie,why,P,plus_]){if(V.mode==='inf'&&V.phase==='bilan')return;const p=PH[ph];")
c('modes.js',"function releve(){if(!tdm()||","function releve(nom){const xr=X.releve(nom);if(xr!==undefined)return xr;if(!tdm()&&V.mode!=='conf'||")
c('regles.js',"{if(!G.on||G.dead>1e6||G.spec||G.duel||c.film?.on","{if(!G.on||G.dead>1e6&&!G.arene||G.spec||G.duel||c.film?.on")
c('regles.js',"G.arene&&!AM.releve()","G.arene&&!AM.releve(nom)")
# what a friend shoots during the countdown or after the end of a round does not count, as for the host himself
c('reseau.js',"if(N.host&&z&&!z.remote&&z.alive){g.AI.S.boum","if(N.host&&z&&!z.remote&&z.alive&&!(G.arene&&g.BR.AM.V.phase!=='jeu')){g.AI.S.boum")
# the map that does not open at the host's: nobody stays for ever in front of « Chargement de la carte… »
c('reseau.js',"setTimeout(()=>{if(R===r&&need){need.clear();ripe()}},45000)})}","setTimeout(()=>{if(R===r&&need){need.clear();ripe()}},45000)}).catch(e=>{console.error('[carte]',e);if(R!==r||!need)return;const q=g.$('charge');if(q)q.style.display='none';g.stay?.();lache();r.message='La carte ne s’est pas ouverte. Relancez la partie.';publish()})}")
# ---------- 4. The graphics card: the match is kept before the game starts again (neuf/secours.js), and very large screens ask less of it ----------
c('jeu.js',"import {triche} from './triche.js';","import {triche} from './triche.js';\nimport {garder} from './secours.js';")
c('jeu.js',"cz.free=true;if(on())document.exitPointerLock();$('charge').style.display='flex';","cz.free=true;if(on())document.exitPointerLock();garder({C,NET,BR,quit:()=>quit(),carte:()=>W.here?.K.zom&&W.here.id});cz.manual=true;$('charge').style.display='flex';")
c('jeu.js',"[8,2,0][PRUDENT],gl.capabilities.maxSamples)});if(PRUDENT<2)","[8,2,0][PRUDENT],gl.capabilities.maxSamples,w*p*h*p>6e6?2:w*p*h*p>2.5e6?4:8)});if(PRUDENT<2)")
json.dump(L,open(D+'/corr.json.n','w',encoding='utf8'),ensure_ascii=False,indent=0);os.replace(D+'/corr.json.n',D+'/corr.json');print(len(L),'corrections')
