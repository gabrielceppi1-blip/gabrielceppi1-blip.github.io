"""pose_code.py <dossier jeu> : les vieux modes (Partie rapide, Kill confirmé, Infecté, Escarmouche, Tournoi, Zombies) quittent le menu, les salles d'amis et les défis (ordre du joueur, 29 déc., 9 h).
Relançable. N'écrit rien si un passage manque. Pour les remettre : git, envoi 20785bba9."""
import sys,re
J=sys.argv[1].rstrip('/')+'/';W={};n=0
def lit(f): return W.get(f) or open(J+f,encoding='utf8').read()
def change(f,a,b,deja):
    global n
    t=lit(f)
    if deja in t: return
    if t.count(a)!=1: sys.exit(f'RATE {f} : {t.count(a)} fois « {a[:60]} »')
    W[f]=t.replace(a,b,1);n+=1
def coupe(f,a,z,b,deja):
    global n
    t=lit(f)
    if deja in t: return
    i=t.find(a);k=t.find(z,i)
    if i<0 or k<0 or t.count(a)!=1: sys.exit(f'RATE {f} : « {a[:60]} »')
    W[f]=t[:i]+b+t[k:];n+=1
coupe('menus/code/jouer.js',"\n ['rapide','Partie rapide'","].filter(Boolean)};\nconst lieu=","/* the old modes are gone until they are made again */","the old modes are gone until")
change('menus/code/menu.js',"zombies:['Tuer des zombies',40],","","/*sans zombies*/") if "zombies:['Tuer des zombies',40]," in lit('menus/code/menu.js') else None
change('menus/code/menu.js',"vagues:['Survivre à des manches',4],","","/*sans manches*/") if "vagues:['Survivre à des manches',4]," in lit('menus/code/menu.js') else None
change('menus/code/menu.js',"tab==='jouer'&&/^[jfh]$/","tab==='jouer'&&/^j$/","tab==='jouer'&&/^j$/")
change('menus/code/menu.js',"const exp=()=>EXPLOITS.map(","const exp=()=>EXPLOITS.filter(q=>!/^(nukes|dur|equipe|zombies|vague)$/.test(q.id)).map(","EXPLOITS.filter(q=>!/^(nukes")
change('menus/code/pages_vie.js',"'partout sauf en zombies'","'en Battle Royale'","kills:['Élimine 5 joueurs','en Battle Royale']")
for f in('moteur/code/jeu.js','en-attente/code/jeu.js'): change(f,"maps:ALL,zmaps:ZOM,","maps:ALL,zmaps:[],","maps:ALL,zmaps:[],")
coupe('en-ligne/code/reseau.js',"${tile('mme',g.map('base')","${r.joueurs.length===3?'':tile('duo'","","<div class=\"m tout\">${r.joueurs.length===3?''")
coupe('en-ligne/code/reseau.js',"${tile('survie',g.pic('menu_zombies.webp')","</div></section></div>`;\n   h+=line(","","un seul gagnant')}</div></section></div>`")
for f,t in W.items(): open(J+f,'w',encoding='utf8').write(t)
print(len(W),'fichiers,',n,'changements')
