#!/bin/bash
# bash build.sh <folder of the sources> <name> : the whole page web/Ile<name>.html; LEGER=1: also the light copy web/leger<name>
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S; R=$(cd "$1" && pwd); N=$2
for l in Plan Essai; do [ -e "$R/../$l" ] || ln -s "$(readlink -f v17/final/$l)" "$R/../$l"; done
NODE_PATH=$PWD/view/node_modules:$PWD/net/node_modules web/npm/node_modules/.bin/esbuild $R/jeu.js --bundle --minify --format=iife --outfile=ile/jeu$N.min.js --log-level=warning || exit 1
OTER=$S/v16/final/oter.txt PLUS=${PLUS:-$S/plus17} python3 $R/fabriquer.py ile/sortie ile libre/tex web/ciel.webp ile/jeu$N.min.js web/Ile$N.html | cut -c1-80; ls -la web/Ile$N.html | awk '{print $5,$9}'
if [ -n "$LEGER" ]; then [ -d web/leger$N ] && mv web/leger$N web/ancien/leger${N}_$(date +%s); python3 $R/leger.py web/Ile$N.html web/leger$N | tail -1; fi
date -u +%H:%M:%S
