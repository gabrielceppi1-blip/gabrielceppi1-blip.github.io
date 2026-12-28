#!/bin/bash
# refais.sh : toute la map, du plan aux donnees (environ 6 minutes)
cd "$(dirname "$0")"; set -e
[ "$1" = "suite" ] || { python3 plan3.py | cut -c1-600; python3 relief3.py | cut -c1-900; python3 dessin3.py; node --max-old-space-size=9000 voies3.mjs | cut -c1-900; }
[ -f finir3.py ] && python3 finir3.py | cut -c1-1500
[ -f jeu3.mjs ] && node --max-old-space-size=9000 jeu3.mjs | cut -c1-2500
[ -f donnees3.sh ] && bash donnees3.sh
echo TOUT FINI
