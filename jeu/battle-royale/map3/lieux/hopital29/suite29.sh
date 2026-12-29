#!/bin/bash
# suite29.sh : the whole chain after a change of ground or of buildings: ground, walk, bots, two poses on a COPY, floating objects (6 min). By place.sh.
S=/tmp/claude-0/s/676820219990/scratchpad;Q=$S/equipes;PY="nice -n 6 $S/blender/env/bin/python";cd $Q/hopital29/donnees;export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
rm -f avant_sf.npz;$PY fais_sol.py vue > ../sol.log 2>&1
[ "$1" = sans ] || ./refais.sh pose
rm -rf ../essai/pret2 ../essai/data;cp -r $Q/final/pret3 ../essai/pret2;mkdir ../essai/data;cp $Q/final/data3/m2_lieux.json $Q/final/data3/m2_plan.webp $Q/final/fichiers.json ../essai/data/
$PY pose.py ../essai/pret2 ../essai/data > ../pose.log 2>&1;(cd ../essai/pret2;for f in m2_carte.json m2_jeu.json m2_voies.json m2_loin.json m2_reseau.json;do md5sum $f;done;zcat m2_sol.bin.gz|md5sum;zcat m2_voies.bin.gz|md5sum;zcat m2_loin.bin.gz|md5sum) > ../essai/m1
$PY pose.py ../essai/pret2 ../essai/data >> ../pose.log 2>&1;(cd ../essai/pret2;for f in m2_carte.json m2_jeu.json m2_voies.json m2_loin.json m2_reseau.json;do md5sum $f;done;zcat m2_sol.bin.gz|md5sum;zcat m2_voies.bin.gz|md5sum;zcat m2_loin.bin.gz|md5sum) > ../essai/m2
diff ../essai/m1 ../essai/m2 > ../deux_poses.log && echo "deux poses : identiques" >> ../deux_poses.log
$PY $Q/final/flotte.py ../essai/pret2 SANG-FROID > ../flotte.log 2>&1;rm -f avant_sf.npz;echo FIN >> ../flotte.log
