#!/bin/bash
# tout_p.sh <sortie> <journal> [vite] : toutes les pieces (maisons, immeubles, chateau, stade, cimetiere) puis le butin d'origine puis les controles ; temoin <journal>.fini
O=$(cd "$(dirname "$0")" && pwd); cd $O; export SORTIE27=$1; J=$2; echo en cours > $J.fini; mkdir -p $1
./py.sh batir27.py $(cat ../essai/liste.txt) chateau_cour chateau_sud chateau_est chateau_logis chateau_ouest cimetiere stade_sud stade_ouest $3 > $J.bat 2>&1; echo batis > $J.fini
python3 butin_d.py $1 > $J.but 2>&1
for d in ../../lieux/modeles ../../lieux2/modeles; do for f in $d/*.json $d/*.bin; do [ -e "$1/$(basename "$f")" ] || ln -s "$(realpath $f)" "$1/$(basename "$f")"; done; done
./py.sh controle27.py $(cat ../essai/lieux.txt) > $J.ctl 2>&1; echo ok > $J.fini
