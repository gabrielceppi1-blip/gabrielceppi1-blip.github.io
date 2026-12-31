#!/bin/bash
# p1.sh NOM : copie essai/ avec col/, chemins des bots refaits (comme la pose), puis toute la marche
cd $(dirname $0); PY=../../../blender/env/bin/python
{ ./essai.sh essai col; # sousmarin : sa reparation ne se rejoue pas sur une map deja posee (rien a voir avec nous) : on garde celui de la map
for x in json bin; do ln -sfn $(realpath gel/pret)/idm_kit.$x essai/pret/idm_kit.$x; done
python3 ../chasse4/reseau.py essai/pret
[ -n "$SANS_CHEMINS" ] || OPENBLAS_NUM_THREADS=1 flock ../../calcul.lock timeout 400 $PY ../../nuit/chemins/chemins.py essai/pret essai/data; } > $1.essai.log 2>&1
./mesure.sh $1 $PWD/essai
