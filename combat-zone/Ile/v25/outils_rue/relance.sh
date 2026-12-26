#!/bin/bash
# opens the bench again with the new street; waits until it listens
cd /tmp/claude-0/s/676820219990/scratchpad/v22/rue; curl -s -m 5 localhost:9960/ferme >/dev/null; sleep 1; (nohup node banc/banc.cjs ile=Ile2 "$@" > log/banc2.log 2>&1 &); for i in $(seq 1 36); do sleep 3; grep -q 'écoute\|RATE\|TROP\|Error' log/banc2.log && break; done; grep -v "Relief\|Murs" log/banc2.log | cut -c1-700
curl -s -m 100 -XPOST -d "X.m.rue.userData.miroir(),1" localhost:9960/js
