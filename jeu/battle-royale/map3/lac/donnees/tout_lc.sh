#!/bin/bash
# tout_lc.sh : pose d'essai sur une copie de la map nue (deux fois), puis controle de ce qui flotte
S=/tmp/claude-0/s/676820219990/scratchpad;E=$S/equipes;D=$E/lac;cd $D/donnees;T=$D/essai/etat
bash copie.sh
bash py.sh terrain_lc.py $T/pret | cut -c1-600;node eau_lc.cjs | cut -c1-420;bash py.sh bat_lc.py herbe | grep -E 'RATE|Error'
bash py.sh verifie_lc.py $T/pret | cut -c1-900
for k in 1 2;do bash py.sh pose.py $T/pret $T/data | tail -6 | cut -c1-420;for f in m2_carte.json m2_jeu.json m2_loin.json m2_paquets.json;do md5sum < $T/pret/$f | cut -c1-8;done | tr '\n' ' ';for f in m2_sol.bin.gz m2_loin.bin.gz;do zcat $T/pret/$f | md5sum | cut -c1-8;done | tr '\n' ' ';echo;done
MAX=60 bash py.sh $E/final/flotte.py $T/pret "LE LAC" > $D/essai/flotte.log;grep -c . $D/essai/flotte.log;cut -c1-150 $D/essai/flotte.log | tail -${1:-14}
