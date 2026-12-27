#!/bin/bash
# essai.sh <nom> <étapes> : joue la vraie page avec le programme fabriqué (construire.sh d'abord). Un seul essai à la fois (5 Go de mémoire), en arrière-plan ; journal jeu/sortie/<nom>.log, dernière ligne FINI. Réglages : HASH=#g2, VIDE=1 (rien n'est dessiné, va plus vite), PHOTO=dossier, MAPS=…, LARGE, HAUT, DUR (secondes), PORT.
O=$(cd "$(dirname "$0")" && pwd); J=$(dirname "$O")/sortie; mkdir -p "$J" ${PHOTO:+"$PHOTO"}; exec 9>"$J/verrou"; flock 9
curl -sf -o /dev/null http://127.0.0.1:${PORT:-8761}/ || { nohup python3 "$O/serveur.py" ${PORT:-8761} 9>&- > "$J/serveur.log" 2>&1 & for i in $(seq 30); do sleep 1; curl -sf -o /dev/null http://127.0.0.1:${PORT:-8761}/ && break; done; }
cd "$O"; REDUIT=${REDUIT:-8} PLAN=$2 MAXS=${MAXS:-1500} timeout ${DUR:-1700} node page.cjs "http://127.0.0.1:${PORT:-8761}/${HASH-#m2}" "$J/$1.log" ${LARGE:-480} ${HAUT:-270} > "$J/$1.out" 2>&1; echo FINI >> "$J/$1.log"
