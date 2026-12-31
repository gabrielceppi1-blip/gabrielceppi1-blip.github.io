#!/bin/bash
# chaine1.sh NOM "vues" [batiments a refaire] : attend une place, refait les modeles, puis la planche essai/NOM.jpg
D=/tmp/claude-0/s/676820219990/scratchpad/equipes/phare; cd $D/donnees; rm -f $D/essai/$1.fini
[ -n "$3" ] && bash py.sh bat_pp.py $3 > $D/essai/bat.log 2>&1
python3 trouve_pp.py > $D/essai/trouve.log 2>&1; timeout 900 python3 vue_pp.py $1 "$2" > $D/essai/$1.log 2>&1; touch $D/essai/$1.fini
