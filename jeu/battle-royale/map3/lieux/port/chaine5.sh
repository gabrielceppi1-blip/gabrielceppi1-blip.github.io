S=/tmp/claude-0/s/676820219990/scratchpad;D=$S/equipes/port;cd $D/donnees;export PYTHONDONTWRITEBYTECODE=1
$S/blender/env/bin/python matieres_pr.py > ../mat.log 2>&1; $S/blender/env/bin/python plan_pr.py > ../plan.log 2>&1
bash ../verif.sh pose plus; echo CHAINE >> ../verif.log; bash monte.sh neuf > ../monte.log 2>&1; echo "code $?" >> ../monte.log
bash bots.sh b2 > ../b2.out 2>&1
