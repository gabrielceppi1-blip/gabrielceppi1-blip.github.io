#!/bin/bash
cd /tmp/claude-0/s/676820219990/scratchpad/v25/e1; until grep -q FINI a/log/m3.log; do sleep 1; done
bash lance.sh a m4 'armes.js={"de":0,"a":18}' 'armes.js={"de":18,"a":60}' 'menus.js={"hasard":250}' 'royale.js={"L":["duo"]}' 'royale.js={"L":["trio"]}' 'zomb21.js={"carte":"ligne"}' 'zomb21.js={"carte":"valbrune"}' 'centieme.js={"carte":"ligne","cle":2,"suite":1}' 'centieme.js={"carte":"ligne","cle":1}' 'centieme.js={"carte":"valbrune","cle":2}' 'centieme.js={"carte":"valbrune","cle":1,"suite":1}' 'armes.js={"de":0,"a":99}'
