#!/bin/bash
# deux.sh <journal> : deux joueurs sur Valbrune (à lancer par atelier.sh aveugle)
V=/tmp/claude-0/s/676820219990/scratchpad/v26/valbrune; O=$V/log/$1.log; : > $O; cd $DOSSIER; bash $AT relais >> $O; bash $AT ferme page=a >> $O; mkdir -p log
for p in a b; do PRIO=1 bash $AT neuf page=$p mode=rien ile=2 w=900 h=520 2>&1 | tail -2 | tr '\n' ' ' | cut -c1-300 >> $O; done
{ echo 'const ARG={"carte":"valbrune","de":2,"manches":6,"ms":200000,"k":10};'; sed "s#v25/amis/log#v26/valbrune/${AT_:-atelier}/log#g" essais/n_mes.js; cat essais/n_coop.js; } > essais/_run_b.js; : > log/journal.log
timeout 595 bash $AT script essais/_run_b.js s=580 2>&1 | cut -c1-2500 > log/.c; cut -c1-900 log/journal.log >> $O; cat log/.c >> $O; echo "FINI $(date -u +%T)" >> $O
