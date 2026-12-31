#!/bin/bash
# apres_photos.sh NOM_PHOTOS NOM VERSION "message" "LIEUX" : attend la fin des photos, puis lance l'envoi suivant
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/equipes/final; for i in $(seq 400); do grep -q "^FINI" jeu/sortie/$1.photos && break; sleep 5; done
ps aux | grep "serveur.py 8791" | grep -v grep | awk '{print $2}' | xargs -r kill; exec ./enligne29.sh "$2" "$3" "$4" "$5"
