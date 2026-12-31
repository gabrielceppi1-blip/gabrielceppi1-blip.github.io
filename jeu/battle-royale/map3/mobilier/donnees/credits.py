import json
R='/tmp/claude-0/s/676820219990/scratchpad/equipes/';A=json.load(open(R+'mobilier/sk/pris.json'));B=json.load(open(R+'libres/pris.json'));O=['MOBILIER DE RUE : a recopier dans combat-zone/CREDITS.md et jeu/menus/code/credits.js']
for k,q in [(k,A[k]) for k in A]+[(k,B[k]) for k in('velo_a','jardiniere3','tablepique2','lampadaire2') if k in B]: O.append('%s | « %s » par %s | %s | %s'%(k,q['nom'],q['auteur'],q['licence'],q['lien']))
O+=['ManholeCover004, Grate001 | ambientCG | CC0 | https://ambientcg.com','Affiches : WPA Posters, Library of Congress, domaine public (« No known restrictions on publication ») :'];import textes_mo as T
P={q['n']:q for q in json.load(open(R+'campagne/affiches/retenues.json'))};O+=['  « %s » %s'%(P[n]['titre'],P[n]['page']) for n in T.AFF if n in P]
open(R+'mobilier/CREDITS_AJOUT.txt','w').write('\n'.join(O)+'\n');print('credits',len(O),'manquent',[k for k in('velo_a','jardiniere3','tablepique2','lampadaire2') if k not in B])
