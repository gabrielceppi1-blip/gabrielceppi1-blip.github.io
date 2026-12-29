#!/bin/bash
# tout.sh [vite] [noms] : assemble, batit, copie les images du kit
cd /tmp/claude-0/s/676820219990/scratchpad/equipes/gare29/donnees;python3 assemble.py || exit 1;bash py.sh bat_gm.py "$@" > ../bat.log 2>&1
python3 - <<'E'
import glob,re,os,shutil
s=set()
for f in glob.glob('../pret/entrepot_gm_*.json'): s|=set(re.findall(r'im_\w+\.webp',open(f).read()))
[shutil.copyfile('../../batir/pret/'+f,'../pret/'+f) for f in s if not os.path.exists('../pret/'+f)]
[os.remove('../pret/'+f) for f in os.listdir('../pret') if f.startswith('im_') and f not in s]
E
grep -a "RATE\|Error\|line " ../bat.log | cut -c1-260 | sort | uniq -c | head -${N:-24};tail -2 ../bat.log | cut -c1-200;echo FINI
