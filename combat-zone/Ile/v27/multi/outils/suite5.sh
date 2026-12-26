#!/bin/bash
cd /tmp/claude-0/s/676820219990/scratchpad/v27/multi; export DEV=1 LONG=900 LAPRES=2200 MAXS=1700 MAXT=1800
VUES="*_v1|11|clair|A|0,0,1;*_v2|11|clair|B|0,0,1" APRES=@dessins.js GW=960 GH=540 RED=4 PRE=t_ MAPS=valbrune,cite,ruines,bourg bash outils/lance.sh r2 carte.cjs 5
VUES="*_v1|11|clair|A|0,0,1;*_v2|11|clair|B|0,0,1" APRES=@dessins.js GW=960 GH=540 RED=4 PRE=tp_ HASH='#g2verifpieces' MAPS=valbrune,cite bash outils/lance.sh r2p carte.cjs 5
PRE=q1_ GW=960 GH=540 H=11 SPOTS_ruines="mur1|10.7,1.3|-0.55|-0.1;sol|2,33|0.06|-0.42" SPOTS_cite="sol|14,31|0.42|-0.35;mur|-20,22|1.4|-0.2" SPOTS_fonderie="mur0|-13,10.9|-2.12|-0.12;sol|-13,13.6|-0.76|-0.42" MAPS=ruines,fonderie bash outils/lance.sh q1 pres.cjs 6
