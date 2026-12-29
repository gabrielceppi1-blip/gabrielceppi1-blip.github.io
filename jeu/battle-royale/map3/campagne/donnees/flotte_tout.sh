#!/bin/bash
# flotte_tout.sh : final/flotte.py autour de chaque scene et de chaque affiche de ville, lignes a nous seulement
cd /tmp/claude-0/s/676820219990/scratchpad/equipes/campagne/essai
python3 -c "
import json
for f,r in(('places',15),('murs',4)):
    for p in json.load(open('../donnees/%s.json'%f)): print('%s,%s %d'%(p['x'],p['y'],r))" | while read c r; do MAX=60 bash ../donnees/py.sh ../../final/flotte.py etat/pret $c $r </dev/null 2>&1 | grep -E "ca_|bo_|er_velo|pr_casiers|rror" | sed "s/^/$c /"; done > flotte.out; echo FINI >> flotte.out
