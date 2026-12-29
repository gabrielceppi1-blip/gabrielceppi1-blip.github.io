#!/bin/bash
# vues.sh image.jpg : ten places on foot in different streets, one at the edge of the town, the whole from the sky
cd "$(dirname "$0")"; export L=${L:-840} H=${H:-525}
bash ../../place.sh python3 vue_sol.py $1 "116,-44,+3>98,-54,+.5,75" "47,-66,+2.2>40,-40,+1,78" "62,14,+1.9>30,8,+1.2,75" "-61,-52,+1.9>-58,-25,+1.5,75" "-80,46,+1.9>-68,20,+1,75" "19,-28,+1.9>14,0,+1.5,75" "68,-20,+2>60,-40,+.8,78" "-10,-8,+1.9>-40,2,+1,78" 2>&1 | grep -v "GL Driver" | head -30 | cut -c1-300
