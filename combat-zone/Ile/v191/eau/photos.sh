# bash photos.sh <avant|apres> : the ten views, light page
cd /tmp/claude-0/s/676820219990/scratchpad/v191/eau; . ./moi.sh; AT=$DOSSIER/py/at_eau.sh; E=$DOSSIER/essais; J=_vues; [ $1 = avant ] && { export DOSSIER=$DOSSIER/vieux PORT=9412; J=_vues_avant; }
GENRE=${G:-leger} bash $AT ouvrir
for i in 1 2 3 4 5 6; do r=$(bash $AT neuf mode=rien ile=2 w=1120 h=630 2>&1 | tr -d '\0' | tail -3 | cut -c1-400); echo "$(date -u +%H:%M:%S) $r"; echo "$r" | grep -q "prête" && ! echo "$r" | grep -q "width" && break; done
timeout 285 bash $AT script $E/$J.js s=280 2>&1 | cut -c1-3000; bash $AT fermer; date -u +%H:%M:%S; echo FINI
