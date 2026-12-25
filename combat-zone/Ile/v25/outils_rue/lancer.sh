#!/bin/bash
# lancer.sh '<shell line>' : detached
cd /tmp/claude-0/s/676820219990/scratchpad/v22/rue; setsid nohup bash -c "$1" >/dev/null 2>&1 </dev/null &
