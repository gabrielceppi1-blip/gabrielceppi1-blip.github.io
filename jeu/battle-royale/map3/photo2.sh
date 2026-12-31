#!/bin/bash
# photo2.sh A,B : deux vues de vues39.py, nettes, l'une apres l'autre (au-dela la machine manque de memoire)
cd "$(dirname "$0")"; python3 vues39.py $1 v; REDUIT=${REDUIT:-1} bash photos_apres.sh v34; grep -v "##" jeu/sortie/v34_vues.log | grep " s {" | cut -c1-160
