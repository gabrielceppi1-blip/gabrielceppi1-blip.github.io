# bash cpu.sh <journal> '{ARG}' [runs of ordinary scripts after…] : the profile of a match on one blind page
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v2/br; . ./moi.sh; AT=$S/v2/br/outils/at.sh; O=$S/v2/br/log/$1.log; A=$2; shift 2; : > $O; bash $AT fermer >/dev/null; GENRE=aveugle bash $AT ouvrir >> $O; PRIO=1 bash $AT neuf mode=rien ile=2 2>&1 | tail -1 >> $O
{ echo "const ARG=$A;"; cat essais/cpu.js; } > essais/_run_cpu.js; timeout 295 bash $AT script $S/v2/br/essais/_run_cpu.js s=290 2>&1 | cut -c1-6000 >> $O
for a in "$@"; do echo "== ${a%%=*} $(date -u +%H:%M:%S)" >> $O; timeout 290 bash $AT run $S/v2/br/essais/${a%%=*} s=285 "args=${a#*=}" 2>&1 | cut -c1-14000 >> $O; done
bash $AT fermer >> $O; echo "FINI $(date -u +%H:%M:%S)" >> $O
