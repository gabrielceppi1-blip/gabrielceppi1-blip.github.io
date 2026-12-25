#!/bin/bash
# suite26.sh [plan] : the last trials of the link, one after the other, holding one place (the coordination gave it): the phone, then the steps of the plan.
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26
for i in $(seq 1 150); do [ "$(free -m | awk 'NR==2{print $7}')" -gt ${GO:-8000} ] && break; sleep 2; done
[ -n "$TEL" ] && { NODE_PATH=/opt/node22/lib/node_modules timeout 900 node $S/v25/tel.cjs http://127.0.0.1:8761/lien26/ > tel26.log 2>&1; echo FINI >> tel26.log; }
REDUIT=8 MAXS=1700 bash page26.sh ${2:-lien2} $1
