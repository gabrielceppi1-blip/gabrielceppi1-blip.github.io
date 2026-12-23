#!/bin/bash
# takes the corrections of the readers as they are now; the dress of the third person is the one of « habits »
cd /tmp/claude-0/s/676820219990/scratchpad/v17/final; for k in zombies_multi packs_comptes eau_quad_vue br_carte_film; do cp ../relecture/corr_$k.json .; done; cp ../habits/corr_habits.json .
python3 - <<'P'
import json
D='/tmp/claude-0/s/676820219990/scratchpad/v17/'
L=[x for x in json.load(open(D+'relecture/corr_assemblage_poids.json')) if x[0]!='vue3.js'];json.dump(L,open(D+'final/corr_assemblage_poids.json','w'),ensure_ascii=False,indent=0)
J=[["br_carte_film","page.html","ile=t==='L’Île'"[:60]],["br_carte_film","page.html","F.querySelector('h1').textContent=t;"[:60]]];json.dump(J,open(D+'final/juge.json','w'),ensure_ascii=False)
P
