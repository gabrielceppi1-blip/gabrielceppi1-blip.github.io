#!/bin/bash
# passe.sh <journal> <vues> [args of banc.cjs] : waits for the memory, opens the quarter, takes the views, closes. Never two at a time.
cd /tmp/claude-0/s/676820219990/scratchpad/v22/rue/monts; J=log/$1; V=$2; shift 2; : > $J.txt
exec 9>/tmp/claude-0/s/676820219990/scratchpad/v15/ouvre.lock; flock -w 75 9 || echo "tour non obtenu" >> $J.txt
for i in $(seq 1 200); do A=$(free -m | awk 'NR==2{print $7}'); [ $A -gt 7000 ] && break; sleep 6; done; echo "libre $A" >> $J.txt
exec 8>/tmp/claude-0/s/676820219990/scratchpad/v25/assemble.lock; flock -s 8
node banc/banc.cjs port=9962 "$@" > $J.banc 2>&1 9>&- 8>&- & B=$!
for i in $(seq 1 120); do grep -q 'écoute\|RATE\|TROP' $J.banc && break; kill -0 $B 2>/dev/null || break; sleep 3; done
flock -u 9; flock -u 8; grep -q écoute $J.banc && for n in $(echo $V | tr , ' '); do curl -s -m 900 "localhost:9962/x?n=$n&vers=${J#log/}&w=1100" | cut -c1-300 >> $J.txt; done
curl -s -m 5 localhost:9962/ferme >/dev/null; sleep 1; kill $B 2>/dev/null; echo FINI >> $J.txt
