#!/bin/bash
# tout_q.sh <dossier> <journal> : TOUTES les pieces avec les memes outils, puis butin d'origine, puis passages et butin repares (repare2), puis arrets invisibles. Temoin <journal>.fini
O=$(cd "$(dirname "$0")" && pwd); cd $O; mkdir -p $1; export SORTIE27=$(realpath $1) PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=2; J=$2; P=../../../blender/env/bin/python; echo en cours > $J.fini
./py.sh batir27.py $(cat ../essai/liste.txt) chateau_cour chateau_sud chateau_est chateau_logis chateau_ouest cimetiere stade_sud stade_ouest > $J.bat 2>&1; echo batis > $J.fini
python3 butin_d.py $SORTIE27 > /dev/null
for d in ../../lieux/modeles ../../lieux2/modeles; do for f in $d/*.json $d/*.bin; do [ -e "$SORTIE27/$(basename "$f")" ] || ln -s "$(realpath $f)" "$SORTIE27/$(basename "$f")"; done; done
nice -n 5 $P repare2.py $SORTIE27 plein $(cat ../essai/lieux.txt | tr ',' ' ') > $J.rep 2>&1; echo repare > $J.fini
$P fantomes.py $SORTIE27 $(cat ../essai/lieux.txt | tr ',' ' ') > $J.fan 2>&1; echo ok > $J.fini
