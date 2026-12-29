#!/bin/bash
# tout29.sh : ground -> wall -> buildings named (default: the wall alone) -> walk, bots, two poses on a copy, floating objects. 5 min.
cd "$(dirname "$0")";bash py.sh fais_sol.py murs plan vue > ../sol0.log 2>&1
bash py.sh bat_sf.py $(python3 -c "import json;print(*['mur%d'%k for k in range(len(json.load(open('enceinte.json'))))])") "$@" > ../bat.log 2>&1; grep -E "RATE|Error" ../bat.log
rm -f ../flotte.log; bash ../../place.sh bash suite29.sh
