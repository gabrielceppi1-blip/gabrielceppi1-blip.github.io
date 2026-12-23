#!/bin/bash
# robots together on several pages of the whole version. bash tout_deux.sh <log> <map> <pages: "a b" or "a b c"> < list (m:'duo',sec:700,…)
cd /tmp/claude-0/s/676820219990/scratchpad/v17/tout; . ./moi.sh; L=$1; bash $AT fermer > /dev/null; GENRE=aveugle bash $AT ouvrir; bash $AT relais; for n in $3; do bash $AT neuf page=$n mode=rien ile=$2; done; echo OUVERT; : > $L; TT=$(for n in $3; do echo -n "'$n',"; done)
i=0; while read -r x; do [ -z "$x" ] && continue; i=$((i+1)); echo "### $i $x $(date -u +%H:%M:%S)" >> $L; (echo "globalThis.ARGS_={T:[$TT],$x};"; cat ../robots/ensemble.js) > essais/_deux.js; timeout 290 bash $AT script essais/_deux.js s=280 >> $L 2>&1; done
echo FINI >> $L; bash $AT fermer
