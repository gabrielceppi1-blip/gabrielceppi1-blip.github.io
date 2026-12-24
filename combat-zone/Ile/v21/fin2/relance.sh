#!/bin/bash
# bash relance.sh : closes the bench of this folder and opens it again (about 100 s) ; then curl localhost:9900/…
D=/tmp/claude-0/s/676820219990/scratchpad/v21/fin2; cd $D; for p in $(pgrep -f "node banc/serveur.cjs"); do pkill -9 -P $p; kill -9 $p; done; sleep 1; setsid nohup nice -n -2 node banc/serveur.cjs fin=2 w=${W:-640} h=${H:-360} lisse=${LISSE:-0} textures=${TEX:-0} ombre=2048 pres=1024 carte=${CARTE:-ligne} > log/serveur.log 2>&1 &
for i in $(seq 1 100); do sleep 3; grep -q "écoute\|RATE" $D/log/serveur.log && break; done; tail -4 $D/log/serveur.log
