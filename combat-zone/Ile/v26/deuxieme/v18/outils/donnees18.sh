#!/bin/bash
# bash donnees18.sh : all the data of the 1.8 in plus18 (houses, furniture, light, ground, steps), the old shapes taken away
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S; python3 v18/outils/assembler.py plus18 && python3 v18/outils/terrain18.py plus18 && python3 v18/outils/alleger.py plus18; [ -d v18/largages/sons ] && cp v18/largages/sons/*.mp3 plus18/ 2>/dev/null; cp v18/sons/porte_*.mp3 plus18/; du -sh plus18 | cut -f1
