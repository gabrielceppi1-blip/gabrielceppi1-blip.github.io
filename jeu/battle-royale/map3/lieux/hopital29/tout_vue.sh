#!/bin/bash
# tout_vue.sh <image> vue… : rebatit tout (ou NOMS=…) puis photographie
cd /tmp/claude-0/s/676820219990/scratchpad/equipes/hopital29/donnees;[ "$NOMS" = rien ] || bash py.sh bat_sf.py $NOMS > ../batf.log 2>&1
python3 -c "
import json,glob,re,os
s=set()
for f in glob.glob('../pret/entrepot_sf_*.json'): s|=set(re.findall(r'[\w]+\.webp',open(f).read()))
for f in s:
    if f.startswith('im_') and not os.path.exists('../pret/'+f): os.system('cp ../../batir/pret/'+f+' ../pret/')
[os.remove('../pret/'+f) for f in os.listdir('../pret') if f.startswith('im_') and f not in s]"
rm -f ../essai/_w*;bash ../../place.sh python3 vue_lieu.py "$@" 2>&1 | grep -v triangles | cut -c1-200
