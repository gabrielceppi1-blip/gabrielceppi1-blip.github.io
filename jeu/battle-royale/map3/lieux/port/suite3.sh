S=/tmp/claude-0/s/676820219990/scratchpad;cd $S/equipes/port/donnees;export PYTHONDONTWRITEBYTECODE=1
until [ -f ../FINI3 ]; do sleep 3; done
bash py.sh bat_pr.py hangar > ../bat3.log 2>&1;bash essai_pose.sh;rm -f ../essai/pret3/*pr_*;nice -n 8 $S/blender/env/bin/python pose.py ../essai/pret3 ../essai/data3 > ../pose.log 2>&1
bash py.sh planche_pr.py planche2.jpg '8,-85.5,1.9>-52,-95,6.5,74' '38,-28.5,2.2>38.5,-70,-.6,72' '-68,-42,1.8>-104,-30,3.4,80' > ../planche2.log 2>&1;touch ../FINI4
