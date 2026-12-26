#!/bin/bash
# opens the page of the whole version, lets the robot play a list, then the monkey another one. bash tout_robots.sh <robot list> <log> <map> [<monkey list>]
cd /tmp/claude-0/s/676820219990/scratchpad/v17/tout; export ILE=${3:-1}; bash ouvre.sh > ouvre.log 2>&1; bash ../robots/campagne.sh $PWD $PWD/$2 < ../robots/$1; [ -n "$4" ] && bash ../robots/singes.sh $PWD $PWD/s_$2 < ../robots/$4; . ./moi.sh; bash $AT fermer
