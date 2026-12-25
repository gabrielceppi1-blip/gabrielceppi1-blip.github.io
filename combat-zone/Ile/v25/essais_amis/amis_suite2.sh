#!/bin/bash
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v25/e1; until grep -q '^FINI' b/log/f2.log; do sleep 2; done; pkill -f 'amis_suite.sh'; sleep 3
bash amis.sh f3 'n_multi.js={"m":"mme","carte":"usine","tenues":["braise","rivemorte"],"armes":["PKM","Ballista"],"ms":45000}' 'n_multi.js={"m":"inf","carte":"marche","tenues":["vieuxgivre","neige"],"ms":120000}' 'n_voiture.js={"k":["pickup","quad"]}' 'n_exe.js={}'
