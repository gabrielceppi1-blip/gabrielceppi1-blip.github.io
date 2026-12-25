#!/bin/bash
# aveugle.sh <log name> <essai.js…> : the present files into the workshop, then one blind page under its turn
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26/armes
bash $S/v25/tour.sh 5 bash -c "python3 fais_corr.py && cp corr.json essai/ && cp neuf/*.js essai/neuf/ && for f in data/*; do ln -sfn $S/v26/armes/\$f essai/f/\$(basename \$f); done; BASE=$S/v25/Final25 bash $S/v15/outils/refaire.sh essai | tail -3; bash essai/lance.sh $*"; echo "aveugle $1 fini"
