#!/bin/bash
# suite.sh <photos> <bots> : photos puis essai avec bots, l'un apres l'autre
cd "$(dirname "$0")"; V=$(python3 w.py "ouvert_dehors|-4.6,-19.2|-5.6,-26,.9" "traversant|5.4,-38.9|-5,-38.4,.9|4.77" "quai|-6,-19.5|6,-10,.6" "mur_rampe|-4,-9.5|-16,-20,-.5|7.13" "halle_dedans|-22,-22.5|-44,-19,1.6" "route|-46,.5|-10,2,1.2" "cour|3,-26.5|26,-17,2.")
[ -n "$1" ] && ./vues3.sh $1 "$V"; [ -n "$2" ] && ./bots3.sh $2
