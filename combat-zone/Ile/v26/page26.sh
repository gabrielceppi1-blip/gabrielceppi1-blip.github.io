#!/bin/bash
# page26.sh <journal> <PLAN> : the true page of the link lien26, nothing drawn (VIDE=1). Under S/v25/tour.sh 5.
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26; bash serveur26.sh; sleep 1; VIDE=${VIDE-1} PLAN=$2 MAXS=${MAXS:-900} timeout 1800 node page26.cjs "http://127.0.0.1:8761/lien26/$3" $S/v26/journal_$1.log ${LARGE:-480} ${HAUT:-270} > $S/v26/journal_$1.out 2>&1; echo FINI >> $S/v26/journal_$1.log
