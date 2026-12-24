#!/bin/bash
# last touches of the light, lighter pictures: reads tmp/sortie (what faire4.py wrote), writes sortie
cd /tmp/claude-0/s/676820219990/scratchpad/v192; timeout 98 ../blender/env/bin/python -I cartes/retouche4.py toits prendre lift=.9,.10,.03 lampe=0,3.55,1.9,1,.66,.34,110,6 img=cartes/toits/tmp/img.json film.expo=2.8 film.ct=.11 film.pied=.36 zone=-6.2,-10,-2.7,6.2,-4.4,-.26,.62 zone=-2.42,-2.42,0,2.42,2.42,3.2,.80 droit=pierre,brique,enduit_o,enduit_g,enduit_r lisse=bois,taille,zinc:0.12 lisse=enduit_g,enduit_o,enduit_r:0.11 q=82 "$@"
