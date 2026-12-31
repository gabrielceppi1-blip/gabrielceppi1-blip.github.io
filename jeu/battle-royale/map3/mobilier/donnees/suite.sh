#!/bin/bash
# suite.sh : apres un changement de VERTIGE ou des routes : calculs, modeles, deux poses sur la copie d'essai (../essai/pret, refaite par etat.sh), objets qui flottent. 5 min.
S=/tmp/claude-0/s/676820219990/scratchpad;Q=$S/equipes;cd $Q/mobilier/donnees;P="bash $Q/rue29/donnees/py.sh";somme(){ (cd ../essai/pret;md5sum m2_carte.json m2_paquets.json m2_voies.json m2_jeu.json;); }
$P prepare.py ../essai/pret 2>&1 | tail -4 | cut -c1-220;$P fab_mo.py > ../fab.log 2>&1;grep "objets.*matieres" ../fab.log | grep -o "[0-9.]* Mo ; .*"
$P pose.py ../essai/pret ../essai/data > ../pose.log 2>&1;somme > ../essai/m1;$P pose.py ../essai/pret ../essai/data > ../pose.log 2>&1;somme > ../essai/m2;cmp ../essai/m1 ../essai/m2 && echo "deux poses identiques"
$P $Q/final/flotte.py ../essai/pret VERTIGE > ../flotte.log 2>&1;echo "flotte, a nous : $(grep -o "'mo_[a-z_0-9]*': [0-9]*" ../flotte.log | tr '\n' ' ')"
