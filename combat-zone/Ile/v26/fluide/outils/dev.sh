#!/bin/bash
# dev.sh <src folder> <out.js> : readable program
S=/tmp/claude-0/s/676820219990/scratchpad; NODE_PATH=$S/view/node_modules:$S/net/node_modules nice -n 5 $S/web/npm/node_modules/.bin/esbuild $1/jeu.js --bundle --format=iife --outfile=$2 --log-level=warning
