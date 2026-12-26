#!/bin/bash
# bash huit.sh [ids…] : the true views of the places, one after the other
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v2/esc
for i in ${@:-cloitre rotonde serre toits chai train palace theatre}; do ATT=300 timeout 900 node banc/banc.cjs $i ${LISTE:-log/l_$i.json} w=${LARG:-960} h=${HAUT:-540} ${VERS:+vers=$VERS} > log/banc_$i.log 2>&1; echo "FIN $(date -u +%H:%M:%S)" >> log/banc_$i.log; done; echo TOUT
