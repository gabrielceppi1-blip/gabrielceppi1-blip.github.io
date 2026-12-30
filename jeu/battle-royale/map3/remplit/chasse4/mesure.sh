#!/bin/bash
# mesure.sh nom [dossier_etat] : toute la marche sur une map posee -> marche_nom.json, nom.log
W=$(cd $(dirname $0);pwd); export SORT=$W/tmp_$1; mkdir -p $SORT; A=""; [ -n "$2" ] && A="-e $2"; V="$W/../chasse3/va.sh $A"
{ $V prepare; $V tour ${T1:-5}; $V juge 8; $V traverse 4; $V liens; $V bilan; } > $W/$1.log 2>&1; cp $SORT/marche.json $W/marche_$1.json; echo FINI $(date -u +%H:%M) >> $W/$1.log
