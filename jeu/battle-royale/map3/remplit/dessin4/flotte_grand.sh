#!/bin/bash
# flotte.sh [centres x] : flotte4.py (final/flotte.py, sans relire tous les vieux kits) sur toute la zone, 16 carres de 410 m, 15 s chacun ; resultats dans fl/
cd $(dirname $0); . ./commun.sh; mkdir -p fl; Q=${CARRE:-essai}
for c in 576,-340,410 576,480,410 -39,275,205 -39,685,205 -39,-135,205; do IFS=, read x y r <<< $c; MAX=0 $L $PY flotte4.py essai/pret $x,$y $r .06 > fl/${x}_$y.log 2>&1 && mv essai/flotte_$x.json fl/${x}_$y.json || echo "RATE $x,$y"; date +%T; done; echo FINI
