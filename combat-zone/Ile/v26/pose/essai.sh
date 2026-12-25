#!/bin/bash
# essai.sh : a copy of the assembled V2.5 with the six places in it (essai/code, essai/data). Hard links for the data: pose.py never writes in place.
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26/pose; exec 8>$S/v25/assemble.lock; flock -s 8
rm -rf $S/v26/pose/essai/code $S/v26/pose/essai/data; mkdir -p essai; cp -r $S/v25/Final25 essai/code; cp -rl $S/plus25 essai/data; python3 pose.py code=$S/v26/pose/essai/code data=$S/v26/pose/essai/data
