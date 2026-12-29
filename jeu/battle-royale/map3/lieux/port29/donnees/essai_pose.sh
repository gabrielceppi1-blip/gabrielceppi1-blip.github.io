#!/bin/bash
# copie des donnees du moment -> essai/pret3 (seulement ce que pose.py touche), verification, pose a blanc
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/equipes/port29; mkdir -p $D/essai/pret3 $D/essai/data3
for f in m2_carte.json m2_jeu.json m2_sol.bin.gz m2_paquets.json m2_loin.json m2_loin.bin.gz m2_mini.webp; do cp $S/equipes/final/pret3/$f $D/essai/pret3/; done; cp $S/equipes/final/data3/m2_plan.webp $D/essai/data3/; rm -f $D/donnees/avant_pr.npz
