#!/bin/bash
# ouvre.sh [args of banc.cjs] : opens the bench in the background if the memory allows it; log/banc2.log says « écoute » when ready
cd /tmp/claude-0/s/676820219990/scratchpad/v22/rue; exec 9>/tmp/claude-0/s/676820219990/scratchpad/v15/ouvre.lock; flock -w 60 9 || { echo 'une autre page se charge'; exit 1; }; A=$(free -m | awk 'NR==2{print $7}'); [ $A -lt 5000 ] && { echo "mémoire $A Mo : j'attends"; exit 1; }
curl -s -m 5 localhost:9960/ferme >/dev/null; setsid nohup node banc/banc.cjs ile=Ile2 "$@" > log/banc2.log 2>&1 < /dev/null 9>&- & disown; echo "ouvert, $A Mo libres"
