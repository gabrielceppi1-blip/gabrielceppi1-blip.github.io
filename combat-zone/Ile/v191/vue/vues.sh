# bash vues.sh <script.js> <json ARG> <log> [s] : node side script on the page a
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v191/vue; . ./moi.sh; { echo "const ARG=$2;"; cat essais/$1; } > essais/_run_$3.js; timeout $((${4:-280}+15)) bash $AT script essais/_run_$3.js s=${4:-280} > log/$3.log 2>&1; echo "FINI $(date -u +%H:%M:%S)" >> log/$3.log
