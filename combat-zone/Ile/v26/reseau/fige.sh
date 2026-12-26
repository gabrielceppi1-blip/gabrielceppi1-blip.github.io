#!/bin/bash
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26/reseau; exec 7>$S/v26/assemble26.lock; flock -s -w 100 7 || exit 1; rm -rf plus base; cp -al $S/plus26 plus; cp -r $S/v26/Final26 base; echo "figé $(date -u +%T) : $(ls plus | wc -l) fichiers"
