S=/tmp/claude-0/s/676820219990/scratchpad;Q=$S/equipes;PY="nice -n 6 $S/blender/env/bin/python";cd $Q/hopital29/donnees
[ "$1" = v ] && { ./refais.sh pose; echo FIN >> ../verif.log; }
rm -rf ../essai/pret2 ../essai/data avant_sf.npz; cp -r ../../final/pret3 ../essai/pret2; mkdir ../essai/data; cp ../../final/data3/m2_lieux.json ../../final/data3/m2_plan.webp ../essai/data/; cp ../../final/fichiers.json ../essai/data/
$PY pose.py ../essai/pret2 ../essai/data > ../pose.log 2>&1; $PY pose.py ../essai/pret2 ../essai/data >> ../pose.log 2>&1
$PY $Q/final/flotte.py ../essai/pret2 SANG-FROID > ../flotte.log 2>&1; echo FIN >> ../flotte.log
