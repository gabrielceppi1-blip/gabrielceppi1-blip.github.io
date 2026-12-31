#!/bin/bash
# essai.sh [voies] : la chaine des routes et pose_neuf dans virages/essai (copies ; final/etat en calque, intact). Sans « voies » : pose seule.
E=/tmp/claude-0/s/676820219990/scratchpad/equipes;D=$E/remplit/virages;X=$D/essai;P=$E/../blender/env/bin/python;export REMPLIT=1 VOIES=$X/voies/
cp $E/train/fait_neuf.py $D/terrain.py $X/train/;sed -i "s#equipes/train/#equipes/remplit/virages/essai/train/#" $X/train/*.py
python3 $X/train/fait_neuf.py|tail -1;$P $D/arrondi.py $CHERCHE|tail -14
for a in voies train;do sed -i "s#remplit/virages/essai/$a/#$a/#g;s#equipes/$a/#equipes/remplit/virages/essai/$a/#g;s#S+'$a/#S+'remplit/virages/essai/$a/#g" $X/voies/*.py $X/voies/*.mjs;done
cd $X/voies
if [ "$1" = voies ];then $P prep.py|tail -1|cut -c1-200;(flock 7;free -g|awk 'NR==2&&$7<10{exit 1}'||{ echo PAS ASSEZ DE MEMOIRE;exit 1; };node --max-old-space-size=9000 voies_neuf.mjs>$X/voies.log 2>&1) 7>>$E/../v16/calcul2.lock||{ tail -5 $X/voies.log;exit 1; };tail -1 $X/voies.log;$P passage.py|tail -5|cut -c1-300;fi
mountpoint -q $X/etat||{ mkdir -p $X/etat $X/ov/{haut,trav};mount -t overlay overlay -o lowerdir=$E/final/etat,upperdir=$X/ov/haut,workdir=$X/ov/trav $X/etat||exit 1; }
SOL_NEUF=$X/sol.npz flock $E/calcul.lock $P -u pose_neuf.py $E/serre/etat_31 $X/etat/pret $X/etat/data>$X/pose.log 2>&1;tail -2 $X/pose.log|cut -c1-300;date -u +%T
