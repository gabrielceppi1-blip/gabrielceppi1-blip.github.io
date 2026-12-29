#!/bin/bash
# deux.sh : tout_cm.sh puis une 2e pose sur la meme copie et le controle
cd /tmp/claude-0/s/676820219990/scratchpad/equipes/place_cm/donnees; PY=/tmp/claude-0/s/676820219990/scratchpad/blender/env/bin/python; bash tout_cm.sh
bash garde.sh $PY pose.py ../essai/pret ../essai/data > ../pose2.log 2>&1; bash garde.sh $PY ../../final/flotte.py ../essai/pret CENT-MARCHES 130 > ../flotte2.log 2>&1; echo FINI > ../fini.txt
