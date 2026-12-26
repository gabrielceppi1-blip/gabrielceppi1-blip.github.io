#!/bin/bash
cd /tmp/claude-0/s/676820219990/scratchpad/v27/multi; export DEV=1 LONG=900 MAXS=1700 MAXT=1800 QUI=1 PRE=q1_ GW=960 GH=540 H=11 RED=2
SPOTS_ruines="mur1|10.7,1.3|-0.55|-0.1;b|-4,-33|3.14|0" SPOTS_cite="b|-12,-31|-2.8|0" SPOTS_fonderie="mur0|-13,10.9|-2.12|-0.12;sol|-13,13.6|-0.76|-0.42" SPOTS_valbrune="monu|3,2|0.8|0.05" MAPS=ruines,fonderie,cite,valbrune bash outils/lance.sh q1 pres.cjs 6
for z in valbrune ligne; do for h in 12.5 23.3; do VIDE=1 GARDE=1 RED=4 HEURE=$h MAPS=$z bash outils/lance.sh z_${z}_${h%.*} partie.cjs 5; done; done
