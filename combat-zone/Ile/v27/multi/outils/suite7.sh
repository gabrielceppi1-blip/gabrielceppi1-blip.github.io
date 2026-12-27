#!/bin/bash
# every map of the multi seen from close by, whole matters: two walls and the ground, and what a picture costs
cd /tmp/claude-0/s/676820219990/scratchpad/v27/multi; export DEV=1 LONG=900 MAXS=2300 MAXT=2400 GW=960 GH=540 H=11 NB=2 PRE=${2:-k_} RED=1 COMPTE=1
SPOTS_ruines="mur0|-4,-33|3.14|0;mur1|10.7,1.3|-0.55|-0.1;sol|2,33|0.06|-0.42" SPOTS_cite="mur0|-12,-31|-2.8|0;mur1|34.6,31.5|1.02|-0.1;sol|14,31|0.42|-0.35" SPOTS_fonderie="mur0|-13,10.9|-2.12|-0.12;mur1|-7.5,6|-0.55|-0.12;sol|-13,13.6|-0.76|-0.42" MAPS=ruines,cite,fonderie,moulin bash outils/lance.sh $1a pres.cjs 6
MAPS=bourg,marche,gare,casse bash outils/lance.sh $1b pres.cjs 6
MAPS=hameau,scierie,lilas,ferme,port bash outils/lance.sh $1c pres.cjs 6
MAPS=base,usine,chantier,depot9,cale,quai7 bash outils/lance.sh $1d pres.cjs 6
