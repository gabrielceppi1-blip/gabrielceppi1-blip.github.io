#!/bin/bash
# chaine29.sh [vite] [noms] : batit, copie les images, photographie tout le lieu -> ../vues29.jpg (journal ../bat29.log)
S=/tmp/claude-0/s/676820219990/scratchpad;cd $S/equipes/stade29/donnees;rm -f ../fini29;date > ../bat29.log
bash py.sh bat29.py "$@" >> ../bat29.log 2>&1;$S/blender/env/bin/python images29.py >> ../bat29.log 2>&1
mapfile -t V < vues29.txt;L=960 H=600 $S/blender/env/bin/python vue29.py ../vues29.jpg "${V[@]}" > ../vue29.log 2>&1;[ "$C" = 1 ] && bash ../../place.sh bash controle29.sh v > ../controle.log 2>&1;date >> ../bat29.log;touch ../fini29
