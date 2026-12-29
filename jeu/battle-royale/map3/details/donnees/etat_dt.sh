#!/bin/bash
# etat_dt.sh <pret de la map posee> <data> : refait la copie d'essai (../essai/pret, ../essai/data) avec des liens ; puis : bash essai.sh ; bash flotte.sh ; python3 flotte_nous.py
D=$(cd $(dirname $0)/..;pwd);rm -rf $D/essai/pret $D/essai/data;mkdir -p $D/essai/pret $D/essai/data;for f in $1/*;do ln -s $f $D/essai/pret/;done;for f in m2_carte.json m2_paquets.json m2_jeu.json;do rm $D/essai/pret/$f;cp $1/$f $D/essai/pret/;done;cp $2/fichiers.json $D/essai/data/
