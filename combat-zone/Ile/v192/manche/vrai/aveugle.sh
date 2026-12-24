# bash aveugle.sh : one blind page of the game with the eight places, light on memory
cd /tmp/claude-0/s/676820219990/scratchpad/v192/manche/vrai; . ./moi.sh; bash $AT fermer > /dev/null; echo aveugle > .genre
(AVEUGLE=1 exec setsid nohup node $DOSSIER/outils/atelier6.cjs $DOSSIER $PORT > atelier.log 2>&1 </dev/null) & for i in $(seq 1 60); do curl -s -m 1 http://127.0.0.1:$PORT/liste.json > /dev/null && break; sleep .25; done
bash $AT neuf mode=rien ile=2 2>&1 | tail -2 | cut -c1-600; date -u +%H:%M:%S
