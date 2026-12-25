#!/bin/bash
# ronde.sh : one page at a time : the Vieux Bourg in the assembled game, measures of the new version then of the 2.1, vehicles and pictures on the card
S=/tmp/claude-0/s/676820219990/scratchpad
job(){ cd $S/v22/rue/atelier$1; . ./moi.sh; bash $S/v15/outils/refaire.sh $DOSSIER > log/refaire.txt 2>&1; MINI=4500 bash lance.sh $2 "$3" > log/$2.out 2>&1; }
job 25 mesure 'mesure.js={}'; job 0 mesure 'mesure.js={}'; job 25 vehicules 'vehicules.js={}'; job 25 bourg 'robot_m.js={"m":"mme","carte":"bourg","sec":620,"dur":0}'; echo TOUT > $S/v22/rue/monts/log/ronde.fini
