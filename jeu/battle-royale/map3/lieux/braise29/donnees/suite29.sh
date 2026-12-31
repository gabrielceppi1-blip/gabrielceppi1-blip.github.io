#!/bin/bash
# suite29.sh [vite] [noms] : rebatit (tout sauf les dalles), puis range les images du kit a cote des modeles
S=/tmp/claude-0/s/676820219990/scratchpad;cd $S/equipes/braise29/donnees;python3 patch29.py||exit 1
V=; [ "$1" = vite ] && { V=vite;shift; };N="$*";[ -n "$N" ] || N="$(for n in halle bureaux chaufferie quai cuve_1 cuve_2 cuve_3 cuve_4 cuve_5 tour pompes bassin tuyau_a tuyau_b pont rack;do echo entrepot_br_$n;done) cheminee_br_a cheminee_br_b cheminee_br_c"
bash py.sh bat_br.py $V $N </dev/null 2>&1 | grep -v tf_porte > ../bat29.log
python3 - <<'P'
import json,glob,re,os,shutil
s=set()
for f in glob.glob('../pret/*.json'): s|=set(re.findall(r'\w+\.webp',open(f).read()))
for f in s:
    if f.startswith('im_') and not os.path.exists('../pret/'+f): shutil.copyfile('../../batir/pret/'+f,'../pret/'+f)
P
grep -c FAIT ../bat29.log;grep -A6 -E "RATE|Error" ../bat29.log | head -20
