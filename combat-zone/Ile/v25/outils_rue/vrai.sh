#!/bin/bash
# vrai.sh <suffixe> : the true page of the assembled game: what the card holds in a match, a pick-up driven (outside, from the seat), the old town in the evening. Pictures in atelier25/ph/, answers in log/vrai<suffixe>.log
S=/tmp/claude-0/s/676820219990/scratchpad;cd $S/v22/rue/atelier25; . ./moi.sh; export FIN=${FIN:-.3} DELAI=850000; AT=$S/v22/rue/monts/at_demi.sh;O=log/vrai$1.log;: > $O;P=$PWD/ph;at(){ timeout 900 bash $AT "$@" 2>&1 | cut -c1-2500 >> $O; echo "-- $(date -u +%H:%M:%S)" >> $O; }
[ -n "$RASSIS" ] || bash $S/v15/outils/refaire.sh $DOSSIER > log/refaire.txt 2>&1
bash $AT fermer >/dev/null; for i in $(seq 1 400); do [ $(free -m | awk 'NR==2{print $7}') -gt ${LIBRE:-5600} ] && break; sleep 5; done
exec 8>$S/v25/assemble.lock; flock -s 8; GENRE=leger bash $AT ouvrir >> $O 8>&-; at neuf mode=rien ile=2 w=640 h=360; flock -u 8
at run essais/vrai.js s=280 'args={}'
at run essais/volant.js s=200 'args={}'; V=$(grep -o "VUE [-0-9.,]*" $O | tail -1 | cut -c5-); at photo $P/dehors$1.jpg vue=$V
at run essais/siege.js s=120 'args={"n":-14}'; at photo $P/siege$1.jpg
at jouer mode=mme carte=bourg; at photo $P/bourg$1.jpg; at run essais/memoire.js s=100 'args={}'
bash $AT fermer >> $O; echo "FINI $(date -u +%H:%M:%S)" >> $O
