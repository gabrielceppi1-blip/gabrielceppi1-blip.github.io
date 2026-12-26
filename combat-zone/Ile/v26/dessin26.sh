#!/bin/bash
# dessin26.sh <journal> <étapes> : a drawn page of the link, only once 8 GB are really free (less, and the machine kills pages, ours or those of others). Under flock lourd2.lock (link to be sent) or tour.sh.
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26; until [ "$(free -m | awk 'NR==2{print $7}')" -gt 8500 ]; do sleep 2; done
VIDE= REDUIT=${REDUIT:-4} PHOTO=$S/v26/atelier26/vues/lien MAXS=1400 LARGE=960 HAUT=540 bash page26.sh $1 $2
