S=/tmp/claude-0/s/676820219990/scratchpad;cd $S/equipes/port/donnees;export PYTHONDONTWRITEBYTECODE=1
until grep -q FINI ../verif.log; do sleep 2; done
nice -n 5 $S/blender/env/bin/python sec.py phare > ../sec.log 2>&1;until [ -f ../FINI4 ]; do sleep 2; done;bash essai_pose.sh;bash ../verif.sh bots
bash py.sh bat_pr.py phare > ../bat2.log 2>&1
rm -f ../essai/pret3/*pr_*;nice -n 8 $S/blender/env/bin/python pose.py ../essai/pret3 ../essai/data3 > ../pose.log 2>&1;nice -n 8 $S/blender/env/bin/python pose.py ../essai/pret3 ../essai/data3 >> ../pose.log 2>&1;python3 poids.py > ../poids.log 2>&1;touch ../FINI5
