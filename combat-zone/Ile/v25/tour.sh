#!/bin/bash
# tour.sh <GB of free memory needed> <command…> : two places for the pages of all the teams. The place is given back when the command ends (what it leaves behind does not keep it).
G=$1; shift; D=/tmp/claude-0/s/676820219990/scratchpad/v25
while :; do for i in 1 2; do L=$D/lourd.lock; [ $i = 2 ] && L=$D/lourd2.lock
 if [ "$(free -m | awk 'NR==2{print $7}')" -gt $((G*1000)) ]; then flock -o -n -E 99 $L "$@"; r=$?; [ $r = 99 ] || exit $r; fi; done; sleep $((3+RANDOM%5)); done
