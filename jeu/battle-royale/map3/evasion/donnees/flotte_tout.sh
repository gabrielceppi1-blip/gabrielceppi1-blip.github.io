#!/bin/bash
# flotte_tout.sh : final/flotte.py autour de chaque scene, lignes a nous (../essai/flotte.out)
cd /tmp/claude-0/s/676820219990/scratchpad/equipes/evasion/essai
python3 -c "
import json
for p in json.load(open('../PLACES.json')): print('%s,%s %d'%(p['x'],p['y'],p['r']))" | while read c r; do MAX=80 bash ../donnees/py.sh ../../final/flotte.py etat/pret $c $r </dev/null 2>&1 | sed "s/^/$c /"; done > flotte.out; wc -l < flotte.out; cut -c1-190 flotte.out | head -40
