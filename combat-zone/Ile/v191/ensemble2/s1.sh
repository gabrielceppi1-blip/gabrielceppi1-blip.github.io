# bash s1.sh '{json}' [seconds] : the true page and the weightless friend
cd /tmp/claude-0/s/676820219990/scratchpad/v191/ensemble2; . ./moi.sh; { echo "const ARG=$1;"; cat essais/_mes.js essais/_ami.js essais/seul2.js; } > essais/_run_s1.js; timeout $((${2:-280}+10)) bash $AT script essais/_run_s1.js s=${2:-280} page=constructor 2>&1 | cut -c1-2500; echo FINI $(date -u +%H:%M:%S)
