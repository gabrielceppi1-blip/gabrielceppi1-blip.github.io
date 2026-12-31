#!/bin/bash
# ville29.sh NOM VERSION VUES [LIEUX] : programme + pose officielle + photos nettes dans le jeu, sans rien envoyer. Prend 2 des 3 places de calcul pendant les photos.
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/equipes/final; N=$1; O=jeu/sortie/$N.suite; export CZ_DEPOT=/home/user/gabrielceppi1-blip.github.io; mkdir -p jeu/sortie/$N; : > $O
(cd jeu && bash outils/construire.sh --attente --interieurs) >> $O 2>&1 || { echo "PROGRAMME RATE" >> $O; exit 1; }
rm -f $S/equipes/rue/donnees/avant_vt.npz; bash ../place.sh python3 -u ${POSE:-pose_lieux.py} ${4:-beton port fort vertige braise gare stade centrale temoin transport} > pose.out 2>&1; grep -q " fichiers " pose.out || { echo "POSE RATEE" >> $O; tail -5 pose.out | cut -c1-600 >> $O; exit 1; }
echo "POSE OK" >> $O; cp "$3" jeu/sortie/$N.vues; python3 jeu/outils/publier.py --normal --retirer ../place/donnees --liste fichiers.json --version $2 2>&1 | tail -1 >> $O
exec 7>>$S/v16/calcul2.lock 8>>$S/v16/calcul3.lock; flock 7; flock 8; echo "PHOTOS" >> $O; REDUIT=1 bash avant_envoi.sh $N vues >> $O 2>&1 7>&- 8>&-; echo FINI >> $O
