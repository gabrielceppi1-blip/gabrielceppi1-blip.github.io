# bash ouvre.sh [MB] : waits for the memory then opens the blind page of the judge (pose + manche on the 1.9.1)
cd /tmp/claude-0/s/676820219990/scratchpad/v192/juge/partie; . ./moi.sh; Q=/tmp/claude-0/s/676820219990/scratchpad/v191/outils/qui.sh
bash $AT fermer >/dev/null; for i in $(seq 1 200); do m=$(bash $Q | tail -2 | head -1); [ "$m" -ge ${1:-4500} ] && break; sleep 3; done; echo "libre $m $(date -u +%T)"
PRIO=1 GENRE=aveugle bash $AT ouvrir; PRIO=1 bash $AT neuf mode=rien ile=2 w=1280 h=720 2>&1 | tail -3 | cut -c1-600; date -u +%T
