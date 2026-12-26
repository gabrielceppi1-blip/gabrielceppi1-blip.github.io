#!/bin/bash
cd /tmp/claude-0/s/676820219990/scratchpad/v27/multi; export DEV=1 LONG=900 RED=4 LAPRES=2200 MAXS=1500 APRES=@dessins.js GW=960 GH=540
export VUES="*_v1|11|clair|A|0,0,1;*_v2|11|clair|B|0,0,1"; export MAPS=${1:-moulin,cite,valbrune}
PRE=t_ bash outils/lance.sh ${2:-r1} carte.cjs 5
[ -n "$3" ] && PRE=tp_ HASH='#g2verifpieces' bash outils/lance.sh $3 carte.cjs 5
