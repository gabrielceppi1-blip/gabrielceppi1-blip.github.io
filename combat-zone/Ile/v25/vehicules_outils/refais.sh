#!/bin/bash
# bash refais.sh names… : builds them one after the other; a killed helper program → the same one again (3 tries)
cd /tmp/claude-0/s/676820219990/scratchpad/v25/vehicules
for n in "$@"; do for k in 1 2 3; do nice -n 5 python3 -u -I neuf/modeles.py $n > log/r_$n.txt 2>&1; grep -q "^fait $n" log/r_$n.txt && break; sleep 5; done; tail -qn1 log/r_$n.txt | cut -c1-200 >> log/refais.log; done; echo "FINI $(date -u +%H:%M:%S)" >> log/refais.log
