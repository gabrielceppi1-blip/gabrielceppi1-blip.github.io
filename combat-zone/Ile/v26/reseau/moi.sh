export DOSSIER=/tmp/claude-0/s/676820219990/scratchpad/v26/reseau PORT=9951 BASE=/tmp/claude-0/s/676820219990/scratchpad/v25/Final25; AT=/tmp/claude-0/s/676820219990/scratchpad/v17/outils/m2/at_libre.sh
# my own copy of the assembled V2.6 of the moment (hard links for the data, read only): « touch base26; bash fige.sh »
if [ -f $DOSSIER/base26 ]; then export BASE=$DOSSIER/base; ln -sfn $DOSSIER/plus $DOSSIER/f; else ln -sfn /tmp/claude-0/s/676820219990/scratchpad/plus25 $DOSSIER/f; fi
