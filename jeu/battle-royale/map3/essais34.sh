#!/bin/bash
# essais34.sh ETAPES... : essais sur le programme deja fabrique (REDUIT, LARGE, HAUT en option)
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/equipes/final; export CZ_DEPOT=/home/user/gabrielceppi1-blip.github.io; exec 7>>$S/v16/calcul2.lock 8>>$S/v16/calcul3.lock 9>>$S/v16/calcul1.lock; flock 7; flock 8; flock 9; bash avant_envoi.sh v34 "$@" 7>&- 8>&- 9>&- | cut -c1-300
