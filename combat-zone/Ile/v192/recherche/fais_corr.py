"""python3 fais_corr.py : corr.json, each old text found once in Base (1.9.1 + pose + manche + trio + bots + atouts + moi without its two lines of entree.js) with the earlier changes applied; then the same check on Tout + pose + manche + trio + bots + atouts, which is where it will really be put."""
import json, os
D = os.path.dirname(os.path.abspath(__file__)) + '/'; L = []; T = {}
def c(f, o, n):
    if f not in T: T[f] = open(D + 'Base/' + f, encoding='utf8').read()
    k = T[f].count(o); assert k == 1, (f, k, o[:140]); T[f] = T[f].replace(o, n); L.append([f, o, n])
def morceau(f, a, b):
    """The text from a to b (included), as it is."""
    if f not in T: T[f] = open(D + 'Base/' + f, encoding='utf8').read()
    i = T[f].index(a); return T[f][i:T[f].index(b, i) + len(b)]
# ---------- the search of the quick modes and of the Battle Royale ----------
c('entree.js', "import {recherche,trouvee,endroit} from './autour.js';", "import {endroit} from './autour.js';import {attente,plan,aussitot} from './attente.js';")
c('entree.js', "const N=(memes??c.AI.names(tot-1)).slice(0,tot-1);S={", "/* a match that never began has left its names there */if(vrais){c.AI.names=vrais;vrais=noms=null}const J=memes??c.AI.names(tot+5)/* some only pass */,N=J.slice(0,tot-1);S={")
c('entree.js', "D:memes?90:3000+Math.random()*1100,n:1,tot,", "P:(memes?aussitot:plan)(m,tot,camps),tot,")
c('entree.js', "etat:'',T:[]};for(let i=1;i<tot;i++)S.T.push(S.D*(.10+.86*((i-Math.random()*.7)/(tot-1))**.85));S.T.sort((a,b)=>a-b);", "etat:''};")
c('entree.js', "ch.innerHTML=recherche?recherche({", "S.a=attente?attente(ch,{plan:S.P,N,X:J.slice(tot-1),ton:c.ton,quitte:()=>annule(),")
c('entree.js', "const t=S.t,k=S.T.filter(x=>x<=t).length+1,q=s=>ch.querySelector(s);", "const t=S.t;")
c('entree.js', morceau('entree.js', " const e=(n-S.t0)/1000|0,u=", "e.classList.add('sort')}}"), " if(!S.fin&&S.a.pas(t/1000,(n-S.t0)/1000))S.fin=t;if(S.fin&&!S.dit){S.dit=1;const v=S.id&&!S.choisi;S.a.trouvee(v?S.im:'',v?carteDe(S.id):null)}")
c('entree.js', "annule()}else if(!/^(Enter|Space|Tab|F\\d+)$/", "annule()}else if(/Enter$/.test(e.code)&&!e.repeat&&document.activeElement?.parentNode!==ch&&S.a.presse()){e.preventDefault();e.stopImmediatePropagation()}else if(!/^(Enter|Space|Tab|F\\d+)$/")
c('autour.js', "const im={},image=k=>", "export const im={},image=k=>")
# ---------- the players online ----------
c('jeu.js', "import {entree} from './entree.js';", "import {entree} from './entree.js';import {compteur} from './presence.js';")
c('jeu.js', "const cz=window.cz={menu:true,", "const cz=window.cz={menu:true,/* {n, la}: the players online (presence.js) */enLigne:compteur({started:()=>started}),")
# ---------- the zombies: the search is true, its steps and its ms too ----------
c('reseau.js', "const ROOM=new Set([", "const ROOM=new Set(['ping','pong',")
c('reseau.js', "function room(o,from){", """/** How long a word takes to go to the other computer and to come back, truly measured while we wait in the room: the host asks each one every two seconds and tells the figures to all. N.ms: {number of the player: ms}. */
N.ms={};function sonde(o,from){if(o.k==='ping'){N.ms={};for(const[p,v]of Array.isArray(o.L)?o.L:[])if(+v>=0)N.ms[p===R.me?0:p|0]=Math.round(+v);hubb.send({k:'pong',t:o.t},hostLink);return}const d=performance.now()-o.t;if(R.host&&d>=0&&d<9000)N.ms[from]=N.ms[from]===undefined?Math.round(d):Math.round(N.ms[from]*.5+d*.5)}
setInterval(()=>{if(!R||!/^(salon|compte)$/.test(R.etat)){N.ms={};return}if(!R.host)return;const V=R.J.filter(j=>j.link);for(const p in N.ms)if(!V.some(j=>j.pid==p))delete N.ms[p];if(V.length)hubb.send({k:'ping',t:Math.round(performance.now()*10)/10,L:Object.entries(N.ms).map(([p,v])=>[+p,v])},V.map(j=>j.link))},2000);
function room(o,from){if(o.k==='ping'||o.k==='pong'){if((o.k==='ping')!==R.host)sonde(o,from);return}""")
c('reseau.js', "R.J=R.J.filter(q=>q!==j);", "R.J=R.J.filter(q=>q!==j);if(R.etat!=='partie')R.message=j.nom+' est parti';")
c('recherche.js', "for(let i=1;i<=SLOTS;i++){const w=await h.hub.open(id(l,i));if(me!==turn)return;if(w==='ok'){at={l,i};h.host(q);", "for(let i=1;i<=SLOTS;i++){h.say(i<2?'On regarde si une salle est déjà ouverte':'Cette salle ne va pas, on essaie la suivante');const w=await h.hub.open(id(l,i));if(me!==turn)return;if(w==='ok'){at={l,i};h.host(q);")
c('recherche.js', "if(w!=='pris'){h.fail(w);return}const v=", "if(w!=='pris'){h.fail(w);return}h.say('Une salle est ouverte, on frappe à la porte');const v=")
c('recherche.js', "if(h.alone()){await look(me);if(me!==turn||!h.waiting())return;h.say(performance.now()-t0>40000?'Personne d’autre ne cherche en ce moment. Attends encore, ou lance la partie seul.':'Recherche de joueurs…')}", "if(h.alone()){h.say('Ta salle est ouverte, on frappe aux autres');const s=await look(me);if(me!==turn||!h.waiting())return;if(h.alone())h.say(performance.now()-t0>40000?'Personne d’autre ne cherche en ce moment. Attends encore, ou lance la partie seul.':s?`On a frappé aux ${s} autres salles : personne pour l’instant`:'Personne pour l’instant, ta salle reste ouverte')}")
c('recherche.js', "if(me!==turn||!F.length||!h.waiting()||!h.alone())return;const b=", "if(me!==turn||!F.length||!h.waiting()||!h.alone())return L.length;const b=")
c('salon.js', "J:J.map(j=>({nom:j.nom,niveau:j.niveau,", "temps:cherche,J:J.map(j=>({nom:j.nom,pid:j.pid,niveau:j.niveau,")
c('salon.js', "function draw(){if(!S.on)return;", """/** What moves without drawing the page again: the time since the search began, and the ms, really measured (reseau.js). */
let debut=0;const vit=()=>{const r=R(),ici=S.on&&inside(r)&&!r.prive;if(!ici){debut=0}else debut||=performance.now();if(!S.on)return;const t=e.querySelector('.at-temps'),s=(performance.now()-debut)/1000|0,h=debut?`Temps ${s/60|0}:${String(s%60).padStart(2,'0')}`:'';if(t&&t.textContent!==h)t.textContent=h;for(const u of e.querySelectorAll('[data-ms]')){const v=N.ms?.[u.dataset.ms],w=v===undefined?'':v+' ms';if(u.textContent!==w){u.textContent=w;u.className=v<45?'':v<80?'b':'c'}}};setInterval(vit,400);
function draw(){if(!S.on)return;""")
c('salon.js', "const i=e.querySelector('input');if(i){if(v)", "vit();const i=e.querySelector('input');if(i){if(v)")
c('salon.js', "const CSS=`", "const CSS=`#zs .at-temps{display:block;margin-top:calc(6*var(--u));font:500 calc(24*var(--u))/1.35 Affiche;color:#c6b3c1}#zs .at-gens [data-ms]{text-decoration:none;margin-left:calc(16*var(--u));font:600 calc(22*var(--u))/1 Affiche;letter-spacing:0;color:#cfe0a4}#zs .at-gens [data-ms].b{color:#ffd98a}#zs .at-gens [data-ms].c{color:#ff9d7d}")
c('autour.js', "<b>${esc(d.dit)}</b><span>${esc(d.sous)}</span></p>`", "<b>${esc(d.dit)}</b><span>${esc(d.sous)}</span>${d.temps?'<small class=\"at-temps\"></small>':''}</p>`")
c('autour.js', "niveau ${j.niveau}</small><em>${j.pret?'prêt'", "niveau ${j.niveau}</small>${j.moi?'':`<u data-ms=\"${j.pid}\"></u>`}<em>${j.pret?'prêt'")
json.dump(L, open(D + 'corr.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1); print(len(L), 'corrections, texte ancien le plus long', max(len(q[1]) for q in L))
