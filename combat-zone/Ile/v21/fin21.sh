# bash fin21.sh <name> : the file and the link version from v21/Essai and plus21, then the true file and the light one, blind
S=/tmp/claude-0/s/676820219990/scratchpad; N=${1:-v21}; cd $S; LEGER=1 PLUS=$S/plus21 bash v18/outils/build18.sh v21/Final $N | cut -c1-160; date -u +%H:%M:%S
[ -n "$SEUL" ] && exit; curl -s -o /dev/null http://127.0.0.1:8719/ || (cd $S/web; setsid nohup python3 -m http.server 8719 > /dev/null 2>&1 < /dev/null &); sleep 1
echo "== le vrai fichier"; timeout 900 node $S/v2/memoire/outils/carte.cjs $S/web/Ile$N.html tout 2>&1 | cut -c1-200
echo "== la version du lien"; timeout 900 node $S/v2/memoire/outils/carte.cjs "http://127.0.0.1:8719/leger$N/" tout 2>&1 | cut -c1-200; date -u +%H:%M:%S; echo FINI
