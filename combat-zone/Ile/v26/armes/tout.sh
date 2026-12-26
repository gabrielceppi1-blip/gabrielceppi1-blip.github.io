#!/bin/bash
# one blind page (all checks), then the bench (prises + the sheet), each under its own turn of tour.sh
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26/armes
bash $S/v25/tour.sh 5 bash essai/lance.sh tir tir.js dix2.js; echo aveugle-fini
bash $S/v25/tour.sh 8 bash $S/v26/armes/run.sh; echo banc-fini
