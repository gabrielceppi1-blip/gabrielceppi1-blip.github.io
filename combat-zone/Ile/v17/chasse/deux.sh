#!/bin/bash
# robots together, two pages: bash deux.sh
cd /tmp/claude-0/s/676820219990/scratchpad/v17/chasse; . ./moi.sh; bash $AT fermer > /dev/null; GENRE=aveugle bash $AT ouvrir; bash $AT relais; for n in a b; do bash $AT neuf page=$n mode=rien; done; echo OUVERT; : > deux.log
i=0; while read -r x; do i=$((i+1)); echo "### $i $x $(date -u +%H:%M:%S)" >> deux.log; (echo "globalThis.ARGS_={T:['a','b'],$x};"; cat ../robots/ensemble.js) > essais/_deux.js; timeout 290 bash $AT script essais/_deux.js s=280 >> deux.log 2>&1; done <<'L'
m:'survie',carte:'ligne',sec:420,ms:150000,seed:11,vie:85,balles:1
m:'duo',sec:700,ms:200000,seed:12,vie:50,balles:1
m:'mme',carte:'bourg',sec:400,ms:150000,seed:13
m:'survie',carte:'valbrune',sec:420,ms:150000,seed:14,vie:85,balles:1
m:'rd',carte:'gare',sec:400,ms:150000,seed:15,dur:1
m:'quatuor',sec:700,ms:200000,seed:16,vie:50,balles:1
L
echo FINI >> deux.log; bash $AT fermer
