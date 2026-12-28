#!/bin/bash
# donnees3.sh : mini-carte, paquets, puis tous les fichiers du lien dans data/
cd "$(dirname "$0")"; set -e; python3 dessin3.py mini; [ -f paquets.json ] && python3 pose_paquet.py tous; python3 donnees3.py | cut -c1-500; python3 duel3.py ../data; du -ch $(python3 -c "import json;print(' '.join(e[1] for e in json.load(open('../data/fichiers.json')) if e[0].startswith('m2')))") | tail -1
