#!/bin/bash
# vues.sh <image> : 8 vues en une image (4 parvis au sol, 4 quais). PARV="…" QUAI="…" pour changer
cd /tmp/claude-0/s/676820219990/scratchpad/equipes/gare29/donnees;rm -f ../essai/_w*
OFF=1.2 python3 vue_gm.py ../essai/_p.jpg ${PARV:-"-14,47,1.7>4,20,8,74" "36,40,1.7>12,18,8,72" "66,44,1.7>84,22,6,70" "-78,48,1.7>-62,30,5,72"} 2>&1 | tail -2 | cut -c1-300
rm -f ../essai/_w*; OFF=${OQ:-0} python3 vue_gm.py ../essai/_q.jpg ${QUAI:-"-75,95,62>4,-4,2,52" "-52,-3.4,2.9>0,1,5,74" "5.5,19.6,2.9>-3,2,6.2,84" "54,-74,1.9>22,-50,6,70"} 2>&1 | tail -2 | cut -c1-300
python3 -c "
from PIL import Image
a,b=Image.open('../essai/_p.jpg'),Image.open('../essai/_q.jpg');q=Image.new('RGB',(a.width,a.height+b.height));q.paste(b,(0,0));q.paste(a,(0,b.height));q.save('$1',quality=86)"
