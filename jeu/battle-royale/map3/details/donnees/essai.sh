#!/bin/bash
# essai.sh : modeles, deux poses sur la copie d'essai (meme resultat ?), objets qui flottent dans tous les lieux
S=/tmp/claude-0/s/676820219990/scratchpad/equipes;D=$S/details;cd $D/donnees;P="bash $S/rue29/donnees/py.sh";som(){ (cd ../essai/pret;md5sum m2_carte.json m2_paquets.json m2_jeu.json;); }
$P fab_dt.py > ../fab.log 2>&1;grep "matieres" ../fab.log | cut -c1-120
$P pose.py $D/essai/pret $D/essai/data > ../pose.log 2>&1;som > ../essai/m1;echo POSE1;$P pose.py $D/essai/pret $D/essai/data > ../pose.log 2>&1;som > ../essai/m2;cmp ../essai/m1 ../essai/m2 && echo "deux poses identiques";echo POSE2
