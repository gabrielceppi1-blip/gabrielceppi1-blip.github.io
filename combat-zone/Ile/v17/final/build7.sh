#!/bin/bash
# The whole game of the v1.7 in one page. bash build7.sh   (sources: v17/final/Tout, data: donnees7.sh)
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S; N=17
[ -z "$SANS" ] && bash v17/final/donnees7.sh
NODE_PATH=$PWD/view/node_modules:$PWD/net/node_modules web/npm/node_modules/.bin/esbuild v17/final/Tout/jeu.js --bundle --minify --format=iife --outfile=ile/jeu$N.min.js --log-level=warning || exit 1
OTER=$S/v16/final/oter.txt PLUS=$S/plus17 python3 v17/final/Tout/fabriquer.py ile/sortie ile libre/tex web/ciel.webp ile/jeu$N.min.js web/Ile$N.html | cut -c1-80; ls -la web/Ile$N.html; date -u +%H:%M:%S
