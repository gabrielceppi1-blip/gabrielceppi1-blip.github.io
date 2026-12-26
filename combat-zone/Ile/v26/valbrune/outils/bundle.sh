#!/bin/bash
# vérifie que le code essai/ s'assemble (esbuild), sans page
S=/tmp/claude-0/s/676820219990/scratchpad; V=$S/v26/valbrune; T=$V/log/IleT; rm -rf $T; cp -rL $V/essai $T; (cd $V/atelier && python3 crochets.py $T/) && NODE_PATH=$S/view/node_modules:$S/net/node_modules $S/web/npm/node_modules/.bin/esbuild $T/jeu.js --bundle --format=iife --charset=utf8 --log-level=warning --outfile=$V/log/t.js 2>&1 | head -8; ls -la $V/log/t.js | cut -c20-60; rm -rf $T $V/log/t.js
