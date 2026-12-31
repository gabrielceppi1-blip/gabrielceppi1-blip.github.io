cd /tmp/claude-0/s/676820219990/scratchpad/equipes/vertige/donnees
bash py.sh bat_vt.py > ../bat.log 2>&1
bash py.sh planche_vt.py planche.jpg > ../planche.log 2>&1; echo FINI >> ../planche.log
