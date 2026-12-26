"""The list of the changes of this part in the files of the assembly: python3 fais_corr.py writes corr.json, each old text checked."""
import json, os
D = os.path.dirname(os.path.abspath(__file__)) + '/'; B = '/tmp/claude-0/s/676820219990/scratchpad/v19/BaseS/'
L = []; T = {}
def c(f, o, n):
    t = T.setdefault(f, open(B + f, encoding='utf8').read()); k = t.count(o); assert k == 1, (f, k, o[:100]); T[f] = t.replace(o, n); L.append([f, o, n])
M = 'menu.js'
c(M, "import {mien,nu,eviter} from './noms.js';", "import * as AF from './affiche.js';\nimport {jouer as pageJouer} from './jouer.js';\nimport {mien,nu,eviter} from './noms.js';")
c(M, "s.textContent=CSS;document.head.append(s)}", "s.textContent=CSS;document.head.append(s)}AF.installe();")
c(M, "function head(){const l=C.level()", "function head(){return JA.tete();const l=C.level()")
c(M, "const jours=()=>`<div class=\"bloc\">", """/** The poster: head, page JOUER, windows (jouer.js). */
const JA=pageJouer({me,C,c,F,fr,esc,AC,TABS,DAILY,things,art,RARES,groupe,salle,nomBeau,today,left,root:$('menu'),bas:(...a)=>bas(...a),BQ:()=>BQ,last:()=>last,draw:()=>draw(),lance:q=>lance(q),zombies(k){last=null;c.zombies(k)},ici:()=>famille(tab),pz:()=>typeof PZ==='undefined'?'':PZ.petit?.(true)??'',neuf:()=>({passe:ready()>0,arsenal:!me.vu.arsenal||AC.neuves(),boutique:me.vu.boutique!==me.jour,defis:prets()>0,caserne:typeof PZ!=='undefined'&&PZ.pret()}),S:{get mode(){return mode},get mmode(){return mmode},get pmode(){return pmode},set pmode(v){pmode=v},get pcarte(){return pcarte},set pcarte(v){pcarte=v}}});
const jours=()=>`<div class="bloc">""")
c(M, "function windows(){if(!win)return'';", "function windows(){if(!win)return'';{const w=JA.fenetre(win,err);if(w)return w}")
c(M, "tab==='jouer'?AC.page()", "tab==='jouer'?JA.page()")
c(M, "e.innerHTML=h;for(const[k,t,l]of keep)", "AF.pose(e,h);for(const[k,t,l]of keep)")
c(M, "V.view={jouer:'accueil',ligne:'multi'}[tab]", "V.view={ligne:'multi'}[tab]")
c(M, "if(d.zombies){last=null;", "if(JA.clic(d))return;if(d.zombies){last=null;")
c(M, "if(k==='j')lance('rapide');else", "if(k==='j')JA.lance();else")
c(M, "else if(libre&&k==='j'&&(tab==='br'", "else if(libre&&k==='enter'&&tab==='jouer'&&!root.contains(f)){e.preventDefault();c.tic();JA.lance()}else if(libre&&k==='j'&&(tab==='br'")
c(M, "return !C.isNew&&tab==='ligne'&&root", "return !C.isNew&&(tab==='ligne'||AF.plein())&&root")
c('vitrine.js', "const VIEWS={accueil:", "const VIEWS={jouer:[.10,1.40,3.15,0,1.33,0,26.5],accueil:")
c('vitrine.js', "/^(multi|br|accueil)$/", "/^(multi|br|accueil|jouer)$/")
c('jeu.js', "zombies:()=>SALON.open()", "zombies:k=>k?SALON.open('mode',k):SALON.open()")
c('ordre.py', '^(menu_|', '^(aff_|menu_|')
c(M, "'RETOUR':'FERMER'", "'Retour':'Fermer'")
c('persos.js', 'data-essayer="${k}">ESSAYER<', 'data-essayer="${k}">Essayer<')
for a, b in [('REGARDER LA PARTIE', 'Regarder la partie'), ('>REPRENDRE<', '>Reprendre<'), ('<h1>ÉLIMINÉ</h1>', '<h1>Éliminé</h1>'), ("'MENU':'PAUSE'", "'Menu':'Pause'"), ('>RELANCER<small>', '>Relancer<small>'), ('>CRÉER MON COMPTE<', '>Créer mon compte<')]: c(M, a, b)
json.dump(L, open(D + 'corr.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0); print(len(L), 'corrections')
