#!/bin/bash
# bash pose.sh : the game of the bench (Ile/) = S/v2/Final + corr.json + neuf/ + what the other workshop has ready
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v21/fin2; for f in $(python3 -c "import json;print(' '.join({c[0] for c in json.load(open('corr.json'))}))"); do cp $S/v2/Final/$f Ile/$f; done; python3 crochets.py Ile/
for x in neuf/*.js; do [ -f $S/v21/materiel/pret/$(basename $x) ] && continue; cmp -s $x Ile/$(basename $x) || cp $x Ile/; done; for x in $S/v21/materiel/pret/*.js; do cmp -s $x Ile/$(basename $x) || cp $x Ile/; done; true
