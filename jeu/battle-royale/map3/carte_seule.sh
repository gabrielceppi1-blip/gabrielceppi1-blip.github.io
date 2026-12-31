#!/bin/bash
# carte_seule.sh NOM ETAPE... : une ou plusieurs etapes d'essai sur l'etat deja pose, 3 places de calcul
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/equipes/final; export CZ_DEPOT=/home/user/gabrielceppi1-blip.github.io; N=$1; shift; O=jeu/sortie/$N.etapes; : > $O; exec 7>>$S/v16/calcul2.lock 8>>$S/v16/calcul3.lock 9>>$S/v16/calcul1.lock; flock 7; flock 8; flock 9
REDUIT=1 bash avant_envoi.sh $N "$@" >> $O 2>&1 7>&- 8>&- 9>&-; echo FINI >> $O
