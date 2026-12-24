# bash suite.sh <log> 'script.js={args}' … : one page, the scripts one after the other
cd /tmp/claude-0/s/676820219990/scratchpad/v192/juge/partie; . ./moi.sh; O=log/$1.log; shift; for a in "$@"; do echo "=== $a $(date -u +%T)" >> $O; timeout 290 bash $AT run essais/${a%%=*} s=280 "args=${a#*=}" 2>&1 | cut -c1-7000 >> $O; done; echo "FINI $(date -u +%T)" >> $O
