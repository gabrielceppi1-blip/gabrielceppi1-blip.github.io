#!/bin/bash
# flotte_tout.sh : final/flotte.py autour de chaque scene et de chaque cachette, lignes a nous seulement (../essai/flotte.out)
cd /tmp/claude-0/s/676820219990/scratchpad/equipes/guerre/essai
python3 -c "
import json
for p in json.load(open('../donnees/places.json')): print('%s,%s %d'%(p['x'],p['y'],30 if p['sc']=='avion' else 17))
for p in json.load(open('../donnees/fixes.json')): print('%s,%s 9'%(round(p['coffre'][0],1),round(p['coffre'][1],1)))" | while read c r; do MAX=60 bash ../donnees/py.sh ../../final/flotte.py etat/pret $c $r </dev/null 2>&1 | grep -E "gu_|pr_barque|sf_m_brancard|bf_projecteur|vt_ru_herisson|grandbiblio|rror" | sed "s/^/$c /"; done > flotte.out; echo FINI >> flotte.out;wc -l < flotte.out;cut -c1-200 flotte.out | head -30
