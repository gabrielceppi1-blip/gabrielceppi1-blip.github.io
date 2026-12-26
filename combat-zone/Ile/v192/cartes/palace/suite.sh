#!/bin/bash
cd /tmp/claude-0/s/676820219990/scratchpad/v192/cartes
until tail -1 palace/tmp/final.log | grep -q fini; do sleep 2; pgrep -f 'faire_p.py palace final' > /dev/null || break; done
tail -1 palace/tmp/final.log | grep -q fini || { echo RATE; exit; }
rm -rf palace/garde2; cp -r palace/sortie palace/garde2
python3 -I palace/polir.py $PWD/palace/sortie palace
timeout 200 /tmp/claude-0/s/676820219990/scratchpad/blender/env/bin/python -I palace/retouche.py palace 2>&1 | tail -1
echo PRET; date -u
./voir3.sh palace f2 ombre=2048 vue=-8.2,-4.3,1.6,1,0,2.0 vue=0,-6.8,1.6,0,2,2.4 vue=-3.6,-3.4,1.7,.4,0,1.5 vue=-16.2,3,1.6,-15,-6,1.4 vue=-13.2,-1.5,1.7,-18.5,3,1.6 vue=-7.2,9.9,1.7,3,9.6,1.2 vue=2.5,-11.0,1.6,-7,-8.5,1.3 vue=-11.2,-11.2,1.65,3,-9,1.35
date -u; echo FINI
