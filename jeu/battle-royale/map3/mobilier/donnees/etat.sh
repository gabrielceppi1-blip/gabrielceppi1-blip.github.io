#!/bin/bash
# etat.sh : l'etat d'essai de la map (../essai/pret, ../essai/data) : VERTIGE deja pose (copie de rue29/essai) + les lieux finis, poses par des COPIES de leurs scripts dans ../essai/cop (rien ne s'ecrit chez eux). 8 min.
S=/tmp/claude-0/s/676820219990/scratchpad;Q=$S/equipes;D=$Q/mobilier;P=$D/essai/pret;A=$D/essai/data;F=$Q/rue29/essai;X=$D/essai/cop
rm -rf $P $A $X;mkdir -p $P $A $X
cd $F/pret2 && for f in m2_* *_marque.json;do [ -f "$f" ] && [ $(stat -c %s "$f") -lt 60000000 ] && cp "$f" $P/;done;cp $F/data/* $A/
for q in $Q/*/;do n=$(basename $q);ln -s $q $X/$n;done
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
for l in hopital29 ecole lotissement marche phare plage;do
 rm $X/$l;mkdir $X/$l;for q in $Q/$l/*;do n=$(basename $q);[ $n = donnees ] || ln -s $q $X/$l/$n;done;cp -r $Q/$l/donnees $X/$l/donnees;rm -f $X/$l/donnees/avant_*.npz
 (cd $X/$l/donnees;bash $Q/place.sh nice -n 6 $S/blender/env/bin/python pose.py $P $A > $D/essai/pose_$l.log 2>&1;echo $l $? $(tail -c 200 $D/essai/pose_$l.log|tr '\n' ' '))
 find $P -maxdepth 1 -type f ! -name 'm2_*' ! -name '*_marque.json' -delete;rm -rf $X/$l
done;rm -rf $X;du -sh $P;echo FINI
