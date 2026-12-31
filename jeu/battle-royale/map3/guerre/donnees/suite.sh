#!/bin/bash
# suite.sh [map] : tout refaire sur une copie : places (celles qui sont bonnes restent), cachettes, deux poses, controles, photos. Modeles deja faits dans ../pret (sinon : prend_gu.py, images_gu.py, conv_gu.py, fab_gu.py)
cd $(dirname $0);bash copie.sh $1 >/dev/null;bash py.sh places_gu.py 2>&1 | grep "PAS\|Err\|places\|refaire\|radio" | cut -c1-200;cd ../essai;P="bash ../donnees/py.sh ../donnees"
$P/fixes_gu.py etat/pret 2>&1 | sed 's/np.float64(\([-0-9.]*\))/\1/g' | cut -c1-230 | grep "manoir\|moulin\|cachettes\|Err"
som(){ (cd etat/pret;(for f in m2_carte.json m2_jeu.json m2_paquets.json m2_loin.json;do md5sum <$f;done;for f in m2_sol.bin.gz m2_loin.bin.gz;do zcat $f|md5sum;done)|cut -c1-8|tr '\n' ' ');echo; }
for i in 1 2; do $P/pose.py etat/pret etat/data 2>&1 | cut -c1-300 | grep "TRACES\|groupes\|Err\|non rel\|autre equipe" | head -$((5-2*i+1)); som; done
$P/controle.py etat/pret 2>&1 | cut -c1-110;bash ../donnees/flotte_tout.sh 2>&1 | cut -c1-240 | tail -6
python3 ../donnees/vue_gu.py scenes "$(cat ../donnees/vues.txt)" 4 2>&1 | tail -1 | cut -c1-200;python3 ../donnees/planche_finale.py;echo SUITE FINIE
