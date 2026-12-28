#!/bin/bash
# garde_mem.sh NOM : surveille la memoire pendant l'essai NOM ; sous 700 Mo, arrete la page de cet essai seulement
L=/tmp/claude-0/s/676820219990/scratchpad/equipes/rue/jeu3/sortie/$1.log; m=99999; t0=$SECONDS
while [ $((SECONDS-t0)) -lt 1700 ]; do a=$(free -m | awk 'NR==2{print $7}'); [ $a -lt $m ] && m=$a
 if [ $a -lt 700 ]; then for p in $(pgrep -f "page.cjs .*8841/.*/$1.log"); do kill $p; done; echo "MEMOIRE $a, essai arrete"; exit; fi
 grep -q '^FINI' "$L" 2>/dev/null && { echo "FINI, memoire libre au plus bas $m Mo"; ls -la $(dirname $L)/$1; grep -E "ERREURS|rate" "$L" | tail -3 | cut -c1-300; exit; }; sleep 4; done; echo TROP LONG
