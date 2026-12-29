#!/bin/bash
# chaine2.sh : images, modeles, planche v2, puis pose d'essai (2 fois), flotte, controle, portes
D=/tmp/claude-0/s/676820219990/scratchpad/equipes/plage; cd $D/donnees; rm -f $D/essai/fin2
python3 images_mr.py | tail -1; bash chaine1.sh v3 "35,-172,92>-4,-24,0,46;-14,-36,-1.5>-60,6,6,62;1.2,-66,1.8>0,-90,4.6,60;18,-24,-.4>0,-40,-1.2,68;-69,-13,.75>-77,4,6.2,74;-29,5.6,1.75>-36.5,13,1.5,68;48,-33,-1.3>36,-21.5,1.9,60;-70.2,1.4,17.5>-20,-24,0,70;.4,-85.8,1.8>-1.8,-93,1.5,76;-75.9,2.5,1.75>-72.6,4.6,2.1,88;4.6,-95.6,5.35>-3,-88,5.2,76;58,-46,-2.4>66,-34,-3.0,60" "kit secours phare jetee sol"
bash tout_mr.sh > $D/essai/tout.log 2>&1; bash py.sh controle_mr.py > $D/essai/controle.log 2>&1; bash py.sh ../../final/portes_libres.py $D/pret > $D/essai/portes.log 2>&1; touch $D/essai/fin2
