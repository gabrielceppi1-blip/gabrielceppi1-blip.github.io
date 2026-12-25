#!/bin/bash
# suite.sh <list> : the pages of the list, one after the other, in one place of the machine. The list is read when the place comes.
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26/fluide; cp $1 log/.$(basename $1); while IFS= read -r l; do [ -n "$l" ] && echo "$(date -u +%T) $l" >> log/suite.out && bash -c "$l"; done < log/.$(basename $1); echo "$(date -u +%T) SUITE FINIE $1" >> log/suite.out
