#!/bin/bash
# programme.sh : code du depot + three, hors navigateur -> programme.mjs
cd $(dirname $0); rm -rf prog; mkdir -p prog/code; cp /home/user/gabrielceppi1-blip.github.io/jeu/{graphismes/code/{murs,murs2,dedans27},battle-royale/code/industrie}.js prog/code/; cp programme.mjs prog/; echo '{"type":"module"}' > prog/package.json; ln -s /tmp/claude-0/s/676820219990/scratchpad/equipes/final/jeu/outils/node_modules prog/node_modules
node prog/programme.mjs prog; r=$?; rm -rf prog; exit $r
