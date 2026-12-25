#!/bin/bash
# file.sh <GB> <list> : waits for a place, then the pages of the list (suite.sh). 99: another suite of mine is running, asked again.
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26/fluide; while :; do bash $S/v25/tour.sh $1 bash outils/suite.sh $2; [ $? = 99 ] || break; sleep 5; done
