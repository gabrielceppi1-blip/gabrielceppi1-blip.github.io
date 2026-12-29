cd /tmp/claude-0/s/676820219990/scratchpad/equipes/port/donnees
rm -f ../FINI1; bash py.sh bat_pr.py $1 > ../bat.log 2>&1; bash py.sh planche_pr.py planche.jpg > ../planche.log 2>&1; touch ../FINI1
