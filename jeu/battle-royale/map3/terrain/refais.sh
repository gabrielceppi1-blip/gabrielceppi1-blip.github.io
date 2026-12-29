#!/bin/bash
# refais.sh : toute la map (8 min) | refais.sh voies : relief naturel garde, hauteurs des voies et la suite (5 min) | refais.sh suite : finitions seules (3 min)
cd "$(dirname "$0")"; set -e; cp -f /dev/null ../travail/etapes.log
if [ "$1" = "" ]; then python3 plan3.py | cut -c1-600; python3 relief3.py | cut -c1-900; python3 dessin3.py; fi
if [ "$1" = "voies" ]; then python3 relief3.py suite | cut -c1-900; fi
if [ "$1" != "suite" ]; then node --max-old-space-size=9000 voies3.mjs | cut -c1-900; python3 pentes.py | cut -c1-900; fi
python3 finir3.py | cut -c1-1500; node --max-old-space-size=9000 jeu3.mjs | cut -c1-2500; bash donnees3.sh
echo TOUT FINI
