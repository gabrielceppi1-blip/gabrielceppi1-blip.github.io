#!/bin/bash
# passe.sh <journal> <vues> [args of banc.cjs] : one quarter, true pictures, closed at once
cd /tmp/claude-0/s/676820219990/scratchpad/v26/pose/banc; J=log/$1; V=$2; shift 2; : > $J.txt
exec 8>/tmp/claude-0/s/676820219990/scratchpad/v25/assemble.lock; flock -s 8
node banc/banc.cjs port=9964 "$@" > $J.banc 2>&1 8>&- & B=$!
for i in $(seq 1 200); do grep -q 'écoute\|RATE\|TROP' $J.banc && break; kill -0 $B 2>/dev/null || break; sleep 3; done
flock -u 8; grep -q écoute $J.banc && for n in $(echo $V | tr , ' '); do curl -s -m 400 "localhost:9964/x?n=$n&vers=${J#log/}&w=960" | cut -c1-500 >> $J.txt; done
curl -s -m 5 localhost:9964/ferme >/dev/null; sleep 1; kill $B 2>/dev/null; echo FINI >> $J.txt
