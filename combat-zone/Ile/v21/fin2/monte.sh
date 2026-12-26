#!/bin/bash
# bash monte.sh : src/*.js → neuf/finale2.js, checked
cd /tmp/claude-0/s/676820219990/scratchpad/v21/fin2; cat src/1.js src/2.js src/3.js src/4a.js src/4b.js src/4c.js > neuf/finale2.js; sed 's/;fo(/;fou(/g' src/4d.js >> neuf/finale2.js; cat src/5.js src/6.js >> neuf/finale2.js; python3 ../fin2c/lignes.py neuf/finale2.js; bash pose.sh; ../../web/npm/node_modules/.bin/esbuild Ile/finale2.js --bundle --external:* --format=esm --log-level=error --outfile=/dev/null; cp neuf/finale2.js /tmp/f2.mjs; node --check /tmp/f2.mjs && echo OK
