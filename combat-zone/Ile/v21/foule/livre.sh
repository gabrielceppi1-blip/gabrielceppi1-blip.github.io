#!/bin/bash
# livre.sh "ligne pour PRET.md" : pose le module dans pret/ par renommage, ajoute une ligne
S=/tmp/claude-0/s/676820219990/scratchpad; P=$S/v21/materiel/pret
cp $S/v21/foule/neuf/finale2_foule.js $P/.finale2_foule.tmp && mv $P/.finale2_foule.tmp $P/finale2_foule.js
[ -n "$1" ] && printf -- '- %s [F foule] %s\n' "$(date -u +%H:%M)" "$1" >> $S/v21/materiel/PRET.md
ls -la $P/finale2_foule.js
