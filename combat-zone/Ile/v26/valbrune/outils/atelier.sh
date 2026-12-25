#!/bin/bash
# atelier.sh <aveugle|leger> <commande…> : ouvre l'atelier de Valbrune (code essai/ ou CODE=, données plus26 + data/), lance la commande, ferme toujours. A lancer sous S/v25/tour.sh.
S=/tmp/claude-0/s/676820219990/scratchpad; V=$S/v26/valbrune; export DOSSIER=$V/${AT_:-atelier} PORT=${PORT_:-9971} FIN=.15 DELAI=800000; AT=$V/outils/at.sh; G=$1; shift
curl -s -m 2 http://127.0.0.1:$PORT/liste.json >/dev/null && { echo "port pris"; exit 1; }
trap "bash $AT fermer >/dev/null" EXIT
cd $DOSSIER; rm -rf Ile f; cp -rL ${CODE:-$V/essai} Ile; python3 crochets.py Ile/ || exit 1; mkdir f; ln -s $S/plus26/* f/; [ -n "$SANSDATA" ] || ln -sf $V/data/* f/
GENRE=$G nice -n 10 bash $AT ouvrir | tail -2 | cut -c1-200; nice bash $AT neuf mode=rien ile=2 w=${W:-800} h=${H:-500} | tail -2 | cut -c1-500
export AT; "$@"; echo "FINI $(date -u +%T)"
