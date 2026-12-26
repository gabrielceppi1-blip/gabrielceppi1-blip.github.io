#!/bin/bash
# attend.sh <file> : waits (9 min 30 at most) until this file is there and not empty; says where things stand
cd /tmp/claude-0/s/676820219990/scratchpad/v26/deux_maps; for i in $(seq 1 114); do [ -s "$1" ] && break; sleep 5; done; echo "$(date -u +%H:%M) $([ -s "$1" ] && echo LA || echo 'pas encore') ; libre $(free -m | awk 'NR==2{print $7}') Mo ; $(ls vues/avant vues/apres | tr '\n' ' ')"; grep -h "^run\|RATE" atelier/log/vues_*.log 2>/dev/null | cut -c1-900
