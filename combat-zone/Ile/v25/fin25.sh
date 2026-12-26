#!/bin/bash
# bash fin25.sh : the link build of V2.5 from S/v25/Final25 and S/plus25, whole pictures: S/web/lien25/ (index.html, jeu.js, f/). LEGERES=1 is not wanted: a phone picks its small pictures by itself.
S=/tmp/claude-0/s/676820219990/scratchpad; N=lien25; SRC=${SRC:-$S/v25/Final25}; cd $S
for l in Plan Essai; do [ -e "$SRC/../$l" ] || ln -s "$(readlink -f v17/final/$l)" "$SRC/../$l"; done
NODE_PATH=$PWD/view/node_modules:$PWD/net/node_modules nice -n 10 web/npm/node_modules/.bin/esbuild $SRC/jeu.js --bundle --minify --format=iife --outfile=ile/jeu25.min.js --log-level=warning || exit 1
nice -n 10 python3 v25/lien25.py $SRC $S/plus25 ile/jeu25.min.js $S/web/$N || exit 1
echo "plus de 100 Mo : $(find $S/web/$N -type f -size +95M | wc -l) ; dossier : $(du -sm $S/web/$N | cut -f1) Mo ; textes 2.1 restants : $(grep -oE 'v2\.1\b' $S/web/$N/index.html $S/web/$N/jeu.js | wc -l)"; date -u +%H:%M:%S; echo FINI
