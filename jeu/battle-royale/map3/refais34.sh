#!/bin/bash
# refais34.sh [ETAPES...] : routes, controle des passages, pose complete, essais. Journal : final/refais34.log
E=/tmp/claude-0/s/676820219990/scratchpad/equipes; P=$E/../blender/env/bin/python; exec > $E/final/refais34.log 2>&1; export REMPLIT=1 SEULS=montagnes,routes,foret,scenes,lieux,lieux2,idees,chantiers,stations,rues,foret2,metro,batiments,bords,rues3,geantes3,lieux3,secrets4,vie4,gares4,train; cd $E/voies
exec 7>>$E/../v16/calcul2.lock 8>>$E/../v16/calcul3.lock 9>>$E/../v16/calcul1.lock; flock 7; flock 8; flock 9
python3 $E/train/fait_neuf.py | tail -2 | cut -c1-300 && $P $E/remplit/virages/arrondi.py | tail -2 | cut -c1-300 && cp -r $E/remplit/virages/cuit/. $E/remplit/ && (cd $E/remplit/metro && $P fab_mt.py | tail -1 | cut -c1-200) || { echo RATE train; exit 1; }
$P prep.py | tail -1 | cut -c1-300 && node --max-old-space-size=9000 voies_neuf.mjs | tail -1 | cut -c1-300 || { echo RATE voies; exit 1; }
$P passage.py | tail -4 | cut -c1-300; flock -u 7; flock -u 8; flock -u 9; exec 7>&- 8>&- 9>&-; date -u +%T
cd $E/final && SUITE=1 bash prepare29.sh v34 3.9.1 "$(cat lieux_poses.txt)" ${*:-br59}; tail -3 jeu/sortie/v34.prep | cut -c1-300; echo TERMINE $(date -u +%T)
