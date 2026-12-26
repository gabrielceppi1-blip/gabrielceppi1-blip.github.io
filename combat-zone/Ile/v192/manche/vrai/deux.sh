# bash deux.sh : two blind pages that play together through a local relay, as soon as there is memory
cd /tmp/claude-0/s/676820219990/scratchpad/v192/manche/vrai; . ./moi.sh; eval "$(sed -n '/^libre()/p' /tmp/claude-0/s/676820219990/scratchpad/v15/outils/at.sh)"
for i in $(seq 1 240); do m=$(libre); [ $m -gt ${MIN:-5200} ] && break; [ $((i%10)) = 1 ] && echo "attend ($m) $(date -u +%H:%M:%S)"; sleep 3; done
bash $AT fermer > /dev/null; echo aveugle > .genre
(AVEUGLE=1 exec setsid nohup node $DOSSIER/outils/atelier6.cjs $DOSSIER $PORT > atelier.log 2>&1 </dev/null) & for i in $(seq 1 60); do curl -s -m 1 http://127.0.0.1:$PORT/liste.json > /dev/null && break; sleep .25; done
bash $AT relais; for p in a b; do bash $AT neuf page=$p mode=rien ile=2 2>&1 | tail -1 | cut -c1-300; date -u +%H:%M:%S; done
timeout 290 bash $AT script essais/${1:-deux_manche.js} s=280 2>&1 | cut -c1-14000; bash $AT fermer; echo FINI $(date -u +%H:%M:%S)
