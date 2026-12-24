# bash seance.sh <dossier des photos> [robot] : one page with true pictures: the views, then the walker, then a match
cd /tmp/claude-0/s/676820219990/scratchpad/v191/eau; . ./moi.sh; AT=$DOSSIER/py/at_eau.sh; [ -n "$VIEUX" ] && { export DOSSIER=$DOSSIER/vieux PORT=9412; }
E=/tmp/claude-0/s/676820219990/scratchpad/v191/eau/essais
bash $AT fermer >/dev/null; GENRE=${G:-leger} bash $AT ouvrir
for i in 1 2 3 4 5; do r=$(bash $AT neuf mode=rien ile=2 w=${LARG:-1120} h=${HAUT:-630} 2>&1 | tail -3 | cut -c1-500); echo "$(date -u +%H:%M:%S) $r"; echo "$r" | grep -q "prête" && ! echo "$r" | grep -q "width" && break; done
timeout 285 bash $AT script $E/_vues$2.js s=280 2>&1 | cut -c1-3000; date -u +%H:%M:%S
if [ -n "$1" ]; then timeout 178 bash $AT run $E/eau_robot.js s=170 'args={"n":300,"ms":140000}' 2>&1 | cut -c1-5000; date -u +%H:%M:%S; timeout 178 bash $AT run $E/robot_l.js s=170 'args={"m":"solo","sec":420,"ms":110000,"im":1}' 2>&1 | cut -c1-5000; date -u +%H:%M:%S; fi
bash $AT fermer; date -u +%H:%M:%S
