# bash s.sh <script.js> [json args] [seconds] : a node-side script on the two open pages
cd /tmp/claude-0/s/676820219990/scratchpad/v191/ensemble2; . ./moi.sh; { echo "const ARG=${2:-{\}};"; cat essais/_mes.js essais/$1; } > essais/_run_${4:-x}.js; timeout $((${3:-280}+15)) bash $AT script essais/_run_${4:-x}.js s=${3:-280} 2>&1 | cut -c1-2500; echo FINI $(date -u +%H:%M:%S)
