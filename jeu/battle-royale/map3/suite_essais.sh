#!/bin/bash
# suite_essais.sh NOM ETAPE... : attend la fin de prepare29.sh, puis fait des essais de plus (NOM.etapes)
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/equipes/final; for i in $(seq 1400); do grep -qE "^FINI|^RATE" jeu/sortie/$1.prep && break; sleep 5; done; grep -q "^RATE" jeu/sortie/$1.prep && exit 1; ps aux | grep "serveur.py 8791" | grep -v grep | awk '{print $2}' | xargs -r kill; exec ./carte_seule.sh "$@"
