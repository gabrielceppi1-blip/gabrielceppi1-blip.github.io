#!/bin/bash
# prises.sh : les 4 vues de controle -> essai/planche.jpg
cd /tmp/claude-0/s/676820219990/scratchpad/equipes/place_cm/donnees
python3 scene.py $PWD/../essai/a.jpg "8,-125,62>8,-14,4,50" moyen 2>&1 | head -1
python3 scene.py $PWD/../essai/b.jpg "${1:-8,-60,1.75>8,20,9,72;-6,-30,1.75>-26,-10,4.5,72;-20,-30,1.75>-36,-42,3.6,70}" 2>&1 | head -1
python3 - <<'P'
from PIL import Image
E='../essai/';A=[Image.open(E+f) for f in('a_0.jpg','b_0.jpg','b_1.jpg','b_2.jpg')];W=1000;R=[a.resize((W,a.height*W//a.width),Image.LANCZOS) for a in A];h=max(r.height for r in R[:2]);h2=max(r.height for r in R[2:]);o=Image.new('RGB',(2*W+8,h+h2+8),(255,255,255));o.paste(R[0],(0,0));o.paste(R[1],(W+8,0));o.paste(R[2],(0,h+8));o.paste(R[3],(W+8,h+8));o.save(E+'planche.jpg',quality=90)
P
