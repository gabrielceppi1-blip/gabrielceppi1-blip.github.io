#!/bin/bash
# photos_apres.sh NOM : photos nettes de l'etat deja pose et prepare ($NOM.vues), 2 places de calcul gardees
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/equipes/final; export CZ_DEPOT=/home/user/gabrielceppi1-blip.github.io; O=jeu/sortie/$1.photos; : > $O; exec 7>>$S/v16/calcul2.lock 8>>$S/v16/calcul3.lock; exec 9>>$S/v16/calcul1.lock; flock 7; flock 8; flock 9; REDUIT=1 bash avant_envoi.sh $1 vues ${ETAPES:-} >> $O 2>&1 7>&- 8>&- 9>&-; echo FINI >> $O
