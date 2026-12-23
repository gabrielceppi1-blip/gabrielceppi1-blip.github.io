#!/bin/bash
# bash campagne.sh <folder of a workshop already open> <log> : the robot plays everything, one mode after the other
D=$1; L=$2; cd $D; . ./moi.sh; cp /tmp/claude-0/s/676820219990/scratchpad/v17/robots/robot.js essais/robot.js; : > $L
i=0; while read -r x; do [ -z "$x" ] && continue; i=$((i+1)); echo "### $i $x $(date -u +%H:%M:%S)" >> $L; timeout 170 bash $AT run essais/robot.js s=160 "args={$x}" >> $L 2>&1; done
echo "FINI $(date -u +%H:%M:%S)" >> $L
