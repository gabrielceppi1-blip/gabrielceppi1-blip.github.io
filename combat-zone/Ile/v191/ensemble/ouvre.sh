# bash ouvre.sh [ile] : the light blind workshop (false graphics card, small memory) with one page of the assembled game
cd /tmp/claude-0/s/676820219990/scratchpad/v191/ensemble; . ./moi.sh; bash ../../v15/outils/refaire.sh $DOSSIER | tail -1; bash $AT fermer > /dev/null; echo aveugle > .genre
(AVEUGLE=1 exec setsid nohup node $DOSSIER/outils/atelier6.cjs $DOSSIER $PORT > atelier.log 2>&1 </dev/null) & for i in $(seq 1 60); do curl -s -m 1 http://127.0.0.1:$PORT/liste.json > /dev/null && break; sleep .25; done
bash $AT neuf mode=rien ile=${1:-2} 2>&1 | tail -1 | cut -c1-600; date -u +%H:%M:%S
