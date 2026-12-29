#!/bin/bash
# garde.sh <commande…> : un seul calcul du stade a la fois, 2 Go de memoire vive au plus (regle du chef) : au-dela, CE calcul s'arrete tout seul. Note le maximum.
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/equipes/place_cm/donnees; exec 9>../calcul.lock; flock 9; export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 NUMBA_NUM_THREADS=2 PYTHONDONTWRITEBYTECODE=1
"$@" 9>&- & M=$!; H=0
fils(){ local c; for c in $(pgrep -P $1); do echo $c; fils $c; done; }
while kill -0 $M 2>/dev/null; do
  for p in $M $(fils $M); do r=$(awk '/VmRSS/{print $2}' /proc/$p/status 2>/dev/null); [ "${r:-0}" -gt $H ] && H=$r; if [ "${r:-0}" -gt 2000000 ]; then echo "ARRET : $((r/1000)) Mo, plus de 2 Go"; kill $p; fi; done; sleep .3
done; wait $M; c=$?; echo "MEMOIRE MAX $((H/1000)) Mo, code $c"; exit $c
