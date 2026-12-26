# bash serie.sh 'script.js={…}' … : waits for the memory, opens a blind page, plays the scripts, closes it
cd /tmp/claude-0/s/676820219990/scratchpad/v192/manche/vrai; eval "$(sed -n '/^libre()/p' /tmp/claude-0/s/676820219990/scratchpad/v15/outils/at.sh)"
for i in $(seq 1 200); do m=$(libre); [ $m -gt ${MIN:-4500} ] && break; [ $((i%8)) = 1 ] && echo "attend ($m) $(date -u +%H:%M:%S)"; sleep 4; done
bash aveugle.sh; bash essai.sh "$@"; . ./moi.sh; bash $AT fermer; echo FINI $(date -u +%H:%M:%S)
