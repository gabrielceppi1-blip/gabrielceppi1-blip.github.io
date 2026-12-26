#!/bin/bash
# opens the page of the whole version, then lets the monkey play the list. bash tout_singes.sh <list> <log> [1|2: the map]
cd /tmp/claude-0/s/676820219990/scratchpad/v17/tout; export ILE=${3:-1}; bash ouvre.sh > ouvre.log 2>&1; bash ../robots/singes.sh $PWD $PWD/$2 < ../robots/$1; . ./moi.sh; bash $AT fermer
