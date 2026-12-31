#!/bin/bash
# tout1.sh : modeles gratuits, kit, batiments
D=/tmp/claude-0/s/676820219990/scratchpad/equipes/ecole;cd $D/donnees
[ -n "$SANS" ] || bash py.sh $D/outils/convertit_er.py | grep -v INFO | grep "^==\|RATE\|Error" | cut -c1-240 > $D/essai/conv.log
bash py.sh fab_er.py | grep -v INFO | tail -30 > $D/essai/kit.log
bash py.sh bat_er.py | grep -v INFO | tail -20 > $D/essai/bat.log
echo FINI >> $D/essai/bat.log
