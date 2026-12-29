#!/bin/bash
# enligne29.sh NOM VERSION "message" "LIEUX" : programme, pose, partie entiere, puis mise en ligne si 0 erreur. Garde 2 des 3 places de calcul pendant la partie.
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/equipes/final; N=$1; O=jeu/sortie/$N.suite; export CZ_DEPOT=/home/user/gabrielceppi1-blip.github.io; mkdir -p jeu/sortie/$N; : > $O
(cd jeu && bash outils/construire.sh --attente --interieurs) >> $O 2>&1 || { echo "RATE programme" >> $O; exit 1; }
rm -f $S/equipes/rue/donnees/avant_vt.npz; bash ../place.sh python3 -u pose_lieux.py $4 > pose.out 2>&1; grep -q " fichiers " pose.out || { echo "RATE pose" >> $O; tail -5 pose.out | cut -c1-600 >> $O; exit 1; }
echo "POSE OK" >> $O; python3 jeu/outils/publier.py --normal --retirer ../place/donnees --liste fichiers.json --version $2 2>&1 | tail -1 >> $O
exec 7>>$S/v16/calcul2.lock 8>>$S/v16/calcul3.lock; flock 7; flock 8; echo "PARTIE" >> $O; bash joue_puis_envoie.sh $N $2 "$3" 7>&- 8>&-; cat jeu/sortie/$N.envoi_suite >> $O; echo FINI >> $O
