#!/bin/bash
# code34.sh ETAPES... : programme neuf seulement, map deja posee (etat/), puis les essais. Journal : jeu/sortie/v34.prep
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/equipes/final; N=v34; O=jeu/sortie/$N.prep; export CZ_DEPOT=/home/user/gabrielceppi1-blip.github.io; : > $O
exec 7>>$S/v16/calcul2.lock 8>>$S/v16/calcul3.lock 9>>$S/v16/calcul1.lock; flock 7; flock 8; flock 9
(cd jeu && bash outils/construire.sh --attente --interieurs) >> $O 2>&1 || { echo "RATE programme" >> $O; exit 1; }
python3 jeu/outils/publier.py --normal --fichiers br_solo.webp br_duo.webp br_trio.webp contrat_prime.webp contrat_zone.webp contrat_cible.webp --retirer ../poids --liste fichiers.json --version 3.7 > jeu/sortie/$N.pub 2>&1; grep -q "PRÉPARÉ" jeu/sortie/$N.pub || { echo "RATE fichiers" >> $O; exit 1; }
echo "ESSAIS $(date -u +%H:%M)" >> $O; bash avant_envoi.sh $N "$@" >> $O 2>&1 7>&- 8>&- 9>&-; echo FINI >> $O; tail -3 $O | cut -c1-400
