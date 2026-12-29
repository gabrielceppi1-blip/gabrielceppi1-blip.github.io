#!/bin/bash
# refait_test.sh : recopie quetes_secretes.js, refabrique et relance seulement les essais
S=/tmp/claude-0/s/676820219990/scratchpad;D=$S/equipes/quetes;F=$S/equipes/final/jeu;cd $D;cp quetes_secretes.js essai/jeu/sortie/code/;python3 stub.py;N=$F/outils/node_modules
NODE_PATH=$N $N/.bin/esbuild essai_quetes.js --bundle --format=iife --outfile=essai/test.out.js --log-level=warning --banner:js="globalThis.D_=globalThis.D_||{};";bash $S/equipes/place.sh node essai_quetes.cjs
