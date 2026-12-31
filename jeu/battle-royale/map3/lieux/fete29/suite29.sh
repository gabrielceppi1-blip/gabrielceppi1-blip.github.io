#!/bin/bash
# suite29.sh : toute la chaine apres un changement de sol : sol, palissade, marche a pied et bots, deux poses sur une COPIE, objets qui flottent (6 min). bash ../../place.sh bash suite29.sh
S=/tmp/claude-0/s/676820219990/scratchpad;Q=$S/equipes;PY="nice -n 6 $S/blender/env/bin/python";cd $Q/fete29/donnees;export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 NUMBA_NUM_THREADS=2
rm -f avant_gf.npz;$PY fais_sol.py murs > /dev/null 2>&1;$PY fais_sol.py plan vue > ../sol.log 2>&1
$PY bat_gf.py $($PY -c "import json;print(*['mur%d'%k for k in range(len(json.load(open('enceinte.json'))))])") > ../murs.log 2>&1
rm -rf ../essai/pret2 ../essai/data;cp -r $Q/final/pret3 ../essai/pret2;mkdir ../essai/data;cp $Q/final/data3/m2_lieux.json $Q/final/data3/m2_plan.webp $Q/final/fichiers.json ../essai/data/
$PY -u verifie_gf.py ../essai/pret2 bots > ../verif.log 2>&1
md(){ (cd ../essai/pret2;for f in m2_carte.json m2_jeu.json m2_voies.json m2_loin.json;do md5sum $f;done;zcat m2_sol.bin.gz|md5sum;zcat m2_voies.bin.gz|md5sum;zcat m2_loin.bin.gz|md5sum); }
$PY pose.py ../essai/pret2 ../essai/data > ../pose.log 2>&1;md > ../essai/m1;$PY pose.py ../essai/pret2 ../essai/data >> ../pose.log 2>&1;md > ../essai/m2
diff ../essai/m1 ../essai/m2 > ../deux_poses.log && echo "deux poses : identiques" >> ../deux_poses.log
$PY $Q/final/flotte.py ../essai/pret2 GRAND-FRISSON 175 > ../flotte.log 2>&1;rm -f avant_gf.npz;echo FIN >> ../flotte.log
