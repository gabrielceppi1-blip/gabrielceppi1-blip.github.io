#!/bin/bash
# deux.sh <nom> <maps> : the same views with the new picture (<nom>) and with today's program (<nom>_av)
cd /tmp/claude-0/s/676820219990/scratchpad/v27/multi; MAPS=$2 bash outils/lance.sh $1 carte.cjs ${GO:-5}; [ -n "$SANS" ] || PRE=av_ HASH='#verif' MAPS=$2 bash outils/lance.sh $1_av carte.cjs ${GO:-5}
