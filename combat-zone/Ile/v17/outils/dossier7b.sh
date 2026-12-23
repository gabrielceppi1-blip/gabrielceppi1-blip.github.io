#!/bin/bash
# bash dossier7b.sh name port : a working folder for version 1.7, on the sources and the data of the finished 1.6
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/v17/$1; mkdir -p $D/neuf $D/f $D/vues $D/essais
[ -f $D/crochets.py ] || cat > $D/crochets.py <<'P'
# My edits of the shared files, small and exact. Run by refaire.sh with the folder of the sources.
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v15/outils')
from ed import ed
R=sys.argv[1]
# ed(R+'regles.js',[("old text, exactly once","new text")])
P
for f in $S/v17/donnees/*; do b=$(basename "$f"); [ -e "$D/f/$b" ] && [ -z "$NEUF" ] || cp "$f" "$D/f/"; done
echo "export DOSSIER=$D PORT=$2 BASE=$S/v17/commun; AT=$S/v17/outils/at7.sh" > $D/moi.sh
. $D/moi.sh; bash $S/v15/outils/refaire.sh $D | tail -1; du -sm $D | cut -f1
