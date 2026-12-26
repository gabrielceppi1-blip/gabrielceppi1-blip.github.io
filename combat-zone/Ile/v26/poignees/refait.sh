#!/bin/bash
# places measured on the bare game, shapes, table, corrections; then the measure of everything as it will be
cd /tmp/claude-0/s/676820219990/scratchpad/v26/poignees; AVANT=1 DN=1 node outils/monte.cjs resout.js > log/resout.txt 2>&1 || tail -5 log/resout.txt; node outils/forme.cjs && python3 fais_corr.py && for f in neuf/*.js; do node --input-type=module --check < $f; done
[ -n "$1" ] && { SORT=apres node outils/monte.cjs mesure.js > log/apres.txt 2>&1; head -1 log/apres.txt; tail -3 log/apres.txt | cut -c1-200; }; true
