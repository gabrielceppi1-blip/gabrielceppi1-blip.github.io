S=/tmp/claude-0/s/676820219990/scratchpad;C=$S/v25/corps;PY=$S/blender/env/bin/python; cd $C
for n in ${@:-1h 3h 5h 4h 2h 1f 3f 5f 4f 2f}; do $PY outils/fiche.py $n || { echo "RATE $n"; continue; }; flock $S/v16/blender.lock timeout 900 $PY outils/rendu.py sortie/f_$n.pkl 2>&1 | grep -E "IMG|FIN|rror"; echo "$n $(date -u +%H:%M:%S)"; done; echo TOUT
