# bash ouvre.sh : closes, rebuilds, opens one blind page; tries again until it is there. Log: log/neuf.txt
cd /tmp/claude-0/s/676820219990/scratchpad/v191/combats; . ./moi.sh; rm -f log/neuf.txt; bash $AT fermer >/dev/null; bash ../../v15/outils/refaire.sh $DOSSIER | tail -1 | cut -c1-80
GENRE=aveugle bash $AT ouvrir > /dev/null
for k in 1 2 3; do timeout 300 bash $AT neuf mode=rien ile=2 > log/neuf0.txt 2>&1; if grep -q "prête" log/neuf0.txt; then cp log/neuf0.txt log/neuf.txt; echo "PRET $(date -u +%H:%M:%S)" >> log/neuf.txt; break; fi; done
