#!/bin/bash
# suite.sh : tout refaire (modeles, images manquantes, planche, bots, deux poses d'essai sur une copie, controles, triangles)
cd $(dirname $0);bash fait.sh 2>&1 | grep -v "^FAIT" | cut -c1-300;python3 trouve_pv.py;python3 planche_pv.py v1;bash tout_pv.sh 2>&1 | cut -c1-420;python3 triangles_pv.py;echo TOUT FINI
