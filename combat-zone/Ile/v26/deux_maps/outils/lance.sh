#!/bin/bash
# lance.sh <log> 'script.js={args}' … : waits for its place, runs dm_essai.sh, survives the tool call
cd /tmp/claude-0/s/676820219990/scratchpad/v26/deux_maps; SEC=${SEC:-250} setsid nohup bash /tmp/claude-0/s/676820219990/scratchpad/v25/tour.sh 5 nice bash /tmp/claude-0/s/676820219990/scratchpad/v26/deux_maps/outils/dm_essai.sh "$@" >/dev/null 2>&1 < /dev/null &
for i in $(seq 1 2); do sleep 5; grep -q "^FINI" /tmp/claude-0/s/676820219990/scratchpad/v26/deux_maps/atelier/log/$1.log 2>/dev/null && break; done
