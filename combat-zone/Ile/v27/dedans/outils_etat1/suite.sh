#!/bin/bash
# suite.sh : fin de la premiere passe, deuxieme passe, puis construction finale des pieces reparees et controle
cd "$(dirname "$0")"; while pgrep -f "repare.py mitoyenne_1b" > /dev/null; do sleep 3; done
python3 repare.py immeuble_zinc immeuble_coin gare > ../essai/repare2.log 2>&1
./tout_d.sh "$(python3 -c "
import json,re;B=json.load(open('blocages.json'));print(' '.join(n for n in open('../essai/liste.txt').read().split() if re.sub(r'_m\d$','',n) in B))")" "mitoyenne_1b mitoyenne_3b immeuble_cinema immeuble_arcades immeuble_zinc immeuble_coin pavillon_3 gare"
