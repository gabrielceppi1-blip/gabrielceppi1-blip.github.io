#!/bin/bash
# waits for the run that is going on, then the places of two against two, before and after
cd /tmp/claude-0/s/676820219990/scratchpad/v27/multi; until grep -q FINI log/h1.log 2>/dev/null; do sleep 3; done
export LONG=700 VUES="*_a||clair|A|0,0,2;*_b||clair|B|0,0,5" RED=4 GW=640 GH=360 MAXS=1500 MAPS=cloitre,rotonde,serre,toits,chai,train,palace,theatre
bash outils/lance.sh e2 carte.cjs 5; PRE=av_ HASH='#verif' bash outils/lance.sh e2_av carte.cjs 5
