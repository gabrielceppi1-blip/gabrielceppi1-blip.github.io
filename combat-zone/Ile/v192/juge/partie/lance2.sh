cd /tmp/claude-0/s/676820219990/scratchpad/v192/juge/partie; . ./moi.sh; bash ouvre.sh 3500 > log/ouvre.log 2>&1; : > log/marche.log; for k in serre toits; do bash suite.sh marche "marche2.js={\"k\":\"$k\",\"n\":300,\"ms\":20000,\"dit\":14}"; done
timeout 290 bash $AT script essais/memoire.js s=280 > log/memoire.log 2>&1; echo FINI >> log/memoire.log
