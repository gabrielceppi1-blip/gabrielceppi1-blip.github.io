#!/bin/bash
# tout.sh : copie neuve, deux poses (memes sommes), marche a pied
S=/tmp/claude-0/s/676820219990/scratchpad/equipes;D=$S/evasion;T=$D/essai/etat;cd $D/donnees;bash copie.sh $S/final/vite/tout32
for k in 1 2;do bash py.sh pose.py $T/pret $T/data 2>&1 | tail -16 | cut -c1-420;for f in m2_carte.json m2_jeu.json m2_loin.json m2_paquets.json;do md5sum < $T/pret/$f | cut -c1-8;done | tr '\n' ' ';for f in m2_sol.bin.gz m2_loin.bin.gz;do zcat $T/pret/$f | md5sum | cut -c1-8;done | tr '\n' ' ';echo;done
bash py.sh controle.py $T/pret
