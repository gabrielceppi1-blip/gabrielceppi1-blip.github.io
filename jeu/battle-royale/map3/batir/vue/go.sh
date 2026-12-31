#!/bin/bash
# go.sh : refait la visionneuse avec le programme du moment
S=/tmp/claude-0/s/676820219990/scratchpad/equipes; cp $S/final/jeu/battle-royale/code/industrie.js $S/final/jeu/sortie/code/; cd $S/final/jeu/outils && NODE_PATH=node_modules node_modules/.bin/esbuild $S/batir/vue/vue.js --bundle --format=iife --outfile=$S/batir/vue/vue.out.js --log-level=warning
