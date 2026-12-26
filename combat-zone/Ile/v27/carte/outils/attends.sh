#!/bin/bash
# attends.sh <name> [s] : one wait for the end of a passage, then its log, short
O=/tmp/claude-0/s/676820219990/scratchpad/v27/carte/outils/log/$1.log; for i in $(seq ${2:-280}); do grep -qs '^FIN$' $O && break; sleep 1; done; cut -c1-${3:-900} $O | tail -${4:-40}
