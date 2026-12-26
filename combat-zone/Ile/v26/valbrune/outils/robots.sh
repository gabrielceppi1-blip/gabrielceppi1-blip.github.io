#!/bin/bash
# robots.sh <journal> 'essai.js={args}' … : à lancer par atelier.sh ; écrit log/<journal>.log
V=/tmp/claude-0/s/676820219990/scratchpad/v26/valbrune; O=$V/log/$1.log; shift; : > $O; cd $DOSSIER
for a in "$@"; do echo "== ${a:0:160} $(date -u +%T)" >> $O; timeout ${SEC2:-1200} bash $AT run essais/${a%%=*} s=${SEC:-1190} "args=${a#*=}" 2>&1 | cut -c1-${LONG:-3500} >> $O; done; echo "FINI $(date -u +%T)" >> $O
