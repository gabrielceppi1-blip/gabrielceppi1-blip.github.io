#!/bin/bash
# lance.sh <journal> 'script.js={ARG}' … : my pages (NP of them, one after the other), then the scripts; « encore » (a file of lines) starts again with fresh code. To be called under the lock:
#   flock -o $S/v25/lourd.lock bash lance.sh …      (it waits for GO Go of free memory once it holds the place)
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26/reseau; . ./moi.sh; O=log/$1.log; shift; : > $O; NP=${NP:-2}; L=$(echo a b c d | cut -d' ' -f1-$NP); GO=${GO:-7}
ferme(){ pkill -f "atelier6_amis.cjs $DOSSIER $PORT"; for i in $(seq 1 60); do pgrep -f "atelier6_amis.cjs $DOSSIER $PORT" >/dev/null || break; sleep .25; done; }
trap 'ferme; echo "FINI $(date -u +%T)" >> $O' EXIT; trap 'exit 1' TERM INT
mem(){ free -m | awk 'NR==2{print $7}'; }
attend(){ for i in $(seq 1 900); do [ "$(mem)" -gt $((GO*1000)) ] && return; [ $((i%20)) = 1 ] && echo "attend la mémoire : $(mem) Mo $(date -u +%T)" >> $O; sleep 2; done; echo "PAS DE MÉMOIRE" >> $O; exit 1; }
moi_(){ for p in $(pgrep -f "atelier6_amis.cjs $DOSSIER $PORT"); do for q in $(pgrep -P $p); do pgrep -P $q; done; done | while read r; do for x in $r $(pgrep -P $r); do grep -qz 'type=renderer' /proc/$x/cmdline 2>/dev/null && awk -v p=$x '/VmRSS|VmHWM/{printf "%s %d Mo ", $1, $2/1000}END{print p}' /proc/$x/status; done; done | sort -u; }
pages(){ ferme; rm -f lu.txt; if [ -f sans_corr ]; then echo '[]' > corr.json; echo 'BASE SEULE' >> $O; else python3 fais_corr.py; fi >> $O 2>&1 || { echo "CORRECTIONS MAUVAISES" >> $O; exit 1; }; bash $S/v15/outils/refaire.sh $DOSSIER > log/refaire.txt 2>&1; cat log/refaire.txt >> $O; attend; echo aveugle > .genre; AVEUGLE=1 setsid nohup node $DOSSIER/atelier6_amis.cjs $DOSSIER $PORT > atelier.log 2>&1 </dev/null & 
 for i in $(seq 1 60); do curl -s -m 1 http://127.0.0.1:$PORT/liste.json >/dev/null && break; sleep .25; done; node poste.mjs '{"a":"relais"}' >> $O; for p in $L; do node poste.mjs "{\"a\":\"neuf\",\"page\":\"$p\",\"mode\":\"rien\",\"ile\":2,\"w\":900,\"h\":520}" 2>&1 | tr '\n' ' ' | cut -c1-600 >> $O; echo " $(date -u +%T) libre $(mem)" >> $O; done; moi_ >> $O; }
un(){ s=${1%%=*}; echo "######## ${1:0:200} $(date -u +%T)" >> $O; { echo "const ARG=${1#*=};"; cat essais/n_mes.js essais/n_vif.js essais/$s; } > essais/_run_b.js; : > log/journal.log; node poste.mjs "{\"a\":\"script\",\"s\":${SEC:-1500}}" essais/_run_b.js 2>&1 | cut -c1-3000 > log/.c; cut -c1-1800 log/journal.log >> $O; tail -c 1800 log/.c >> $O; moi_ >> $O; }
pages; mapfile -t G < <(printf '%s\n' "$@")
for t in 1 2 3 4 5 6; do for g in "${G[@]}"; do [ -f assez ] && break; [ -n "$g" ] && un "$g"; [ -f encore ] && break; done; [ -f encore ] || break; mapfile -t G < encore; rm -f encore assez; echo "======== ENCORE $(date -u +%T)" >> $O; pages; done; rm -f assez
