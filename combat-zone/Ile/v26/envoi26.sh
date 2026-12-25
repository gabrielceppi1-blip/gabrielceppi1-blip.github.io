#!/bin/bash
# envoi26.sh <name> : the whole proof of a link to be sent, holding one place (right given by the coordination): drawn (wall, new weapons, picture of La Cale), then the phone, then blind (small map, Ligne 13, whole Battle Royale)
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26; att(){ for i in $(seq 1 150); do [ "$(free -m | awk 'NR==2{print $7}')" -gt $1 ] && break; sleep 2; done; }
if [ -z "$SANS_DESSIN" ]; then att 8000; VIDE= REDUIT=4 LISTE=cale DESSIN='MG42,Thompson,SPAS-12' DIST='[[0,0.7,0],[1,0.36,0]]' ARMES='M4A1,M9' PHOTO=$S/v26/atelier26/vues/lien MAXS=1500 LARGE=960 HAUT=540 bash page26.sh $1_dessin ${PLAN_D:-mur,armes26,menucarte}; fi
att 6000; NODE_PATH=/opt/node22/lib/node_modules timeout 900 node $S/v25/tel.cjs http://127.0.0.1:8761/lien26/ > journal_$1_tel.log 2>&1; echo FINI >> journal_$1_tel.log
att 6000; REDUIT=8 MAXS=1700 bash page26.sh $1_aveugle ${PLAN_A:-multi,manches,brfin}
