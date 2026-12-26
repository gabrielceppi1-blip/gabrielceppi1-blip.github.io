cd /tmp/claude-0/s/676820219990/scratchpad/v192/bots/banc; for a in "$@"; do timeout 110 node ${V:-apres}.mjs "$a" | sed 's/ (tire/(/g; s/s, tue en /s,/g'; done; date -u +%H:%M:%S
