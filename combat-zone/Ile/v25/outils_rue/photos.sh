#!/bin/bash
# bash photos.sh vers largeur vue1 vue2 … : quick looks (one drawing, no mirror in the puddles)
cd /tmp/claude-0/s/676820219990/scratchpad/v22/rue; V=$1; W=$2; shift 2; for n in "$@"; do python3 -c "
import json;q=json.load(open('vues.json'))['$n'];q.update(w=$W,h=round($W*9/16),deux=0);print(json.dumps(q))" | curl -s -XPOST --data-binary @- "localhost:9960/photo?n=$n&vers=$V"; done; echo FINI
