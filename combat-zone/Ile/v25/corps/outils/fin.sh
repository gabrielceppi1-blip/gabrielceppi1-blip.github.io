S=/tmp/claude-0/s/676820219990/scratchpad;C=$S/v25/corps;PY=$S/blender/env/bin/python; cd $C
while pgrep -f "outils/(suite|tout).sh" >/dev/null; do sleep 3; done
$PY outils/ligne.py h f
for s in h f; do flock $S/v16/blender.lock timeout 600 $PY outils/rendu.py sortie/l_$s.pkl 2>&1 | grep -E "IMG|FIN|rror"; done
python3 outils/planche.py lignes; python3 outils/planche.py 1 2 3 4 5; echo PLANCHES
