#!/bin/bash
# tout.sh [noms] : convertit chaque modele (un programme par modele, sous le verrou commun), saute ceux deja faits
E=/tmp/claude-0/s/676820219990/scratchpad/equipes;cd $E/remplit/modeles;P=$E/../blender/env/bin/python;export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=2
N="$*";[ -z "$N" ] && N=$(python3 -c "import sys;sys.path.insert(0,'donnees');from table_rp import M;import os;print(' '.join(n for n,c in M.items() if os.path.exists(c['src']+'/scene.gltf') and not os.path.exists('mod/%s.npz'%n)))")
for n in $N;do flock $E/calcul.lock timeout 100 nice -n 6 $P donnees/convertit_rp.py $n 2>&1 | grep -E "^==|RATE|Error" | cut -c1-260;done
