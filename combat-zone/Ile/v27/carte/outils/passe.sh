#!/bin/bash
# passe.sh <name> <view@hour[@weather]>… ["q=w=1280&h=720&niv=normal"] : pictures of the island in vues/<name>/, log in outils/log/<name>.log (last line FIN). Run it in the background, then attends.sh.
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v27/carte/outils; mkdir -p log; O=log/$1.log; : > $O
bash $S/v25/tour.sh ${GO:-5} timeout 1500 nice -n 3 node page27.cjs "$@" equipe=v26/carte27 >> $O 2>&1; echo FIN >> $O
