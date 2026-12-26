#!/bin/bash
cd /tmp/claude-0/s/676820219990/scratchpad/v27/multi; until grep -q FINI log/p2_av.log 2>/dev/null; do sleep 3; done
export LONG=900 VIDE=1 RED=4 GW=640 GH=360
MAXS=2400 MAXT=2500 MAPS=moulin,cite,moulin,cite,valbrune bash outils/lance.sh f2 partie.cjs 5
L=moulin,quai7,hameau,marche,lilas; VUES="" MAPS=$L bash outils/lance.sh t2 carte.cjs 5; HASH='#verif' VUES="" MAPS=$L bash outils/lance.sh t2_av carte.cjs 5
VIDE=0 HASH='#m2verif' GW=960 GH=540 VUES="m2_ok|22.4|clair|-33,-8.2|6,-9,1.5" bash outils/lance.sh m2 vues.cjs 5
