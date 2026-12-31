#!/bin/bash
# tout_rp.sh : marche a pied, pose deux fois sur une copie, puis ce qui flotte
E=/tmp/claude-0/s/676820219990/scratchpad/equipes;D=$E/reperes;cd $D/donnees;T=$D/essai/etat;[ -n "$SANSCOPIE" ] || bash copie.sh
for s in aq ob ci;do RP=$s bash py.sh terrain_rp.py $T/pret | cut -c1-500;RP=$s bash py.sh verifie_rp.py $T/pret | grep -E "ATTEINT|BOTS|COFFRES \[|Error" | cut -c1-700;done
for k in 1 2;do bash py.sh pose.py $T/pret $T/data | grep -v "^peint" | cut -c1-330;for f in m2_carte.json m2_jeu.json m2_loin.json m2_paquets.json;do md5sum < $T/pret/$f | cut -c1-8;done | tr '\n' ' ';for f in m2_sol.bin.gz m2_loin.bin.gz;do zcat $T/pret/$f | md5sum | cut -c1-8;done | tr '\n' ' ';echo;done
rm -f $D/essai/flotte.log;for c in "-140,-496:85" "456,414:45" "330,-540:62";do MAX=60 bash py.sh $E/final/flotte.py $T/pret "${c%:*}" ${c#*:} >> $D/essai/flotte.log;done;cut -c1-170 $D/essai/flotte.log | tail -40
