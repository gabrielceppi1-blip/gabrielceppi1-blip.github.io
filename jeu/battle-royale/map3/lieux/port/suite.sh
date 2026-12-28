S=/tmp/claude-0/s/676820219990/scratchpad;cd $S/equipes/port
rm -f FINI2 pose.log;cd donnees;nice -n 8 $S/blender/env/bin/python sec.py > ../sec.log 2>&1;bash essai_pose.sh;bash ../verif.sh pose;timeout 200 nice -n 6 $S/blender/env/bin/python diag.py > ../diag.log 2>&1;bash py.sh kit_pr.py > ../kit.log 2>&1;bash py.sh bat_pr.py > ../bat.log 2>&1
bash essai_pose.sh; nice -n 8 $S/blender/env/bin/python pose.py ../essai/pret3 ../essai/data3 > ../pose.log 2>&1; nice -n 8 $S/blender/env/bin/python pose.py ../essai/pret3 ../essai/data3 >> ../pose.log 2>&1
rm -f ../planche.jpg*;bash py.sh planche_pr.py planche.jpg > ../planche.log 2>&1;touch ../FINI2
