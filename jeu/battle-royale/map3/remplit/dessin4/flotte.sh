#!/bin/bash
# flotte.sh [centres x] : flotte4.py (final/flotte.py, sans relire tous les vieux kits) sur toute la zone, 16 carres de 410 m, 15 s chacun ; resultats dans fl/
cd $(dirname $0); . ./commun.sh; mkdir -p fl; Q=${CARRE:-essai}
for x in ${@:--449 -39 371 781}; do for y in -545 -135 275 685; do MAX=0 $L $PY flotte4.py $Q/pret $x,$y 205 .06 > fl/${x}_$y.log 2>&1 && mv $Q/flotte_$x.json fl/${x}_$y.json || echo "RATE $x,$y $(tail -1 fl/${x}_$y.log | cut -c1-120)"; done; done; echo FINI
