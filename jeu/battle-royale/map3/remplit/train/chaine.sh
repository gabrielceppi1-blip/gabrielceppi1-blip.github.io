#!/bin/bash
# chaine.sh : voies + pose_neuf sur la copie train/essai, puis les controles de la voie. Journal : chaine.log
E=/tmp/claude-0/s/676820219990/scratchpad/equipes;P=$E/../blender/env/bin/python;export REMPLIT=1;cd $E/train;python3 fait_neuf.py||exit 1;cd $E/voies
$P prep.py | tail -1 | cut -c1-200;node --max-old-space-size=9000 voies_neuf.mjs > $E/train/voies.log 2>&1||{ tail -5 $E/train/voies.log;exit 1; };grep voirie $E/train/voies.log | cut -c1-420
cd $E/train;bash essai.sh > essai.log 2>&1;tail -3 essai.log | cut -c1-300;$P terrain.py essai/pret/ 
