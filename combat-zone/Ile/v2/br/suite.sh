# bash suite.sh <journal> <dossier> <port> 'script.js={args}' … : on a page that is already open, then closes it
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v2/br; O=$S/v2/br/log/$1.log; export DOSSIER=$S/v2/$2 PORT=$3; shift 3; : > $O
for a in "$@"; do echo "== ${a%%=*} $(date -u +%H:%M:%S)" >> $O; timeout 290 bash outils/at.sh run $S/v2/br/essais/${a%%=*} s=285 "args=${a#*=}" 2>&1 | cut -c1-15000 >> $O; done; bash outils/at.sh fermer >> $O; echo "FINI $(date -u +%H:%M:%S)" >> $O
