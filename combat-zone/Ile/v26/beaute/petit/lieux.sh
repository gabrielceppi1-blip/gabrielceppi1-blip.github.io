#!/bin/bash
cd /tmp/claude-0/s/676820219990/scratchpad/v26/beaute/petit
for q in "q=0" "lieu=valbrune" "lieu=bourg" "lieu=quai7" "lieu=ligne" "lieu=ruines"; do for v in avant apres; do n=0; [ "$q" = "q=0" ] && n=7; nice -n 10 timeout 300 node petit.cjs $v rue "$q" $n; done; done
nice -n 10 timeout 400 node petit.cjs avant rue,mur,ombre "" 11; nice -n 10 timeout 400 node petit.cjs apres rue,mur,ombre "" 11
