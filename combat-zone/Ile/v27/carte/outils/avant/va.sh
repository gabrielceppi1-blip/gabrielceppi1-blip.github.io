#!/bin/bash
# va.sh <name> <s> <views…> : launches passe.sh and waits at most <s> seconds, then the short log
cd /tmp/claude-0/s/676820219990/scratchpad/v27/carte; n=$1; w=$2; shift 2; mkdir -p outils/log; : > outils/log/$n.log; (setsid nohup bash outils/passe.sh $n "$@" >/dev/null 2>&1 </dev/null &); for i in $(seq $w); do grep -qs '^FIN$' outils/log/$n.log && break; sleep 1; done; grep -v '^ *at ' outils/log/$n.log | cut -c1-${L:-330} | tail -${T:-14}
