#!/usr/bin/env python3
"""appliquer.py DOSSIER_JEU : refait le ménage du 28 décembre sur un dossier `jeu` (celui qui contient battle-royale/, moteur/, outils/…).
1. la surcouche en-attente/code et en-attente/interieurs entre dans les dossiers normaux ; 2. les fichiers morts partent ; 3. chaque bloc de coupes.json est retrouvé UNE fois et remplacé ; 4. construire.sh accepte qu'il n'y ait plus de surcouche.
Rien n'est écrit si un seul bloc manque : la liste des blocs introuvables s'affiche. --essai : contrôle seulement."""
import glob,json,os,shutil,subprocess,sys
I=os.path.dirname(os.path.abspath(__file__))+'/';J=sys.argv[1].rstrip('/')+'/';C=json.load(open(I+'coupes.json',encoding='utf8'))
lis=lambda p:open(p,encoding='utf8').read();T={};P={};mal=[]
if not os.path.isfile(J+'moteur/code/jeu.js'): sys.exit('pas un dossier jeu : '+J)
for p in glob.glob(J+'*/code/*.js'):
    if '/en-attente/' in p or '/sortie/' in p: continue
    n=os.path.basename(p)
    if n in P: sys.exit('même nom dans deux dossiers : '+n)
    P[n]=p;T[n]=lis(p)
# 1. la surcouche
for p in glob.glob(J+'en-attente/code/*.js'):
    n=os.path.basename(p);P.setdefault(n,J+'battle-royale/code/'+n);T[n]=lis(p)
N=J+'en-attente/interieurs/'
if os.path.isdir(N):
    for p in glob.glob(N+'*.js'): n=os.path.basename(p);P.setdefault(n,J+'battle-royale/code/'+n);T[n]=lis(p)
    if os.path.isfile(N+'retouches.json'):
        for f,a,b in json.load(open(N+'retouches.json',encoding='utf8')):
            c=T[f].count(a)
            if c==1: T[f]=T[f].replace(a,b)
            elif b not in T[f]: mal.append((f,'retouche des intérieurs ×%d'%c,a))
# 2. les fichiers morts
for n in C['supprimer']:
    if n in T: del T[n]
    else: print('déjà parti :',n)
# 3. les blocs
for f,L in C['blocs'].items():
    if f not in T: mal.append((f,'fichier absent',''));continue
    s=T[f];E=[]
    for a,b in L:
        c=s.count(a)
        if c==1: E.append((s.index(a),a,b))
        else: mal.append((f,'bloc trouvé %d fois'%c,a))
    E.sort(reverse=True)
    for i,a,b in E: s=s[:i]+b+s[i+len(a):]
    T[f]=s
if mal:
    print('RIEN N’A ÉTÉ ÉCRIT :',len(mal),'morceau(x) introuvable(s)')
    for f,q,a in mal: print(' -',f,':',q,':',a[:160].replace('\n','⏎'))
    sys.exit(1)
if '--essai' in sys.argv: sys.exit(print('tout est retrouvé, rien écrit') or 0)
for n in C['supprimer']:
    if n in P: os.path.isfile(P[n]) and os.unlink(P[n])
for n,t in T.items(): open(P[n],'w',encoding='utf8').write(t)
for d in('en-attente/code','en-attente/interieurs','outils/calc'):
    if os.path.isdir(J+d): shutil.rmtree(J+d)
if os.path.isfile(J+'outils/etapes/choix.cjs'): os.unlink(J+'outils/etapes/choix.cjs')
# 4. construire.sh
p=J+'outils/construire.sh';s=lis(p);a='if [ "$1" = --attente ]; then cp';b='if [ "$1" = --attente ] && ls "$J"/en-attente/code/*.js >/dev/null 2>&1; then cp';a2='[ "$2" = --interieurs ] && python3';b2='[ "$2" = --interieurs ] && [ -f "$J/en-attente/interieurs/poser.py" ] && python3'
for u,v in((a,b),(a2,b2)):
    if s.count(u)==1: s=s.replace(u,v)
    elif v not in s: print('construire.sh : ligne non retrouvée, à changer à la main :',u)
open(p,'w',encoding='utf8').write(s)
if os.path.isfile(J+'outils/index.py'): subprocess.run([sys.executable,'outils/index.py'],cwd=J,stdout=subprocess.DEVNULL)
print('ménage fait :',len(C['supprimer']),'fichiers de code en moins,',sum(map(len,C['blocs'].values())),'blocs changés')
