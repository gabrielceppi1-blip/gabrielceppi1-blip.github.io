#!/bin/bash
# trois.sh : the sheet of the quarters in small passes (one page holds about 5 quarters)
cd /tmp/claude-0/s/676820219990/scratchpad/v27/carte; Q="q=w=1280&h=720&niv=normal"
bash outils/passe.sh f1 avion@13 avion2@19 avion@23 chateau@16 stade@13 "$Q"
bash outils/passe.sh f2 vertige@13 gare@13 claqueden@13 coudeacou@15 "$Q"
bash outils/passe.sh f3 midipile@13 clairalle@17 portrouil@13 barrage@13 tunnel2@13 "$Q"
