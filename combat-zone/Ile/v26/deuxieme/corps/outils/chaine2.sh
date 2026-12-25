# chaine2.sh <skin>… : a mounted skin -> its four levels, with the budget written in its recipe
S=/tmp/claude-0/s/676820219990/scratchpad;C=$S/v25/corps;PY=$S/blender/env/bin/python; cd $C; export CORPS_OU=$C/jeu/
for n in "$@"; do b=$(python3 -c "
import json;R=json.load(open('$C/skins/$n.json'));B=json.load(open('$C/jeu/budget.json'));B.update(R.get('budget',{}));json.dump(B,open('$C/jeu/sortie/budget_$n.json','w'));print('homme' if R['base']=='h' else 'femme')")
nice -n 10 $PY outils/match25.py $n $b > log/skins/n_$n.log 2>&1; grep -E "ECRIT|rror" log/skins/n_$n.log | tail -2; nice -n 10 $PY outils/loin.py $n 2>&1 | tail -1; done; echo CHAINE2
