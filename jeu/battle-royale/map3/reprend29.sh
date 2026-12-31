#!/bin/bash
# reprend29.sh NOM VERSION ETAPE... : map deja posee ; refait programme et fichiers allegees, puis les essais UN PAR UN ; s'arrete a la premiere erreur. N'envoie rien.
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/equipes/final; N=$1; V=$2; shift 2; O=jeu/sortie/$N.prep; export CZ_DEPOT=/home/user/gabrielceppi1-blip.github.io; : > $O
(cd jeu && bash outils/construire.sh --attente --interieurs) >> $O 2>&1 || { echo "RATE programme" >> $O; exit 1; }
python3 jeu/outils/publier.py --normal --retirer ../poids --liste fichiers.json --version $V > jeu/sortie/$N.pub 2>&1; grep -q "PRÉPARÉ" jeu/sortie/$N.pub || { echo "RATE fichiers" >> $O; tail -3 jeu/sortie/$N.pub | cut -c1-400 >> $O; exit 1; }
exec 7>>$S/v16/calcul2.lock 8>>$S/v16/calcul3.lock 9>>$S/v16/calcul1.lock; flock 7; flock 8; flock 9; echo "ESSAIS $(date -u +%H:%M)" >> $O
for e in "$@"; do L=jeu/sortie/${N}_$e.log; rm -f $L; REDUIT=1 bash avant_envoi.sh $N $e >> $O 2>&1 7>&- 8>&- 9>&- & P=$!
 while kill -0 $P 2>/dev/null; do sleep 3; grep -q "ERREUR console\|PAS PRÊTE" $L 2>/dev/null && { sleep 5; echo "RATE $e : $(grep -A3 "ERREUR console\|PAS PRÊTE" $L | head -4 | tr '\n' ' ' | cut -c1-500)" >> $O; pkill -P $P; for q in $(ps aux | grep -E "${N}_$e|127.0.0.1:8791|serveur.py 8791" | grep -v grep | awk '{print $2}'); do kill $q; done; exit 1; }; done
 grep "avis m2" $L | sort | uniq -c | cut -c1-200 | head -30 >> $O; grep -q "ERREURS 0" $L || { echo "RATE $e sans fin" >> $O; exit 1; }; done; echo FINI >> $O
