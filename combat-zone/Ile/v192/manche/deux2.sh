# bash deux2.sh [script] : two light pages that play together through a local relay
cd /tmp/claude-0/s/676820219990/scratchpad/v192/manche; . ./moi.sh; bash ../../v15/outils/refaire.sh $DOSSIER | tail -1 | cut -c1-80; bash $AT fermer > /dev/null; echo aveugle > .genre
(AVEUGLE=1 exec setsid nohup node $DOSSIER/outils/atelier6.cjs $DOSSIER $PORT > atelier.log 2>&1 </dev/null) & for i in $(seq 1 60); do curl -s -m 1 http://127.0.0.1:$PORT/liste.json > /dev/null && break; sleep .25; done
bash $AT relais; for p in a b; do bash $AT neuf page=$p mode=rien ile=2 2>&1 | tail -1 | cut -c1-300; done; timeout 290 bash $AT script essais/${1:-deux_manche.js} s=280 2>&1 | cut -c1-12000; bash $AT fermer; echo FINI $(date -u +%H:%M:%S)
