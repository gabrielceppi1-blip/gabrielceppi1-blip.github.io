#!/bin/bash
# tout.sh : copie neuve, places, murs, deux poses d'essai (memes sommes ?), marche
cd $(dirname $0);bash copie.sh >/dev/null;[ "$1" = vite ] || { bash py.sh places.py | tail -1;bash py.sh choix.py | cut -c1-${2:-700};bash py.sh murs.py | cut -c1-600; }
cd ../essai;for i in 1 2;do bash ../donnees/py.sh ../donnees/pose.py etat/pret etat/data | cut -c1-330 | head -$((i==1?9:1));(cd etat/pret;(for f in m2_carte.json m2_jeu.json m2_paquets.json m2_loin.json;do md5sum <$f;done;for f in m2_sol.bin.gz m2_loin.bin.gz;do zcat $f|md5sum;done)|cut -c1-8|tr '\n' ' ');echo;done
bash ../donnees/py.sh ../donnees/controle.py etat/pret | cut -c1-110
