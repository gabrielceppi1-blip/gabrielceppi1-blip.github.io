# the page is being opened by an earlier request: wait for it, then the views, the walker, the match
cd /tmp/claude-0/s/676820219990/scratchpad/v191/eau; . ./moi.sh; AT=$DOSSIER/py/at_eau.sh; E=$DOSSIER/essais
for i in $(seq 1 90); do r=$(bash $AT pages); echo "$r" | grep -q "^a" && break; sleep 3; done; echo "$(date -u +%H:%M:%S) pages: $r"
timeout 285 bash $AT script $E/_vues.js s=280 2>&1 | cut -c1-3000; date -u +%H:%M:%S
timeout 178 bash $AT run $E/eau_robot.js s=170 'args={"n":300,"ms":140000}' 2>&1 | cut -c1-5000; date -u +%H:%M:%S; timeout 178 bash $AT run $E/robot_l.js s=170 'args={"m":"solo","sec":420,"ms":110000,"im":1}' 2>&1 | cut -c1-5000; date -u +%H:%M:%S
bash $AT fermer; date -u +%H:%M:%S
