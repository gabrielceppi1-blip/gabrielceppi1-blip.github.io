S=/tmp/claude-0/s/676820219990/scratchpad;cd $S/equipes/port/donnees;export PYTHONDONTWRITEBYTECODE=1 NUMBA_CACHE_DIR=$S/equipes/port/essai/nb
nice -n 8 $S/blender/env/bin/python sec.py > ../sec.log 2>&1;rm -f avant_pr.npz.x;until [ -f ../FINI2 ]; do sleep 3; done
bash essai_pose.sh;bash ../verif.sh bots;nice -n 6 $S/blender/env/bin/python diag.py > ../diag.log 2>&1
bash py.sh bat_pr.py grue_b phare > ../bat2.log 2>&1
rm -f ../essai/pret3/*pr_* ;nice -n 8 $S/blender/env/bin/python pose.py ../essai/pret3 ../essai/data3 > ../pose.log 2>&1; nice -n 8 $S/blender/env/bin/python pose.py ../essai/pret3 ../essai/data3 >> ../pose.log 2>&1
touch ../FINI3
