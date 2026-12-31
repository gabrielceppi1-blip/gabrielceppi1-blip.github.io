#!/bin/bash
# fin29.sh : suite29.sh, puis coffres et butin sur la copie, puis les vues (planche.jpg)
S=/tmp/claude-0/s/676820219990/scratchpad;cd $S/equipes/fete29/donnees
bash ../../place.sh bash suite29.sh > ../suite.out 2>&1
cp ../../final/data3/m2_placements.json ../essai/data/;cp ../../final/data3/m2_lieux.json ../essai/data/lieux0.json
bash py.sh ../../final/butin_lieux.py ../essai/pret2 ../essai/data > ../butin.log 2>&1
bash vues.sh ../planche.jpg > ../vues.log 2>&1;echo OK >> ../vues.log
