#!/bin/bash
# serveur.sh : port 8773 on S/web, started when it is not there
S=/tmp/claude-0/s/676820219990/scratchpad; curl -s -o /dev/null -m 3 http://127.0.0.1:8773/lienfluide/index.html && exit 0
cd $S/web && setsid nohup python3 -m http.server 8773 --bind 127.0.0.1 >/dev/null 2>&1 & echo $! > $S/v26/fluide/outils/serveur.pid; sleep 1
