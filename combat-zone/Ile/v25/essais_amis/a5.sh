#!/bin/bash
cd /tmp/claude-0/s/676820219990/scratchpad/v25/e1; until grep -q FINI a/log/m4.log; do sleep 1; done
bash lance.sh a m5 'armes.js={"de":0,"a":99}' 'robot_m.js={"m":"tournoi","carte":"","aide":1,"l":1}' 'robot_m.js={"m":"rd","carte":"gare","aide":1,"l":1}' 'robot_m.js={"m":"inf","carte":"scierie","aide":1,"l":1}'
