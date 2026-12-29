#!/bin/bash
# envoi_complet.sh NOM VERSION "message" "LIEUX…" "OBJET:n:recul …" : photos nettes devant des objets (REDUIT=1 ; REPRISE=1 : seul « transport » est repose) ; pose, construit, charge la vraie page ; des que la map charge sans fichier refuse, met en ligne ; puis finit les photos et joue une partie entiere. Journal : jeu/sortie/NOM.suite
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/equipes/final; N=$1; V=$2; M=$3; L=$4; Q=$5; mkdir -p jeu/sortie/$N; O=jeu/sortie/$N.suite; : > $O; P="python3 jeu/outils/publier.py --normal --retirer ../place/donnees --liste fichiers.json --version $V"; export CZ_DEPOT=/home/user/gabrielceppi1-blip.github.io
python3 -u pose_lieux.py $L > pose.out 2>&1; grep -q " fichiers " pose.out || { echo "POSE RATEE" >> $O; exit 1; }
python3 ../transport/outils/vues_objets.py etat/pret $Q > jeu/sortie/$N.vues 2>/dev/null; (cd jeu && bash outils/construire.sh --attente --interieurs 2>&1 | tail -1) >> $O; $P 2>&1 | tail -1 >> $O
REDUIT=1 bash avant_envoi.sh $N vues >> $O 2>&1 &
for i in $(seq 260); do C=$(grep " chargé " jeu/sortie/${N}_vues.log 2>/dev/null | tail -1); [ -n "$C" ] && break; sleep 4; done
case "$C" in *",{},"*) echo "CHARGE $(date +%H:%M)" >> $O;; *) echo "NE CHARGE PAS : rien envoye" >> $O; exit 1;; esac
timeout 900 $P --en-ligne "$M" > jeu/sortie/$N.envoi 2>&1; tail -1 jeu/sortie/$N.envoi | cut -c1-100 >> $O
for i in $(seq 60); do curl -s --max-time 30 "https://gabrielceppi1-blip.github.io/combat/?x=$RANDOM" | grep -q "${V//./\\.}" && { echo "EN LIGNE $V $(date +%H:%M)" >> $O; break; }; sleep 10; done
wait; bash avant_envoi.sh $N br59 >> $O 2>&1; grep "bilan" jeu/sortie/${N}_br59.log | cut -c1-500 >> $O; echo FINI >> $O
