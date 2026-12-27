#!/bin/bash
# suite8.sh <nom> <prefixe> [groupe de maps]… : maps of the multi at a man's height beside a wall, whole matters, what a picture costs; the shadow drawn by pieces proved on the first map of each page. DEV: which program (g2.dev.js, or the one of before)
cd /tmp/claude-0/s/676820219990/scratchpad/v27/multi; export DEV=${DEV-1} LONG=900 MAXS=2300 MAXT=2400 GW=960 GH=540 H=${H:-11} NB=${NB:-1} OFF=${OFF:-.95} SOL=${SOL:-0} PRE=$2 RED=${RED:-1} COMPTE=${COMPTE-1} ETALE=${ETALE-1}
N=$1; shift 2; i=0; for G in "$@"; do i=$((i+1)); MAPS=$G bash outils/lance.sh $N$i pres.cjs ${GO:-7}; done
