#!/bin/bash
# bash tout25.sh : assembles, builds the link, and the same program with its names kept (for the profile)
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v25; python3 assemble.py 2>&1 | tail -2 | cut -c1-300; bash fin25.sh; NODE_PATH=$S/view/node_modules:$S/net/node_modules $S/web/npm/node_modules/.bin/esbuild Final25/jeu.js --bundle --format=iife --outfile=$S/ile/jeu25.dev.js --log-level=warning; echo TOUT FINI
