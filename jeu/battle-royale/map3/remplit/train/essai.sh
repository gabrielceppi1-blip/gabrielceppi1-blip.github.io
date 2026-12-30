#!/bin/bash
# essai.sh [complet] : pose_neuf.py (puis tout jusqu'aux chemins) sur train/essai = calque (overlay) pose sur final/etat, qui reste intact
E=/tmp/claude-0/s/676820219990/scratchpad/equipes;T=$E/train;P=$E/../blender/env/bin/python;export REMPLIT=1 SUITE=1
export SEULS=montagnes,routes,foret,scenes,lieux,lieux2,idees,chantiers,stations,rues,foret2,metro,batiments,bords,rues3,geantes3,lieux3,train
mountpoint -q $T/essai||mount -t overlay overlay -o lowerdir=$E/final/etat,upperdir=$T/ov/haut,workdir=$T/ov/trav $T/essai||exit 1
if [ "$1" = complet ];then python3 - <<'p'
E='/tmp/claude-0/s/676820219990/scratchpad/equipes/';t=open(E+'final/pose_lieux.py',encoding='utf8').read();a="D=F+'etat/data/';P=F+'etat/pret/'";assert t.count(a)==1 and t.count("\nAV=lis(")==1
open(E+'train/pose_essai.py','w',encoding='utf8').write(t.replace(a,"D=Q+'train/essai/data/';P=Q+'train/essai/pret/'").split("\nAV=lis(")[0].replace("F+'etat/","Q+'train/essai/")+"\nprint('FIN ESSAI',round(time.time()-T0),'s')\n")
p
cd $T;python3 -u pose_essai.py
else export SOL_NEUF=$T/sol_essai.npz;$P -u $E/voies/pose_neuf.py $E/serre/etat_31 $T/essai/pret $T/essai/data;fi
