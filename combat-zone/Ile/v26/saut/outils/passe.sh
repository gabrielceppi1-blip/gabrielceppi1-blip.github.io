#!/bin/bash
# passe.sh <name> <views…> : the place kept for this team (given by the coordination until the first sheet is looked at); one passage at a time, ten minutes at most
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26/saut/outils; mkdir -p log; O=log/$1.log; : > $O
exec flock -o $S/v25/lourd.lock bash -c 'until [ "$(free -m | awk "NR==2{print \$7}")" -gt 3500 ]; do sleep 2; done; exec timeout 600 nice -n 3 node morceau.cjs "$@"' _ "$@" >> $O 2>&1
