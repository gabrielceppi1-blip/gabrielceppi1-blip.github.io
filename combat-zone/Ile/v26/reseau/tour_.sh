#!/bin/bash
# tour_.sh <Go> <pages> <journal> 'script={…}' … : in the queue of everybody, then my pages
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26/reseau; G=$1; N=$2; shift 2; NP=$N GO=$((G-2)) setsid nohup bash $S/v25/tour.sh $G bash lance.sh "$@" > log/$1.out 2>&1 < /dev/null &
