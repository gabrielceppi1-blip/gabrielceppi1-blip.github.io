#!/bin/bash
# ronde2.sh : when the first round is over, the corrected measures, new version then 2.1
S=/tmp/claude-0/s/676820219990/scratchpad; for i in $(seq 1 900); do [ -f $S/v22/rue/monts/log/ronde.fini ] && break; sleep 4; done
for a in 25 0; do cd $S/v22/rue/atelier$a; . ./moi.sh; MINI=4500 bash lance.sh mesure2 'mesure.js={}' > log/mesure2.out 2>&1; done; echo TOUT > $S/v22/rue/monts/log/ronde2.fini
