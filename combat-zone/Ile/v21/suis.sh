S=/tmp/claude-0/s/676820219990/scratchpad; for i in $(seq 1 130); do grep -q "ERREURS\|Error" $S/v21/clic_a.log && break; sleep 5; done; cut -c1-220 $S/v21/clic_a.log
