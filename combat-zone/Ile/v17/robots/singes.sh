#!/bin/bash
# bash singes.sh <folder with an open blind page> <log> < list : the monkey, one match for each line; the page is opened again when it dies
D=$1; L=$2; cd $D; . ./moi.sh; : > $L; while read -r x; do [ -z "$x" ] && continue; echo "### $x $(date -u +%H:%M:%S)" >> $L; r=$(timeout 118 bash $AT run essais/singe_jeu.js s=110 "args=$x" 2>&1); echo "$r" | cut -c1-4000 >> $L; if echo "$r" | grep -q "crashed\|closed\|RATE"; then echo "(page rouverte)" >> $L; bash ouvre.sh > ouvre.log 2>&1; fi; done; echo FINI >> $L
