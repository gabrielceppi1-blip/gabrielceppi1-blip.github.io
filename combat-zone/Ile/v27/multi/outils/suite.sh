#!/bin/bash
cd /tmp/claude-0/s/676820219990/scratchpad/v27/multi; export LONG=900 MAXS=1900 GW=1200 GH=675 RED=2
export VUES_moulin="moulin_x||clair|0,-15|0,6,1.5" VUES_quai7="quai7_x||clair|A|0,0,1" 
M1="moulin_1|12.6|clair|0,-15|0,6,1.5;moulin_2|18.5|clair|0,-15|0,6,1.5;moulin_3|22.6|clair|0,-15|0,6,1.5;moulin_4|15|pluie|0,-15|0,6,1.5;moulin_x||clair|-13,-4|-13,4,1.5"
VUES_moulin="$M1" VUES_quai7="quai7_1|9.2|clair|A|0,0,1" VUES_marche="marche_1|22.6|clair|A|0,0,1" VUES_bourg="bourg_1|17.6|clair|A|0,0,1" MAPS=moulin,quai7,marche,bourg bash outils/lance.sh p1 carte.cjs 5
VUES_moulin="moulin_1||clair|0,-15|0,6,1.5" VUES_quai7="quai7_1||clair|A|0,0,1" VUES_marche="marche_1||clair|A|0,0,1" VUES_bourg="bourg_1||clair|A|0,0,1" PRE=av_ HASH='#verif' MAPS=moulin,quai7,marche,bourg bash outils/lance.sh p1_av carte.cjs 5
export RED=3; export RED=4
VUES_valbrune="valbrune_1||clair|A|0,0,1" VUES_fonderie="fonderie_1|16.5|clair|A|0,0,1" MAPS=fonderie,valbrune bash outils/lance.sh p2 carte.cjs 5
VUES_valbrune="valbrune_1||clair|A|0,0,1" VUES_fonderie="fonderie_1||clair|A|0,0,1" PRE=av_ HASH='#verif' MAPS=fonderie,valbrune bash outils/lance.sh p2_av carte.cjs 5
