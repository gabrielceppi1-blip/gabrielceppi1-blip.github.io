#!/bin/bash
# borne.sh commande… : lance UN calcul, le coupe s'il passe 2 Go (lui et ses enfants), note sa pointe dans memoire.log
D=/tmp/claude-0/s/676820219990/scratchpad/equipes/centrale; "$@" & P=$!; M=0; N=$(echo "$*" | grep -oE '[a-z_]+\.py' | tail -1)
desc(){ echo $1; for c in $(pgrep -P $1); do desc $c; done; }
while kill -0 $P 2>/dev/null; do R=0; for q in $(desc $P); do r=$(awk '/VmRSS/{print $2}' /proc/$q/status 2>/dev/null); R=$((R+${r:-0})); done; [ $R -gt $M ] && M=$R
  if [ $R -gt 2000000 ]; then kill $(desc $P) 2>/dev/null; echo "$N COUPE a $((R/1000)) Mo" >> $D/memoire.log; exit 9; fi; sleep .5; done
wait $P; E=$?; echo "$N pointe $((M/1000)) Mo, code $E" >> $D/memoire.log; exit $E
