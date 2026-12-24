"""The hooks of autour.js in the files of the game, each old text checked. python3 fais_corr.py writes corr.json."""
import json, os
D = os.path.dirname(os.path.abspath(__file__)) + '/'; B = '/tmp/claude-0/s/676820219990/scratchpad/v19/BaseS/'
L = []; T = {}
def c(f, o, n):
    t = T.setdefault(f, open(B + f, encoding='utf8').read()); k = t.count(o); assert k == 1, (f, k, o[:100]); T[f] = t.replace(o, n); L.append([f, o, n])
M = 'menu.js'
c(M, "import {DUR} from './dur.js';", "import {DUR} from './dur.js';\nimport * as AU from './autour.js';")
# the options: list of the pages, enormous word, paint on the sliders
c(M, "let h=title('Options','1')+pills(P,page,'page')+'<section class=\"opt\">',side='';", "let h=AU.reglages(P,page,c.started()),side='';")
c(M, "value=\"${set[k]}\"><em>${f(set[k])}</em>", "value=\"${set[k]}\" ${AU.trait(set[k],a,b)}><em>${f(set[k])}</em>")
c(M, "if(tab==='options')h+='<div class=\"sombre\"></div>';", "if(tab==='options')h+=AU.nuit(live);")
c(M, "side=`<h3>Ton compte est à toi</h3><p>Tout est gardé sur ce PC en trois exemplaires : armes, accessoires, camouflages, pièces, niveau et réglages.</p><p>Si tu changes de PC ou que tu effaces ton navigateur, la copie enregistrée te rend tout. Garde-la pour toi : celui qui l’a peut reprendre ton compte.</p><p>La connexion avec Google, Steam et les autres arrivera avec le jeu en ligne.</p>`", "side=`<h3>Ton compte est à toi</h3><p>Tout est gardé sur ce PC, en trois exemplaires. Si tu changes de PC ou que tu effaces ton navigateur, la copie enregistrée te rend tout. Garde-la pour toi : celui qui l’a peut reprendre ton compte.</p>`")
c(M, "?'#ff8f7c':'#8fd377'}", "?'#ff8d6e':'#cfe0a4'}")
c(M, "keyName(keyOf(a)):'—'}</button>", "keyName(keyOf(a)):'Aucune'}</button>")
# pause, death
c(M, "function hold(){const s=c.state();", "function hold(){const s=c.state();return AU.arret(tab,s,{out,sure,neuve,me,pic:o=>V.pic(o,420,170),amis:c.net?.on&&c.net.others.length,mode:s.arene?(MODES().find(m=>m.id===s.arene)?.t??'Multijoueur')+(DUR.on?' · Hardcore':''):s.br?s.survie?'Zombies':'Battle Royale':'Entraînement'});")
# the big screens
E = 'ecrans.js'
c(E, "import {film} from './film.js';", "import {film} from './film.js';\nimport {ecran,apres} from './autour.js';")
c(E, "const body=(o,sec)=>`", "const body=(o,sec)=>ecran?ecran(o,sec):`")
c(E, "body(o,sec)+`<div class=\"suite\">${phone?'Touche l’écran':'Clique'} pour continuer</div>${o.encore?'<div class=\"relance\">RELANCER<b>N</b></div>':''}`);", "body(o,sec)+apres(phone,o.encore));")
c(E, "{if(go&&performance.now()-since>1200){x.stopPropagation();next()}}", "{if(go&&x.target?.closest?.('.a-relance')){x.stopPropagation();dispatchEvent(new KeyboardEvent('keydown',{code:'KeyN'}));return}if(go&&performance.now()-since>1200){x.stopPropagation();next()}}")
# the search and the picture of the place
N = 'entree.js'
c(N, "export function entree(c){", "import {recherche,trouvee,endroit} from './autour.js';\nexport function entree(c){")
c(N, "ch.innerHTML=`<div class=\"cga\">", "ch.style.setProperty('--k',1/tot);ch.innerHTML=recherche?recherche({up:D.up,tot,camps,m,moi:moi(),nom:petit?choisi?carteDe(id).t:'Carte au hasard':c.lieu.t,sous:petit?choisi?carteDe(id).s:'Elle est tirée au sort':c.lieu.s,im:choisi?im:'',phone:c.phone}):`<div class=\"cga\">")
c(N, "if(k!==S.n){q('.cno span').textContent=k;", "if(k!==S.n){q('.cno span').textContent=k;ch.style.setProperty('--k',k/S.tot);")
c(N, "L[i].classList.add('ok');", "L[i]?.classList.add('ok');")
c(N, "q('h1').textContent='Partie trouvée';", "trouvee(ch,S.id&&!S.choisi?S.im:'');")
c(N, "e.style.backgroundImage=`url(${S.im})`;", "")
c(N, "en.innerHTML=`<div class=\"evu\"", "en.innerHTML=endroit?endroit({im,t:K?.t??(m==='survie'?'La nuit des morts':c.lieu.t),s:K?.s??(m==='survie'?'':c.lieu.s),up:D.up,b:D.b,p:D.p}):`<div class=\"evu\"")
# the room of the zombies: the look only
Z = 'salon.js'
c(Z, "/** c: {C (account), N (network)", "import {zLieux,zSurvol,zMode,zSalle} from './autour.js';\n/** c: {C (account), N (network)")
c(Z, "document.body.append(e);\nconst R=", "document.body.append(e);zSurvol(e);\nconst R=")
c(Z, "function lieu(){return tete(", "function lieu(){return zLieux(c.maps.map(m=>{const r=recs()[m.id],s=c.SA().get(m.id);return{id:m.id,t:m.t,s:LIEUX[m.id]?.[1]??m.s??'',im:c.pic(m.id),note:[s&&'partie gardée, manche '+s.manche,r&&'record, manche '+r.manche].filter(Boolean).join(', ')}}),c.maps.some(m=>m.id===S.carte)?S.carte:c.maps[0].id);return tete(")
c(Z, "function mode(){const s=c.SA().get(S.carte);return tete(", "function mode(){const s=c.SA().get(S.carte);return zMode({nom:nom(S.carte),dit:S.fin?`Dernière partie : manche ${S.fin.manche}, ${fr(S.fin.tues)} éliminés.`:LIEUX[S.carte]?.[1]??'',code:S.code,erreur:S.dit,rec:S.rec?classement():'',L:[s&&['reprend',`Reprendre, manche ${s.manche+1}`,`gardée du ${date(s.date)}, ${fr(s.cash)} $`,1],['seul','Jouer seul',s?'nouvelle partie, elle remplace la gardée à la manche 5':'elle se garde toutes les 5 manches',!s],['ligne','Partie en ligne','de vrais joueurs, jusqu’à 4'],['prive','Partie privée','avec tes potes, et jusqu’à 3 bots'],!S.code&&['code','J’ai un code',''],['rec',S.rec?'Fermer les classements':'Classements','']]});return tete(")
c(Z, " return tete(esc(nom(r.carte||S.carte)),r.prive?'Privée':'En ligne'", " return zSalle({nom:nom(r.carte||S.carte),dit:T,sous:r.message&&r.message.replace(/…$/,'')!==T.replace(/…$/,'')?r.message:cherche&&n<2?'Personne pour l’instant : tu peux attendre, ou lancer maintenant.':'',n:r.etat==='compte'?r.compte:0,bots:r.prive&&r.hote?r.bots:null,rec:S.rec?classement():'',J:J.map(j=>({nom:j.nom,niveau:j.niveau,moi:j.moi,pret:j.pret,hote:j.hote,teinte:HUE[j.pid]??HUE[0]})),vides:Array.from({length:4-n},(_,i)=>i<bots?'Bot':r.prive?'Place libre':'<span class=\"pts\">Recherche de joueur</span>'),L:[r.etat!=='recherche'&&['pret',moi?.pret?'Prêt':'Je suis prêt',moi?.pret?'clique encore pour annuler':n<2&&!r.prive?'la partie part dès qu’un joueur arrive et qu’il est prêt':'',1],r.hote&&(r.prive||n<2)&&r.etat==='salon'&&['lance',n<2?r.prive&&bots?'Lancer avec mes bots':'Lancer maintenant':'Lancer sans attendre',''],r.prive&&r.code&&['lien',S.copie?'Lien copié':'Copier le lien d’invitation','ou donne ce code : '+r.code],r.hote&&r.etat==='salon'&&['carte','Changer de carte',''],['rec',S.rec?'Fermer les classements':'Classements','']]});return tete(esc(nom(r.carte||S.carte)),r.prive?'Privée':'En ligne'")
# the loading screen
P = 'page.html'
u = lambda t: __import__('re').sub(r'(-?\d*\.?\d+)u\b', r'calc(\1*var(--u))', t)
c(P, "h1{margin:0;font-size:clamp(34px,6vw,60px)", u("""#charge{color:#f3e9e2;background-color:#150b1a;font:500 24u/1.35 Affiche,"Segoe UI",sans-serif;text-shadow:0 0 12u rgba(18,8,20,.8)}#charge:before{background:linear-gradient(0deg,rgba(14,7,17,.94),rgba(14,7,17,.56) 27%,rgba(20,10,26,.05) 58%,rgba(20,10,26,.42)),linear-gradient(90deg,rgba(20,10,26,.62),rgba(20,10,26,.10) 58%,transparent)}
#charge h1{left:88u;top:auto;bottom:306u;padding:.12em .2em .16em 0;font-family:Affiche,"Arial Narrow",sans-serif;font-weight:800;font-stretch:75%;font-size:344u;line-height:.8;letter-spacing:-.012em;text-transform:none;white-space:nowrap;text-shadow:none;color:transparent;background:linear-gradient(97deg,#e4d6da 0%,#f6e9da 42%,#f9d0a6 80%,#f2a676 100%);-webkit-background-clip:text;background-clip:text;-webkit-mask:var(--usure,none) 0 0/860u;mask:var(--usure,none) 0 0/860u}#charge h1 b{font-weight:800;color:inherit}#charge.lieu h1{font-size:240u;bottom:300u}
#charge #sous,#charge.lieu #sous{left:96u;top:50u;font-size:24u;font-weight:500;letter-spacing:0;color:#c6b3c1;text-transform:lowercase}#charge #sous::first-letter{text-transform:uppercase}
#charge .conseil{left:96u;right:auto;bottom:112u;height:190u;max-width:1200u}#charge .conseil b{font-weight:700;font-stretch:78%;font-size:46u;line-height:1.18;letter-spacing:-.012em;text-transform:none}#charge .conseil p{margin:6u 0 0;max-width:1000u;font:500 24u/1.4 Affiche,"Segoe UI",sans-serif;color:#d9cbd6}
#charge #texte{left:96u;right:300u;bottom:96u;font-size:24u;color:#c6b3c1}#c_pc{right:96u;bottom:92u;font-size:46u;font-weight:700;font-stretch:78%;letter-spacing:-.012em}#fond{left:78u;right:78u;bottom:44u;height:40u;background:none}#fond::before{content:"";position:absolute;left:18u;right:18u;top:50%;height:2u;background:rgba(243,233,226,.18)}#barre{position:relative;background:none;overflow:hidden}#barre::before{content:"";position:absolute;left:0;top:0;bottom:0;width:calc(100vw - 156*var(--u));background:var(--p-long,linear-gradient(#d2491f,#d2491f) 0 50%/100% 40% no-repeat) 0 0/100% 100%}
@media(max-height:480px){#charge h1{left:38u;top:auto;bottom:210u;font-size:230u}#charge.lieu h1{font-size:170u;bottom:210u}#charge #sous,#charge.lieu #sous{left:44u;top:22u}#charge .conseil{left:44u;bottom:80u;height:120u}#charge #texte{left:44u;bottom:58u}#c_pc{right:44u;bottom:54u}#fond{bottom:16u}}
""") + "h1{margin:0;font-size:clamp(34px,6vw,60px)")
c(P, "<h1>COMBAT<br><b>ZONE</b></h1>", "<h1>Combat Zone</h1>")
c(P, "les bornes violettes".replace('les', 'Les', 1), "Les bornes violettes") if False else None
c(P, "q('barre'),{attributes:true,attributeFilter:['style']});", """q('barre'),{attributes:true,attributeFilter:['style']});
/* The letters and the paint of the poster, as soon as their files are there (they are the first ones). */{const D=document.documentElement,w=[['police_bricolage.woff2'],['aff_usure.webp','--usure'],['aff_trait_long.webp','--p-long']],pose=()=>{for(let i=w.length;i--;){const[k,v]=w[i],e=window.FICHIERS?.[k]??document.querySelector(`script[data-f="${k}"]`);let b=e instanceof Uint8Array?e:null,t='';if(e?.nodeType){if(!e.nextSibling&&document.readyState==='loading')continue;t=e.textContent.trim();if(!t)continue}if(!b&&!t)continue;w.splice(i,1);if(v){if(!t){for(let j=0;j<b.length;j+=8192)t+=String.fromCharCode(...b.subarray(j,j+8192));t=btoa(t)}if(!D.style.getPropertyValue(v))D.style.setProperty(v,`url(data:image/webp;base64,${t})`)}else{b??=Uint8Array.from(atob(t),x=>x.charCodeAt(0));new FontFace('Affiche',b,{weight:'200 800',stretch:'75% 100%'}).load().then(f=>document.fonts.add(f),()=>{})}}return!w.length};if(!pose()){const t=setInterval(()=>{if(pose()||window.cz?.ready)clearInterval(t)},60)}}""")
c('ordre.py', '        if n.startswith("film"): return 0', '        if n in ("police_bricolage.woff2", "aff_usure.webp", "aff_trait_long.webp"): return -1            # the loading screen wears them\n        if n.startswith("film"): return 0')
json.dump(L, open(D + 'corr.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0); print(len(L), 'corrections')
