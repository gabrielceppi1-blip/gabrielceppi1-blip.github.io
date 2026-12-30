#!/bin/bash
# prepare29.sh NOM VERSION "LIEUX" ETAPE... : programme, pose, fichiers prets et allegees, puis les essais nommes ; N'ENVOIE RIEN (ensuite : joue_puis_envoie.sh NOM VERSION "message")
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/equipes/final; N=$1; V=$2; L=$3; shift 3; O=jeu/sortie/$N.prep; export CZ_DEPOT=/home/user/gabrielceppi1-blip.github.io; mkdir -p jeu/sortie/$N; : > $O
rm -f $S/equipes/rue29/donnees/avant_vt.npz; bash ../place.sh python3 -u pose_lieux.py $L > pose.out 2>&1; grep -q " fichiers " pose.out || { echo "RATE pose" >> $O; tail -5 pose.out | cut -c1-600 >> $O; exit 1; }
(cd jeu && bash outils/construire.sh --attente --interieurs) >> $O 2>&1 || { echo "RATE programme" >> $O; exit 1; }      # apres la pose : les places des secrets sont dans le programme
echo "POSE OK $(date -u +%H:%M)" >> $O; python3 jeu/outils/publier.py --normal --fichiers br_solo.webp br_duo.webp br_trio.webp contrat_prime.webp contrat_zone.webp contrat_cible.webp --retirer ../poids --liste fichiers.json --version $V > jeu/sortie/$N.pub 2>&1; tail -2 jeu/sortie/$N.pub | cut -c1-300 >> $O; grep -q "PRÉPARÉ" jeu/sortie/$N.pub || { echo "RATE fichiers" >> $O; exit 1; }
exec 7>>$S/v16/calcul2.lock 8>>$S/v16/calcul3.lock 9>>$S/v16/calcul1.lock; flock 7; flock 8; flock 9; echo "ESSAIS $(date -u +%H:%M)" >> $O
REDUIT=1 bash avant_envoi.sh $N "$@" >> $O 2>&1 7>&- 8>&- 9>&-; echo FINI >> $O
