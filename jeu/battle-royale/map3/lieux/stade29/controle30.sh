#!/bin/bash
# controle30.sh : sol, marche a pied et bots, deux poses sur une COPIE, flotte avant / apres, portes, butin. Par place.sh. N'ecrit que dans ce dossier.
S=/tmp/claude-0/s/676820219990/scratchpad;Q=$S/equipes;cd $Q/stade29/donnees;PY="nice -n 6 $S/blender/env/bin/python";export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 NUMBA_NUM_THREADS=2
rm -rf ../essai/pret2 ../essai/data avant29_cf.npz ajouts_cf.json fourres.npy;$PY fais_sol.py vue > ../sol.log 2>&1
cp -rL $Q/final/pret3 ../essai/pret2;mkdir -p ../essai/data;cp $Q/final/data3/{m2_plan.webp,m2_lieux.json,m2_placements.json} $Q/final/fichiers.json ../essai/data/ 2>/dev/null
$PY verifie_cf.py ../essai/pret2 bots > ../verif29.log 2>&1;$PY $Q/final/flotte.py ../essai/pret2 COUP-FRANC 175 > ../flotte_avant.log 2>&1
so(){ (cd ../essai/pret2;for f in m2_carte.json m2_jeu.json m2_voies.json m2_loin.json m2_paquets.json;do md5sum $f;done;for f in m2_sol m2_voies m2_loin;do zcat $f.bin.gz|md5sum;done); }
for i in 1 2;do $PY pose.py ../essai/pret2 ../essai/data > ../pose$i.log 2>&1;tail -1 ../pose$i.log|cut -c1-300;so > ../essai/m$i;done
diff ../essai/m1 ../essai/m2 && echo "deux poses : identiques"
$PY $Q/final/flotte.py ../essai/pret2 COUP-FRANC 175 > ../flotte29.log 2>&1;echo AVANT;tail -3 ../flotte_avant.log|cut -c1-250;echo APRES;tail -3 ../flotte29.log|cut -c1-250
$PY $Q/final/portes_libres.py $Q/stade29/pret > ../portes29.log 2>&1;tail -1 ../portes29.log|cut -c1-200
python3 -c "import json;p='../essai/data/m2_placements.json';J=json.load(open(p));J['quartiers']=[q for q in J['quartiers'] if q['nom']=='COUP-FRANC'];json.dump(J,open(p,'w'))";$PY $Q/final/butin_lieux.py ../essai/pret2 ../essai/data > ../butin29.log 2>&1;grep -n "COUP" ../butin29.log|cut -c1-300;tail -3 ../butin29.log|cut -c1-300
grep -E "ATTEINT|BOTS|ABRI|coffre" ../verif29.log|cut -c1-300;rm -f avant29_cf.npz;echo FINI
