#!/bin/bash
# passe.sh <log> 'script.js={args}' … : one blind page on the workshop of the two maps, closed at the end
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/v26/deux_maps; cd $D/atelier; . ./moi.sh; O=log/$1.log; shift; : > $O
cp $D/corr.json corr.json; cp $D/neuf/* neuf/; sed -i '/^window.CZ_VRAI/d' neuf/carte_essai.js
bash $AT fermer >/dev/null; curl -s -m 2 http://127.0.0.1:$PORT/liste.json >/dev/null && { echo "port pris" >> $O; echo FINI >> $O; exit 1; }; exec 8>$S/v25/assemble.lock; flock -s 8; nice bash $S/v15/outils/refaire.sh $DOSSIER > log/refaire.txt 2>&1 || { cat log/refaire.txt >> $O; exit 1; }
GENRE=aveugle bash $AT ouvrir >> $O 8>&-; bash $AT neuf mode=rien ile=2 2>&1 | tail -1 | cut -c1-300 >> $O; flock -u 8
for a in "$@"; do echo "== ${a:0:200} $(date -u +%H:%M:%S)" >> $O; timeout 295 bash $AT run essais/${a%%=*} s=${SEC:-285} "args=${a#*=}" 2>&1 | cut -c1-7000 >> $O; done
bash $AT fermer >> $O; echo "FINI $(date -u +%H:%M:%S)" >> $O
