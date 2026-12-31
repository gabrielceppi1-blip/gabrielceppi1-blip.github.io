#!/bin/bash
# seul.sh <commande…> : un seul calcul a la fois pour l'aerodrome, 2 Go au plus (consignes du chef). Au-dela, il arrete SON calcul (ses propres enfants), jamais un autre.
D=/tmp/claude-0/s/676820219990/scratchpad/equipes/aerodrome;MAXI=2000   # plafond fixe, non reglable
exec 9>$D/essai/seul.lock; flock 9
setsid "$@" 9>&- & P=$!; pic=0
while kill -0 $P 2>/dev/null; do
  m=$(ps -o rss= -g $P 2>/dev/null | awk '{s+=$1}END{print int(s/1024)}'); [ "${m:-0}" -gt $pic ] && pic=$m
  if [ "${m:-0}" -gt $MAXI ]; then echo "ARRET MEMOIRE : $m Mo pour $1 $2 $3 $4" | tee -a $D/essai/memoire.log; kill -- -$P; sleep 1; break; fi
  sleep .5
done
wait $P; r=$?; echo "$(date +%H:%M) pic $pic Mo, code $r : $*" | cut -c1-160 >> $D/essai/memoire.log; exit $r
