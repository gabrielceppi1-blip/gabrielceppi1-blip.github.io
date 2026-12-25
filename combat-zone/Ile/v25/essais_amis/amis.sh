#!/bin/bash
# amis.sh <journal> 'script.js={ARG}' … : NP blind pages (2) through the local relay (atelier b), one scenario after the other
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v25/e1/b; . ./moi.sh; O=log/$1.log; shift; : > $O; NP=${NP:-2}; L=$(echo a b c d | cut -d' ' -f1-$NP)
exec 7>$S/v25/lourd.lock; flock 7
for i in $(seq 1 400); do [ "$(free -m | awk 'NR==2{print $7}')" -gt $((NP*3300+1500)) ] && break; sleep 3; done; bash $AT fermer >/dev/null 7>&-
exec 8>$S/v25/assemble.lock; flock -s 8; bash $S/v15/outils/refaire.sh $DOSSIER > log/refaire.txt 2>&1 7>&-; GENRE=aveugle bash $AT ouvrir >> $O 7>&- 8>&-; bash $AT relais >> $O
for p in $L; do PRIO=1 bash $AT neuf page=$p mode=rien ile=2 w=900 h=520 2>&1 | tail -2 | tr '\n' ' ' | cut -c1-300 >> $O; echo >> $O; done; flock -u 8
for g in "$@"; do s=${g%%=*}; echo "######## ${g:0:200} $(date -u +%T)" >> $O; if [ $s = n_exe.js ]; then cat essais/$s > essais/_run_b.js; else { echo "const ARG=${g#*=};"; cat essais/n_mes.js essais/$s; } > essais/_run_b.js; fi; : > log/journal.log; timeout 295 bash $AT script essais/_run_b.js s=${SEC:-288} 2>&1 | cut -c1-3000 > log/.c; [ $s = n_exe.js ] || cut -c1-1500 log/journal.log >> $O; cat log/.c >> $O; done
bash $AT fermer >> $O; flock -u 7; echo "FINI $(date -u +%T)" >> $O
