#!/bin/bash
# va.sh [-e dossier_etat] commande [parts] : lance marche.py (ou PY=…) part par part (58 s au plus chacune, un calcul a la fois) ; dit RATE si une part echoue
set -o pipefail; E=/tmp/claude-0/s/676820219990/scratchpad/equipes; F=$E/final/etat; [ "$1" = -e ] && { F=$2; shift 2; }
export DATA=$F/data PRET=$F/pret CARTE=$F/pret NUMBA_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1
n=${2:-0}; f=${PY:-marche.py}; for i in $( [ $n = 0 ] && echo x || seq 0 $((n-1)) ); do flock $E/calcul.lock timeout ${T:-58} $E/../blender/env/bin/python $(dirname $0)/$f $1 $( [ $i = x ] || echo $i/$n ) 2>&1 | tail -4 || echo "RATE $1 $i"; done
