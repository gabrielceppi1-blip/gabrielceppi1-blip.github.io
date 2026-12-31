S=/tmp/claude-0/s/676820219990/scratchpad;D=$S/equipes/port;cd $D/donnees;export PYTHONDONTWRITEBYTECODE=1;PY="nice -n 5 $S/blender/env/bin/python"
$PY plan_pr.py place > ../plan.log 2>&1; bash ../verif.sh pose; echo CHAINE >> ../verif.log
until grep -q CHAINE ../bat.log 2>/dev/null; do sleep 3; done
bash monte.sh neuf > ../monte.log 2>&1; echo "code $?" >> ../monte.log
V=$(python3 w.py 'quai|-66,-79|30,-88,3' 'pont|-68,-103|10,-101,2|6.4' 'cale_nav|-2,-104|-40,-101,1|1.0' 'hangar|-79,-41|-95,-29,-6|3.6' 'criee|76,-56|86,-38,-4' 'criee_in|73,-38|92,-41,-6|3.6' 'haut|-150,-190|10,-40,0|75' 'cour|-35,-43|30,-42,2' 'route|-38,57.5|-100,59,2' 'phare|-117.4,-77.5|-20,-80,8|16.3')
rm -rf ../jeu/sortie/s2*; bash vues.sh s2 "$V" > ../s2.out 2>&1
