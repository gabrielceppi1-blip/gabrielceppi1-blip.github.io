# bash essai.sh 'script.js={json}' … : scripts in the open page
cd /tmp/claude-0/s/676820219990/scratchpad/v191/ensemble; . ./moi.sh; for a in "$@"; do echo "=== $a"; timeout 175 bash $AT run essais/${a%%=*} s=160 "args=${a#*=}" 2>&1 | cut -c1-5000; done; date -u +%H:%M:%S
