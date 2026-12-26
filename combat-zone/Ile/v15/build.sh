#!/bin/bash
# The whole game of the v1.5 in one page, then its light version. bash build.sh [version]
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S; V=${1:-1.5}; N=${V//./}
bash v15/final/donnees.sh 2>/dev/null | tr '\n' ' '
NODE_PATH=$PWD/view/node_modules:$PWD/net/node_modules web/npm/node_modules/.bin/esbuild v15/final/Tout/jeu.js --bundle --minify --format=iife --outfile=ile/jeu$N.min.js --log-level=warning || exit 1
PLUS=$S/plus15 python3 v15/final/Tout/fabriquer.py ile/sortie ile libre/tex web/ciel.webp ile/jeu$N.min.js web/Ile$N.html | cut -c1-60; date -u +%H:%M:%S
