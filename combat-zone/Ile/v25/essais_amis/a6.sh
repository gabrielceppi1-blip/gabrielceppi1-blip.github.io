#!/bin/bash
cd /tmp/claude-0/s/676820219990/scratchpad/v25/e1; until grep -q FINI a/log/m5.log; do sleep 1; done; M='n_mem.js={}'
bash lance.sh a m6 "$M" 'centieme.js={"carte":"valbrune","cle":2}' "$M" 'centieme.js={"carte":"valbrune","cle":1,"suite":1}' "$M" 'centieme.js={"carte":"ligne","cle":1}' "$M" 'match.js={"L":[["mme","usine",0]]}' "$M" 'match.js={"L":[["mme","usine",0],["mme","usine",0]]}' "$M" 'royale.js={"L":["solo"],"fins":["perd"]}' "$M" 'royale.js={"L":["trio"]}' "$M"
