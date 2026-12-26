# the walker and a match on a blind page
cd /tmp/claude-0/s/676820219990/scratchpad/v191/eau; . ./moi.sh; AT=$DOSSIER/py/at_eau.sh; E=$DOSSIER/essais
GENRE=aveugle bash $AT ouvrir
for i in 1 2 3 4 5 6; do r=$(bash $AT neuf mode=rien ile=2 2>&1 | tr -d '\0' | tail -3 | cut -c1-400); echo "$(date -u +%H:%M:%S) $r"; echo "$r" | grep -q "prête" && break; done
timeout 150 bash $AT run $E/eau_robot.js s=140 'args={"n":300,"ms":75000}' 2>&1 | cut -c1-5000; date -u +%H:%M:%S; timeout 150 bash $AT run $E/robot_l.js s=140 'args={"m":"solo","sec":420,"ms":75000,"im":1}' 2>&1 | cut -c1-5000; date -u +%H:%M:%S
bash $AT fermer; date -u +%H:%M:%S; echo FINI
