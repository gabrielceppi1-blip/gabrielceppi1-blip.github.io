#!/bin/bash
cd $(dirname $0); until grep -q FINI p1.log 2>/dev/null; do sleep 3; done
export IMG=/tmp/claude-0/s/676820219990/scratchpad/equipes/batir/vue/img PY=dessin.py; A="-e $PWD/essai"
{ ./va.sh $A images 4; ./va.sh $A clignote; ./va.sh $A pose; } > dessin.log 2>&1; mkdir -p dess; mv tmp/img_* tmp/clig.json tmp/pose.json dess/; unset PY
./passe.sh p2
