#!/bin/bash
# passe.sh nom : repare.log fini -> cols+lods, bouches, copie essai/, marcheurs dessus
cd $(dirname $0); E=$(realpath ../..); until grep -q FINI repare.log; do sleep 1; done
{ cp $E/nuit/collisions/cols.json col/; python3 reunit_lods.py
export DATA=$E/final/etat/data PRET=$E/final/etat/pret CARTE=$E/final/etat/pret OPENBLAS_NUM_THREADS=1
SORT=$PWD/tmp_l flock $E/calcul.lock timeout 58 $E/../blender/env/bin/python bouches.py
rm -rf base; ./essai.sh essai; python3 reseau.py essai/pret; } > passe.log 2>&1
T1=5 ./mesure.sh $1 $PWD/essai
