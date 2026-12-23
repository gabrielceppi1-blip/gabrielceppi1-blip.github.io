#!/bin/bash
# GROUPES="a,b c,d" bash tout.sh <page> <folder> : a fresh page for each group of maps
cd /tmp/claude-0/s/676820219990/scratchpad/v17/multi
for g in ${GROUPES:-quai7,depot9,usine,base gare,ruines,port,cale scierie,hameau,chantier,casse marche,cite,ferme,bourg,lilas}; do OU=$2 SEUL=$g node multi.cjs $1 ${3:-1120} ${4:-630}; done; echo TOUT FINI
