# niveaux.sh <skin>… : only the four levels and the bench (the person is already put together)
S=/tmp/claude-0/s/676820219990/scratchpad;C=$S/v25/corps;PY=$S/blender/env/bin/python; cd $C; export CORPS_OU=$C/jeu/
for n in "$@"; do b=$(python3 -c "import json;print('homme' if json.load(open('$C/skins/$n.json'))['base']=='h' else 'femme')"); cp jeu/budget.json jeu/sortie/budget_$n.json; nice -n 10 $PY outils/match25.py $n $b 2>&1 | grep -E "rror"; $PY outils/loin.py $n | tr "\n" " "; echo; done
nice -n 10 $PY outils/reunit.py $(ls jeu/sortie/corps_*.json | sed 's/.*corps_//;s/.json//') | tail -1 | cut -c1-60; echo NIVEAUX
