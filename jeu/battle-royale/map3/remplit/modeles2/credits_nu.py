"""credits_nu.py : CREDITS_AJOUT.txt, seulement les modeles presents dans le kit"""
import json,os,sys
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/modeles2/';sys.path.insert(0,D+'donnees');from table_nu import M
A=json.load(open(D+'sk/pris.json'));B=json.load(open(D+'../../libres/pris.json'));O=['MODELES NEUFS (nu_) : a recopier dans combat-zone/CREDITS.md et jeu/menus/code/credits.js'];vu=set()
for n,c in M.items():
    k=os.path.basename(c['src'])
    if not os.path.exists(D+'mod/%s.npz'%n) or k in vu: continue
    vu.add(k);q=(B if '/libres/' in c['src'] else A)[k];O.append('%s | « %s » par %s | %s | %s'%(k,q['nom'],q['auteur'],q['licence'],q['lien']))
open(D+'CREDITS_AJOUT.txt','w').write('\n'.join(O)+'\n');print('credits',len(O)-1)
