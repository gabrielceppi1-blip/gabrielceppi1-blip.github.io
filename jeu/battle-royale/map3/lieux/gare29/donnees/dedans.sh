#!/bin/bash
# dedans.sh <image> : les 6 vues de l'interieur (hall x2, buffet, salle d'attente, dortoir, grenier)
cd /tmp/claude-0/s/676820219990/scratchpad/equipes/gare29/donnees;rm -f ../essai/_w*
OFF=0 L=${L:-900} H=${H:-560} python3 vue_gm.py $1 "0.2,20.2,2.95>-0.3,4,4.9,88" "1.2,8.6,2.9>-7.6,14.6,3.3,80" "21.2,4.6,2.9>12.4,12.2,2.6,82" "-20.2,7.2,2.95>-11.2,3.2,2.5,86" "92.4,18.6,8.0>101.5,26.6,7.3,84" "56.9,22.9,10.1>67.1,20.2,9.2,86" $PLUS 2>&1 | tail -2 | cut -c1-300
