#!/bin/bash
# the server of V2.6: port 8761, folder S/web
S=/tmp/claude-0/s/676820219990/scratchpad; curl -s -m 2 -o /dev/null http://127.0.0.1:8761/ && exit 0; cd $S/web; setsid nohup python3 -m http.server 8761 >/dev/null 2>&1 </dev/null & echo $! > $S/v26/serveur26.pid
