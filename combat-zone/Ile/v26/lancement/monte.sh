#!/bin/bash
# monte.sh : Code/ = v26/Final26 + corr.json + neuf/ ; jeu.dev.js, jeu.min.js
S=/tmp/claude-0/s/676820219990/scratchpad; L=$S/v26/lancement; cd $L; python3 fais_corr.py || exit 1
rm -rf Code; cp -r $S/v26/Final26 Code; cp neuf/*.js Code/
python3 - <<'P' || exit 1
import json,sys
S='/tmp/claude-0/s/676820219990/scratchpad/v26/lancement/';T={}
for f,a,b in json.load(open(S+'corr.json')):
    p=S+'Code/'+f;t=T.get(p) or open(p,encoding='utf8').read()
    if t.count(a)!=1:sys.exit(f'{f}: {t.count(a)} fois : {a[:80]}')
    T[p]=t.replace(a,b)
for p,t in T.items():open(p,'w',encoding='utf8').write(t)
P
export NODE_PATH=$S/view/node_modules:$S/net/node_modules; E=$S/web/npm/node_modules/.bin/esbuild
$E Code/jeu.js --bundle --format=iife --outfile=jeu.dev.js --log-level=warning && nice $E Code/jeu.js --bundle --minify --format=iife --outfile=jeu.min.js --log-level=warning && ls -la jeu.*.js | awk '{print $5,$9}'
