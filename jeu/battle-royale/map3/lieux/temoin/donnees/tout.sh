#!/bin/bash
# tout.sh [neuf] : pose sur une copie (essai/pret3 + essai/data), fait les donnees du jeu, le butin, puis jeu/sortie/lien
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/equipes/temoin; cd $D/donnees; set -e; PY="nice -n 5 $S/blender/env/bin/python"; export PYTHONDONTWRITEBYTECODE=1 TF_PRET=${TF_PRET:-pret_neuf/}
rm -rf ../essai/pret3 ../essai/data; cp -r ../base/pret3 ../essai/pret3; cp -r ../base/data ../essai/data; rm -f avant_tf.npz
$PY pose.py ../essai/pret3 ../essai/data; python3 data_tf.py | tail -1 | cut -c1-200; $PY $S/equipes/final/butin_lieux.py ../essai/pret3 ../essai/data | tail -4 | cut -c1-400
python3 - <<'P'
import json,os
E='/tmp/claude-0/s/676820219990/scratchpad/equipes/temoin/essai/fichiers.json';L=json.load(open(E))
for q in L: q[2]=os.path.getsize(q[1])
json.dump(L,open(E,'w'))
P
$PY $S/equipes/final/flotte.py ../essai/pret3 TÔLE-FROIDE 95 | grep -v "^   .*grillage" | cut -c1-190 | head -${N:-30}; cd ..; python3 donnees/lien_essai.py essai/fichiers.json | cut -c1-120; echo MONTE
