#!/bin/bash
# attends.sh <nom> <secondes> : one long wait for the end of a page
M=/tmp/claude-0/s/676820219990/scratchpad/v27/multi; sleep 4; for i in $(seq 1 $(($2/4))); do grep -q FINI $M/log/$1.log 2>/dev/null && break; sleep 4; done; cut -c1-${LARG:-900} $M/log/$1.log | grep -v KHR_par | tail -${3:-30}
