S=/tmp/claude-0/s/676820219990/scratchpad;D=$S/equipes/port;cd $D/donnees;export PYTHONDONTWRITEBYTECODE=1;PY="nice -n 5 $S/blender/env/bin/python"
$PY plan_pr.py place > ../plan.log 2>&1
bash py.sh kit_pr.py > ../kit.log 2>&1; bash py.sh bat_pr.py phare > ../bat2.log 2>&1; $PY sec.py > ../sec.log 2>&1
bash ../verif.sh pose; echo CHAINE >> ../verif.log
