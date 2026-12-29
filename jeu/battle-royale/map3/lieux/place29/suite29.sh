#!/bin/bash
# suite29.sh : bots, deux poses sur une COPIE, objets qui flottent (par place.sh). Journaux dans ..
S=/tmp/claude-0/s/676820219990/scratchpad;Q=$S/equipes;PY="nice -n 6 $S/blender/env/bin/python";cd $Q/place29/donnees;export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
rm -rf avant_cm.npz ../essai/pret2 ../essai/data;cp -r $Q/final/pret3 ../essai/pret2;mkdir ../essai/data;cp $Q/final/data3/m2_lieux.json $Q/final/data3/m2_plan.webp $Q/final/fichiers.json ../essai/data/
$PY -u verifie_cm.py ../essai/pret2 bots > ../verif.log 2>&1
em(){ (cd ../essai/pret2;for f in m2_carte.json m2_jeu.json m2_voies.json m2_loin.json m2_paquets.json;do md5sum $f;done;for f in m2_sol m2_voies m2_loin;do zcat $f.bin.gz|md5sum;done); }
$PY pose.py ../essai/pret2 ../essai/data > ../pose.log 2>&1;em > ../essai/m1
$PY pose.py ../essai/pret2 ../essai/data > ../pose2.log 2>&1;em > ../essai/m2
diff ../essai/m1 ../essai/m2 > ../deux_poses.log && echo "deux poses : identiques" >> ../deux_poses.log
$PY $Q/final/flotte.py ../essai/pret2 CENT-MARCHES 130 > ../flotte.log 2>&1;rm -f avant_cm.npz;cp $Q/final/data3/m2_placements.json ../essai/data/ 2>/dev/null;python3 -c "import json;p='../essai/';a=json.load(open(p+'data/m2_placements.json'));a['bots']=json.load(open(p+'pret2/m2_jeu.json'))['bots'];json.dump(a,open(p+'data/m2_placements.json','w'))";$PY $Q/final/butin_lieux.py ../essai/pret2 ../essai/data > ../butin.log 2>&1;echo FIN >> ../flotte.log
