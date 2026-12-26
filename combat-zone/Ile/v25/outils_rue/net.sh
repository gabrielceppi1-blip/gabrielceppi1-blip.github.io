#!/bin/bash
# net.sh [cas=… m=… images] : measures of the clean picture, when the memory allows it → log/net.txt
cd /tmp/claude-0/s/676820219990/scratchpad/v22/rue; for i in $(seq 1 40); do A=$(free -m | awk 'NR==2{print $7}'); [ $A -gt 3500 ] && break; sleep 5; done; echo "libre $A" > log/net.txt; node banc/net.cjs "$@" >> log/net.txt 2>&1; echo FINI >> log/net.txt
