#!/bin/bash
# bash tout26.sh [sans=… avec=…] : assembles V2.6 and builds its link S/web/lien26 (+ S/ile/jeu26.dev.js, the same program with its names). Page: http://127.0.0.1:8761/lien26/
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S; exec 7>$S/v26/tout26.lock; flock 7
python3 v26/assemble26.py "$@" || echo "ASSEMBLAGE : DES CHOSES À REPRENDRE"
SRC=$S/v26/Final26; for l in Plan Essai; do [ -e "$S/v26/$l" ] || ln -s "$(readlink -f v17/final/$l)" "$S/v26/$l"; done
export NODE_PATH=$S/view/node_modules:$S/net/node_modules; E=$S/web/npm/node_modules/.bin/esbuild
nice -n 10 $E $SRC/jeu.js --bundle --minify --format=iife --outfile=ile/jeu26.min.js --log-level=warning || exit 1
$E $SRC/jeu.js --bundle --format=iife --outfile=ile/jeu26.dev.js --log-level=warning
nice -n 10 python3 v26/lien26.py || exit 1
echo "plus de 100 Mo : $(find $S/web/lien26 -type f -size +95M | wc -l) ; dossier : $(du -sm $S/web/lien26 | cut -f1) Mo, à lui seul $(find $S/web/lien26 -type f -links 1 -printf '%s\n' | awk '{s+=$1}END{printf "%.0f",s/1e6}') Mo ; textes v2.5 restants : $(grep -oE 'v2\.5\b' web/lien26/index.html web/lien26/jeu.js | wc -l) ; $(date -u +%H:%M:%S) FINI"
